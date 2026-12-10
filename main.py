import os
from pathlib import Path

LETTER = """Dear future me,

Remember selling 0.07 BTC in March 2023 for your sister's final $1,840 tuition bill, then watching it triple while you called yourself a fool? Last June she sent her graduation photo, cap crooked, grinning. That was the return. The lesson: money sold for a real life is not a loss. Now, before you sell, write what it is for; if the answer is a person, never check the price again. The chart kept rising. So did she.

Love, past you"""


def main() -> None:
    if not 1 <= len(LETTER) <= 500 or not LETTER.strip():
        raise ValueError("letter must be 1-500 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
