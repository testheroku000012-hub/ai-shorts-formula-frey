"""Best AI Shorts Formula — PAYCHECK night-shift entry.

Writes one repeatable formula for AI Shorts of 60 seconds or under to
/output/entry.txt: a hook template for the first two seconds, a caption
system, a second-by-second retention beat map, and the tool chain —
applied beat by beat to the example Short "I Let My AI Farm a Testnet
While I Slept" (30s faceless).

Angle: the PAYCHECK / night-shift paycheck. The AI is a worker on the
night shift; every morning the viewer checks whether it earned its pay.
The hook is a green balance jump on the opening frame, the open loop is
"did it get paid?", and the ending loops back to the next shift at
02:00, so tomorrow's Short answers today's question.

Python standard library only. Deterministic: the same text every run.
"""

import os
import sys

ENTRY = (
    "PAYCHECK: HOOK 0-2s +$3.17 green; VO 'My AI clocked in at midnight.' "
    "Loop: payday? CAPS line<=4w top Montserrat XB, $ green/fail red. "
    "2-8 02:00/03:30/05:00; 8-15 freeze 'ONE LINE IS WRONG'; 15-24 fix; "
    "24-30 balance, shift 02:00. TOOLS Claude/Runway 9:16/TTS onyx/Whisper+DaVinci."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def validate(text):
    """Gate check: UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters; the gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
