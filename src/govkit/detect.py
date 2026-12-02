"""Find sensitive data in text, deterministically: checksums and patterns, no AI.

Each finding has a data class, which `policy.yaml` maps to an action (block, mask, allow). Classes:

- card_number      payment card number (PAN): 12-19 digits passing the Luhn check. PCI DSS scope.
- sa_id_number     South African ID number: 13 digits, a real birth date, citizenship digit 0-2, Luhn check digit. POPIA
                   "unique identifier" (s 1).
- national_id      other national identifiers, validated by their official structure or checksum: US Social Security
                   number (dashed format, invalid ranges excluded), UK National Insurance number, Australian Tax File
                   Number (mod-11 weighted checksum), Canadian Social Insurance Number (Luhn), Indian Aadhaar (Verhoeff).
                   TFN, SIN and Aadhaar have weak checksums that about 1 in 10 random numbers pass, so they are only
                   reported when the text names them nearby ("TFN", "SIN", "Aadhaar"...).
- iban             international bank account number with a valid mod-97 checksum (GDPR personal data in the EU).
- email, phone     contact details (South African and international formats).
- secret           API keys, tokens and private keys: never belong in a prompt.
- health           health information: POPIA special personal information (s 26), GDPR Art 9 special category, HIPAA PHI
                   when combined with an identifier. Detected conservatively from medical vocabulary and diagnosis codes.

What this does NOT detect (stated so nobody relies on it): personal names and street addresses (needs a named-entity
model such as Microsoft Presidio, which can be added as an extra detector), South African bank account numbers (no
checksum to tell them from other numbers), and information that is sensitive only in context.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Finding:
    cls: str
    start: int
    end: int
    value: str  # kept in memory only, for masking; never written to the audit log


def luhn_ok(digits: str) -> bool:
    total, double = 0, False
    for ch in reversed(digits):
        d = int(ch)
        if double:
            d = d * 2 - 9 if d > 4 else d * 2
        total += d
        double = not double
    return total % 10 == 0


def sa_id_ok(digits: str) -> bool:
    """13 digits: YYMMDD (a real date), SSSS, C (0 citizen, 1 permanent resident, 2 refugee), A, Z (Luhn check digit)."""
    if len(digits) != 13 or not digits.isdigit():
        return False
    yy, mm, dd = int(digits[0:2]), int(digits[2:4]), int(digits[4:6])
    for century in (1900, 2000):
        try:
            date(century + yy, mm, dd)
            break
        except ValueError:
            continue
    else:
        return False
    return digits[10] in "012" and luhn_ok(digits)


def tfn_ok(digits: str) -> bool:
    """Australian Tax File Number: 9 digits, weighted sum divisible by 11."""
    if len(digits) != 9:
        return False
    return sum(int(d) * w for d, w in zip(digits, (1, 4, 3, 7, 5, 8, 6, 9, 10))) % 11 == 0


_V_D = [[0,1,2,3,4,5,6,7,8,9],[1,2,3,4,0,6,7,8,9,5],[2,3,4,0,1,7,8,9,5,6],[3,4,0,1,2,8,9,5,6,7],[4,0,1,2,3,9,5,6,7,8],
        [5,9,8,7,6,0,4,3,2,1],[6,5,9,8,7,1,0,4,3,2],[7,6,5,9,8,2,1,0,4,3],[8,7,6,5,9,3,2,1,0,4],[9,8,7,6,5,4,3,2,1,0]]
_V_P = [[0,1,2,3,4,5,6,7,8,9],[1,5,7,6,2,8,3,0,9,4],[5,8,0,3,7,9,6,1,4,2],[8,9,1,6,0,4,3,5,2,7],[9,4,5,3,1,2,6,8,7,0],
        [4,2,8,6,5,7,3,9,0,1],[2,7,9,3,8,0,6,4,1,5],[7,0,4,6,9,1,3,2,5,8]]


def verhoeff_ok(digits: str) -> bool:
    c = 0
    for i, d in enumerate(reversed(digits)):
        c = _V_D[c][_V_P[i % 8][int(d)]]
    return c == 0


def aadhaar_ok(digits: str) -> bool:
    """Indian Aadhaar: 12 digits, not starting with 0 or 1, Verhoeff check digit."""
    return len(digits) == 12 and digits[0] not in "01" and verhoeff_ok(digits)


def iban_ok(raw: str) -> bool:
    s = re.sub(r"\s", "", raw).upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{11,30}", s):
        return False
    moved = s[4:] + s[:4]
    return int("".join(str(int(c, 36)) for c in moved)) % 97 == 1


# Major card networks' numbers start 2-6 (Mastercard 2/5, Amex 3, Visa 4, Discover/UnionPay 6). Requiring this cuts
# false alarms from long reference numbers that pass Luhn by chance (1 in 10 do); cards from rarer schemes starting
# with other digits would be missed, which is stated in the README.
CARD_FIRST_DIGITS = "23456"
SSN = re.compile(r"(?<![\d-])(?!000|666|9\d\d)\d{3}-(?!00)\d{2}-(?!0000)\d{4}(?![\d-])")
NINO = re.compile(r"\b(?!BG|GB|NK|KN|TN|NT|ZZ)[A-CEGHJ-PR-TW-Z][A-CEGHJ-NPR-TW-Z] ?\d{2} ?\d{2} ?\d{2} ?[A-D]\b")
NINE = re.compile(r"(?<![\d-])\d{3}[ -]?\d{3}[ -]?\d{3}(?![\d-])")
TWELVE = re.compile(r"(?<![\d-])\d{4}[ -]?\d{4}[ -]?\d{4}(?![\d-])")
CONTEXT = {"tfn": re.compile(r"\bTFN\b|tax file number", re.I), "sin": re.compile(r"\bSIN\b|social insurance", re.I),
           "aadhaar": re.compile(r"aadhaa?r|\bUIDAI\b|\bUID\b", re.I)}


def named_nearby(text: str, start: int, kind: str, window: int = 40) -> bool:
    return bool(CONTEXT[kind].search(text[max(0, start - window):start]))


def card_shaped(digits: str) -> bool:
    """Length and brand range: 13-19 digits from a major network, or 12 digits only in Maestro's range (50, 56-69)."""
    if len(digits) == 12:
        return digits[:2] == "50" or 56 <= int(digits[:2]) <= 69
    return 13 <= len(digits) <= 19 and digits[0] in CARD_FIRST_DIGITS


DIGIT_RUN = re.compile(r"(?<![\d-])(?:\d[ -]?){11,18}\d(?![\d-])")
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")
PHONE = re.compile(r"(?<![\w+])(?:\+27|0027|0)\s?(?:\(0\)\s?)?[1-8]\d(?:[\s-]?\d){7}(?!\d)|(?<![\w+])\+(?!27)[1-9]\d{0,2}(?:[\s-]?\d){7,12}(?!\d)")
IBAN = re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){2,7}(?:\s?[A-Z0-9]{1,3})?\b")
SECRET = re.compile(
    r"sk-ant-[A-Za-z0-9_-]{20,}|sk-(?:proj-)?[A-Za-z0-9_-]{32,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{36,}|xox[abposr]-[A-Za-z0-9-]{10,}"
    r"|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\bpa-[A-Za-z0-9_-]{40,}")
HEALTH_TERMS = (
    r"diagnos(?:is|ed|es)|prognosis|ICD[- ]?10|HIV|AIDS|tuberculosis|\bTB\b|cancer|oncolog\w*|chemotherapy|diabet\w*|insulin|"
    r"hypertension|pregnan\w*|miscarriage|abortion|psychiatr\w*|depression|bipolar|schizophren\w*|anxiety disorder|"
    r"mental (?:health|illness)|substance (?:abuse|use)|rehab(?:ilitation)?|prescri(?:bed|ption)|medication|dosage|"
    r"blood (?:test|results)|lab results|biopsy|X-ray|MRI|surgery|medical (?:history|record|aid claim)|patient file|clinical notes"
)
HEALTH = re.compile(rf"\b(?:{HEALTH_TERMS})\b", re.I)
ICD10 = re.compile(r"\b(?:ICD[- ]?10[: ]+)?[A-TV-Z]\d{2}\.\d{1,2}\b")


def find(text: str) -> list[Finding]:
    """All findings, longest-first where they overlap (a card number isn't also reported as a phone number)."""
    out: list[Finding] = []
    for m in SSN.finditer(text):
        out.append(Finding("national_id", m.start(), m.end(), m.group()))
    for m in NINO.finditer(text):
        out.append(Finding("national_id", m.start(), m.end(), m.group()))
    for m in NINE.finditer(text):
        d = re.sub(r"\D", "", m.group())
        if (named_nearby(text, m.start(), "tfn") and tfn_ok(d)) or (named_nearby(text, m.start(), "sin") and luhn_ok(d)):
            out.append(Finding("national_id", m.start(), m.end(), m.group()))
    for m in TWELVE.finditer(text):
        d = re.sub(r"\D", "", m.group())
        if named_nearby(text, m.start(), "aadhaar") and aadhaar_ok(d):
            out.append(Finding("national_id", m.start(), m.end(), m.group()))
    for m in DIGIT_RUN.finditer(text):
        digits = re.sub(r"\D", "", m.group())
        if len(digits) == 13 and sa_id_ok(digits):
            out.append(Finding("sa_id_number", m.start(), m.end(), m.group()))
        elif card_shaped(digits) and luhn_ok(digits) and len(set(digits)) > 1:
            out.append(Finding("card_number", m.start(), m.end(), m.group()))
    for cls, rx, check in (("email", EMAIL, None), ("iban", IBAN, iban_ok), ("secret", SECRET, None), ("phone", PHONE, None)):
        for m in rx.finditer(text):
            if check is None or check(m.group()):
                out.append(Finding(cls, m.start(), m.end(), m.group()))
    health_terms = list(HEALTH.finditer(text))
    for m in health_terms:
        out.append(Finding("health", m.start(), m.end(), m.group()))
    # a bare code like "T39.6" is also a printer part number: it counts as a diagnosis code only in medical context
    if health_terms or re.search(r"\bdiagnosis code|\bICD\b", text, re.I):
        for m in ICD10.finditer(text):
            out.append(Finding("health", m.start(), m.end(), m.group()))
    # resolve overlaps: keep the longer span (ties: first found, which follows the order above)
    out.sort(key=lambda f: (f.start, -(f.end - f.start)))
    kept: list[Finding] = []
    for f in out:
        if kept and f.start < kept[-1].end:
            if (f.end - f.start) > (kept[-1].end - kept[-1].start):
                kept[-1] = f
            continue
        kept.append(f)
    return kept
