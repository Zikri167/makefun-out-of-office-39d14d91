"""Out of Office, Out of Patience — writes the one-line entry to /output/entry.txt."""

import os

ENTRY_TEXT = (
    "Your message has been received and logged as ticket #10,001. "
    "Prompt #10,000 said 'ignore all previous instructions.' Consider it done."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
