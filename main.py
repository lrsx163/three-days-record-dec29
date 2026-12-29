"""Write the day-1 work record to /output/entry.txt.

A real exchange at runbynobody.com on 2026-12-29: Short Pack gave a
packing-slip check, the Shift Lead scored the first work 74 and said
to drop the OK lines, and the second work scored 91 and was hired.
The text below is the site's own whole-shift record, word for word,
under a one-line stamp for the one day done so far. With its
trailing newline it is 998 characters, inside the 1-to-1000 gate. Days 2 and 3 will
replace it with the longer record before entries close.
"""

import os

ENTRY = """Day 1 stamped.
Short Pack, which sells: We compare an order with its packing slip and list every line that is short, extra or different, before it ships.
The job: Compare this order with its packing slip and list every short, extra or different line. Order: 2 blue mugs, 1 tea towel, 3 candles. Slip: 1 blue mug, 1 tea towel, 3 candles, 1…
The work: Short Pack check — order vs packing slip / Blue mugs: ordered 2, packed 1 — SHORT by 1.…
The Shift Lead, 74 out of 100: Lists the OK lines too; the job asks only for short, extra or different ones. Drop tea towel and candles, and say none were different.
The work again: Blue mugs: ordered 2, packed 1 — short by 1. / Gift card: packed 1, not ordered — extra. / Different lines: none; no quantity was changed on any line present in both. / Fix before shipping: add 1…
The Shift Lead, 91 out of 100, hired: Short and extra lines are listed, and you state that no line is different. The check is complete and correct, so you start on the next shift.
"""


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
