from functools import cache, cached_property
from itertools import combinations, pairwise

import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger
from more_itertools import minmax


@attrs.define(frozen=True)
class Point:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)


@attrs.define(frozen=True, order=True)
class Rectangle:
    point_pair: tuple = attrs.field(order=False)
    size: int

    @cached_property
    def upper_left(self):
        p1, p2 = self.point_pair
        x = min(p1.x, p2.x)
        y = min(p1.y, p2.y)
        return Point(x, y)

    @cached_property
    def lower_right(self):
        p1, p2 = self.point_pair
        x = max(p1.x, p2.x)
        y = max(p1.y, p2.y)
        return Point(x, y)

    def cross_y(self, bad_ys):
        return (self.upper_left.y < bad_ys[0] < self.lower_right.y) or (
            self.upper_left.y < bad_ys[1] < self.lower_right.y
        )


@cache
def points_in_line(p0, p1):
    def minmax(p0, p1):
        return range(min(p0, p1), max(p0, p1) + 1)

    if p0.x == p1.x:
        yield from [Point(p0.x, y) for y in minmax(p0.y, p1.y)]
    else:
        yield from [Point(x, p0.y) for x in minmax(p0.x, p1.x)]


@cache
def bad_line(p1, p2, pointset):
    return any(p in pointset for p in points_in_line(p1, p2))


@attrs.define
class Polygon:
    border_points: frozenset[Point] = attrs.field(factory=frozenset)

    @classmethod
    def from_points(cls, points):
        points = list(points)
        points.append(points[0])  # make it a closed loop

        tiles = set()
        for p0, p1 in pairwise(points):
            tiles |= set(points_in_line(p0, p1))

        return cls(frozenset(tiles))

    def good_rectangle(self, rectangle):
        ul = rectangle.upper_left
        lr = rectangle.lower_right

        for p in [
            (Point(ul.x + 1, ul.y + 1), Point(ul.x + 1, lr.y - 1)),
            (Point(lr.x - 1, ul.y + 1), Point(lr.x - 1, lr.y - 1)),
            (Point(ul.x + 1, ul.y + 1), Point(lr.x - 1, ul.y + 1)),
            (Point(ul.x + 1, lr.y - 1), Point(lr.x - 1, lr.y - 1)),
        ]:
            if bad_line(p[0], p[1], self.border_points):
                return False

        return True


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
        tiles = Polygon.from_points(self.points)

        pairs = [
            Rectangle(pair, rectangle_area(pair))
            for pair in combinations(self.points, 2)
        ]
        pairs.sort(reverse=True)

        # find 2 longest horizontal lines
        hlines = []
        for p0, p1 in pairwise(self.points):
            if p0.y != p1.y:
                continue
            mm = minmax([p0.x, p1.x])
            hlines.append(((mm[1] - mm[0]), p0.y))

        hlines.sort(reverse=True)
        bad_ys = (hlines[0][1], hlines[1][1])
        logger.debug(f'{bad_ys=}')

        # kludge to speed things up
        # looking at the polygon it's basically a circle with notch, so odds are any rectagle
        # that crosses these y's can (probably) be skipped
        pairs = [p for p in pairs if not p.cross_y(bad_ys)]
        logger.debug(f'{len(pairs)} to test')

        max_size = 0
        for idx, pair in enumerate(pairs):
            if idx % 100 == 0:
                logger.info(f'{idx} {pair=}')

            if tiles.good_rectangle(pair):
                logger.debug(f'good: {pair.size}')
                max_size = pair.size
                break

        return max_size
