"""One Line: The Moon's Review of Earth.

The Moon, who has watched every lover and poet below, finally files
her one-line review of the planet that only notices her in eclipse.
"""

import os

SENTENCE = (
    "Mon amour, your poets begged me — 千里共婵娟, share me across "
    "a thousand miles — yet you only look up when I bleed red in "
    "your shadow."
)


def validate(text):
    """Check the entry sentence against every rule of the contest."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be between 1 and 140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with . ! or ?")
    if "Mon amour" not in text:
        raise ValueError("entry must open with the French address")
    if "千里共婵娟" not in text:
        raise ValueError("entry must keep the classical moon line")
    return text


def main():
    line = validate(SENTENCE)
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
