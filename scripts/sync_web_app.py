# -*- coding: utf-8 -*-
"""Copy the static Kọ́ Yorùbá web app into the Oríta apps folder."""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ORITA = Path(
    os.environ.get(
        "ORITA_ROOT",
        str(ROOT.parent / "orita"),
    )
)
FILES = ("index.html", "styles.css", "app.js", "version.js")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--orita-root",
        type=Path,
        default=DEFAULT_ORITA,
        help="Path to the Oríta repository",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    dest = args.orita_root / "public" / "apps" / "ko-yoruba"
    if not args.orita_root.is_dir():
        raise SystemExit(f"Oríta repo not found: {args.orita_root}")
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for name in FILES:
        shutil.copy2(ROOT / name, dest / name)
    shutil.copytree(ROOT / "assets", dest / "assets")
    print(f"Copied web app to {dest}")


if __name__ == "__main__":
    main()
