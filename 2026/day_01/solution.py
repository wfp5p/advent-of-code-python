import math
from collections import Counter

from aoc_base import IntSplitSolution, answer


class Solution(IntSplitSolution):
    _year = 2026
    _day = 1

    @answer((43117448, None))
    def solve(self):
        counters = Counter(self.input)
        part1 = math.prod([x[0] for x in counters.most_common(3)])

        return (part1, None)
