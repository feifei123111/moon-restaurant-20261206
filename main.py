#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes one funny sentence reviewing a restaurant on the Moon to
/output/entry.txt (the kit's output file) and prints it.
"""

import os

REVIEW = "Five stars for the view, zero for the food: the cheese platter was literally rock, the waiter floated away mid-order, and the $12,000 bill — plus a $400 oxygen surcharge — still felt worth it for sunset over Earth."

OUTPUT = "/output/entry.txt"


def main():
    # One sentence, one file: the review is the whole entry.
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
