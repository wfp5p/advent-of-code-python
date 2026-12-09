import copy
import math
from collections import defaultdict
from typing import ClassVar

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Point:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)

    max_x: ClassVar[int] = 0
    max_y: ClassVar[int] = 0

    @property
    def valid(self):
        return 0 <= self.x < self.max_x and 0 <= self.y < self.max_y

    def adj4(self):
        """return all surrounding points of given point"""
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            p2 = Point(self.x + dx, self.y + dy)
            if p2.valid:
                yield p2


@attrs.define
class ListGrid:
    max_x: int
    max_y: int
    default_value: str | int | None = attrs.field(kw_only=True, default=None, alias='default')
    grid: list = attrs.field(init=False)

    def __attrs_post_init__(self):
        Point.max_x = self.max_x
        Point.max_y = self.max_y
        self.grid = [[self.default_value for _ in range(self.max_x)] for _ in range(self.max_y)]

    def __getitem__(self, p: Point):
        if not p.valid:
            raise IndexError
        return self.grid[p.y][p.x]

    def __setitem__(self, p: Point, val):
        if not p.valid:
            raise IndexError
        self.grid[p.y][p.x] = val

    def indexOf(self, val):
        for y, row in enumerate(self.grid):
            if val in row:
                return Point(row.index(val), y)
        return None

    def fillGrid(self, adj_list):
        corners = {k for k, v in adj_list.items() if len(v) == 2}
        edges = {k for k, v in adj_list.items() if len(v) <= 3}

        pval = corners.pop()
        corners.add(pval)

        def draw_xline(y):

            for x in range(self.max_x):
                cp = Point(x, y)
                clabel = self[cp]

                for next_label in adj_list[clabel]:
                    if next_label not in edges or self.indexOf(next_label):
                        continue
                    if clabel in corners:
                        if y == 0:
                            self[Point(x, y + 1)] = next_label
                        else:
                            self[Point(x, y - 1)] = next_label
                    else:
                        self[Point(x + 1, y)] = next_label

        def draw_sides():
            for y in range(self.max_y):
                for x in (0, self.max_y - 1):
                    cp = Point(x, y)
                    clabel = self[cp]
                    for next_label in adj_list[clabel]:
                        if next_label not in edges or self.indexOf(next_label):
                            continue
                        if clabel in corners:
                            if x == 0:
                                self[Point(x + 1, y)] = next_label
                            else:
                                self[Point(x - 1, y)] = next_label
                        else:
                            self[Point(x, y + 1)] = next_label

        self[Point(0, 0)] = pval
        self[Point(1, 0)] = adj_list[pval][0]

        draw_xline(0)
        draw_sides()
        draw_xline(self.max_y - 1)
        # now fill the rest
        for y in range(self.max_y):
            for x in range(1, self.max_x):
                cp = Point(x, y)
                clabel = self[cp]
                for next_label in adj_list[clabel]:
                    if self.indexOf(next_label):
                        continue
                    self[Point(x, y + 1)] = next_label

    def rotate(self):
        r = [list(row) for row in zip(*self.grid[::-1], strict=True)]
        self.grid = r

    def mirror(self):
        """mirror left to right"""
        m = [row[::-1] for row in self.grid]
        self.grid = m

    def flip(self):
        """flip top to bottom"""
        self.grid.reverse()

    def pprint(self):
        for y in reversed(range(self.max_y)):
            print(' '.join([str(self[Point(x, y)]) for x in range(self.max_x)]))


@attrs.define
class Day6:
    adj_list: defaultdict = attrs.field(factory=lambda: defaultdict(set))

    def processLine(self, line):
        """process line from input"""
        x, y = line.split('-')
        ylist = y.split(',')
        self.adj_list[x].update(ylist)
        for y in ylist:
            self.adj_list[y].add(x)


def buildLG(dset):
    # dist is dict(set) we want dict(tuple)
    adj_list = {k: tuple(v) for k, v in dset.items()}

    maxes = math.isqrt(len(adj_list))
    Point.max_x = maxes
    Point.max_y = maxes
    lg = ListGrid(maxes, maxes)
    lg.fillGrid(adj_list)

    return lg


def findMiddle(adj_list):
    """keep removing the outside edges until only one value is left"""
    if len(adj_list) == 1:
        # wow this looks ugly, but RUF015 says it's the new hotness
        return next(iter(adj_list.keys()))

    edges = [k for k, v in adj_list.items() if len(v) <= 3]

    for edge in edges:
        for con in adj_list[edge]:
            adj_list[con].remove(edge)
        del adj_list[edge]

    return findMiddle(adj_list)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 6

    @answer(('1252', None))
    def solve(self):
        day6 = Day6()

        for line in self.input:
            day6.processLine(line)

        part1 = findMiddle(copy.deepcopy(day6.adj_list))

        lg = buildLG(day6.adj_list)

        points = ((Point(47, 30), '1'), (Point(29, 59), '2'), (Point(56, 35), '3'))

        print(lg.max_x)
        print(lg.indexOf('3'))
        # print(lg[Point(4,13)])

        return (part1, None)
