from aoc_base import StrSplitSolution, answer

SHAPEVALUE = {'A': 1, 'B': 2, 'C': 3, 'X': 1, 'Y': 2, 'Z': 3}


def playGame(row):
    """convert row into numeric value of each play plus result"""

    sp = row.split()
    aval = SHAPEVALUE[sp[0]]
    bval = SHAPEVALUE[sp[1]]

    result = bval

    if bval == aval:
        result += 3

    if (aval == 3 and bval == 1) or (bval == aval + 1):
        result += 6

    return result


class Solution(StrSplitSolution):
    _year = 2022
    _day = 2

    @answer((14069, None))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for row in self.input:
            part_1 += playGame(row)

        return (part_1, part_2)
