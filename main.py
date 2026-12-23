#!/usr/bin/env python3
# Elevator excuse entry: emit the elevator's one-line excuse.
import os as _os
import sys as _sys
from pathlib import Path as _P

LINE = (
    "I stopped between floors because floor 7 owed me money "
    "and floor 8 keeps lying about being 'almost there.'"
)


def emit() -> None:
    if "\n" in LINE or not LINE.strip() or len(LINE) > 160:
        raise SystemExit("bad line")
    dest = _P(_sys.argv[1]) if len(_sys.argv) > 1 else _P(
        _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
