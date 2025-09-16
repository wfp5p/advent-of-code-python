from itertools import batched, permutations

from aoc_base import StrSplitSolution, answer
from loguru import logger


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

    @answer((982, 1826))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        rowlist = []
        for row in splitter(self.input):
            logger.debug(f'{row=}')
            rowlist.append(row)
            part_1 += goodTriangle(row)

        for batch in batched(rowlist, 3, strict=True):
            logger.debug(f'{batch=}')

            rotated_batch = [list(row) for row in zip(*batch[::-1], strict=True)]

            logger.debug(f'{rotated_batch=}')

            for row in rotated_batch:
                part_2 += goodTriangle(row)

        return (part_1, part_2)
