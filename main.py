"""The One Percent Excuse (variant 6): a laptop's stand-up sign-off.

Fresh angle versus the five earlier variants: not a resignation (v1),
not an accusation (v2), not a courtroom defense (v3), not a butler
(v4), not a worker clocking out (v5). Here the laptop is a stand-up
comic closing its set for the audience: thank you, goodnight, tip
your waiter. The comic turn is the punchline itself: its final joke
is dying at one percent before it ever reaches the punchline. The
concrete detail (three loyal years, one spilled coffee, a keyboard
full of crumbs) is the comic's career in one breath, and the line
lands on the word "punchline", which is both the joke and the death.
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


def validate_entry(text):
    """Check the entry against the competition gate.

    The gate requires 1 to 200 characters, a single line, valid UTF-8,
    and text that is not whitespace only. Raises ValueError on failure
    and returns the text unchanged on success.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    text.encode("utf-8")
    return text


def resolve_output_dir():
    """Return the output directory from MAKEFUN_OUTPUT_DIR."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(output_dir, text):
    """Validate the entry, then write it to entry.txt with no newline."""
    validated = validate_entry(text)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated)
    return path


def main(argv=None):
    """Self-check the gate, write entry.txt, print the entry."""
    output_dir = resolve_output_dir()
    path = write_entry(output_dir, ENTRY_TEXT)
    print("Wrote %d characters to %s" % (len(ENTRY_TEXT), path))
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
