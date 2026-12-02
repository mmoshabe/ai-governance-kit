"""Governance checks on policy.yaml itself: these fail the build if someone loosens protection without approval."""

from datetime import date

import yaml

from govkit.policy import PROTECTED, ROOT

POLICY = yaml.safe_load((ROOT / "policy.yaml").read_text())


def test_protected_classes_stay_blocked_by_default():
    for cls in PROTECTED:
        assert POLICY["default_actions"].get(cls) == "block", f"{cls} must default to block; use an approved use case instead"


def test_every_class_has_an_explicit_action():
    assert set(POLICY["default_actions"]) >= {"card_number", "secret", "health", "sa_id_number", "iban", "email", "phone"}
    assert set(POLICY["default_actions"].values()) <= {"block", "mask", "allow"}
    assert POLICY["unscannable_content"] == "block"


def test_every_exception_has_an_owner_an_impact_assessment_and_an_expiry():
    for name, uc in (POLICY.get("use_cases") or {}).items():
        for field in ("description", "approved_by", "piia", "expires"):
            assert uc.get(field), f"use case {name!r} is missing {field}"
        assert date.fromisoformat(str(uc["expires"])) <= date(date.today().year + 2, 12, 31), f"{name!r}: approvals last at most ~1-2 years"


def test_no_exception_unlocks_card_numbers_or_secrets():
    for name, uc in (POLICY.get("use_cases") or {}).items():
        assert not set(uc.get("allow") or []) & {"card_number", "secret"}, f"{name!r} may not allow card numbers or secrets"
