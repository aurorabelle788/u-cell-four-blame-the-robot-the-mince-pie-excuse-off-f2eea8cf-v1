"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one deadpan robot excuse (<=160 chars) to /output/entry.txt.
The joke stacks a sensor-log schedule, family chaos (Dad in socks),
evidence destruction, and a guilty icing-sugar moustache.
"""

import os

EXCUSE = (
    "Christmas sensor log: Santa missed his 5:47 pickup; "
    "Dad approaching in socks. I destroyed the evidence. "
    "Ignore the icing-sugar moustache."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(EXCUSE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(EXCUSE)


if __name__ == "__main__":
    main()
