import copy
import math
from collections import defaultdict

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True, order=True)
class Point:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)


@attrs.define
class DictGrid:
    """2d grid using dict storage"""

    default_value: str | int | None = attrs.field(default='.')
    grid: dict = attrs.field(factory=dict)

    def __getitem__(self, point):
        return self.grid.get(point, self.default_value)

    def __setitem__(self, point, x):
        if not isinstance(point, Point):
            raise TypeError(f'require Point class, got {point!r}')

        if x == self.default_value:
            self.grid.pop(point, None)
        else:
            self.grid[point] = x

    def __delitem__(self, point):
        self.grid.pop(point, None)

    def __contains__(self, point):
        return point in self.grid

    def valueInGrid(self, value):
        """return True if value is in the grid"""
        return value in self.grid.values()

    def findValue(self, value):
        """return first key with value == value"""
        return next((k for k, v in self.grid.items() if v == value), None)

    def __len__(self):
        return len(self.grid)

    def __iter__(self):
        """only walks points that exist, default points are ignored"""
        yield from self.grid

    def clear(self):
        self.grid.clear()

    def bounds(self):
        """Returns (min_x, max_x, min_y, max_y) of set cells"""
        if not self.grid:
            return None, None, None, None
        xs = [p.x for p in self.grid]
        ys = [p.y for p in self.grid]
        return min(xs), max(xs), min(ys), max(ys)

    def center(self):
        xc = (self.min_x + self.max_x) // 2
        yc = (self.min_y + self.max_y) // 2
        return Point(xc, yc)

    def mirror(self, *, inplace=True):
        ngrid = {}
        for p, val in self.grid.items():
            ngrid[Point(self.max_x - p.x, p.y)] = val

        if not inplace:
            return attrs.evolve(self, grid=ngrid)

        self.grid = ngrid
        return None

    def flip(self, *, inplace=True):
        ngrid = {}
        for p, val in self.grid.items():
            ngrid[Point(p.x, self.max_x - p.y)] = val

        if not inplace:
            return attrs.evolve(self, grid=ngrid)

        self.grid = ngrid
        return None

    def rotate(self):
        ngrid = {}
        cp = self.center()

        for p, val in self.grid.items():
            nx = cp.x + (p.y - cp.y)
            ny = cp.y - (p.x - cp.x)
            ngrid[Point(nx, ny)] = val

        self.grid = ngrid

    def shift(self, dx, dy):
        """shift points by dx,dy"""
        ngrid = {Point(p.x + dx, p.y + dy): v for p, v in self.grid.items()}
        self.grid = ngrid

    @property
    def min_x(self):
        return self.bounds()[0]

    @property
    def max_x(self):
        return self.bounds()[1]

    @property
    def min_y(self):
        return self.bounds()[2]

    @property
    def max_y(self):
        return self.bounds()[3]

    def get_points_in_row(self, y):
        row = []
        for x in range(self.min_x, self.max_x + 1):
            p = Point(x, y)
            if p in self:
                row.append(p)
        return row

    def fillGrid(self, adj_list):
        maxes = math.isqrt(len(adj_list))
        corners = {k for k, v in adj_list.items() if len(v) == 2}
        edges = {k for k, v in adj_list.items() if len(v) <= 3}

        def draw_xline(y):
            for x in range(maxes):
                cp = Point(x, y)
                clabel = self[cp]

                for next_label in adj_list[clabel]:
                    if next_label not in edges or self.valueInGrid(next_label):
                        continue
                    if clabel in corners:
                        if y == 0:
                            self[Point(x, y + 1)] = next_label
                        else:
                            self[Point(x, y - 1)] = next_label
                    else:
                        self[Point(x + 1, y)] = next_label

        def draw_sides():
            for y in range(maxes):
                for x in (0, maxes - 1):
                    cp = Point(x, y)
                    clabel = self[cp]
                    for next_label in adj_list[clabel]:
                        if next_label not in edges or self.valueInGrid(next_label):
                            continue
                        if clabel in corners:
                            if x == 0:
                                self[Point(x + 1, y)] = next_label
                            else:
                                self[Point(x - 1, y)] = next_label
                        else:
                            self[Point(x, y + 1)] = next_label

        pval = next(iter(corners))
        self[Point(0, 0)] = pval
        self[Point(1, 0)] = adj_list[pval][0]

        draw_xline(0)
        draw_sides()
        draw_xline(maxes - 1)
        # now fill the rest
        for y in range(maxes):
            for x in range(1, maxes):
                cp = Point(x, y)
                clabel = self[cp]
                for next_label in adj_list[clabel]:
                    if self.valueInGrid(next_label):
                        continue
                    self[Point(x, y + 1)] = next_label

    def prettyPrint(self):
        min_x, max_x, min_y, max_y = self.bounds()
        for y in reversed(range(min_y, max_y + 1)):
            print(''.join([self[Point(x, y)] for x in range(min_x, max_x + 1)]))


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


def buildDG(dset):
    adj_list = {k: tuple(v) for k, v in dset.items()}
    dg = DictGrid(default_value=None)
    dg.fillGrid(adj_list)

    return dg


def return_correct_orientation(dg, ref_lights):
    def is_correct_orientation(dg):
        """guided by https://notes.hamatti.org/technology/advent-of-code/2026/day-6"""

        lights = [(dg.findValue(light_id), light_id) for light_id in ref_lights]

        sorted_by_x = [val for _, val in sorted(lights, key=lambda x: x[0].x)]
        sorted_by_y = [val for _, val in sorted(lights, key=lambda x: x[0].y)]

        correct_x_order = [
            light_id for light_id, _ in sorted(ref_lights.items(), key=lambda item: item[1].x)
        ]
        correct_y_order = [
            light_id for light_id, _ in sorted(ref_lights.items(), key=lambda item: item[1].y)
        ]

        return sorted_by_x == correct_x_order and sorted_by_y == correct_y_order

    for _ in range(4):
        if is_correct_orientation(dg):
            return dg

        ndg = dg.mirror(inplace=False)
        if is_correct_orientation(ndg):
            return ndg

        ndg = dg.flip(inplace=False)
        if is_correct_orientation(ndg):
            return ndg

        dg.rotate()

    return None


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

    @answer(('1252', Point(42, 40)))
    def solve(self):
        day6 = Day6()

        for line in self.input:
            day6.processLine(line)

        part1 = findMiddle(copy.deepcopy(day6.adj_list))

        dg = buildDG(day6.adj_list)
        assert dg[dg.center()] == part1

        reference_lights = {'1': Point(47, 30), '2': Point(29, 59), '3': Point(56, 35)}

        if (ndg := return_correct_orientation(dg, reference_lights)) is None:
            raise ValueError

        dg = ndg

        curP1 = dg.findValue('1')
        newP1 = reference_lights['1']

        dx = abs(curP1.x - newP1.x)
        dy = abs(curP1.y - newP1.y)
        dg.shift(dx, dy)
        part2 = dg.findValue('2026')

        return (part1, part2)
