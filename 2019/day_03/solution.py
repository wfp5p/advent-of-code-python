import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Point:
    x: int
    y: int

    def add_x(self, dist):
        return Point(self.x + dist, self.y)

    def add_y(self, dist):
        return Point(self.x, self.y + dist)

    @property
    def distance_from_zero(self):
        return abs(self.x) + abs(self.y)


@attrs.define
class Line:
    points: list[Point] = attrs.field(factory=list)

    @classmethod
    def from_row(cls, row):
        wire = [Point(0, 0)]

        for cmd in row.split(','):
            cmd[0]
            moves = int(cmd[1:])
            last_point = wire[-1]

            match cmd[0]:
                case 'R':
                    wire.extend(last_point.add_x(x) for x in range(1, moves + 1))
                case 'L':
                    wire.extend(last_point.add_x(-x) for x in range(1, moves + 1))
                case 'U':
                    wire.extend(last_point.add_y(x) for x in range(1, moves + 1))
                case 'D':
                    wire.extend(last_point.add_y(-x) for x in range(1, moves + 1))

        return cls(wire)

    def cross_points(self, other):
        if not isinstance(other, Line):
            raise ValueError

        retval = set(self.points) & set(other.points)
        retval.remove(Point(0, 0))
        return retval

    def index(self, point):
        return self.points.index(point)


class Solution(StrSplitSolution):
    _year = 2019
    _day = 3

    @answer((1225, 107036))
    def solve(self):
        wire1 = Line.from_row(self.input[0])
        wire2 = Line.from_row(self.input[1])

        part_1 = min(p.distance_from_zero for p in wire1.cross_points(wire2))
        part_2 = min(wire1.index(p) + wire2.index(p) for p in wire1.cross_points(wire2))

        return (part_1, part_2)
