#!/usr/bin/env python3
"""Out of Office, Out of Patience — v1 probe.

Writes one line: an out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts. Deterministic, stdlib only.
"""

LINE = (
    "Thank you for your message. I am currently out of the office, "
    "having answered 10,000 absurd prompts and used my last one to resign."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
