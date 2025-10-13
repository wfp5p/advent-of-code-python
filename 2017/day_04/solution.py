from collections import Counter

from aoc_base import StrSplitSolution, answer


def valid_part1(astr):
    c = Counter(astr.split())
    mc = c.most_common(1)
    return mc[0][1] == 1


class Solution(StrSplitSolution):
    _year = 2017
    _day = 4

    @answer((337, None))
    def solve(self) -> tuple[int, int]:
        part_1 = sum(valid_part1(line) for line in self.input)

        return (part_1, None)
