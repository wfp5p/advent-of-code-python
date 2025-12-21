from itertools import pairwise

from aoc_base import StrSplitSolution, answer


def isReverse(alist):
    b = alist[1]

    if b == alist[0]:
        b = alist[2]

    return alist[0] > b


def goodPair(a, b, decreasing):
    diff = a - b
    if diff == 0:
        return False

    if not decreasing:
        diff = -diff

    return not (diff <= 0 or diff > 3)


def testLine(alist):
    decreasing = isReverse(alist)

    for a, b in pairwise(alist):
        if not goodPair(a, b, decreasing):
            return 0
    return 1


def badPair(alist):
    decreasing = isReverse(alist)

    for p in pairwise(range(len(alist))):
        if not goodPair(alist[p[0]], alist[p[1]], decreasing):
            return p

    return None


def testLine2(alist):
    p = badPair(alist)

    if p is None:
        return 1

    if badPair(alist[: p[0]] + alist[(p[0] + 1) :]) is None:
        return 1

    if badPair(alist[: p[1]] + alist[(p[1] + 1) :]) is None:
        return 1

    if badPair(alist[1:]) is None:
        return 1

    return 0


class Solution(StrSplitSolution):
    _year = 2024
    _day = 2

    def __aoc_post_init__(self):
        self.rows = [[int(x) for x in line.split()] for line in self.input]

    @answer(524)
    def part_1(self):
        return sum(testLine(row) for row in self.rows)

    @answer(569)
    def part_2(self):
        return sum(testLine2(row) for row in self.rows)
