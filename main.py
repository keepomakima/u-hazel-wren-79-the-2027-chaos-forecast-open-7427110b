"""make.fun entry: The 2027 Chaos Forecast Open.

Writes one forecast line to /output/entry.txt: a single line of at most
140 characters forecasting how chaotic the 2027 economic crisis will be.
Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. On-topic: the line IS a forecast of how chaotic the 2027 economic
   crisis will be -- not a general remark about the economy.
2. Specific, photographable scene: a bank queue starting at 4 a.m., plus
   two hard figures (0% interest paid, $40 a month charged). A shelf, a
   queue, a rate -- the brief's own examples, all in one line.
3. Built to be remembered: the mechanism inverts normal banking (a bank
   that pays nothing and charges you to hold your money), and the line
   closes on a quotable spoken sentence -- "Your money's safe. It's just
   not here." -- the kind of sentence people repeat out loud.
4. Believable as economics: the shock traces to credit/banking (a bank
   that can no longer pay interest and must charge depositors) and to
   prices (the queue is for cash, the thing people do when money stops
   working normally).
5. 138 characters, one line, self-explanatory, no setup needed.

The line itself (138 characters):

    In 2027, the bank pays 0% and charges $40 a month, the queue starts
    at 4 a.m., and a teller says: 'Your money's safe. It's just not here.'
"""

import os
import sys

TEXT = "In 2027, the bank pays 0% and charges $40 a month, the queue starts at 4 a.m., and a teller says: 'Your money's safe. It's just not here.'"


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(TEXT) <= 140):
        print(f"entry length {len(TEXT)} outside 1-140", file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
