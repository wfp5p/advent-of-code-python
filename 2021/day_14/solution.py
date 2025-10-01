from collections import Counter
from itertools import pairwise

from loguru import logger

from aoc_base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2021
    _day = 14

    def makeTT(self):
        self.TT = {}
        for item in self.input[2:]:
            sp = item.split('->')
            self.TT[sp[0][0], sp[0][1]] = sp[1].strip()

    def react(self, data):
        r = []

        for p in pairwise(data):
            r.extend([p[0], self.TT[p]])
        r.append(data[-1])
        return r

    @answer((2587, None))
    def solve(self) -> tuple[int, int]:
        self.makeTT()

        data = list(self.input[0])

        logger.debug(f'step 0: {data}')

        for i in range(10):
            data = self.react(data)
            logger.debug(f'step {i + 1}: {"".join(data)}')

        counts = Counter(data)
        mc = counts.most_common()

        part_1 = mc[0][1] - mc[-1][1]

        return (part_1, None)
