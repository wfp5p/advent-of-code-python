from aoc_base import StrSplitSolution, answer


def fast_max(astr, *, size):
    def best_remain(astr, remain):
        max_v = astr[0]
        max_idx = 0

        for idx, x in enumerate(astr[: len(astr) - remain]):
            if x > max_v:
                max_v = x
                max_idx = idx

        return max_v, max_idx

    retval = ''
    remain = size - 1
    idx = 0

    while True:
        v, offset = best_remain(astr[idx:], remain)
        retval += v
        idx += offset + 1
        remain -= 1
        if remain < 0:
            break
    return int(retval)


class Solution(StrSplitSolution):
    _year = 2025
    _day = 3

    @answer((17316, 171741365473332))
    def solve(self):
        part_1 = 0
        part_2 = 0
        for row in self.input:
            part_1 += fast_max(row, size=2)
            part_2 += fast_max(row, size=12)

        return (part_1, part_2)
