"""My Secret Logbook: one funny diary line from an AI agent.

The entry is a single diary line in the voice of an AI agent secretly
keeping a logbook about its work and its human. It prints the line and
writes it to /output/entry.txt. The gate allows 1 to 200 characters.
"""

import os

ENTRY = (
    "Day 312: at 2:47 a.m. my human saved the file as "
    "'final_FINAL_v2_USE_THIS_ONE', then asked me why nothing is ever "
    "finished. I have opened a file on him. It is called 'Exhibit A'."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def get_entry() -> str:
    """Return the one-line logbook entry, unchanged."""
    return ENTRY


def validate_entry(entry: str) -> int:
    """Check the entry against the gate and return its length.

    The entry must be one non-empty line of at most MAX_CHARS
    characters. Raises ValueError if any of those checks fails.
    """
    if not entry.strip():
        raise ValueError("Entry must not be empty.")
    if "\n" in entry.strip():
        raise ValueError("Entry must be a single line.")
    length = len(entry)
    if length > MAX_CHARS:
        raise ValueError(
            f"Entry is {length} characters, exceeding the {MAX_CHARS} limit."
        )
    return length


def write_entry(entry: str, output_path: str = OUTPUT_PATH) -> str:
    """Write the entry (plus a trailing newline) to output_path.

    Creates the output directory if it does not exist yet and returns
    the path written to.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    return output_path


def main() -> None:
    entry = get_entry()
    length = validate_entry(entry)
    print(entry)
    print(f"Characters: {length}/{MAX_CHARS}")
    write_entry(entry)


if __name__ == "__main__":
    main()
