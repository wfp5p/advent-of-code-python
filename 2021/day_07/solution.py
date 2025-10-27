from aoc_base import IntSplitSolution, answer


def fuel_to_depth(depths, target):
    fuel = 0
    for d in depths:
        fuel += abs(d - target)
    return fuel


class Solution(IntSplitSolution):
    _year = 2021
    _day = 7
    separator = ','

    @answer((353800, None))
    def solve(self) -> tuple[int, int]:
        part_1 = min(fuel_to_depth(self.input, depth) for depth in set(self.input))

        return (part_1, None)
