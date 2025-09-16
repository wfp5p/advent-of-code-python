from aoc_base import StrSplitSolution, answer


def val_to_shape(val):
    return 'ABC'[val % 3]


def shape_to_int(shape):
    shape_int = ord(shape)

    if shape in 'ABC':
        return shape_int - ord('A')

    if shape in 'XYZ':
        return shape_int - ord('X')

    raise ValueError


def playGame(row):
    sp = row.split()
    aval = shape_to_int(sp[0])
    bval = shape_to_int(sp[1])

    result = bval + 1  # +1 since shape_to_int() is 0 based

    if bval == aval:
        result += 3

    if (aval == 2 and bval == 0) or (bval == aval + 1):
        result += 6

    return result


def fixGame(row):
    sp = row.split()
    aval = shape_to_int(sp[0])

    match sp[1]:
        case 'X':  # must lose
            bval = aval - 1
        case 'Y':  # must tie
            bval = aval
        case 'Z':  # must win
            bval = aval + 1

    return playGame(' '.join((sp[0], val_to_shape(bval))))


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
