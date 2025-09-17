from itertools import combinations

from loguru import logger

from aoc_base import StrSplitSolution, answer


def splitter(row):
    return [int(x) for x in row.split('x')]


def totalSize(row):
    sides = [a * b for (a, b) in combinations(splitter(row), 2)]
    logger.debug(f'{sides=} {min(sides)=}')

    return sum(x * 2 for x in sides) + min(sides)


class Solution(StrSplitSolution):
    _year = 2015
    _day = 2

    @answer((1586300, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = None

        for row in self.input:
            part_1 += totalSize(row)

        return (part_1, part_2)
