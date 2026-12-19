"""TardyText entry for make.fun participation 502.

Writes one App Store listing description to /output/entry.txt.
The listing pitches a one-tap late-to-work message app: concrete
inputs (what happened, the boss's mood, a new ETA), a never-repeat
memory, and a closing invitation to download.
"""

import os
import sys

# Kept under the 500-character gate, long enough to read as a real
# store listing: benefit first, concrete features, download close.
LISTING = (
    "TardyText turns 'I'm running late' into a polished, believable "
    "message in one tap. Pick what actually happened — a snoozed "
    "alarm, a stalled train, a cat asleep on your keys — choose your "
    "boss's mood, and get a calm note with a fresh ETA, ready to "
    "send. TardyText remembers every excuse you have ever used, "
    "warns you before one wears thin, and keeps a straight face so "
    "you don't have to. Download TardyText: late happens, panic is "
    "optional."
)

MAX_CHARS = 500


def check(text: str) -> str:
    """Return the listing if it passes the gate, else exit loudly."""
    if not text.strip():
        sys.exit("listing is empty")
    if len(text) > MAX_CHARS:
        sys.exit(f"listing is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text.strip():
        sys.exit("listing must stay one scannable paragraph")
    return text


def main() -> None:
    text = check(LISTING)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
