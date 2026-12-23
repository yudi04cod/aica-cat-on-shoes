#!/usr/bin/env python3
"""Entry for make.fun competition u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb."""
import os
from pathlib import Path

TEXT = "Sorry I'm late — my cat sat on both shoes, made eye contact, and legally became my landlord for twenty minutes."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
