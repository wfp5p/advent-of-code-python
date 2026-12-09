from collections import defaultdict

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class Day6:
    grid: defaultdict = attrs.field(factory=lambda: defaultdict(set))

    def addLine(self, line):
        x, y = line.split('-')
        ylist = y.split(',')
        self.grid[x].update(ylist)
        for y in ylist:
            self.grid[y].add(x)


def findMiddle(grid):
    """keep removing the outside edges until only one value is left"""
    if len(grid) == 1:
        return next(iter(grid.keys()))  # wow this looks ugly, but RUF015 says it's the new hotness

    edges = [k for k, v in grid.items() if len(v) <= 3]

    for edge in edges:
        for con in grid[edge]:
            grid[con].remove(edge)
        del grid[edge]

    return findMiddle(grid)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 6

    @answer(('1252', None))
    def solve(self):
        grid = Day6()

        for line in self.input:
            grid.addLine(line)

        part1 = findMiddle(grid.grid)

        return (part1, None)
