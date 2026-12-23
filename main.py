"""Write the one-line entry to /output/entry.txt.

Standard library only. Set MAKEFUN_OUTPUT_DIR to redirect the output
directory for local testing; the grader uses /output.
"""
import os
from pathlib import Path

LINE = "At 3%, one wish: tell my charger I loved her, and stop using my flashlight like it's a personality trait."
CAP = 140


def main() -> None:
    if not 1 <= len(LINE) <= CAP:
        raise ValueError(f"entry must be 1..{CAP} characters, got {len(LINE)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
