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
    lights: dict[Point, bool] = attrs.field(init=False, factory=dict)

    def __attrs_post_init__(self):
        self.turnOff(Point(0, 0), Point(self.max_x, self.max_y))

    def turnOff(self, p1, p2):
        for p in rectanglePoints(p1, p2):
            self.lights[p] = False

    def turnOn(self, p1, p2):
        for p in rectanglePoints(p1, p2):
            self.lights[p] = True

    def toggle(self, p1, p2):
        for p in rectanglePoints(p1, p2):
            self.lights[p] = not self.lights[p]

    def totalOn(self):
        retval = 0
        for v in self.lights.values():
            if v:
                retval += 1
        return retval


class Solution(StrSplitSolution):
    _year = 2015
    _day = 6

    @answer((400410, None))
    def solve(self):
        grid = Grid()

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
                    case 'turn on':
                        grid.turnOn(p1, p2)
                    case 'turn off':
                        grid.turnOff(p1, p2)
            else:
                print(f'{line} no match')

        part1 = grid.totalOn()

        return (part1, None)
