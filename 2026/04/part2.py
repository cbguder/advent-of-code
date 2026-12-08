#!/usr/bin/env python3

import pyperclip


def main():
    ret = 0

    with open("input") as f:
        lines = f.readlines()
        line = "".join(line.strip() for line in lines)
        ret = solve(line)

    print(ret)
    pyperclip.copy(ret)


def solve(s: str) -> int:
    for n in range(1, len(s)):
        if solveable(s, n):
            return n

    return len(s)


def solveable(s: str, n: int) -> bool:
    for i in range(n):
        colors = set(s[i + j : i + j + 1] for j in range(0, len(s), n))
        colors -= {"", "?"}
        if len(colors) > 1:
            return False

    return True


if __name__ == "__main__":
    main()
