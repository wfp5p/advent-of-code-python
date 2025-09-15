from aoc_base import StrSplitSolution, answer


def splitter(row):
    return [int(x) for x in row.split()]


class Solution(StrSplitSolution):
    _year = 2017
    _day = 2

    # @answer(1234)
    # def part_1(self) -> int:
    #     pass

    # @answer(1234)
    # def part_2(self) -> int:
    #     pass

    @answer((37923, 0))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0
        for row in self.input:
            srow = splitter(row)

            part_1 += max(srow) - min(srow)

        return (part_1, part_2)
