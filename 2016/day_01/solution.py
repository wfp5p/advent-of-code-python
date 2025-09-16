import attrs
from loguru import logger

from aoc_base import StrSplitSolution, answer


@attrs.define
class Position:
    facing: complex = 1j  # start facing North
    position: complex = 0j

    def turn(self, direction):
        if direction == 'L':
            self.facing *= 1j
        else:
            self.facing *= -1j

    def walk(self, paces):
        self.position += self.facing * complex(paces)

    def move(self, wat):
        wat = wat.strip()
        direction = wat[0]
        paces = int(wat[1:])

        self.turn(direction)
        self.walk(paces)

    def cart(self):
        """return cartesian tuple"""
        return (int(self.position.real), int(self.position.imag))

    def dist_to_origin(self):
        (x, y) = self.cart()
        return abs(x) + abs(y)


class Solution(StrSplitSolution):
    _year = 2016
    _day = 1
    separator = ','

    @answer((278, None))
    def solve(self) -> tuple[int, int]:
        currPos = Position()
        for x in self.input:
            currPos.move(x)
        logger.debug(f'{currPos.cart()=}')
        part_1 = currPos.dist_to_origin()

        return (part_1, None)
