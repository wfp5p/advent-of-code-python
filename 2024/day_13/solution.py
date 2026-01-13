import re

import attrs
import numpy as np
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Button:
    id: str
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)

    @classmethod
    def from_line(cls, line):
        m = re.search(r'^Button ([AB]): X\+(\d+),\s+Y\+(\d+)', line)
        return cls(m[1], m[2], m[3])


@attrs.define(frozen=True)
class Prize:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)

    @classmethod
    def from_line(cls, line):
        m = re.search(r'^Prize:\s+X=(\d+),\s+Y=(\d+)', line)
        return cls(m[1], m[2])

    def make_prize2(self):
        return attrs.evolve(self, x=self.x + 10000000000000, y=self.y + 10000000000000)


@attrs.define
class Problem:
    buttons: tuple[Button]
    prize: Prize

    def solve_part1(self):
        xarray = [b.x for b in self.buttons]
        yarray = [b.y for b in self.buttons]
        parray = np.array(attrs.astuple(self.prize))

        A = np.array([xarray, yarray])
        solution = np.linalg.solve(A, parray)

        for x in solution:  # return 0 if solution is not an int
            if x < 0:
                return 0

            if abs(round(x) - x) > 0.0001:
                return 0

        return round(solution[0]) * 3 + round(solution[1])


class Solution(StrSplitSolution):
    _year = 2024
    _day = 13

    separator = '\n\n'

    def __aoc_post_init__(self):
        self.problems = []
        for grp in self.input:
            strs = grp.split('\n')
            buttons = (Button.from_line(strs[0]), Button.from_line(strs[1]))
            prize = Prize.from_line(strs[2])
            self.problems.append(Problem(buttons, prize))

    @answer((31065, 93866170395343))
    def solve(self):
        part1 = 0
        part2 = 0
        for p in self.problems:
            part1 += p.solve_part1()

            p2 = attrs.evolve(p, prize=p.prize.make_prize2())

            part2 += p2.solve_part1()

        return (part1, part2)
