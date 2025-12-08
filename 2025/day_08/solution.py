import math
import operator
from functools import reduce
from itertools import combinations

import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


@attrs.frozen(order=True)
class Point3d:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)
    z: int = attrs.field(converter=int)

    def distance_to(self, other):
        if not isinstance(other, Point3d):
            raise TypeError('other must be Point3d')

        return math.dist(attrs.astuple(self), attrs.astuple(other))


def distance_between(a, b):
    if not isinstance(a, Point3d) or not isinstance(b, Point3d):
        raise TypeError

    return a.distance_to(b)


@attrs.frozen(order=True)
class Distance:
    points: frozenset = attrs.field(converter=frozenset, order=False)
    distance: float = attrs.field(order=True)


@attrs.define
class Circuits:
    circuits: list[set[Point3d]]

    @classmethod
    def from_points(cls, points):
        return cls([{x} for x in points])

    def find_point_index(self, p):
        """return index of item point p is in"""
        for idx, x in enumerate(self.circuits):
            if p in x:
                return idx
        return None

    def connect(self, pair):
        """connect pair"""
        p0, p1 = list(pair)

        if (p0_idx := self.find_point_index(p0)) is None:
            raise ValueError

        if (p1_idx := self.find_point_index(p1)) is None:
            raise ValueError

        if p0_idx == p1_idx:
            return

        self.circuits[p0_idx] |= self.circuits[p1_idx]
        self.circuits[p1_idx].clear()

    def top_sizes(self, x):
        sizes = sorted([len(c) for c in self.circuits], reverse=True)
        return sizes[:x]

    def all_connected(self):
        total = 0
        for c in self.circuits:
            if len(c) > 0:
                total += 1

            if total > 1:
                return False

        return True


class Solution(StrSplitSolution):
    _year = 2025
    _day = 8

    def __aoc_post_init__(self):
        self.points = [Point3d(*astr.split(',')) for astr in self.input]
        self.points.sort()

    @answer((96672, 22517595))
    def solve(self):
        circuits = Circuits.from_points(self.points)
        point_distances = sorted([
            Distance((x, y), distance_between(x, y))
            for x, y in combinations(self.points, 2)
        ])

        firstX = 1000
        if self.use_test_data:
            firstX = 10

        for idx, pd in enumerate(point_distances, start=1):
            circuits.connect(pd.points)
            if idx == firstX:
                part_1 = reduce(operator.mul, circuits.top_sizes(3))
            if circuits.all_connected():
                logger.info(f'all connected at {idx} connections')
                p = list(pd.points)
                part_2 = p[0].x * p[1].x
                break

        return (part_1, part_2)
