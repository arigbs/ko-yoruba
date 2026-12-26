# -*- coding: utf-8 -*-
"""Build the app inventory from the word list and audio manifest."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDY_CSV = ROOT / "data" / "words.csv"
MANIFEST = ROOT / "data" / "audio_manifest.csv"
OUT = ROOT / "assets" / "inventory.json"
OUT_JS = ROOT / "assets" / "inventory.js"


def main() -> None:
    files = {}
    with MANIFEST.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            files[int(row["study_number"])] = row["filename"]

    items = []
    with STUDY_CSV.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            serial = int(row["study_number"])
            items.append(
                {
                    "serial": serial,
                    "category": row["category"],
                    "english": row["english"],
                    "yoruba": row["yoruba"].strip(),
                    "audio": files[serial],
                }
            )

    if len(items) != 1000:
        raise SystemExit(f"Expected 1000 items, found {len(items)}")
    payload = json.dumps(items, ensure_ascii=False, indent=2)
    OUT.write_text(payload + "\n", encoding="utf-8")
    OUT_JS.write_text("window.INVENTORY = " + payload + ";\n", encoding="utf-8")
    print(f"Wrote {OUT} ({len(items)} items)")


if __name__ == "__main__":
    main()
