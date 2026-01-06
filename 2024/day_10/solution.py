import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Point:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)

    def adj4(self):
        """return all surrounding points of given point"""
        for v in (-1, 1):
            yield from [Point(self.x + v, self.y), Point(self.x, self.y + v)]


@attrs.define
class Visted:
    xmax: int
    ymax: int
    visited: list[list] = attrs.field(init=False)

    def __attrs_post_init__(self):
        self.visited = [[False] * self.xmax for _ in range(self.ymax)]

    def set_visit(self, pt):
        self.visited[pt.y][pt.x] = True

    def has_visited(self, pt):
        return self.visited[pt.y][pt.x]


@attrs.define
class RowGrid:
    grid: tuple[tuple]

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

    def iter_char(self, char):
        for y, row in enumerate(self.grid):
            for x, c in enumerate(row):
                if c == char:
                    yield Point(x, y)

    def make_visted(self):
        return Visted(len(self.grid[0]), len(self.grid))

    def pathsToChar(self, point, dest, seen):
        if seen is not None:
            if seen.has_visited(point):
                return 0
            seen.set_visit(point)

        currVal = self.getLetter(point)
        if currVal == dest:
            return 1

        total = 0
        for newP in point.adj4():
            if not self.inBounds(newP):
                continue
            nextVal = self.getLetter(newP)
            if int(nextVal) == int(currVal) + 1:
                total += self.pathsToChar(newP, dest, seen)

        return total


class Solution(StrSplitSolution):
    _year = 2024
    _day = 10

    @answer((548, 1252))
    def solve(self):
        rowgrid = RowGrid(tuple(tuple(line.rstrip()) for line in self.input))

        part1 = 0
        part2 = 0
        for p in rowgrid.iter_char('0'):
            part1 += rowgrid.pathsToChar(p, '9', rowgrid.make_visted())
            part2 += rowgrid.pathsToChar(p, '9', None)

        return (part1, part2)
