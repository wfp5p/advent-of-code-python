import math
import operator
from functools import reduce
from itertools import combinations

import attrs
from loguru import logger

from aoc_base import StrSplitSolution, answer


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
            logger.info(f'{pair} are already connected')
            return

        self.circuits[p0_idx] |= self.circuits[p1_idx]
        self.circuits[p1_idx].clear()

    def top_sizes(self, x):
        sizes = sorted([len(c) for c in self.circuits], reverse=True)
        return sizes[:x]


class Solution(StrSplitSolution):
    _year = 2025
    _day = 8

    def __aoc_post_init__(self):
        self.points = [Point3d(*astr.split(',')) for astr in self.input]
        self.points.sort()

    @answer((96672, None))
    def solve(self):
        circuits = Circuits.from_points(self.points)
        point_distances = sorted([
            Distance((x, y), distance_between(x, y))
            for x, y in combinations(self.points, 2)
        ])

        firstX = 1000
        if self.use_test_data:
            firstX = 10

        for pd in point_distances[:firstX]:
            circuits.connect(pd.points)

        part_1 = reduce(operator.mul, circuits.top_sizes(3))

        return (part_1, None)
