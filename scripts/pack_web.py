# -*- coding: utf-8 -*-
"""Pack the static web app for a GitHub release."""

from __future__ import annotations

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
DIST = ROOT / "dist"
OUT = DIST / f"KoYoruba-web-{VERSION}.zip"
FILES = ("index.html", "styles.css", "app.js", "version.js")


def main() -> None:
    DIST.mkdir(parents=True, exist_ok=True)
    if OUT.exists():
        OUT.unlink()
    with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name in FILES:
            archive.write(ROOT / name, name)
        for path in (ROOT / "assets").rglob("*"):
            if path.is_file():
                archive.write(path, path.relative_to(ROOT).as_posix())
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
