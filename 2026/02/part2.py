#!/usr/bin/env python3

WAYPOINTS = "roygbv"

import pyperclip


def main():
    cur_idx = 0
    ret = 0

    with open("input") as f:
        for line in f:
            line = line.strip()
            for c in sorted(
                line,
                key=lambda x: (WAYPOINTS[1:] + WAYPOINTS[:1]).index(x),
                reverse=True,
            ):
                idx = WAYPOINTS.find(c)
                steps = (idx - cur_idx) % len(WAYPOINTS)
                if steps == 0:
                    steps = len(WAYPOINTS)
                ret += steps
                cur_idx = idx

    print(ret)
    pyperclip.copy(ret)


if __name__ == "__main__":
    main()
