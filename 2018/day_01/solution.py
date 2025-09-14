import itertools

from aoc_base import IntSplitSolution, answer


class Solution(IntSplitSolution):
    _year = 2018
    _day = 1

    @answer((531, 76787))
    def solve(self) -> tuple[int, int]:
        part_1 = 0

        for x in self.input:
            part_1 += x

        part_2 = 0
        seen = {part_2}

        for x in itertools.cycle(self.input):
            part_2 += x
            if part_2 in seen:
                break
            seen.add(part_2)

        return (part_1, part_2)
