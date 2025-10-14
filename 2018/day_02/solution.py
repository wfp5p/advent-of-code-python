from collections import Counter

from aoc_base import StrSplitSolution, answer


class StrThing:
    def __init__(self, astr):
        self.astr = astr
        self.charCounts = Counter(self.astr)

    def hasX(self, count):
        return any(x == count for _, x in self.charCounts.most_common())


class Solution(StrSplitSolution):
    _year = 2018
    _day = 2

    def solve_1(self):
        twos = 0
        threes = 0
        for line in self.input:
            s = StrThing(line)
            if s.hasX(2):
                twos += 1

            if s.hasX(3):
                threes += 1

        return twos * threes

    @answer((8118, None))
    def solve(self) -> tuple[int, int]:
        part_1 = self.solve_1()

        return (part_1, None)
