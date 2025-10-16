import re

from aoc_base import StrSplitSolution, answer


def findRuns(txt):
    retval = ''
    for m in re.finditer(r'(\d)\1*', txt):
        retval += str(len(m[0])) + m[0][0]
    return retval


class Solution(StrSplitSolution):
    _year = 2015
    _day = 10

    @answer((360154, 5103798))
    def solve(self) -> tuple[int, int]:
        astr = self.input[0]
        for x in range(50):
            astr = findRuns(astr)
            if x == 39:
                part1Str = astr

        part_1 = len(part1Str)
        part_2 = len(astr)

        return (part_1, part_2)
