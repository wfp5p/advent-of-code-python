import operator
from functools import reduce

from aoc_base import StrSplitSolution, answer


def calc_row(row):
    match row[-1]:
        case '*':
            op = operator.mul
        case '+':
            op = operator.add
        case _:
            raise ValueError

    return reduce(op, [int(x) for x in row[:-1]])


class Solution(StrSplitSolution):
    _year = 2025
    _day = 6

    def __aoc_post_init__(self):
        alist = [x.split() for x in self.input]
        self.data = [list(x) for x in zip(*alist, strict=True)]

        # part 2
        data2 = []
        idx = len(self.input[0]) - 1  # assume all rows are equal length

        arow = []
        while idx >= 0:
            aval = ''
            for row in self.input:
                if row[idx] != ' ':
                    aval += row[idx]
            if aval:
                op = None
                if aval[-1] in '*+':
                    op = aval[-1]
                    aval = aval[:-1]
                arow.append(int(aval))

                if op:
                    arow.append(op)
                    data2.append(arow)
                    arow = []
            idx -= 1

        self.data2 = data2

    @answer((4805473544166, 8907730960817))
    def solve(self):
        part_1 = sum(calc_row(row) for row in self.data)
        part_2 = sum(calc_row(row) for row in self.data2)

        return (part_1, part_2)
