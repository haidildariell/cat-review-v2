"""Cat Review v2 — One Line Only: Your Cat's Honest Review of You.

Writes the chosen one-line cat review to /output/entry.txt.

Deterministic, stdlib-only, no network, no file reads outside this repo.
"""

import os

TEXT = "She paid $29.99 for a toy, yet the box it shipped in outranks her; she funds excellent packaging."


def validate(text):
    """Gate check mirroring the sealed scorer: 1-120 chars, single line."""
    if not text or text != text.strip():
        raise SystemExit("entry must not be blank or padded")
    if not 1 <= len(text) <= 120:
        raise SystemExit("entry length out of range: %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    return text


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main():
    write_entry(validate(TEXT.strip()))


if __name__ == "__main__":
    main()
