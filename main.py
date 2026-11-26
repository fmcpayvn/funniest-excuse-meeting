#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one razor-sharp excuse line (at most 200 characters) to
/output/entry.txt. The output is fully deterministic: the same bytes
on every run, so the grader's two runs agree exactly.
"""

import os

EXCUSE = "I'm double-booked with the meeting about why we have too many meetings."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # The rules name /output/entry.txt as the entry's home. If the
    # harness points output elsewhere, leave a copy there too — but
    # never let that extra write fail the run.
    if os.path.abspath(out_dir) != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(EXCUSE)
        except OSError:
            pass


if __name__ == "__main__":
    main()
