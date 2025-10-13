import re
from collections import Counter

import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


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

    def replaceTo_e(self):
        """this is too naive, but appears to work"""
        count = 0
        currStr = self.astr
        while currStr != 'e':
            for r in sorted(self.tlist, key=lambda x: len(x[1]), reverse=True):
                newStr, subs = re.subn(rf'{r[1]}', r[0], currStr)
                logger.debug(f'{newStr=}')
                logger.debug(f'{subs=}')
                count += subs
                if newStr == 'e':
                    return count
                currStr = newStr

        logger.debug(f'{newStr=}')
        return count


class Solution(StrSplitSolution):
    _year = 2015
    _day = 19

    separator = '\n\n'

    def __aoc_post_init__(self):
        self.transList = []
        for line in self.input[0].split('\n'):
            x = line.split('=>')
            self.transList.append((x[0].strip(), x[1].strip()))

    @answer((518, 200))
    def solve(self) -> tuple[int, int]:
        rthing = ReplaceThing(self.input[1], self.transList)

        strCount = Counter()
        for foo in rthing.replaceAll():
            strCount[foo] += 1

        part_1 = len(strCount)

        part_2 = rthing.replaceTo_e()

        return (part_1, part_2)
