import operator
from functools import reduce
from itertools import combinations

from aoc_base import StrSplitSolution, answer
from loguru import logger


def splitter(row):
    return [int(x) for x in row.split('x')]


def totalPaper(row):
    sides = [a * b for (a, b) in combinations(splitter(row), 2)]

    return sum(x * 2 for x in sides) + min(sides)


def totalRibbon(row):
    sides = sorted(splitter(row))
    logger.debug(f'{sides=}')

    ribbon = 2 * sum(sides[:2])
    ribbon += reduce(operator.mul, sides)

    logger.debug(f'{ribbon=}')

    return ribbon


class Solution(StrSplitSolution):
    _year = 2015
    _day = 2

    @answer((1586300, 3737498))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for row in self.input:
            part_1 += totalPaper(row)
            part_2 += totalRibbon(row)

        return (part_1, part_2)
