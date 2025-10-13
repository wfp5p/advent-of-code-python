import string

from aoc_base import StrSplitSolution, answer


def part1(line):
    mid = len(line) // 2
    aset = set(line[:mid])
    bset = set(line[mid:])

    c = list(aset & bset)
    return string.ascii_letters.index(c[0]) + 1


class Solution(StrSplitSolution):
    _year = 2022
    _day = 3

    @answer((7785, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        for line in self.input:
            part_1 += part1(line)

        return (part_1, None)
