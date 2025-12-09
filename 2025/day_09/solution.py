from itertools import combinations

import attrs

from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Point:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)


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

    def part_2(self):
        pass
