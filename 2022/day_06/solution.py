from collections import Counter, deque

from aoc_base import StrSplitSolution, answer


def four_no_match(astr):
    d = deque(maxlen=4)
    for idx, c in enumerate(astr, start=1):
        d.append(c)
        if len(d) != 4:
            continue
        if len(Counter(d)) == 4:
            return idx
    return None


class Solution(StrSplitSolution):
    _year = 2022
    _day = 6

    @answer((1582, None))
    def solve(self) -> tuple[int, int]:
        if self.use_test_data:
            for line in self.input:
                print(f'{line} {four_no_match(line)}')

        part_1 = four_no_match(self.input[0])

        return (part_1, None)
