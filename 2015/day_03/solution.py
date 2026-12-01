from collections import Counter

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

    @answer((2081, None))
    def solve(self):
        houses = Counter()
        current_point = Point(0, 0)
        houses[current_point] = 1

        for x in self.input:
            new_point = current_point.movePoint(x)
            houses[new_point] += 1
            current_point = new_point

        part1 = len(houses)
        return (part1, None)
