import more_itertools
from aoc_base import StrSplitSolution, answer


def unique_chars(astr, num):
    for idx, substr in enumerate(more_itertools.windowed(astr, num)):
        if more_itertools.all_unique(substr):
            return idx + num
    return None


class Solution(StrSplitSolution):
    _year = 2022
    _day = 6

    @answer((1582, 3588))
    def solve(self) -> tuple[int, int]:
        if self.use_test_data:
            for line in self.input:
                print(f'{line} 4:{unique_chars(line, 4)} 14:{unique_chars(line, 14)}')

        part_1 = unique_chars(self.input[0], 4)
        part_2 = unique_chars(self.input[0], 14)

        return (part_1, part_2)
