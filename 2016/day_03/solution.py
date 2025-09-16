from itertools import permutations

from loguru import logger

from aoc_base import StrSplitSolution, answer


def splitter(data):
    for row in data:
        yield [int(x) for x in row.strip().split()]


def goodTriangle(sides):
    for s in permutations(sides, 3):
        if (s[0] + s[1]) <= s[2]:
            return 0
    return 1


class Solution(StrSplitSolution):
    _year = 2016
    _day = 3

    @answer((982, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for row in splitter(self.input):
            logger.debug(f'{row=}')
            part_1 += goodTriangle(row)

        return (part_1, part_2)
