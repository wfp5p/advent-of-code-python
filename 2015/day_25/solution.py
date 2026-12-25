import re

from aoc_base import TextSolution, answer


def calc_code(x, y):
    diag = x + y - 1
    idx = (diag - 1) * diag // 2 + x

    return (20151125 * pow(252533, idx - 1, 33554393)) % 33554393


class Solution(TextSolution):
    _year = 2015
    _day = 25

    @answer(8997277)
    def part_1(self):
        m = re.search(r'row\s+(\d+),\s+column\s+(\d+)\.', self.input)
        y, x = int(m[1]), int(m[2])

        return calc_code(x, y)

    @answer(None)
    def part_2(self):
        pass
