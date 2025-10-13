import itertools
from collections import Counter

from aoc_base import StrSplitSolution, answer


def valid_part1(astr):
    c = Counter(astr.split())
    mc = c.most_common(1)
    return mc[0][1] == 1, c


def valid_part2(c):
    for combo in itertools.combinations(c.elements(), 2):
        if sorted(combo[0]) == sorted(combo[1]):
            return 0
    return 1


class Solution(StrSplitSolution):
    _year = 2017
    _day = 4

    @answer((337, 231))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0
        for line in self.input:
            valid1, cntWords = valid_part1(line)
            if valid1:
                part_1 += 1
                part_2 += valid_part2(cntWords)

        return (part_1, part_2)
