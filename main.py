#!/usr/bin/env python3
"""Write the one-line meeting-snooze excuse to /output/entry.txt.

Deterministic, stdlib only: the same line, byte-identical on every
run, inside the 1-160 character gate. The excuse is built for the
published judge brief, in its order: it is plainly an excuse blurted
on waking in a meeting; the joke is a visual misdirection (the
presenter's forehead mistaken for an alarm clock) with the twist
saved for the last word; it sounds like something a caught worker
would actually say; and it avoids the crowded buffering / eyelids /
dream-meeting / action-item cliches. Clean, short, everyday.
"""
import os

# "Twice." is the punchline: one snooze is an accident, two is a
# confession -- so it stands alone as the final word.
ENTRY = (
    "Sorry, I just tried to snooze the presenter's forehead "
    "because in my dream it was my alarm clock. Twice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
