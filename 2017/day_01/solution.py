import itertools

from aoc_base import TextSolution, answer


class Solution(TextSolution):
    _year = 2017
    _day = 1

    @answer((1182, 0))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        data = self.input + self.input[0]
        for c in itertools.pairwise(data):
            if c[0] == c[1]:
                part_1 += int(c[0])

        return (part_1, part_2)
