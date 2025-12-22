import itertools

import attrs
from aoc_base import StrSplitSolution, answer


def StarPoints(pt, count):
    """return points in all directions"""
    return [pt.GetPoints(d, count) for d in DIRECTIONS]


def CrossPoints(pt):
    """return lists of cross locations"""

    upl = pt.MovePoint('UpL')
    lol = pt.MovePoint('LoL')

    return [
        upl.GetPoints('LoR', 3),
        lol.GetPoints('UpR', 3),
    ]


@attrs.define(frozen=True)
class Point:
    x: int
    y: int

    def MovePoint(self, direction):
        dpoint = DIRECTIONS[direction]
        return Point(self.x + dpoint.x, self.y + dpoint.y)

    def GetPoints(self, direction, count):
        cp = self
        retval = [cp]
        for _ in range(count - 1):
            newPoint = cp.MovePoint(direction)
            retval.append(newPoint)
            cp = newPoint
        return retval


DIRECTIONS = {
    'UP': Point(0, -1),
    'DOWN': Point(0, 1),
    'RIGHT': Point(1, 0),
    'LEFT': Point(-1, 0),
    'UpR': Point(1, -1),
    'LoR': Point(1, 1),
    'UpL': Point(-1, -1),
    'LoL': Point(-1, 1),
}


@attrs.define
class RowGrid:
    wordgrid: tuple[tuple] = attrs.field(converter=tuple)

    @property
    def totalRows(self):
        return len(self.wordgrid)

    @property
    def totalColumns(self):
        return len(self.wordgrid[0])

    def getLetter(self, pt):
        if pt.x < 0 or pt.y < 0:
            return '.'

        try:
            return self.wordgrid[pt.y][pt.x]
        except IndexError:
            return '.'

    def iterForLetter(self, letter):
        """iter returning all locations of letter"""
        for x, y in itertools.product(range(self.totalColumns), range(self.totalRows)):
            pt = Point(x, y)
            if self.getLetter(pt) == letter:
                yield pt

    def makeStr(self, points):
        return ''.join([self.getLetter(pt) for pt in points])


class Solution(StrSplitSolution):
    _year = 2024
    _day = 4

    @answer((2390, 1809))
    def solve(self):
        rowgrid = RowGrid([tuple(line.rstrip()) for line in self.input])

        part1 = 0
        for pt in rowgrid.iterForLetter('X'):
            for c in StarPoints(pt, 4):
                if rowgrid.makeStr(c) == 'XMAS':
                    part1 += 1

        part2 = 0
        for pt in rowgrid.iterForLetter('A'):
            c = CrossPoints(pt)
            str1 = rowgrid.makeStr(c[0])
            str2 = rowgrid.makeStr(c[1])

            if str1 in {'MAS', 'SAM'} and str2 in {'MAS', 'SAM'}:
                part2 += 1

        return (part1, part2)
