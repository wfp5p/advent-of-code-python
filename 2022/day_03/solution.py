import itertools
import string

from aoc_base import StrSplitSolution, answer


def chr_score(c):
    return string.ascii_letters.index(c) + 1


def part1(line):
    mid = len(line) // 2
    aset = set(line[:mid])
    bset = set(line[mid:])

    c = list(aset & bset)
    return chr_score(c[0])


def part2(alist):
    cset = set(alist[0])
    for item in alist[1:]:
        cset &= set(item)

    c = list(cset)
    return chr_score(c[0])


class Solution(StrSplitSolution):
    _year = 2022
    _day = 3

    @answer((7785, 2633))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        for line in self.input:
            part_1 += part1(line)

        part_2 = 0
        for b in itertools.batched(self.input, 3):
            part_2 += part2(b)

        return (part_1, part_2)
