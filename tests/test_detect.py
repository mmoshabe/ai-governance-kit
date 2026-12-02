"""Detectors and policy, offline. Card numbers are the networks' published test numbers; ID numbers are generated."""

from datetime import date

from govkit.detect import find, iban_ok, luhn_ok, sa_id_ok
from govkit.policy import Policy, Vault, apply


def classes(text):
    return [f.cls for f in find(text)]


def sa_id(born="800101", seq="5009", citizen="0", a="8"):
    """A structurally valid SA ID number: the Luhn check digit is computed, not copied from anyone."""
    body = born + seq + citizen + a
    for z in "0123456789":
        if luhn_ok(body + z):
            return body + z


def test_luhn_and_card_numbers():
    assert luhn_ok("4111111111111111") and not luhn_ok("4111111111111112")
    assert classes("Card 4111 1111 1111 1111 exp 12/29") == ["card_number"]
    assert classes("pay with 5555-5555-5555-4444 please") == ["card_number"]
    assert classes("Order 4111 1111 1111 1112 shipped") == []  # fails Luhn: an order number, not a card
    assert classes("tracking 0000000000000000") == []  # repeated digits are never treated as a card


def test_sa_id_numbers_are_told_apart_from_cards():
    good = sa_id()
    assert sa_id_ok(good) and classes(f"ID {good}") == ["sa_id_number"]
    assert not sa_id_ok(good[:2] + "13" + good[4:])  # month 13
    assert not sa_id_ok(good[:10] + "5" + good[11:])  # citizenship digit must be 0, 1 or 2
    assert sa_id_ok(sa_id(born="000229"))  # 29 Feb 2000 is a real date


def test_contact_details_iban_and_secrets():
    assert classes("mail thandi@example.co.za now") == ["email"]
    assert classes("call 082 111 2233 or +27 21 555 0199") == ["phone", "phone"]
    assert iban_ok("DE89 3704 0044 0532 0130 00") and not iban_ok("DE89 3704 0044 0532 0130 01")
    assert classes("IBAN DE89 3704 0044 0532 0130 00") == ["iban"]
    assert classes("key sk-ant-api03-" + "x" * 40) == ["secret"]
    assert classes("-----BEGIN PRIVATE KEY-----") == ["secret"]


def test_health_information():
    assert "health" in classes("Patient was diagnosed with type 2 diabetes, ICD-10 E11.9")
    assert classes("The invoice total is R 4 500.00, due in 30 days.") == []


def test_ordinary_business_text_has_no_findings():
    text = ("Quote Q-2026-0412 for 25 laptops, delivery 2026-12-15, total R 412 500.00 incl. VAT. "
            "Reference 20261202. Call centre hours 08:00-17:00.")
    assert find(text) == []


def test_policy_masks_reversibly_and_blocks_protected_classes():
    pol = Policy.load()
    vault = Vault()
    text, ds = apply("Email thandi@example.com and thandi@example.com, phone 0821112233", pol, vault)
    assert text == "Email [EMAIL_1] and [EMAIL_1], phone [PHONE_1]" and {d.action for d in ds} == {"mask"}
    assert vault.restore("Reply sent to [EMAIL_1]") == "Reply sent to thandi@example.com"
    _, ds = apply("card 4111111111111111", pol, Vault())
    assert [d.action for d in ds] == ["block"]


def test_use_case_approval_and_expiry():
    pol = Policy.load()
    assert pol.action("health") == "block"
    assert pol.action("health", "clinical-coding", today=date(2026, 12, 2)) == "allow"
    assert pol.action("health", "clinical-coding", today=date(2027, 7, 1)) == "block"  # approval expired
    assert pol.action("card_number", "clinical-coding") == "block"  # a use case can't unlock what it doesn't list
    assert pol.action("some_new_class") == "block"  # unknown classes are blocked, never silently allowed


def test_part_numbers_and_reference_numbers_are_not_flagged():
    assert classes("Part number T39.6 for the printer") == []  # shaped like an ICD-10 code, but no medical context
    assert "health" in classes("ICD-10 T39.6 recorded on the claim")
    assert classes("Reference 900000000000008 for the transfer") == []  # passes Luhn but no card network starts with 9


def test_global_national_identifiers():
    assert classes("SSN 123-45-6789 on file") == ["national_id"]
    assert classes("SSN 000-12-3456 and 666-12-3456") == []  # ranges that are never issued
    assert classes("NI number AB 12 34 56 C") == ["national_id"]
    assert classes("NI number QQ 12 34 56 C") == []  # the UK's published example: deliberately invalid, no NINO starts with Q
    assert classes("TFN 123 456 782") == ["national_id"]  # passes the ATO mod-11 checksum
    assert classes("TFN 123 456 789") == []  # fails it
    assert classes("Order 123 456 782 shipped") == []  # same digits, no TFN named nearby
    assert classes("SIN 046-454-286") == ["national_id"]  # Luhn-valid, named
    assert classes("Aadhaar 2345 6789 0124") == ["national_id"]  # Verhoeff-valid, named
    assert classes("Aadhaar 2345 6789 0123") == []  # Verhoeff fails


def test_policy_masks_national_identifiers():
    from govkit.policy import Policy, Vault, apply

    text, ds = apply("Client SSN 123-45-6789", Policy.load(), Vault())
    assert text == "Client SSN [NATIONAL_ID_1]" and [d.action for d in ds] == ["mask"]


def test_twelve_digit_numbers_are_cards_only_in_maestros_range():
    from govkit.detect import card_shaped

    assert card_shaped("501800000009") and card_shaped("675900000009")  # Maestro ranges
    assert not card_shaped("484347955276")  # a 12-digit booking reference starting 48
