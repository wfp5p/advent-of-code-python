import itertools

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(slots=False)
class Oasis:
    alist: list[int] = attrs.field(factory=list)

    def part1(self):
        seqs = [self.alist]
        done = False
        while not done:
            nxt = [x[1] - x[0] for x in itertools.pairwise(seqs[-1])]
            seqs.append(nxt)
            done = all(x == 0 for x in nxt)

        seqs[-1].append(0)

        for p in itertools.pairwise(reversed(seqs)):
            p[1].append(p[0][-1] + p[1][-1])

        self.seqs = seqs
        return seqs[0][-1]


class Solution(StrSplitSolution):
    _year = 2023
    _day = 9

    def __aoc_post_init__(self):
        self.input_lists = [[int(x) for x in alist.split()] for alist in self.input]

    @answer((1980437560, 977))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for x in self.input_lists:
            o = Oasis(x)
            part_1 += o.part1()

            o_r = Oasis(list(reversed(x)))
            part_2 += o_r.part1()

        return (part_1, part_2)
