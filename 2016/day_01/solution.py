import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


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


@attrs.define(slots=False)
class PositionWithPoints(Position):
    def __attrs_post_init__(self):
        self.seenPoints = set()
        self.firstCross = None

    def walk(self, paces):
        for _ in range(paces):
            self.position += self.facing

            if self.firstCross is None:
                if self.position not in self.seenPoints:
                    self.seenPoints.add(self.position)
                else:
                    self.firstCross = self.position

    def fp_to_origin(self):
        fc = self.firstCross

        return abs(int(fc.real)) + abs(int(fc.imag))


class Solution(StrSplitSolution):
    _year = 2016
    _day = 1
    separator = ','

    @answer((278, 161))
    def solve(self) -> tuple[int, int]:
        currPos = Position()
        cX = PositionWithPoints()

        for x in self.input:
            currPos.move(x)
            cX.move(x)

        logger.debug(f'{currPos.cart()=}')
        part_1 = currPos.dist_to_origin()
        part_2 = cX.fp_to_origin()

        return (part_1, part_2)
