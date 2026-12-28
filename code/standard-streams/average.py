# average.py
# Reads one number per line from standard input and prints the average.
# The result goes to stdout. Warnings about bad lines go to stderr.
#
#   python average.py                            type the numbers
#   cat numbers.txt | python average.py          read a file
#   python make_numbers.py | python average.py   read another program

import sys


def compute_average(stream):
    """Return the average of the numbers in a text stream, one per line.

    Lines that are not numbers are skipped, with a warning on stderr.
    Returns None if there are no numbers.
    """
    total = 0
    count = 0

    for line in stream:
        text = line.strip()
        try:
            total += float(text)
            count += 1
        except ValueError:
            print(f"WARNING: bad line {text!r}", file=sys.stderr)

    if count == 0:
        return None
    return total / count


average = compute_average(sys.stdin)

if average is None:
    print("ERROR: no numbers found", file=sys.stderr)
else:
    print(f"RESULT: average={average:.1f}")
