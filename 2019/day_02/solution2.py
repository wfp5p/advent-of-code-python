from itertools import product

from aoc_base import IntSplitSolution, answer
from loguru import logger

from ..int_computer import Int_Computer


class Solution(IntSplitSolution):
    _year = 2019
    _day = 2
    separator = ','

    @answer((2842648, 9074))
    def solve(self):

        c = Int_Computer(list(self.input))
        c.poke(1, 12)
        c.poke(2, 2)

        c.run_program()

        part_1 = c.peek(0)

        for noun, verb in product(range(100), range(100)):
            c = Int_Computer(list(self.input))
            c.poke(1, noun)
            c.poke(2, verb)
            c.run_program()
            if c.peek(0) == 19690720:
                logger.info(f'part 2 success: {noun=} {verb=}')
                part_2 = 100 * noun + verb
                break

        return (part_1, part_2)
