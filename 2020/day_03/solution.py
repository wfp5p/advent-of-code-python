import itertools

from aoc_base import StrSplitSolution, answer


def getChar(data, position):
    count = 0
    repeater = itertools.cycle(data)

    while count <= position:
        char = next(repeater)
        count += 1
    return char


class Solution(StrSplitSolution):
    _year = 2020
    _day = 3

    @answer((257, 0))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        x_pos = 3
        for row in self.input[1:]:
            if getChar(row, x_pos) == '#':
                part_1 += 1
            x_pos += 3

        return (part_1, part_2)
