#!/usr/bin/env python3
"""The funniest one-line excuse for being late to work.

Rationale: a three-beat escalation in one breath — alarm goes off
(setup), gets negotiated down to a "strongly worded suggestion"
(twist: corporate-speak for hitting snooze), then the sleeper misses
the appeal (tag that tops the twist, punchline on the last word).
Self-deprecating, blames nobody else, speaks aloud cleanly.

Deterministic, standard library only. Prints exactly one line.
If MAKEFUN_OUTPUT_DIR is set, also writes the line to output.txt there.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my alarm went off at 7, but I negotiated it down "
    "to a strongly worded suggestion, then slept through the appeal."
)

assert len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} characters, limit is 160"
assert "\n" not in EXCUSE, "excuse must be a single line"


def main() -> None:
    print(EXCUSE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "output.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
