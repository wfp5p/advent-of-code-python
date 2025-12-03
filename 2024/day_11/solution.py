from collections import Counter

from aoc_base import IntSplitSolution, answer


def blink(value):
    if value == 0:
        return [1]

    astr = str(value)
    div, mod = divmod(len(astr), 2)

    if mod == 0:
        return [int(astr[:div]), int(astr[div:])]

    return [value * 2024]


class Solution(IntSplitSolution):
    _year = 2024
    _day = 11
    separator = ' '

    @answer(194557)
    def part_1(self):

        stones = list(self.input)

        for _ in range(25):
            new_stones = []
            for v in stones:
                new_stones.extend(blink(v))
            stones = new_stones

        return len(stones)

    @answer(231532558973909)
    def part_2(self):

        stones = Counter(self.input)

        for _ in range(75):
            new_stones = Counter()
            for value in stones:
                for x in blink(value):
                    new_stones[x] += stones[value]
            stones = new_stones

        return stones.total()
