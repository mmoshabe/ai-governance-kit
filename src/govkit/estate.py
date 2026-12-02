"""Read-only compliance checks against real systems (GitHub first), producing dated evidence.

    govkit estate-scan --github-owner <user-or-org> [--out estate/]

Every check only reads settings through the provider's API; nothing is changed. Each result is pass, fail, or
unknown (with the reason, e.g. "token lacks the read:user scope"), never a guess. Results map to controls in the
frameworks (ISO/IEC 27001 Annex A, SOC 2, POPIA), so the output is evidence an auditor can read.

Findings describe real weaknesses in live systems: write them to a private folder (the default `estate/` is
gitignored) and fix them before publishing anything.
"""

from __future__ import annotations

import json
import subprocess
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


@dataclass
class Result:
    check: str
    target: str
    status: str  # pass | fail | unknown | n/a
    detail: str
    controls: str


CHECKS = {
    "GH-2FA": ("Account has two-factor authentication", "ISO A.8.5 · SOC 2 CC6.1 · POPIA s 19"),
    "GH-BRANCH": ("Default branch protected (protection rule or ruleset)", "ISO A.8.32 · SOC 2 CC8.1"),
    "GH-SECRET-SCAN": ("Secret scanning enabled", "ISO A.8.12 · SOC 2 CC6.7 · POPIA s 19"),
    "GH-PUSH-PROTECT": ("Push protection blocks committed secrets", "ISO A.8.12 · SOC 2 CC6.7"),
    "GH-SECRET-ALERTS": ("No open secret-scanning alerts", "ISO A.8.12, A.5.26 · SOC 2 CC7.3"),
    "GH-DEPENDABOT": ("Dependency vulnerability alerts on, none high/critical open", "ISO A.8.8 · SOC 2 CC7.1"),
    "GH-ACTIONS-TOKEN": ("CI token is read-only by default (least privilege)", "ISO A.8.2 · SOC 2 CC6.1"),
}


def gh(path: str) -> tuple[int, object]:
    """GET a GitHub API path with the gh CLI's existing login. Returns (HTTP status, parsed body or None)."""
    r = subprocess.run(["gh", "api", "-i", path], capture_output=True, text=True)
    head, _, body = r.stdout.partition("\r\n\r\n") if "\r\n\r\n" in r.stdout else r.stdout.partition("\n\n")
    try:
        status = int(head.split()[1])
    except (IndexError, ValueError):
        status = 0
    try:
        return status, json.loads(body) if body.strip() else None
    except json.JSONDecodeError:
        return status, None


def gh_all(path: str) -> list:
    r = subprocess.run(["gh", "api", "--paginate", path], capture_output=True, text=True)
    out = []
    for chunk in r.stdout.replace("][", "]\n[").splitlines():
        if chunk.strip():
            out.extend(json.loads(chunk))
    return out


def res(check: str, target: str, status: str, detail: str) -> Result:
    return Result(check, target, status, detail, CHECKS[check][1])


def account_checks() -> list[Result]:
    _, user = gh("user")
    tfa = (user or {}).get("two_factor_authentication")
    if tfa is None:
        return [res("GH-2FA", "account", "unknown", "Not visible to this token; run `gh auth refresh -s read:user`, or check Settings > Password and authentication")]
    return [res("GH-2FA", "account", "pass" if tfa else "fail", "enabled" if tfa else "two-factor authentication is OFF")]


def repo_checks(owner: str, repo: dict) -> list[Result]:
    name = repo["full_name"]
    out: list[Result] = []
    branch = repo.get("default_branch", "main")
    st, _ = gh(f"repos/{name}/branches/{branch}/protection")
    rs_st, rules = gh(f"repos/{name}/rules/branches/{branch}")
    protected = st == 200 or (rs_st == 200 and bool(rules))
    out.append(res("GH-BRANCH", name, "pass" if protected else "fail",
                   f"{branch} protected" if protected else f"{branch} has no protection rule or ruleset: anyone with push access can force-push or skip CI"))
    sa = repo.get("security_and_analysis") or {}
    for check, key in (("GH-SECRET-SCAN", "secret_scanning"), ("GH-PUSH-PROTECT", "secret_scanning_push_protection")):
        status = (sa.get(key) or {}).get("status")
        if status is None:
            out.append(res(check, name, "n/a" if repo["private"] else "unknown",
                           "not available for this private repository on this plan" if repo["private"] else "setting not returned"))
        else:
            out.append(res(check, name, "pass" if status == "enabled" else "fail", status))
    st, alerts = gh(f"repos/{name}/secret-scanning/alerts?state=open&per_page=100")
    if st == 200:
        n = len(alerts or [])
        out.append(res("GH-SECRET-ALERTS", name, "pass" if n == 0 else "fail", f"{n} open secret alert(s)"))
    else:
        out.append(res("GH-SECRET-ALERTS", name, "n/a" if st == 404 else "unknown", f"HTTP {st}"))
    st_va, _ = gh(f"repos/{name}/vulnerability-alerts")
    if st_va == 204:
        st, alerts = gh(f"repos/{name}/dependabot/alerts?state=open&per_page=100")
        sev = [((a.get("security_advisory") or {}).get("severity") or "unknown") for a in (alerts or [])] if st == 200 else []
        bad = [s for s in sev if s in ("high", "critical")]
        detail = f"{len(sev)}{"+" if len(sev) == 100 else ""} open alert(s)" + (f", {len(bad)} high/critical" if bad else "")
        out.append(res("GH-DEPENDABOT", name, "fail" if bad else "pass", detail))
    else:
        out.append(res("GH-DEPENDABOT", name, "fail", "vulnerability alerts are switched off"))
    st, perms = gh(f"repos/{name}/actions/permissions/workflow")
    if st == 200:
        ro = (perms or {}).get("default_workflow_permissions") == "read"
        out.append(res("GH-ACTIONS-TOKEN", name, "pass" if ro else "fail",
                       "read-only by default" if ro else "CI token has write access by default"))
    else:
        out.append(res("GH-ACTIONS-TOKEN", name, "unknown", f"HTTP {st}"))
    return out


def scan_github(owner: str) -> list[Result]:
    repos = [r for r in gh_all(f"user/repos?affiliation=owner&per_page=100") if not r["fork"] and not r["archived"]
             and r["owner"]["login"] == owner]
    out = account_checks()
    for r in sorted(repos, key=lambda r: r["full_name"]):
        _, full = gh(f"repos/{r['full_name']}")  # the list endpoint omits security_and_analysis
        out.extend(repo_checks(owner, full or r))
    return out


def report(results: list[Result], out_dir: Path) -> Path:
    when = datetime.now(timezone.utc)
    day = out_dir / "evidence" / when.strftime("%Y-%m-%d")
    day.mkdir(parents=True, exist_ok=True)
    (day / "github.json").write_text(json.dumps({"collected_at": when.isoformat(timespec="seconds"), "results": [asdict(r) for r in results]}, indent=1))
    lines = [f"# Estate compliance scan: GitHub", "", f"Collected {when.isoformat(timespec='seconds')} (read-only). "
             "Evidence: `" + str((day / 'github.json').relative_to(out_dir)) + "`.", "",
             "| Check | What it verifies | Pass | Fail | Unknown | Controls |", "|---|---|---|---|---|---|"]
    for cid, (title, controls) in CHECKS.items():
        rs = [r for r in results if r.check == cid]
        c = {s: sum(r.status == s for r in rs) for s in ("pass", "fail", "unknown")}
        lines.append(f"| {cid} | {title} | {c['pass']} | {c['fail']} | {c['unknown']} | {controls} |")
    lines += ["", "## Failures and unknowns", ""]
    for r in results:
        if r.status in ("fail", "unknown"):
            lines.append(f"- **{r.check}** `{r.target}`: {r.status}: {r.detail}")
    path = out_dir / "reports" / f"github-{when.strftime('%Y-%m-%d')}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")
    return path
