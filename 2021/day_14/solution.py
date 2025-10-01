from collections import Counter
from itertools import pairwise

from aoc_base import StrSplitSolution, answer
from loguru import logger


class Solution(StrSplitSolution):
    _year = 2021
    _day = 14

    def __aoc_post_init__(self):
        self.TT = {}
        for item in self.input[2:]:
            sp = item.split('->')
            self.TT[sp[0][0], sp[0][1]] = sp[1].strip()

    @answer(2587)
    def part_1(self):
        def react(data):
            r = []
            for p in pairwise(data):
                r.extend([p[0], self.TT[p]])
            r.append(data[-1])
            return r

        data = list(self.input[0])

        for _ in range(10):
            data = react(data)

        counts = Counter(data)
        mc = counts.most_common()

        return mc[0][1] - mc[-1][1]

    @answer(3318837563123)
    def part_2(self):
        data = list(self.input[0])
        char_counts = Counter(data)

        pair_counts = Counter()
        for p in pairwise(data):
            pair_counts[p] += 1

        for i in range(40):
            logger.debug(f'{i=}')
            new_pc = pair_counts.copy()

            for pair, newchar in self.TT.items():
                if x := pair_counts[pair]:
                    char_counts[newchar] += x
                    new_pc[pair] -= x
                    new_pc[pair[0], newchar] += x
                    new_pc[newchar, pair[1]] += x

            pair_counts = new_pc

        mc = char_counts.most_common()

        return mc[0][1] - mc[-1][1]
