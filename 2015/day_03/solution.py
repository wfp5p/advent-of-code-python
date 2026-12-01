from collections import Counter
from itertools import batched

import attrs
from aoc_base import TextSolution, answer


@attrs.frozen
class Point:
    x: int
    y: int

    def movePoint(self, direction):
        match direction:
            case '^':
                return Point(self.x, self.y + 1)
            case 'v':
                return Point(self.x, self.y - 1)
            case '<':
                return Point(self.x - 1, self.y)
            case '>':
                return Point(self.x + 1, self.y)


class Solution(TextSolution):
    _year = 2015
    _day = 3

    @answer((2081, 2341))
    def solve(self):

        current_point = Point(0, 0)
        houses = Counter([current_point])

        for x in self.input:
            current_point = current_point.movePoint(x)
            houses[current_point] += 1

        part1 = len(houses)

        santa_point = Point(0, 0)
        robo_point = Point(0, 0)
        houses = Counter([santa_point])

        for santa_direction, robo_direction in batched(self.input, 2, strict=True):
            santa_point = santa_point.movePoint(santa_direction)
            houses[santa_point] += 1

            robo_point = robo_point.movePoint(robo_direction)
            houses[robo_point] += 1

        part2 = len(houses)

        return (part1, part2)
