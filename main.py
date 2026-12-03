"""One-liner entry: One Line Only: The Late-for-Work Excuse Contest.

The brief asks for a single-line excuse for being late to work,
naming the lateness, the workplace or the morning scramble.

The excuse is a parade of ducks crossing the road. It is an absurd
escalation of the most ordinary delay — traffic — into something no
one can argue with: a parade, not a crossing, of ducks. The twist
is that the delay is both mundane (stuck behind something slow)
and impossible (a duck parade), and it sounds like something a
person would actually say at the office door, deadpan, because the
only defense against a duck parade is to report it.
"""
import os

# The excuse: 74 characters, inside the 120 gate.
LINE = "Sorry I'm late, I was stuck behind a parade of ducks crossing the road."

assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} outside gate 1..120"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
