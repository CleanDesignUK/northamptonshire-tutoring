#!/usr/bin/env python3
"""Apply location-safe language to generated pages after both build stages.

The deployment rebuilds HTML, so editing checked-in HTML alone is insufficient.
This final pass ensures published HTML, SEO metadata and JSON-LD use language
describing the audience we serve, not a claimed local business presence.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {"assets", ".github", "_site", "source"}
changes = 0
for page in ROOT.rglob("*.html"):
    if any(part in EXCLUDED for part in page.relative_to(ROOT).parts):
        continue
    original = page.read_text(encoding="utf-8")
    updated = original
    # Keep explicit denials of a local physical office truthful and natural.
    updated = re.sub(r"rather than a physical tutoring centre in Northamptonshire",
                     "rather than at a physical Northamptonshire tutoring centre", updated, flags=re.I)
    updated = re.sub(r"we do not (?:advertise|operate|have) an? (?:in-person |physical )?Northamptonshire tutoring centre",
                     "we provide online lessons and do not operate a local tuition centre", updated, flags=re.I)
    updated = re.sub(r"live in Northamptonshire\?", "looking for tutoring for a Northamptonshire student?", updated, flags=re.I)
    updated = re.sub(r"online tutors in Northamptonshire", "online tutors for Northamptonshire students", updated, flags=re.I)
    updated = re.sub(r"tutors in Northamptonshire", "tutors for Northamptonshire students", updated, flags=re.I)
    updated = re.sub(r"tutoring in Northamptonshire", "tutoring for Northamptonshire students", updated, flags=re.I)
    updated = re.sub(r"tuition in Northamptonshire", "tuition for Northamptonshire students", updated, flags=re.I)
    updated = re.sub(r"\bin Northamptonshire\b", "across Northamptonshire", updated, flags=re.I)
    if updated != original:
        page.write_text(updated, encoding="utf-8")
        changes += 1
print(f"Location wording verified/updated in {changes} generated pages")
