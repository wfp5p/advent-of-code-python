from functools import reduce
from math import isqrt

from aoc_base import IntSolution, answer


def int_factors(n):
    yield from set(
        reduce(list.__add__, ([i, n // i] for i in range(1, isqrt(n) + 1) if n % i == 0))
    )


def sleeping_elf(elf, house):
    return house > 50 * elf


def house_total(house, part2=False):  # noqa: FBT002
    if not part2:
        return sum(10 * elf for elf in int_factors(house))

    return sum(11 * elf for elf in int_factors(house) if not sleeping_elf(elf, house))


class Solution(IntSolution):
    _year = 2015
    _day = 20

    @answer((786240, 831600))
    def solve(self):
        house = 1000
        while True:
            if house_total(house) >= self.input:
                break
            house += 1

        part1 = house

        # blindly assume part 2 is greater than part 1
        while True:
            if house_total(house, part2=True) >= self.input:
                break
            house += 1

        part2 = house

        return (part1, part2)
