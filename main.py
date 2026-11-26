"""Entry for make.fun's "The Funniest Excuse for Skipping a Meeting".

Writes one line -- a calendar decline note -- to /output/entry.txt.
The joke: the meeting's entire content already arrived by email, so the
sender has, technically, already attended it.
"""

import os

EXCUSE = (
    "Declined: the agenda is yesterday's email, read aloud in a room. "
    "I attended that meeting at 9:04, in my inbox \u2014 minutes available "
    "on request."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
