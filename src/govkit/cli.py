"""govkit: command line for the gateway, the audit log and the controls.

    govkit scan "text to check" [--use-case clinical-coding]   # what would the gateway do?
    govkit serve [--port 8787]                                 # run the gateway
    govkit verify-audit                                        # is the audit log intact?
    govkit controls                                            # run every control's tests, write evidence/controls-report.md
    govkit estate-scan --github-owner <user>                   # read-only compliance checks of a real GitHub estate
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def cmd_scan(a) -> int:
    from .policy import Policy, Vault, apply, explain

    masked, decisions = apply(a.text, Policy.load(), Vault(), a.use_case)
    blocked = [d for d in decisions if d.action == "block"]
    print(json.dumps({"allowed": not blocked, "would_send": None if blocked else masked,
                      "decisions": [f"{d.cls}: {d.action}" for d in decisions],
                      "message": explain(blocked) if blocked else "ok"}, indent=2, ensure_ascii=False))
    return 1 if blocked else 0


def cmd_verify(a) -> int:
    from . import audit

    ok, n, msg = audit.verify(Path(a.path) if a.path else None)
    print(("OK: " if ok else "TAMPERED: ") + msg)
    return 0 if ok else 2


def cmd_controls(a) -> int:
    """Run each control's tests and write dated evidence: which control, which tests, pass/fail, git commit."""
    import yaml

    controls = yaml.safe_load((ROOT / "controls.yaml").read_text())["controls"]
    sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip() or "uncommitted"
    when = datetime.now(timezone.utc).isoformat(timespec="seconds")
    out_dir = ROOT / "evidence"
    out_dir.mkdir(exist_ok=True)
    rows, failed = [], 0
    for c in controls:
        tests = c.get("tests") or []
        if not tests:
            rows.append((c, "manual", "procedural control: evidence is the document listed"))
            continue
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "--no-header", "-p", "no:cacheprovider", *tests],
                           cwd=ROOT, capture_output=True, text=True)
        status = "pass" if r.returncode == 0 else "FAIL"
        failed += status == "FAIL"
        summary = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
        rows.append((c, status, summary))
    lines = ["# Control test evidence", "", f"Generated {when} from commit `{sha}` by `govkit controls`. "
             "Automated controls are re-tested on every run; procedural controls point to the document that evidences them.", "",
             "| Control | Title | Result | Detail | Evidence |", "|---|---|---|---|---|"]
    for c, status, detail in rows:
        lines.append(f"| {c['id']} | {c['title']} | {'✅ pass' if status == 'pass' else ('📄 manual' if status == 'manual' else '❌ FAIL')} "
                     f"| {detail} | {c.get('evidence', '')} |")
    (out_dir / "controls-report.md").write_text("\n".join(lines) + "\n")
    auto = [r for r in rows if r[1] != "manual"]
    print(f"{len(auto) - failed}/{len(auto)} automated controls pass, {len(rows) - len(auto)} procedural -> evidence/controls-report.md")
    return 1 if failed else 0


def cmd_estate(a) -> int:
    from .estate import report, scan_github

    results = scan_github(a.github_owner)
    path = report(results, Path(a.out))
    counts = {s: sum(r.status == s for r in results) for s in ("pass", "fail", "unknown", "n/a")}
    print(f"{len(results)} checks: {counts['pass']} pass, {counts['fail']} fail, {counts['unknown']} unknown, {counts['n/a']} n/a -> {path}")
    return 1 if counts["fail"] else 0


def cmd_serve(a) -> int:
    import uvicorn

    uvicorn.run("govkit.gateway:app", host="127.0.0.1", port=a.port)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="govkit")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan")
    s.add_argument("text")
    s.add_argument("--use-case")
    v = sub.add_parser("verify-audit")
    v.add_argument("--path")
    sub.add_parser("controls")
    es = sub.add_parser("estate-scan", help="read-only compliance checks against real systems")
    es.add_argument("--github-owner", required=True)
    es.add_argument("--out", default=str(ROOT / "estate"))
    sv = sub.add_parser("serve")
    sv.add_argument("--port", type=int, default=8787)
    a = ap.parse_args()
    return {"scan": cmd_scan, "verify-audit": cmd_verify, "controls": cmd_controls, "serve": cmd_serve, "estate-scan": cmd_estate}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
