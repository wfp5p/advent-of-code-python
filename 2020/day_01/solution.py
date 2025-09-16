from itertools import combinations

from aoc_base import IntSplitSolution, answer
from loguru import logger


class Solution(IntSplitSolution):
    _year = 2020
    _day = 1

    @answer((567171, 212428694))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for a, b in combinations(self.input, 2):
            if a + b == self._year:
                part_1 = a * b

        logger.debug(f'{part_1=}')

        for a, b, c in combinations(self.input, 3):
            if a + b + c == self._year:
                part_2 = a * b * c

        logger.debug(f'{part_2=}')

        return (part_1, part_2)
