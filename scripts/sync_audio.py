# -*- coding: utf-8 -*-
"""Copy accepted Yoruba clips from the TTS workspace into this app repo."""

from __future__ import annotations

import argparse
import csv
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TTS = Path(
    os.environ.get(
        "KO_YORUBA_TTS_ROOT",
        r"C:\Users\dadaa\Documents\naiijaML_tts_test",
    )
)
DEST = ROOT / "assets" / "audio"
MANIFEST = ROOT / "data" / "audio_manifest.csv"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--tts-root",
        type=Path,
        default=DEFAULT_TTS,
        help="Path to the NaijaML TTS workspace",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    source = args.tts_root / "output" / "yoruba_words"
    source_manifest = source / "manifest.csv"
    if not source.is_dir():
        raise SystemExit(f"TTS audio folder not found: {source}")
    if not source_manifest.is_file():
        raise SystemExit(f"TTS manifest not found: {source_manifest}")

    DEST.mkdir(parents=True, exist_ok=True)
    copied = 0
    missing = []
    with source_manifest.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 1000:
        raise SystemExit(f"Expected 1000 manifest rows, found {len(rows)}")

    for row in rows:
        name = row["filename"]
        src = source / name
        if not src.is_file():
            missing.append(name)
            continue
        shutil.copy2(src, DEST / name)
        copied += 1

    if missing:
        raise SystemExit("Missing accepted clips:\n" + "\n".join(missing))

    shutil.copy2(source_manifest, MANIFEST)
    print(f"Copied {copied} clips to {DEST}")
    print(f"Updated {MANIFEST}")


if __name__ == "__main__":
    main()
