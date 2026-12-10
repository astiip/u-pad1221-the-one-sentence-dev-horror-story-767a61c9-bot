"""The One-Sentence Dev Horror Story.

Writes one sentence (at most 200 characters) to /output/entry.txt: the
only engineer who understood the auth system quits, takes the master key
with him, and leaves behind a single commit message: good luck.
"""

import os

ENTRY = (
    "The only engineer who understood our auth system quit, took the "
    "master key with him, and his last commit message was just: good luck."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry is %d chars, outside the 1-200 gate" % len(ENTRY))
    if not ENTRY.strip() or "\n" in ENTRY.strip():
        raise SystemExit("entry must be one non-blank line")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if any(p in ENTRY[:-1] for p in ("!", "?")):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
