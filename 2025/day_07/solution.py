from aoc_base import StrSplitSolution, answer


def find_all(line):
    for x, c in enumerate(line):
        if c in 'S|':
            yield x


class Solution(StrSplitSolution):
    _year = 2025
    _day = 7

    @answer(1658)
    def part_1(self):
        lines = [list(x) for x in self.input]
        idx = 1

        splits = 0
        while idx < len(lines):
            for x in find_all(lines[idx - 1]):
                match lines[idx][x]:
                    case '.':
                        lines[idx][x] = '|'
                    case '^':  # split
                        splits += 1
                        if x == 0:
                            raise ValueError
                        for z in (-1, 1):
                            lines[idx][x + z] = '|'
            idx += 1

        return splits

    def part_2(self):
        pass
