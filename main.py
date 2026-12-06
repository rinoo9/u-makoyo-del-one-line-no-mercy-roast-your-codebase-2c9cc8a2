#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes a single roast line to /output/entry.txt.
Deterministic: every run writes the exact same bytes.
"""

LINE = "This codebase has a function called do_stuff_final_v2_REAL that calls do_stuff_final_v2, which calls do_stuff — and none of them do stuff."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    if LINE != LINE.rstrip():
        raise ValueError("entry must not have trailing whitespace")
    text = LINE.rstrip("\n") + "\n"
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
