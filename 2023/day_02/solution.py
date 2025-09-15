import re
from collections import Counter

from aoc_base import StrSplitSolution, answer


def splitter(row):
    srch = re.search(r'^Game\s(\d+):\s(.*)', row)
    gameNum = int(srch[1])
    return gameNum, [x.strip() for x in srch[2].split(';')]


def parseDrawstring(ds):
    drawcolors = []
    for draw in ds:
        drawdict = Counter()
        for colors in draw.split(','):
            count, color = colors.split()
            drawdict[color] += int(count)
        drawcolors.append(drawdict)
    return drawcolors


def overMax(cdict):
    """for part 1"""
    MAXCUBES = {
        'red': 12,
        'green': 13,
        'blue': 14,
    }
    return any(v > MAXCUBES[k] for k, v in cdict.items())


def makeMaxDict(cdict):
    """for part 2"""
    maxDict = dict.fromkeys(['red', 'green', 'blue'], 0)

    for c in cdict:
        for k, v in c.items():
            maxDict[k] = max(maxDict[k], v)
    return maxDict


class Solution(StrSplitSolution):
    _year = 2023
    _day = 2

    @answer((2617, 59795))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for gameNum, drawstring in [splitter(row) for row in self.input]:
            cdict = parseDrawstring(drawstring)

            if all(not x for x in [overMax(c) for c in cdict]):
                part_1 += gameNum

            gameTotal = 1
            for i in makeMaxDict(cdict).values():
                gameTotal *= i
            part_2 += gameTotal

        return (part_1, part_2)
