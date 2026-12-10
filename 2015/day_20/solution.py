from functools import reduce
from math import isqrt

from aoc_base import IntSolution, answer


def int_factors(n):
    yield from set(
        reduce(list.__add__, ([i, n // i] for i in range(1, isqrt(n) + 1) if n % i == 0))
    )


def house_total(house):
    return sum(10 * elf for elf in int_factors(house))


class Solution(IntSolution):
    _year = 2015
    _day = 20

    @answer((786240, None))
    def solve(self):
        house = 1000
        while True:
            if house_total(house) >= self.input:
                break
            house += 1

        part1 = house

        return (part1, None)
