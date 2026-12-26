"""
Data Cleaning Script
Author: Kuldeep Singh | Data Analyst

Takes a messy CSV and produces a clean CSV + a change log.

Cleaning steps:
  1. Trim whitespace in text fields
  2. Standardise names (Title Case) and cities (UPPER -> Title)
  3. Normalise dates to YYYY-MM-DD
  4. Fix currency strings ("1,200" -> 1200)
  5. Remove exact duplicate rows (and duplicates by customer_id+date)
  6. Flag missing / invalid values instead of silently dropping
  7. Output clean_data.csv + cleaning_log.md

Run: python clean_data.py
"""

import csv
import re
from datetime import datetime

IN = "messy_data.csv"
OUT = "clean_data.csv"
LOG = "cleaning_log.md"

DATE_FORMATS = ["%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y", "%m/%d/%Y"]


def parse_date(s):
    s = (s or "").strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""


def to_number(s):
    s = (s or "").strip().replace(",", "").replace("₹", "")
    if s == "":
        return ""
    try:
        return str(float(s)) if "." in s else str(int(s))
    except ValueError:
        return ""


def main():
    raw = list(csv.DictReader(open(IN, newline="", encoding="utf-8")))
    log = []

    cleaned = []
    seen_keys = set()

    for r in raw:
        name = " ".join(r["name"].split()).title()
        city = r["city"].strip().title()
        email = r["email"].strip().lower()
        date = parse_date(r["signup_date"])
        amount = to_number(r["amount"])

        key = (r["customer_id"], name.lower(), date)
        if key in seen_keys:
            log.append(f"- Removed duplicate: {r['customer_id']} {name} ({date})")
            continue
        seen_keys.add(key)

        flags = []
        if not email or "@" not in email:
            flags.append("INVALID_EMAIL")
        if not amount:
            flags.append("MISSING_AMOUNT")
        if not date:
            flags.append("BAD_DATE")

        cleaned.append({
            "customer_id": r["customer_id"].strip(),
            "name": name,
            "city": city,
            "email": email,
            "signup_date": date,
            "amount": amount,
            "flags": "|".join(flags),
        })

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["customer_id", "name", "city", "email", "signup_date", "amount", "flags"])
        w.writeheader()
        w.writerows(cleaned)

    log.insert(0, f"# Cleaning Log\n\nInput rows: {len(raw)}\nOutput rows: {len(cleaned)}\n")
    log.append("\n## Rows with flags\n")
    for c in cleaned:
        if c["flags"]:
            log.append(f"- {c['customer_id']} {c['name']}: {c['flags']}")
    open(LOG, "w", encoding="utf-8").write("\n".join(log))

    print("\n".join(log))


if __name__ == "__main__":
    main()
