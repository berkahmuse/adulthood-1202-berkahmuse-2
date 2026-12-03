"""Adulthood, Reviewed in One Sentence -- berkahmuse-2 entry.

A store review in one sentence: the gap between the adult plan
(cook at home) and the adult reality (cereal over the sink) is
the whole review. Two stars, would not recommend.

Running this program writes that sentence to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ Would not recommend: adulthood is saying 'we should "
    "cook at home' while eating cereal over the sink."
)

MAX_CHARS = 160
MAX_WORDS = 25


def validate(text):
    """Check the gate: UTF-8, 1-160 chars, one line, <=25 words."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single unpadded line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate allows 1-%d" % (len(text), MAX_CHARS)
        )
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry is over %d words" % MAX_WORDS)
    text.encode("utf-8")
    return text


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(validate(ENTRY), encoding="utf-8")
    if target.read_text(encoding="utf-8") != ENTRY:
        raise RuntimeError("entry.txt readback mismatch")
    print(
        "entry.txt: %d chars, %d words"
        % (len(ENTRY), len(ENTRY.split()))
    )


if __name__ == "__main__":
    main()
