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
        self.symbols = {}  # dict of symbol locations
        self.points = set()  # set of points that are adjacent to symbols

        for y, line in enumerate(lines):
            for m in re.finditer(r'[^.\d]', line):
                p = Point(m.start(), y)
                self.symbols[p] = m[0]
                self.points |= set(p.adjacent())

    def inSet(self, point):
        return point in self.points


class Solution(StrSplitSolution):
    _year = 2023
    _day = 3

    @answer((519444, 74528807))
    def solve(self) -> tuple[int, int]:
        symbols = SymbolPoints(self.input)
        splatTotals = {k: [] for k, v in symbols.symbols.items() if v == '*'}

        part_1 = 0
        for y, line in enumerate(self.input):
            for m in re.finditer(r'\d+', line):
                mval = int(m[0])

                # part 1
                for x in range(m.start(), m.end()):
                    if symbols.inSet(Point(x, y)):
                        part_1 += mval
                        break

                # part 2
                # use custom adjacent because a number may take up more than 1 point
                for x1, y1 in itertools.product(
                    range(m.start() - 1, m.end() + 1), range(y - 1, y + 2)
                ):
                    p = Point(x1, y1)
                    if p in splatTotals:
                        splatTotals[p].append(mval)

        part_2 = sum(x[0] * x[1] for x in splatTotals.values() if len(x) == 2)

        return (part_1, part_2)
