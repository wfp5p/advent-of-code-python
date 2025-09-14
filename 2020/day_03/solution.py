import itertools

from aoc_base import StrSplitSolution, answer


def getChar(data, position):
    count = 0
    repeater = itertools.cycle(data)

    while count <= position:
        char = next(repeater)
        count += 1
    return char


def countTrees(data, rt, down):
    x_pos = 0
    trees = 0
    for row in data[0::down]:
        if getChar(row, x_pos) == '#':
            trees += 1
        x_pos += rt
    return trees


class Solution(StrSplitSolution):
    _year = 2020
    _day = 3

    @answer((257, 1744787392))
    def solve(self) -> tuple[int, int]:
        part_1 = countTrees(self.input, 3, 1)

        part_2 = part_1
        for x in ((1, 1), (5, 1), (7, 1), (1, 2)):
            part_2 *= countTrees(self.input, x[0], x[1])

        return (part_1, part_2)
