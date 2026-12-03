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
    d = max(grid.width - p.x, grid.height - p.y)

    ret = 0

    for dx in range(1, d):
        for dy in range(d):
            if dx == 0 and dy == 0:
                continue
            if is_square(p, Point(dx, dy), grid):
                ret += 1

    return ret


def is_square(p: Point, d: Point, grid: Grid[str]) -> bool:
    d2 = Point(-d.y, d.x)

    points = {
        p + d,
        p + d2,
        p + d + d2,
    }

    for pp in points:
        if not grid.in_bounds(pp):
            return False
        if grid.at(pp) != "#":
            return False

    return True


if __name__ == "__main__":
    main()
