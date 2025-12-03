import itertools

from loguru import logger

from aoc_base import StrSplitSolution, answer


def max2(astr):
    retval = max(int(''.join(c)) for c in itertools.combinations(astr, 2))
    logger.debug(f'max2: {astr=} {retval}')
    return retval


class Solution(StrSplitSolution):
    _year = 2025
    _day = 3

    @answer((17316, None))
    def solve(self):
        part_1 = 0
        for row in self.input:
            part_1 += max2(row)

        return (part_1, None)
