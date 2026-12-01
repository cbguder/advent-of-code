#!/usr/bin/env python3

from collections import defaultdict
from functools import reduce

import pyperclip


def main():
    counts = defaultdict(int)

    with open("input") as f:
        for line in f:
            line = line.strip()
            counts[int(line)] += 1

    top = sorted(counts.items(), key=lambda x: x[1], reverse=True)

    ret = reduce(lambda x, y: x * y, [x[0] for x in top[-3:]], 1)
    print(ret)
    pyperclip.copy(ret)


if __name__ == "__main__":
    main()
