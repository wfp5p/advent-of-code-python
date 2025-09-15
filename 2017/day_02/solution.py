from itertools import combinations

from aoc_base import StrSplitSolution, answer


def splitter(row):
    return [int(x) for x in row.split()]


class Solution(StrSplitSolution):
    _year = 2017
    _day = 2

    @answer(37923)
    def part_1(self) -> int:
        result = 0
        for row in self.input:
            srow = splitter(row)
            result += max(srow) - min(srow)
        return result

    @answer(263)
    def part_2(self) -> int:
        result = 0
        for row in self.input:
            srow = sorted(splitter(row), reverse=True)
            for x in combinations(srow, 2):
                div, mod = divmod(x[0], x[1])
                if mod == 0:
                    result += div
                    break
        return result
