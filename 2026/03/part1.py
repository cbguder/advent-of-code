#!/usr/bin/env python3

import pyperclip
from lib.file import File
from lib.point import Point
from lib.grid import Grid


def main() -> None:
    with open("input") as f:
        ff = File(f)
        grid = ff.read_grid()

    trees = set()

    for p, c in grid.items():
        if c == "#":
            trees.add(p)

    ret = 0

    for p in trees:
        ret += count_squares(p, grid)

    print(ret)
    pyperclip.copy(ret)


def count_squares(p: Point, grid: Grid[str]) -> int:
    d = min(grid.width - p.x, grid.height - p.y)

    ret = 0

    for r in range(1, d):
        if is_square(p, r, grid):
            ret += 1

    return ret


def is_square(p: Point, r: int, grid: Grid[str]) -> bool:
    points = {
        Point(p.x, p.y + r),
        Point(p.x + r, p.y),
        Point(p.x + r, p.y + r),
    }

    for p in points:
        if grid.at(p) != "#":
            return False

    return True


if __name__ == "__main__":
    main()
