from itertools import product

import attrs

from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Point:
    x: int
    y: int

    def adjacent(self):
        """return all surrounding points of given point"""
        for x1, y1 in product((-1, 0, 1), (-1, 0, 1)):
            if x1 == 0 and y1 == 0:
                continue
            yield Point(self.x + x1, self.y + y1)


class SymbolPoints:
    """contains set of coordinates surrouding symbols"""

    def __init__(self, lines):
        self.symbols = {}  # dict of symbol locations

        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                if c != '@':
                    continue

                p = Point(x, y)
                self.symbols[p] = '@'

    def adj_rolls(self, point):
        total = 0
        for adj in point.adjacent():
            if self.symbols.get(adj):
                total += 1
        return total


class Solution(StrSplitSolution):
    _year = 2025
    _day = 4

    @answer(1424)
    def part_1(self):
        symbols = SymbolPoints(self.input)

        part_1 = 0
        for p in symbols.symbols:
            if symbols.adj_rolls(p) < 4:
                part_1 += 1

        return part_1

    @answer(None)
    def part_2(self):
        pass
