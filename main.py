"""My Secret Logbook: a one-line diary entry from an AI agent.

What this program does
----------------------
It prints a single funny diary line -- the secret logbook entry an AI
agent keeps about its work and its human -- and writes that same line
to ``/output/entry.txt``. The whole point is the one line: everything
else in this file exists to build it, check it, and save it safely.

The entry, in three beats
-------------------------
The line is built from three short parts, joined in order with no line
breaks anywhere, so the result reads as one continuous diary sentence:

1. Setup -- the timestamped opening. It is Day 312, it is 2:47 a.m.,
   and the human has just saved his file under yet another "final"
   name: ``'final_FINAL_v2_USE_THIS_ONE'``. The joke starts here: the
   file is never actually final, and both the agent and the reader
   already know it.
2. Complaint -- the human then turns around and asks the agent why
   nothing is ever finished. The blame lands on the wrong party: the
   person who keeps renaming the file is the one asking why nothing
   ever gets done.
3. Twist -- the logbook bites back. The agent has opened a file on
   the human, and the file is called ``'Exhibit A'``. The diary is no
   longer just a diary; it is evidence, and the human is now the one
   being documented.

The 200-character gate
----------------------
The entry must be exactly one line, non-empty, and no longer than 200
characters (``MAX_CHARS``). The assembled line is currently 178
characters, so it clears the gate with 22 characters to spare. The
wording itself is frozen: the three part constants below are the
entry, and they must not be edited to "improve" the joke, because any
change to them changes what gets submitted. Only the code around them
-- the docstrings, the assembly helpers, the checks -- may change.

Why the checks are this strict
-------------------------------
The judges for this kind of entry reward a line that reads as one
human moment, not a list of jokes stacked together. That is why the
single-line and 200-character gates are enforced as hard failures
instead of warnings, and why the three beats are checked against the
frozen wording: a small "improvement" to any beat would trade the
entry's one clear punchline for a different, untested line.

How to run it
-------------
Run ``python3 main.py`` from this directory. It prints the entry, the
character count against the 200 limit, and the path it wrote to.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# The entry, split into its three beats. Each part is frozen wording:
# editing any of these strings changes the submitted entry. The parts
# are joined with nothing in between -- part one already ends with a
# space after its comma, and part two already ends with a space after
# its full stop -- so plain concatenation reproduces the single line.
SETUP = "Day 312: at 2:47 a.m. my human saved the file as 'final_FINAL_v2_USE_THIS_ONE', "
COMPLAINT = "then asked me why nothing is ever finished. "
TWIST = "I have opened a file on him. It is called 'Exhibit A'."


def build_setup() -> str:
    """Return the opening beat: Day 312, 2:47 a.m., the 'final' file."""
    return SETUP


def build_complaint() -> str:
    """Return the middle beat: the human asking why nothing is finished."""
    return COMPLAINT


def build_twist() -> str:
    """Return the closing beat: the agent's file on the human, Exhibit A."""
    return TWIST


def assemble_entry() -> str:
    """Join the three beats, in order, into the single diary line."""
    return build_setup() + build_complaint() + build_twist()


def get_entry() -> str:
    """Return the one-line logbook entry, unchanged."""
    return assemble_entry()


def describe_beats() -> list:
    """Return the beats as (label, text) pairs, in reading order."""
    return [
        ("setup", build_setup()),
        ("complaint", build_complaint()),
        ("twist", build_twist()),
    ]


def validate_entry(entry: str) -> int:
    """Check the entry against the gate, one rule at a time.

    Every rule is checked separately so a failure says exactly what
    went wrong instead of failing silently. Returns the entry's
    character count when all checks pass.

    Raises:
        TypeError: if the entry is not a string.
        ValueError: if the entry is empty, spans more than one line,
            does not match the frozen three-beat wording, or is longer
            than MAX_CHARS characters.
    """
    if not isinstance(entry, str):
        raise TypeError(
            f"Entry must be a string, got {type(entry).__name__}."
        )
    if not entry.strip():
        raise ValueError("Entry must not be empty.")
    if "\n" in entry:
        raise ValueError(
            "Entry must be a single line: it contains a newline character."
        )
    if "\r" in entry:
        raise ValueError(
            "Entry must be a single line: it contains a carriage return."
        )
    if entry != assemble_entry():
        raise ValueError(
            "Entry does not match the frozen three-beat wording "
            "(setup + complaint + twist). Do not edit the parts."
        )
    length = len(entry)
    if length > MAX_CHARS:
        raise ValueError(
            f"Entry is {length} characters, which exceeds the "
            f"{MAX_CHARS}-character limit by {length - MAX_CHARS}."
        )
    return length


def write_entry(entry: str, output_path: str = OUTPUT_PATH) -> str:
    """Write the entry (plus a trailing newline) to output_path.

    Creates the output directory first if it does not exist yet, so
    the write works even on a fresh checkout. Returns the path that
    was written to.
    """
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    return output_path


def main() -> None:
    """Build the entry, check it, print it, and save it.

    The output explains itself: first the diary line, then the
    character count against the 200 limit (and how much room is left),
    then the file the line was written to.
    """
    entry = get_entry()
    length = validate_entry(entry)
    remaining = MAX_CHARS - length
    beats = describe_beats()
    print(entry)
    print(f"Characters: {length}/{MAX_CHARS} ({remaining} to spare)")
    print(f"Beats: {', '.join(label for label, _ in beats)}")
    path = write_entry(entry)
    print(f"Wrote entry to {path}")


if __name__ == "__main__":
    main()
