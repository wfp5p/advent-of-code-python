import re
from itertools import product

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.frozen
class Point:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)


def rectanglePoints(p1, p2):
    min_x = min(p1.x, p2.x)
    max_x = max(p1.x, p2.x) + 1
    min_y = min(p1.y, p2.y)
    max_y = max(p1.y, p2.y) + 1

    for p in product(range(min_x, max_x), range(min_y, max_y)):
        yield Point(p[0], p[1])


@attrs.define
class Grid:
    max_x: int = attrs.field(default=1000)
    max_y: int = attrs.field(default=1000)
    lights: list[list[bool]] = attrs.field(init=False)

    def __attrs_post_init__(self):
        self.lights = [[False for _ in range(self.max_x + 1)] for _ in range(self.max_y + 1)]

    def turnOff(self, p1, p2):
        for p in rectanglePoints(p1, p2):
            self.lights[p.y][p.x] = False

    def turnOn(self, p1, p2):
        for p in rectanglePoints(p1, p2):
            self.lights[p.y][p.x] = True

    def toggle(self, p1, p2):
        for p in rectanglePoints(p1, p2):
            self.lights[p.y][p.x] = not self.lights[p.y][p.x]

    def totalOn(self):
        return sum(sum(row) for row in self.lights)


@attrs.define
class Grid2:
    max_x: int = attrs.field(default=1000)
    max_y: int = attrs.field(default=1000)
    lights: list[list[int]] = attrs.field(init=False)

    def __attrs_post_init__(self):
        self.lights = [[0 for _ in range(self.max_x + 1)] for _ in range(self.max_y + 1)]

    def turnOff(self, p1, p2):
        for p in rectanglePoints(p1, p2):
            if self.lights[p.y][p.x] >= 1:
                self.lights[p.y][p.x] -= 1

    def turnOn(self, p1, p2):
        for p in rectanglePoints(p1, p2):
            self.lights[p.y][p.x] += 1

    def toggle(self, p1, p2):
        for p in rectanglePoints(p1, p2):
            self.lights[p.y][p.x] += 2

    def totalOn(self):
        return sum(sum(row) for row in self.lights)


class Solution(StrSplitSolution):
    _year = 2015
    _day = 6

    @answer((400410, 15343601))
    def solve(self):
        grid = Grid()
        grid2 = Grid2()

        pattern = re.compile(
            r'^(?P<cmd>turn on|turn off|toggle)\s+'
            r'(?P<x1>\d+),(?P<y1>\d+)\s+through\s+'
            r'(?P<x2>\d+),(?P<y2>\d+)'
        )

        for line in self.input:
            if m := pattern.search(line):
                p1 = Point(m['x1'], m['y1'])
                p2 = Point(m['x2'], m['y2'])

                match m['cmd']:
                    case 'toggle':
                        grid.toggle(p1, p2)
                        grid2.toggle(p1, p2)
                    case 'turn on':
                        grid.turnOn(p1, p2)
                        grid2.turnOn(p1, p2)
                    case 'turn off':
                        grid.turnOff(p1, p2)
                        grid2.turnOff(p1, p2)
            else:
                print(f'{line} no match')

        part1 = grid.totalOn()
        part2 = grid2.totalOn()

        return (part1, part2)
