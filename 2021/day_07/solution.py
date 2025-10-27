from aoc_base import IntSplitSolution, answer


def part1_fuel(depth, target):
    return abs(depth - target)


def part2_fuel(depth, target):
    x = part1_fuel(depth, target)
    return x * (x + 1) // 2


def fuel_to_depth(depths, target, fuelFunc):
    fuel = 0
    for d in depths:
        fuel += fuelFunc(d, target)
    return fuel


class Solution(IntSplitSolution):
    _year = 2021
    _day = 7
    separator = ','

    @answer((353800, 98119739))
    def solve(self) -> tuple[int, int]:
        part_1 = min(
            fuel_to_depth(self.input, depth, part1_fuel) for depth in set(self.input)
        )

        # we got lucky using the existing depths in part 1, the test data fails doing that
        # for part 2 so we'll brute force all the depths
        self.input.sort()
        part_2 = min(
            fuel_to_depth(self.input, depth, part2_fuel)
            for depth in range(self.input[0], self.input[-1] + 1)
        )

        return (part_1, part_2)
