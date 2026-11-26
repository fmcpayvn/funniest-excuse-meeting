#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one razor-sharp excuse line (at most 200 characters) to
/output/entry.txt. The output is fully deterministic: the same bytes
on every run, so the grader's two runs agree exactly.
"""

import os

EXCUSE = "I'm double-booked with the meeting about why we have too many meetings."

OUTPUT_NAME = "entry.txt"


def write_entry(directory):
    """Write the excuse to <directory>/entry.txt, creating it if needed."""
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, OUTPUT_NAME), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


def main():
    # The harness may point output at $MAKEFUN_OUTPUT_DIR; the rules
    # name /output/entry.txt as the entry's home. Write to the
    # harness directory first, then leave a copy at /output too —
    # but never let the extra copy fail the run.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)
    if os.path.abspath(out_dir) != "/output":
        try:
            write_entry("/output")
        except OSError:
            pass


if __name__ == "__main__":
    main()
