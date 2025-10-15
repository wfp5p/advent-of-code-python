import itertools
import re

import attrs

from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Point:
    x: int
    y: int

    def adjacent(self):
        """return all surrounding points of given point"""
        for x1, y1 in itertools.product(
            range(self.x - 1, self.x + 2), range(self.y - 1, self.y + 2)
        ):
            yield Point(x1, y1)


class SymbolPoints:
    """contains set of coordinates surrouding symbols"""

    def __init__(self, lines):
        self.points = set()
        for y, line in enumerate(lines):
            for m in re.finditer(r'[^.\d]', line):
                p = Point(m.start(), y)
                self.points |= set(p.adjacent())

    def inSet(self, point):
        return point in self.points


class Solution(StrSplitSolution):
    _year = 2023
    _day = 3

    @answer((519444, None))
    def solve(self) -> tuple[int, int]:
        symbols = SymbolPoints(self.input)

        part_1 = 0
        for y, line in enumerate(self.input):
            for m in re.finditer(r'\d+', line):
                for x in range(m.start(), m.end()):
                    if symbols.inSet(Point(x, y)):
                        part_1 += int(m[0])
                        break

        return (part_1, None)
