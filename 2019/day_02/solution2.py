import operator
from itertools import product

import attrs
from loguru import logger

from aoc_base import IntSplitSolution, answer


@attrs.define
class Int_Computer:
    """Intcode computer"""

    memory: list[int] = attrs.field(factory=list)
    mptr: int = 0

    def read_next(self, *, count=1):
        """read and advance pointer"""
        retval = tuple(self.memory[self.mptr : self.mptr + count])
        self.mptr += count
        return retval

    def load(self, x):
        """return value at x"""
        return self.memory[x]

    def store(self, x, z):
        """set location x to z"""
        self.memory[x] = z

    def run_op(self):
        """run operation at current memory pointer return False code is 99"""
        opcode = self.read_next()[0]
        match opcode:
            case 99:
                return False
            case 1:
                self.simple_op(operator.add)
            case 2:
                self.simple_op(operator.mul)

        return True

    def simple_op(self, op):
        (xloc, yloc, zloc) = self.read_next(count=3)
        z = op(self.load(xloc), self.load(yloc))
        self.store(zloc, z)

    def run_program(self):
        while self.run_op():
            pass


class Solution(IntSplitSolution):
    _year = 2019
    _day = 2
    separator = ','

    @answer((2842648, 9074))
    def solve(self):

        c = Int_Computer(list(self.input))
        c.store(1, 12)
        c.store(2, 2)

        c.run_program()

        assert attrs.asdict(c) == SOL1

        part_1 = c.load(0)

        for noun, verb in product(range(100), range(100)):
            c = Int_Computer(list(self.input))
            c.store(1, noun)
            c.store(2, verb)
            c.run_program()
            if c.load(0) == 19690720:
                logger.info(f'part 2 success: {noun=} {verb=}')
                part_2 = 100 * noun + verb
                break

        return (part_1, part_2)


SOL1 = {
    'memory': [
        2842648,
        12,
        2,
        2,
        1,
        1,
        2,
        3,
        1,
        3,
        4,
        3,
        1,
        5,
        0,
        3,
        2,
        10,
        1,
        48,
        1,
        19,
        6,
        50,
        2,
        13,
        23,
        250,
        1,
        27,
        13,
        255,
        1,
        9,
        31,
        258,
        1,
        35,
        9,
        261,
        1,
        39,
        5,
        262,
        2,
        6,
        43,
        524,
        1,
        47,
        6,
        526,
        2,
        51,
        9,
        1578,
        2,
        55,
        13,
        7890,
        1,
        59,
        6,
        7892,
        1,
        10,
        63,
        7896,
        2,
        67,
        9,
        23688,
        2,
        6,
        71,
        47376,
        1,
        75,
        5,
        47377,
        2,
        79,
        10,
        189508,
        1,
        5,
        83,
        189509,
        2,
        9,
        87,
        568527,
        1,
        5,
        91,
        568528,
        2,
        13,
        95,
        2842640,
        1,
        99,
        10,
        2842644,
        1,
        103,
        2,
        2842646,
        1,
        107,
        6,
        0,
        99,
        2,
        14,
        0,
        0,
    ],
    'mptr': 113,
}
