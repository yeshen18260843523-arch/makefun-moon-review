"""One Line: The Moon's Review of Earth entry: one line, at most 140 characters."""

import os

SENTENCE = "Mon amour, your poets begged me — 千里共婵娟, share me across a thousand miles — yet you only look up when I bleed red in your shadow."


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must use single spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    if "Mon amour" not in text:
        raise ValueError('entry must contain "Mon amour"')
    if "千里共婵娟" not in text:
        raise ValueError('entry must contain "千里共婵娟"')
    text.encode("utf-8")
    return True


def main():
    validate(SENTENCE)
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
