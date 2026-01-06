import itertools

import attrs
from aoc_base import StrSplitSolution, answer

DIRECTIONS = {
    'UP': (0, -1),
    'RIGHT': (1, 0),
    'DOWN': (0, 1),
    'LEFT': (-1, 0),
}


@attrs.define(frozen=True)
class Point:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)

    def adj4(self):
        """return all surrounding points of given point"""
        for dt in DIRECTIONS.values():
            yield Point(self.x + dt[0], self.y + dt[1])

    def move(self, direction):
        dt = DIRECTIONS[direction]
        return Point(self.x + dt[0], self.y + dt[1])


@attrs.define
class RowGrid:
    grid: dict

    @classmethod
    def from_tuple(cls, t):
        grid = {}
        for y, row in enumerate(t):
            for x, char in enumerate(row):
                grid[Point(x, y)] = char

        return cls(grid)

    def getLetter(self, pt):
        return self.grid.get(pt, None)

    def findLetter(self, letter):
        """find first occurance of letter"""
        for k, v in self.grid.items():
            if v == letter:
                return k
        return None


@attrs.define
class Guard:
    rowgrid: RowGrid
    path: set = attrs.field(factory=set)
    start_position: Point = attrs.field(init=False)
    position: Point = attrs.field(init=False)
    dir: itertools.cycle = attrs.field(init=False)
    facing: str = attrs.field(init=False)

    def __attrs_post_init__(self):
        self.start_position = self.rowgrid.findLetter('^')
        self.reset()

    def reset(self):
        self.position = self.start_position
        self.dir = itertools.cycle(DIRECTIONS)
        self.facing = next(self.dir)
        self.path = {self.start_position}

    def runPatrol(self):
        while True:
            nextPoint = self.position.move(self.facing)
            nextTile = self.rowgrid.getLetter(nextPoint)

            if nextTile is None:  # ran off the edge
                break

            if nextTile == '#':
                self.facing = next(self.dir)
                continue

            self.rowgrid.grid[nextPoint] = 'X'
            self.path.add(nextPoint)
            self.position = nextPoint


class Solution(StrSplitSolution):
    _year = 2024
    _day = 6

    @answer((4696, 1443))
    def solve(self):
        guard = Guard(RowGrid.from_tuple([tuple(line.rstrip()) for line in self.input]))
        guard.runPatrol()
        part1 = len(guard.path)

        return (part1, None)
