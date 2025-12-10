import operator
from itertools import combinations

import attrs
from aoc_base import StrSplitSolution, answer
from more_itertools import minmax
from shapely import Polygon, box


@attrs.define(frozen=True)
class Point:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)


def make_rectangle(points):
    p1, p2 = points

    xmm = minmax(p1.x, p2.x)
    ymm = minmax(p1.y, p2.y)

    return box(xmm[0], ymm[0], xmm[1], ymm[1])


def rectangle_area(points):
    p1, p2 = points

    return (abs(p1.x - p2.x) + 1) * (abs(p1.y - p2.y) + 1)


class Solution(StrSplitSolution):
    _year = 2025
    _day = 9

    def __aoc_post_init__(self):
        self.points = tuple(Point(*astr.split(',')) for astr in self.input)

    @answer(4752484112)
    def part_1(self):

        return max(rectangle_area(pair) for pair in combinations(self.points, 2))

    @answer(1465767840)
    def part_2(self):
        blob = Polygon([(attrs.astuple(p)) for p in self.points])

        pairs = [(pair, rectangle_area(pair)) for pair in combinations(self.points, 2)]

        max_len = 0
        for pair in sorted(pairs, key=operator.itemgetter(1), reverse=True):
            if blob.contains(make_rectangle(pair[0])):
                max_len = pair[1]
                break

        return max_len
