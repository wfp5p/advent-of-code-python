import itertools
from collections import defaultdict

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Point:
    x: int
    y: int


@attrs.define
class RowGrid:
    grid: tuple[tuple] = attrs.field(converter=tuple)
    antennas: defaultdict = attrs.field(factory=lambda: defaultdict(list))

    def __attrs_post_init__(self):
        for y, row in enumerate(self.grid):
            for x, char in enumerate(row):
                if char == '.':
                    continue
                self.antennas[char].append(Point(x, y))

    def inBounds(self, pt):
        if pt.x < 0 or pt.y < 0:
            return False

        try:
            _x = self.grid[pt.y][pt.x]
            return True
        except IndexError:
            return False

    def getLetter(self, pt):
        if not self.inBounds(pt):
            return None

        return self.grid[pt.y][pt.x]

    def antennaPoints1(self, pt1, pt2):
        """Points for part 1"""

        def offsetPoint(p1, p2):
            dx = (p2.x - p1.x) * 2
            dy = (p2.y - p1.y) * 2
            return Point(p1.x + dx, p1.y + dy)

        retval = []
        for p1, p2 in itertools.permutations([pt1, pt2]):
            pt = offsetPoint(p1, p2)
            if self.inBounds(pt):
                retval.append(pt)

        return set(retval)

    def antennaPoints2(self, pt1, pt2):
        """Points for part 2"""

        def offsetPoints(p1, p2):
            dx = p2.x - p1.x
            dy = p2.y - p1.y
            pt = p1
            while self.inBounds(pt):
                yield pt
                pt = Point(pt.x + dx, pt.y + dy)

        retval = [pt1, pt2]
        for p1, p2 in itertools.permutations([pt1, pt2]):
            retval.extend(list(offsetPoints(p1, p2)))

        return set(retval)


class Solution(StrSplitSolution):
    _year = 2024
    _day = 8

    @answer((256, 1005))
    def solve(self):
        rowgrid = RowGrid([tuple(line.rstrip()) for line in self.input])

        p1set = set()
        p2set = set()
        for val in rowgrid.antennas.values():
            for pt1, pt2 in itertools.combinations(val, 2):
                p1set |= rowgrid.antennaPoints1(pt1, pt2)
                p2set |= rowgrid.antennaPoints2(pt1, pt2)

        part1 = len(p1set)
        part2 = len(p2set)

        return (part1, part2)
