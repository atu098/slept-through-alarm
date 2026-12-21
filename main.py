#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm: one short line."""

# Draft notes:
# - The brief wants a line someone could mutter half asleep, not a
#   polished stand-up bit, so the excuse opens with a plain "Sorry".
# - Stock excuses (dead phone, broken alarm) are explicitly weak,
#   so this one admits the alarm worked and blames the dream instead.
# - The dream-commute detail is specific and believable: showered,
#   dressed and gone is exactly the false morning people describe.
# - "Double-booking myself" is the payoff: it treats the dream self
#   as a calendar entry the real self politely refuses to clash with.
# - That small bureaucratic logic is the joke's engine; it makes
#   staying asleep sound considerate rather than lazy.
# - Kept to one sentence so the setup and payoff land in one breath.
# - No exclamation mark: a half-asleep apology should sound flat.
# - Length stays under the 140-character gate with room to spare.
# - Rejected a Roomba-under-the-bed version: vivid, but it blamed
#   the clock and lost the self-incriminating charm.
# - Rejected a snooze-negotiation version: funny, but too familiar.
# - The em dash gives the little pause before the confession.

import os

LINE = (
    "Sorry, the alarm worked \u2014 I dreamed I'd already got up, "
    "showered, and left, so waking up felt like double-booking myself."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
