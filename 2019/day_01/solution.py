from aoc_base import IntSplitSolution, answer


def fuelCalc(mass):
    return (mass // 3) - 2


class Solution(IntSplitSolution):
    _year = 2019
    _day = 1

    @answer((3305115, 4954799))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for mass in self.input:
            moduleFuel = fuelCalc(mass)
            part_1 += moduleFuel
            part_2 += moduleFuel

            extraFuel = fuelCalc(moduleFuel)
            while extraFuel > 0:
                part_2 += extraFuel
                extraFuel = fuelCalc(extraFuel)

        return (part_1, part_2)
