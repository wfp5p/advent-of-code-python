import operator
from itertools import product

import attrs
from aoc_base import IntSplitSolution, answer
from loguru import logger


@attrs.define
class Memory:
    memory: list[int] = attrs.field(factory=list)
    ptr: int = 0

    def read_next(self, *, count=1):
        """read and advance pointer"""
        retval = tuple(self.memory[self.ptr : self.ptr + count])
        self.ptr += count
        return retval

    def load(self, x):
        """return value at x"""
        return self.memory[x]

    def store(self, x, z):
        """set location x to z"""
        self.memory[x] = z


@attrs.define
class Int_Computer:
    """Intcode computer"""

    memory: Memory

    def run_op(self):
        """run operation at current memory pointer return False code is 99"""
        opcode = self.memory.read_next()[0]
        match opcode:
            case 99:
                return False
            case 1:
                self.simple_op(operator.add)
            case 2:
                self.simple_op(operator.mul)

        return True

    def simple_op(self, op):
        (xloc, yloc, zloc) = self.memory.read_next(count=3)
        z = op(self.memory.load(xloc), self.memory.load(yloc))
        self.memory.store(zloc, z)

    def run_program(self):
        while self.run_op():
            pass


class Solution(IntSplitSolution):
    _year = 2019
    _day = 2
    separator = ','

    @answer((2842648, 9074))
    def solve(self):

        c = Int_Computer(Memory(list(self.input)))
        c.memory.store(1, 12)
        c.memory.store(2, 2)

        c.run_program()

        part_1 = c.memory.load(0)

        for noun, verb in product(range(100), range(100)):
            c = Int_Computer(Memory(list(self.input)))
            c.memory.store(1, noun)
            c.memory.store(2, verb)
            c.run_program()
            if c.memory.load(0) == 19690720:
                logger.info(f'part 2 success: {noun=} {verb=}')
                part_2 = 100 * noun + verb
                break

        return (part_1, part_2)
