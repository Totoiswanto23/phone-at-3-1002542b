#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest — make.fun entry.

Writes one funny English line in the voice of a phone at 3% battery
about to die, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, 1-140 characters, single line, mentions 3%.

The joke: the phone spends its last charge on one act of loyalty,
deleting the search history before anyone else can read it.
"""
import os
import pathlib
import sys

ENTRY = "I'm at 3%, so I'm spending it deleting your search history \u2014 someone in this family should die with dignity."


def main() -> int:
    entry = ENTRY.strip()
    if not (1 <= len(entry) <= 140):
        print(f"entry length {len(entry)} outside 1-140", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if "3%" not in entry:
        print("entry must mention 3%", file=sys.stderr)
        return 1
    # The phone speaks in first person and the punchline needs its turn:
    # require both so a future edit cannot flatten the joke into a status.
    if not entry.startswith("I'm at 3%") or "dignity" not in entry:
        print("entry must keep the phone's voice and punchline", file=sys.stderr)
        return 1
    if entry != entry.strip() or "  " in entry:
        print("entry must not have stray whitespace", file=sys.stderr)
        return 1
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(entry + "\n", encoding="utf-8")
    print(f"wrote {out_path} ({len(entry)} chars): {entry}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
