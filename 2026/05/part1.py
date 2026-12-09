#!/usr/bin/env python3

import pyperclip


def main():
    with open("input") as f:
        buttons = f.read().split()

    solutions = {0}

    for n in range(3):
        new_solutions = set()

        for soln in solutions:
            for button in buttons:
                new_solutions.add(press(soln, button))

        solutions.update(new_solutions)

    ret = sum(solutions)

    print(ret)
    pyperclip.copy(ret)


def press(cur: int, button: str) -> int:
    if button == "[bksp]":
        return int("0" + str(cur)[:-1])
    elif button == "[oct]":
        return int(oct(cur)[2:])
    elif "/" in button:
        return cur // int(button[2])
    elif "*" in button:
        return cur * int(button[2])
    elif "->" in button:
        return int(str(cur).replace(button[1], button[4]))
    else:
        return (cur * 10) + int(button[1])

    raise ValueError


if __name__ == "__main__":
    main()
