import itertools

from aoc_base import IntSplitSolution, answer


class Solution(IntSplitSolution):
    _year = 2015
    _day = 17

    def __aoc_post_init__(self):
        self.containers = sorted(x for x in self.input)

    @answer((1638, 17))
    def solve(self):
        part1 = 0
        r = 4  # from eyeballing the data, min of 4 is needed to add to 150

        while True:
            before = part1
            for p in itertools.combinations(self.containers, r):
                if sum(p) == 150:
                    part1 += 1

            if r == 4:
                part2 = part1

            r += 1
            if part1 == before:
                break

        return (part1, part2)
