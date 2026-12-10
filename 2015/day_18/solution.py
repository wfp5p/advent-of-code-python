import copy
import itertools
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

    def adj8(self):
        """return all surrounding points of given point"""
        yield from [
            Point(self.x + p[0], self.y + p[1])
            for p in itertools.product((-1, 0, 1), (-1, 0, 1))
            if p != (0, 0)
        ]


@attrs.define
class ListGrid:
    max_x: int
    max_y: int
    default_value: str | int | None = attrs.field(kw_only=True, default=None, alias='default')
    grid: list = attrs.field(init=False)

    def __attrs_post_init__(self):
        if (Point.max_x, Point.max_y) == (0, 0):
            Point.max_x = self.max_x
            Point.max_y = self.max_y

        self.initGrid()

    def initGrid(self):
        self.grid = [[self.default_value for _ in range(self.max_x)] for _ in range(self.max_y)]

    def clone(self):
        """return a self at starting setup"""
        newlg = copy.deepcopy(self)
        newlg.initGrid()
        return newlg

    def __getitem__(self, p: Point):
        if not p.valid:
            return self.default_value
        return self.grid[p.y][p.x]

    def __setitem__(self, p: Point, val):
        if not p.valid:
            raise IndexError
        self.grid[p.y][p.x] = val

    def iterAllPoints(self):
        """return Point() for every point in grid"""
        for y in range(self.max_y):
            for x in range(self.max_x):
                yield Point(x, y)

    def stuck_lights(self):
        """used for part 2"""
        for p in (
            Point(0, 0),
            Point(0, self.max_y - 1),
            Point(self.max_x - 1, 0),
            Point(self.max_x - 1, self.max_y - 1),
        ):
            self[p] = 1

    def total_lights_on(self):
        return sum(map(sum, self.grid))

    def sumAround(self, pt):
        """return the sum of all points around pt"""
        return sum(self[p] for p in pt.adj8())

    def pprint(self):
        tt = str.maketrans('01', '.#')
        for y in reversed(range(self.max_y)):
            line = ''.join([str(self[Point(x, y)]) for x in range(self.max_x)])
            print(line.translate(tt))


def runStep(lg, part2=False):  # noqa: FBT002
    """run a step and return a new lg"""
    newlg = lg.clone()

    for p in newlg.iterAllPoints():
        pval = lg[p]
        adj_sum = lg.sumAround(p)

        if pval:  # currently on
            if str(adj_sum) not in '23':
                pval = 0
        elif adj_sum == 3:
            pval = 1

        newlg[p] = pval

    if part2:
        newlg.stuck_lights()

    return newlg


class Solution(StrSplitSolution):
    _year = 2015
    _day = 18

    @answer((814, 924))
    def solve(self):
        lg = ListGrid(len(self.input[0]), len(self.input), default=0)
        for y, line in enumerate(reversed(self.input)):
            for x, val in enumerate(line):
                if val == '#':
                    lg[Point(x, y)] = 1

        lg2 = copy.deepcopy(lg)  # init state copy for part 2

        steps = 100

        for _ in range(steps):
            lg = runStep(lg)

        part1 = lg.total_lights_on()

        lg = lg2
        lg.stuck_lights()

        for _ in range(steps):
            lg = runStep(lg, part2=True)

        part2 = lg.total_lights_on()

        return (part1, part2)
