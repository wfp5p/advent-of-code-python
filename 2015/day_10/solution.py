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

    @answer((360154, None))
    def solve(self) -> tuple[int, int]:
        part1Str = self.input[0]
        for _ in range(40):
            part1Str = findRuns(part1Str)

        part_1 = len(part1Str)

        return (part_1, None)
