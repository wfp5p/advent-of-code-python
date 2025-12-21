from collections import Counter

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.frozen
class Row:
    a: int = attrs.field(converter=int)
    b: int = attrs.field(converter=int)


class Solution(StrSplitSolution):
    _year = 2024
    _day = 1

    def __aoc_post_init__(self):
        rows = []
        for line in self.input:
            nums = line.split()
            rows.append(Row(nums[0], nums[1]))
        self.rows = rows

    @answer((3246517, 29379307))
    def solve(self):
        alist = []
        blist = []
        bcount = Counter()
        for row in self.rows:
            alist.append(row.a)
            blist.append(row.b)
            bcount[row.b] += 1

        part1 = 0
        for a, b in zip(sorted(alist), sorted(blist), strict=False):
            part1 += abs(b - a)

        part2 = 0
        for x in alist:
            part2 += x * bcount[x]

        return (part1, part2)
