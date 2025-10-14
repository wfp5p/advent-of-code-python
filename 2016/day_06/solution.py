from collections import Counter

from aoc_base import StrSplitSolution, answer


class CharCounts:
    def __init__(self, size):
        self.cc = [Counter() for _ in range(size)]

    def add(self, astr):
        for idx, c in enumerate(astr):
            self.cc[idx][c] += 1

    def get(self):
        retval = ''
        for c in self.cc:
            retval += c.most_common(1)[0][0]
        return retval


class Solution(StrSplitSolution):
    _year = 2016
    _day = 6

    @answer(('liwvqppc', None))
    def solve(self) -> tuple[int, int]:
        counts = CharCounts(len(self.input[0]))
        for astr in self.input:
            counts.add(astr)

        part_1 = counts.get()

        return (part_1, None)
