import itertools

import more_itertools

from aoc_base import IntSplitSolution, answer


class Solution(IntSplitSolution):
    _year = 2021
    _day = 1

    @answer(1342)
    def part_1(self) -> int:
        diffs = [x[1] - x[0] for x in itertools.pairwise(self.input)]

        return sum(1 for x in diffs if x > 0)

    def part_2(self) -> int:
        pass
