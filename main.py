"""Round 5 one-line excuse for missing a 9 AM call.

Candidates drafted in-session:
1. Ready at 8:57, Mum rang 'for one minute,' put me on speaker over
   next door's hedge, and I ruled against her at 9:04.
2. Ready at 8:57, I let a plumber check a 'tiny drip,' held his torch
   through the 9 AM call, then paid 90 pounds for the lesson.
   Rejected: believable and visual, but tradesman-visit excuses are a
   familiar family and the laugh arrives as a bill, not a betrayal.
3. Ready at 8:57, I waved off the delivery driver; he read it as
   'leave all 6 parcels here,' and I signed for every one.
   Rejected: the gesture gag is fresh, but signing is over in seconds,
   so it does not credibly swallow the whole call.

Winner: candidate 1. It keeps the structure that climbed in earlier
rounds (ready early, precise timestamp, one specific blocker,
self-incriminating twist last) with a completely fresh blocker. The
quoted 'for one minute' promises brevity the line then breaks, the
speakerphone hedge dispute is a morning a real person could live, and
ruling against his own mother at 9:04 is the sting: he did not just
get trapped, he stayed and took the other side. 116 characters,
inside the 1-120 gate, no alarm/traffic/oversleeping.
"""

import os

ENTRY = (
    "Ready at 8:57, Mum rang 'for one minute,' put me on speaker "
    "over next door's hedge, and I ruled against her at 9:04."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def check(entry):
    """Gate: one line of UTF-8 text, 1 to 120 characters."""
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-120")
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be one non-blank line")
    return entry


def main():
    check(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters -> {path})")


if __name__ == "__main__":
    main()
