"""Entry program for make.fun bounty: One Line: The Funniest Excuse for Being Late.

Writes the excuse line to entry.txt in the harness output directory
(MAKEFUN_OUTPUT_DIR when set, else /output), as UTF-8 text of 1-200
characters for the judged-artifact gate.
"""

import os

LINE = (
    "Sorry I'm late — I was in the parking lot at 8:45, rehearsing "
    "'good morning' for twelve minutes. Take three sounded human."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only white space"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
