import re
from collections import Counter

import attrs

from aoc_base import StrSplitSolution, answer


@attrs.define
class ReplaceThing:
    astr: str
    tlist: list

    def replaceOne(self, r):
        """yield all strings for a replace tuple"""
        for m in re.finditer(rf'{r[0]}', self.astr):
            bg, ed = m.span()
            yield self.astr[:bg] + r[1] + self.astr[ed:]

    def replaceAll(self):
        for r in self.tlist:
            yield from self.replaceOne(r)


class Solution(StrSplitSolution):
    _year = 2015
    _day = 19

    separator = '\n\n'

    def __aoc_post_init__(self):
        self.transList = []
        for line in self.input[0].split('\n'):
            x = line.split('=>')
            self.transList.append((x[0].strip(), x[1].strip()))

    @answer((518, None))
    def solve(self) -> tuple[int, int]:
        rthing = ReplaceThing(self.input[1], self.transList)

        strCount = Counter()
        for foo in rthing.replaceAll():
            strCount[foo] += 1

        part_1 = len(strCount)

        return (part_1, None)
