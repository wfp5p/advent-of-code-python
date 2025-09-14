from aoc_base import IntSplitSolution, answer


def fuelCalc(mass):
    return (mass // 3) - 2


class Solution(IntSplitSolution):
    _year = 2019
    _day = 1

    @answer((3305115, 0))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for mass in self.input:
            moduleFuel = fuelCalc(mass)
            part_1 += moduleFuel

        return (part_1, part_2)
