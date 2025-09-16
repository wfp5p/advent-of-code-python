from aoc_base import StrSplitSolution, answer

SHAPEVALUE = {'A': 1, 'B': 2, 'C': 3, 'X': 1, 'Y': 2, 'Z': 3}
VALTOSHAPE = {0: 'C', 1: 'A', 2: 'B', 3: 'C', 4: 'A'}


def playGame(row):
    sp = row.split()
    aval = SHAPEVALUE[sp[0]]
    bval = SHAPEVALUE[sp[1]]

    result = bval

    if bval == aval:
        result += 3

    if (aval == 3 and bval == 1) or (bval == aval + 1):
        result += 6

    return result


def fixGame(row):
    sp = row.split()
    aval = SHAPEVALUE[sp[0]]

    match sp[1]:
        case 'X':  # must lose
            bval = aval - 1
        case 'Y':  # must tie
            bval = aval
        case 'Z':  # must win
            bval = aval + 1

    return playGame(' '.join((sp[0], VALTOSHAPE[bval])))


class Solution(StrSplitSolution):
    _year = 2022
    _day = 2

    @answer((14069, 12411))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for row in self.input:
            part_1 += playGame(row)
            part_2 += fixGame(row)

        return (part_1, part_2)
