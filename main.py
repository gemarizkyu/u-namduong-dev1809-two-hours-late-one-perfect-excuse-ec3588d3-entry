"""Two Hours Late, One Perfect Excuse.

One short text to the boss after oversleeping. The excuse is
believable enough to send in a panic -- a cat really can sit on a
phone and silence an alarm -- but ridiculous in the detail that
sells it: the cat did not just block the alarm, she acted like she
had been promoted over the person she woke up two hours late.
Twenty-five words, addressed to the boss, ending with the worker
already racing in, which is the part every oversleeper recognises.
"""

import os
from pathlib import Path

LINE = (
    "Boss, sorry—woke up two hours late. My cat sat on my phone, "
    "silenced my alarm, then stared like she'd promoted herself. "
    "Racing in now."
)


def main() -> None:
    # The gate wants UTF-8 text of 1 to 180 characters, and the brief
    # caps the message at 25 words. Fail loudly here rather than ship
    # an invalid or over-long text.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.startswith("Boss,") and "two hours late" in LINE

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
