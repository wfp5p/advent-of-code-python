from itertools import combinations

from loguru import logger

from aoc_base import IntSplitSolution, answer


class Solution(IntSplitSolution):
    _year = 2020
    _day = 1

    @answer((567171, 0))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for a, b in combinations(self.input, 2):
            if a + b == 2020:
                part_1 = a * b

        logger.debug(f'{part_1=}')

        return (part_1, part_2)
