#!/usr/bin/env python3
"""Write one small-job shift as a short script to /output/entry.txt.

The script keeps every required part in order: the company and what it
sells, the job, the first work, the shift lead's score and missing
point, the revised work, and the lead's final score and word.  The
revision fixes exactly the point the lead raised: the first error
messages name the problem, the second ones also give the next step.
"""

import os

ENTRY = """COMPANY: Patchbox sells replacement phone screens by post.
JOB: Rewrite three checkout errors for buyers ordering on the cracked
phone itself. They read: "Error 41." "Invalid." "Failed."
WORK, FIRST TRY:
1. "That card was declined."
2. "That postcode does not match."
3. "Your basket timed out."
SHIFT LEAD, 58/100: "Clear, but each line stops at the problem.
On a cracked screen, give the buyer the next step."
WORK, AGAIN:
1. "Card declined. Try another card, or ask your bank why."
2. "That postcode does not match your card. Check it, then try again."
3. "Your basket timed out. Refresh, check it, then pay once."
SHIFT LEAD, 91/100: "Now every error moves the buyer. Hired:
these go live as written."
"""

# The required parts, in the order the brief lists them.
PARTS = (
    "COMPANY:",
    "JOB:",
    "WORK, FIRST TRY:",
    "SHIFT LEAD, 58/100:",
    "WORK, AGAIN:",
    "SHIFT LEAD, 91/100:",
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    positions = [text.index(part) for part in PARTS]
    assert positions == sorted(positions), "parts out of order"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
