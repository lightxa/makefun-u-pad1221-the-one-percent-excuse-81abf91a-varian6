"""The One Percent Excuse, variant 6: a laptop's stand-up sign-off.

The laptop is a comic closing its set: thank you, goodnight, tip
your waiter. Its final joke never lands because the machine dies
at one percent before the punchline, so the line itself is the
dying joke. Three loyal years, one spilled coffee, a keyboard
full of crumbs: a whole career in a single breath, and the line
lands on the word "punchline", which is both the joke and the
death.
"""

import os
import sys

ENTRY_TEXT = (
    "Thank you, goodnight, tip your waiter: after three loyal years, "
    "one spilled coffee and a keyboard full of crumbs, my final joke "
    "is dying at one percent before I reach the punchline."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def check_entry(text):
    """Validate one entry line against the competition gate.

    The gate wants 1 to 200 characters, valid UTF-8, a single line,
    and text that is not whitespace only. Returns the text when it
    passes, raises ValueError when it does not.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, length)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    text.encode("utf-8")
    return text


def output_path():
    """Return the path of entry.txt under the output directory."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def verify_written(path, expected):
    """Re-read the written file and confirm it matches the entry."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != expected:
        raise ValueError("entry.txt does not match the entry")
    if "\n" in written or "\r" in written:
        raise ValueError("entry.txt must be a single line")
    return len(written)


def main(argv=None):
    """Check the entry, write it, verify it, print it."""
    entry = check_entry(ENTRY_TEXT)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    written = verify_written(path, entry)
    print("Wrote %d characters to %s" % (len(entry), path))
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
