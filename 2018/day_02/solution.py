from collections import Counter
from itertools import combinations

from aoc_base import StrSplitSolution, answer


class StrThing:
    def __init__(self, astr):
        self.astr = astr
        self.charCounts = Counter(self.astr)

    def hasX(self, count):
        return any(x == count for _, x in self.charCounts.most_common())


def combo_off_by1(combo):
    offbys = None
    for idx, x in enumerate(zip(combo[0], combo[1], strict=True)):
        if x[0] != x[1]:
            if offbys is None:
                offbys = idx
            else:
                return False

    return offbys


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

    @answer((8118, 'jbbenqtlaxhivmwyscjukztdp'))
    def solve(self) -> tuple[int, int]:
        part_1 = self.solve_1()
        part_2 = None

        for combo in combinations(self.input, 2):
            if idx := combo_off_by1(combo):
                part_2 = combo[0][:idx] + combo[0][idx + 1 :]

        return (part_1, part_2)
