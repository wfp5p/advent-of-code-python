from collections import deque
from itertools import permutations

import attrs
from aoc_base import IntSplitSolution, answer


@attrs.define
class XMAS:
    bsize: int = attrs.field(default=25)
    D: deque[int] = attrs.field(init=False, factory=deque)

    def __attrs_post_init__(self):
        self.D = deque(maxlen=self.bsize)

    def valid(self, x):
        """return True if x is valid for next position"""
        if len(self.D) < self.bsize:
            return True

        return any(p[0] + p[1] == x for p in permutations(set(self.D), 2))

    def add_if_valid(self, x):
        if self.valid(x):
            self.D.append(x)
            return True
        return False


def find_run(alist, target):
    idx = 0

    while idx < len(alist):
        total = alist[idx]

        for idx2 in range(idx + 1, len(alist)):
            total += alist[idx2]

            if total == target:
                rng = alist[idx : idx2 + 1]
                rng.sort()
                return rng[0] + rng[-1]

            if total > target:
                break

        idx += 1
    return None


class Solution(IntSplitSolution):
    _year = 2020
    _day = 9

    @answer((90433990, 11691646))
    def solve(self) -> tuple[int, int]:
        part_1 = None

        if self.use_test_data:
            xm = XMAS(5)
        else:
            xm = XMAS(25)

        all_data = []
        for x in self.input:
            if part_1 is None and not xm.add_if_valid(x):
                part_1 = x
                continue
            all_data.append(x)

        part_2 = find_run(all_data, part_1)

        return (part_1, part_2)
