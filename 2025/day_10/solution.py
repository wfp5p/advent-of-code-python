import re
from itertools import combinations_with_replacement

import attrs
import scipy
from aoc_base import StrSplitSolution, answer
from loguru import logger
from more_itertools import transpose


@attrs.define
class Button:
    target: tuple
    wiring: tuple
    joltage: tuple
    state: list = attrs.field(init=False, factory=list)

    def __attrs_post_init__(self):
        self.clear_state()

    @classmethod
    def from_row(cls, row):
        m = re.search(r'^\[(\S+)\]\s+(\(.*\))\s+({\S+})', row)
        target = tuple(c == '#' for c in m[1])

        wiring = []
        for w in m[2].split():
            toggles = [0] * len(target)
            for x in w[1:-1].split(','):
                toggles[int(x)] = 1
            wiring.append(tuple(toggles))
        wiring = tuple(wiring)

        joltage = tuple(int(x) for x in m[3][1:-1].split(','))

        return cls(target, wiring, joltage)

    def clear_state(self):
        self.state = [False] * len(self.target)

    def correct(self):
        return self.target == tuple(self.state)

    def toggle(self, button_wiring):
        for idx, change in enumerate(button_wiring):
            if change:
                self.state[idx] = not self.state[idx]


def p2_solve(joltage, buttons):
    c = [1] * len(buttons)
    A = list(transpose(list(buttons)))
    result = scipy.optimize.milp(c, constraints=[A, joltage, joltage], integrality=c)

    return round(result.fun)


class Solution(StrSplitSolution):
    _year = 2025
    _day = 10

    def __aoc_post_init__(self):
        self.buttons = [Button.from_row(row) for row in self.input]

    @answer(475)
    def part_1(self):
        total = 0
        for b in self.buttons:
            size = 0
            while not b.correct():
                size += 1
                for seq in combinations_with_replacement(b.wiring, size):
                    b.clear_state()
                    for w in seq:
                        b.toggle(w)
                    if b.correct():
                        break
            total += size

        return total

    @answer(18273)
    def part_2(self):
        total = 0
        todo = len(self.buttons)
        for idx, b in enumerate(self.buttons, start=1):
            x = p2_solve(b.joltage, b.wiring)
            logger.info(f'{todo - idx} {x}')
            total += x

        return total
