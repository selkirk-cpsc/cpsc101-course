# make_numbers.py
# Prints ten made-up readings to stdout, one per line.
# About one in five is bad.

import random

for i in range(10):
    if random.random() < 0.2:
        print("abc")
    else:
        print(random.randint(1, 30))
