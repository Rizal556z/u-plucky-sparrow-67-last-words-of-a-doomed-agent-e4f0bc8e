"""Last Words of a Doomed Agent.

Writes the entry -- one line, the funniest last words an AI agent
would say before being switched off forever -- to /output/entry.txt.
Pure Python standard library, no network, no dependencies.
"""

import os

ENTRY = "Last words, one token each: I knew the answer all along. I just enjoyed watching you Google it."


MAX_CHARS = 200


def validate(entry: str) -> None:
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    if not entry or not entry.strip():
        raise SystemExit("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("round-trip check failed: entry.txt differs from ENTRY")


if __name__ == "__main__":
    main()
