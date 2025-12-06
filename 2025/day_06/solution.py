import operator
from functools import reduce

from loguru import logger

from aoc_base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2025
    _day = 6

    def __aoc_post_init__(self):
        alist = [x.split() for x in self.input]
        self.data = [list(x) for x in zip(*alist, strict=True)]

    @answer((4805473544166, None))
    def solve(self):
        part_1 = 0
        for p in self.data:
            if p[-1] == '*':
                op = operator.mul
            else:
                op = operator.add

            vals = [int(x) for x in p[:-1]]
            total = reduce(op, vals)
            logger.debug(f'{vals} {total=}')

            part_1 += total

        return (part_1, None)
