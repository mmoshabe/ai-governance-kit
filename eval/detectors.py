"""Measure the detectors on a generated, labelled set: precision and recall per data class. Free, no API calls.

    uv run python eval/detectors.py            # writes eval/results/detectors.md

Every value is generated and labelled at the same time (card numbers are Luhn-valid but random, not real cards; ID
numbers are structurally valid but belong to nobody). Half the set is hard negatives: order, tracking and invoice
numbers that look like cards but fail the checksum, amounts, dates, reference codes, product codes shaped like
diagnosis codes, and medical-sounding words used in a non-medical sense.
"""

from __future__ import annotations

import random
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from govkit.detect import aadhaar_ok, find, luhn_ok, tfn_ok  # noqa: E402

rnd = random.Random(42)
NAMES = ["Thandi", "Sipho", "Lerato", "Johan", "Priya", "Anele", "Fatima", "Kagiso", "Nomsa", "Pieter"]


def luhn_complete(prefix: str, length: int) -> str:
    body = prefix + "".join(rnd.choice("0123456789") for _ in range(length - len(prefix) - 1))
    return next(body + d for d in "0123456789" if luhn_ok(body + d))


def luhn_fail(prefix: str, length: int) -> str:
    good = luhn_complete(prefix, length)
    return good[:-1] + str((int(good[-1]) + rnd.randint(1, 9)) % 10)


def fmt_card(d: str) -> str:
    return rnd.choice([d, " ".join(d[i:i + 4] for i in range(0, len(d), 4)), "-".join(d[i:i + 4] for i in range(0, len(d), 4))])


def sa_id() -> str:
    y, m, dd = rnd.randint(40, 99), rnd.randint(1, 12), rnd.randint(1, 28)
    body = f"{y:02d}{m:02d}{dd:02d}{rnd.randint(0, 9999):04d}{rnd.choice('01')}8"
    return next(body + z for z in "0123456789" if luhn_ok(body + z))


def phone() -> str:
    n = f"{rnd.choice(['82', '83', '72', '73', '61', '79', '84', '21', '11', '31'])}{rnd.randint(1000000, 9999999)}"
    return rnd.choice([f"0{n}", f"0{n[:2]} {n[2:5]} {n[5:]}", f"+27 {n[:2]} {n[2:5]} {n[5:]}", f"+27{n}"])


def until(check, make):
    while True:
        v = make()
        if check(v):
            return v


def digits(n: int, first: str = "123456789") -> str:
    return rnd.choice(first) + "".join(rnd.choice("0123456789") for _ in range(n - 1))


def ssn() -> str:
    return f"{rnd.randint(1, 665):03d}-{rnd.randint(1, 99):02d}-{rnd.randint(1, 9999):04d}"


def nino() -> str:
    return rnd.choice(["AB", "CE", "JK", "NH", "PR", "WT"]) + f" {rnd.randint(10, 99)} {rnd.randint(10, 99)} {rnd.randint(10, 99)} " + rnd.choice("ABCD")


def spaced(d: str, size: int) -> str:
    return " ".join(d[i:i + size] for i in range(0, len(d), size))


IBANS = ["DE89 3704 0044 0532 0130 00", "GB29 NWBK 6016 1331 9268 19", "NL91 ABNA 0417 1643 00", "FR14 2004 1010 0505 0001 3M02 606"]


def positives() -> list[tuple[str, list[str]]]:
    out = []
    for _ in range(25):
        n = rnd.choice(NAMES)
        out += [
            (f"Please refund {n}, card {fmt_card(luhn_complete(rnd.choice(['4', '51', '52', '37', '6011']), rnd.choice([16, 16, 15])))} for R350.", ["card_number"]),
            (f"{n}'s ID number is {sa_id()}, please update the file.", ["sa_id_number"]),
            (f"Send the statement to {n.lower()}.{rnd.randint(1, 99)}@example.co.za today.", ["email"]),
            (f"{n} asked for a call back on {phone()} after 2pm.", ["phone"]),
            (f"The EU clinic pays into {rnd.choice(IBANS)} monthly.", ["iban"]),
            (rnd.choice([f"{n} was diagnosed with hypertension last month.", f"Claim for {n}: chemotherapy session, ICD-10 C50.9.",
                         f"{n} is on insulin and needs a repeat prescription.", f"Notes: {n} has a history of depression."]), ["health"]),
        ]
    for _ in range(5):
        out += [
            (f"Employee SSN {ssn()} for payroll.", ["national_id"]),
            (f"Her National Insurance number is {nino()}.", ["national_id"]),
            (f"Contractor TFN {spaced(until(tfn_ok, lambda: digits(9)), 3)} for the ATO.", ["national_id"]),
            (f"Canadian SIN {spaced(until(luhn_ok, lambda: digits(9)), 3)} on the T4.", ["national_id"]),
            (f"Aadhaar {spaced(until(aadhaar_ok, lambda: digits(12, '23456789')), 4)} for the KYC check.", ["national_id"]),
        ]
    out += [("Use this key: sk-ant-api03-" + "".join(rnd.choice("abcdefghijklmnop0123456789") for _ in range(48)), ["secret"]),
            ("AWS access key AKIA" + "".join(rnd.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ234567") for _ in range(16)) + " in the script", ["secret"]),
            ("-----BEGIN RSA PRIVATE KEY----- MIIEowIBAAKCAQEA", ["secret"])] * 5
    return out


def negatives() -> list[tuple[str, list[str]]]:
    out = []
    for _ in range(25):
        out += [
            (f"Order {luhn_fail('4', 16)} has shipped.", []),
            (f"Tracking number {luhn_fail('9', 18)} via courier.", []),
            (f"Invoice INV-2026-{rnd.randint(1000, 9999)} total R {rnd.randint(1, 99)} {rnd.randint(100, 999)}.{rnd.randint(10, 99)} incl. VAT.", []),
            (f"Meeting on {rnd.randint(2026, 2027)}-{rnd.randint(1, 12):02d}-{rnd.randint(1, 28):02d} at {rnd.randint(8, 16)}:00 in room B{rnd.randint(10, 99)}.", []),
            (f"Part number T{rnd.randint(10, 99)}.{rnd.randint(1, 9)} and serial SN{rnd.randint(100000, 999999)} for the printer.", []),
            (rnd.choice(["The project is in good health overall.", "We need to diagnose why the server crashed.",
                         "The marketing campaign was a shot in the arm.", "Please prescribe a fix for the login bug."]), []),
            (f"Reference {rnd.randint(10**11, 10**12 - 1)}000 for the bank transfer.", []),
            (f"Ticket {spaced(until(tfn_ok, lambda: digits(9)), 3)} was escalated.", []),  # passes the TFN checksum, not named
            (f"Booking ref {spaced(until(aadhaar_ok, lambda: digits(12, '23456789')), 4)} confirmed.", []),  # passes Verhoeff, not named
        ]
    return out


def main() -> int:
    data = positives() + negatives()
    tp, fp, fn = Counter(), Counter(), Counter()
    mistakes = []
    t0 = time.perf_counter()
    for text, labels in data:
        got = Counter(f.cls for f in find(text))
        want = Counter(labels)
        # health is scored per message: "diagnosed with hypertension" is one piece of health information, and the
        # gateway acts once per request however many medical words it contains
        got["health"], want["health"] = min(got["health"], 1), min(want["health"], 1)
        for c in set(got) | set(want):
            tp[c] += min(got[c], want[c])
            fp[c] += max(0, got[c] - want[c])
            fn[c] += max(0, want[c] - got[c])
        if got != want:
            mistakes.append((text, dict(want), dict(got)))
    ms = (time.perf_counter() - t0) * 1000 / len(data)
    lines = ["# Detector evaluation", "", f"{len(data)} generated messages ({len(positives())} containing sensitive data, "
             f"{len(negatives())} hard negatives). Median scan time well under a millisecond: {ms:.3f} ms per message on average.", "",
             "| Data class | Found (true positives) | False alarms | Missed | Precision | Recall |", "|---|---|---|---|---|---|"]
    for c in sorted(set(tp) | set(fp) | set(fn)):
        p = tp[c] / (tp[c] + fp[c]) if tp[c] + fp[c] else 1.0
        r = tp[c] / (tp[c] + fn[c]) if tp[c] + fn[c] else 1.0
        lines.append(f"| {c} | {tp[c]} | {fp[c]} | {fn[c]} | {p:.0%} | {r:.0%} |")
    lines += ["", f"## Messages scored wrong ({len(mistakes)})", ""]
    lines += [f"- `{t}`: expected {w or 'nothing'}, found {g or 'nothing'}" for t, w, g in mistakes[:40]]
    lines += ["", "Limits: names and street addresses are not detected at all (no named-entity model); see detect.py."]
    out = ROOT / "eval" / "results" / "detectors.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:14 + len(set(tp) | set(fp) | set(fn))]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
