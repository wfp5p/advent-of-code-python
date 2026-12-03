import itertools

import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


@attrs.define(frozen=True)
class Point:
    """point in a grid, x and y must be >= 0"""

    x: int = attrs.field(
        converter=int, validator=[attrs.validators.instance_of(int), attrs.validators.ge(0)]
    )
    y: int = attrs.field(
        converter=int, validator=[attrs.validators.instance_of(int), attrs.validators.ge(0)]
    )


def squarePoints(p1, p2):
    """given 2 points on a row, return remaining 2 points to make a square"""
    dist = abs(p1.x - p2.x)
    return Point(p1.x, p1.y + dist), Point(p2.x, p2.y + dist)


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

    def __len__(self) -> int:
        return len(self.grid)

    def __iter__(self):
        """only walks points that exist, default points are ignored"""
        yield from self.grid.items()

    def clear(self) -> None:
        self.grid.clear()

    def bounds(self):
        """Returns (min_x, max_x, min_y, max_y) of set cells"""
        if not self.grid:
            return None, None, None, None
        xs = [p.x for p in self.grid]
        ys = [p.y for p in self.grid]
        return min(xs), max(xs), min(ys), max(ys)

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

    def PrettyPrint(self):
        min_x, max_x, min_y, max_y = self.bounds()
        for y in reversed(range(min_y, max_y + 1)):
            print(''.join([self[Point(x, y)] for x in range(min_x, max_x + 1)]))


class Solution(StrSplitSolution):
    _year = 2026
    _day = 3

    @answer((390, None))
    def solve(self):
        grid = DictGrid()

        for y, line in enumerate(reversed(self.input)):
            for x, c in enumerate(line):
                grid[Point(x, y)] = c

        part1 = 0
        for row in reversed(range(grid.min_y, grid.max_y + 1)):
            for p1, p2 in itertools.combinations(grid.get_points_in_row(row), 2):
                p3, p4 = squarePoints(p1, p2)
                if p3 in grid and p4 in grid:
                    logger.debug(f'{p1} {p2} {p3} {p4}')
                    part1 += 1

        logger.info(f'part1: {part1}')

        return (part1, None)
