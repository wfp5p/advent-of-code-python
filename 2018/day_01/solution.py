from aoc_base import IntSplitSolution, answer


class Solution(IntSplitSolution):
    _year = 2018
    _day = 1

    @answer((531, 0))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for x in self.input:
            part_1 += x

        return (part_1, part_2)
