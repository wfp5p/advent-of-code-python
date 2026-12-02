import itertools
import re

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class CircleList:
    items: list[str]

    def getLeft(self, x):
        return self.items[self.items.index(x) - 1]

    def getRight(self, x):
        idx = (self.items.index(x) + 1) % len(self.items)
        return self.items[idx]


def scoreSeating(scoredict, seats):
    clist = CircleList(seats)
    score = 0
    for x in seats:
        score += scoredict[x][clist.getLeft(x)]
        score += scoredict[x][clist.getRight(x)]
    return score


class Solution(StrSplitSolution):
    _year = 2015
    _day = 13

    @answer((709, None))
    def solve(self):

        regexp = re.compile(r'^(\S+) would (gain|lose) (\d+).*\s(\S+)\.$')

        scoredict = {}

        for line in self.input:
            if m := regexp.search(line):
                name1, wat, spoints, name2 = m.groups()
                points = int(spoints)
                if wat == 'lose':
                    points = -points

                scoredict.setdefault(name1, {})[name2] = points

        scores = [
            scoreSeating(scoredict, seats)
            for seats in itertools.permutations(list(scoredict.keys()))
        ]

        part1 = max(scores)

        return (part1, None)
