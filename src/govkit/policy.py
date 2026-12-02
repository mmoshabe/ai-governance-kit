"""Apply policy.yaml to text: decide block / mask / allow for each finding, and mask reversibly."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import yaml

from .detect import find

ROOT = Path(__file__).resolve().parents[2]
PROTECTED = {"card_number", "secret", "health"}  # classes whose default must stay "block" (checked by control tests)
LABEL = {"card_number": "a payment card number (PCI DSS)", "secret": "an API key or credential",
         "health": "health information (POPIA special personal information)", "sa_id_number": "an SA ID number",
         "national_id": "a national ID or tax number",
         "iban": "a bank account number (IBAN)", "email": "an email address", "phone": "a phone number"}


@dataclass
class Policy:
    default_actions: dict[str, str]
    unscannable_content: str = "block"
    use_cases: dict[str, dict] = field(default_factory=dict)

    @classmethod
    def load(cls, path: Path | None = None) -> "Policy":
        data = yaml.safe_load((path or ROOT / "policy.yaml").read_text())
        return cls(data["default_actions"], data.get("unscannable_content", "block"), data.get("use_cases") or {})

    def use_case(self, name: str | None, today: date | None = None) -> dict:
        """An approved use case, or {} if unknown or expired (an expired approval grants nothing)."""
        uc = self.use_cases.get(name or "") or {}
        if uc and date.fromisoformat(str(uc["expires"])) < (today or date.today()):
            return {}
        return uc

    def action(self, cls: str, use_case: str | None = None, today: date | None = None) -> str:
        if cls in (self.use_case(use_case, today).get("allow") or []):
            return "allow"
        return self.default_actions.get(cls, "block")  # an unknown class is blocked, never silently allowed

    def unscannable(self, use_case: str | None = None, today: date | None = None) -> str:
        return "allow" if self.use_case(use_case, today).get("allow_unscannable") else self.unscannable_content


@dataclass
class Vault:
    """Per-request token map: [EMAIL_1] -> the real value, used to restore values in the model's reply."""
    tokens: dict[str, str] = field(default_factory=dict)
    counts: dict[str, int] = field(default_factory=dict)

    def token_for(self, cls: str, value: str) -> str:
        for t, v in self.tokens.items():
            if v == value and t.startswith(f"[{cls.upper()}_"):
                return t
        self.counts[cls] = self.counts.get(cls, 0) + 1
        t = f"[{cls.upper()}_{self.counts[cls]}]"
        self.tokens[t] = value
        return t

    def restore(self, text: str) -> str:
        for t, v in self.tokens.items():
            text = text.replace(t, v)
        return text


@dataclass
class Decision:
    cls: str
    action: str


def apply(text: str, policy: Policy, vault: Vault, use_case: str | None = None, today: date | None = None) -> tuple[str, list[Decision]]:
    """Return the text with masked values replaced by tokens, and one decision per finding.

    The caller refuses the request if any decision is "block"; the masked text is only sent when nothing is blocked.
    """
    decisions, parts, pos = [], [], 0
    for f in find(text):
        act = policy.action(f.cls, use_case, today)
        decisions.append(Decision(f.cls, act))
        parts.append(text[pos:f.start])
        parts.append(vault.token_for(f.cls, f.value) if act == "mask" else f.value)
        pos = f.end
    parts.append(text[pos:])
    return "".join(parts), decisions


def explain(blocked: list[Decision]) -> str:
    kinds = sorted({LABEL.get(d.cls, d.cls) for d in blocked})
    return ("Blocked by the data-protection gateway: the request contains " + ", ".join(kinds) +
            ". Remove it, or ask the Information Officer about an approved use case.")
