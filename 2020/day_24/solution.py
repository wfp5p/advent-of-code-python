import attrs
from loguru import logger

from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Hextile:
    q: int
    r: int

    def move(self, ht):
        if not isinstance(ht, Hextile):
            raise TypeError('Can only add 2 Hextile')
        return Hextile(self.q + ht.q, self.r + ht.r)


DIRMAP = {
    'e': Hextile(1, 0),
    'ne': Hextile(+1, -1),
    'nw': Hextile(0, -1),
    'w': Hextile(-1, 0),
    'sw': Hextile(-1, +1),
    'se': Hextile(0, +1),
}


class HexMap:
    """False == tile is white, True == tile is black"""

    def __init__(self):
        self.hexmap = {Hextile(0, 0): False}

    def flip(self, ht):
        """a tile not seen before is considered white"""
        if not isinstance(ht, Hextile):
            raise TypeError('param must be a Hextile')

        self.hexmap[ht] = not self.hexmap.get(ht)

    def values(self):
        yield from self.hexmap.values()

    def blackTileSet(self):
        """return set of blackTiles"""
        retval = set()
        for k, v in self.hexmap.items():
            if v:
                retval.add(k)
        return retval


def getDirection(line):
    idx = 0

    while idx < len(line):
        if line[idx] in 'ns':
            yield line[idx : idx + 2]
            idx += 2
            continue
        yield line[idx]
        idx += 1


class Solution(StrSplitSolution):
    _year = 2020
    _day = 24

    @answer((263, None))
    def solve(self):
        hexmap = HexMap()

        for line in self.input:
            currPos = Hextile(0, 0)
            for d in getDirection(line):
                currPos = currPos.move(DIRMAP[d])

            logger.debug(f'flipping {currPos}')

            hexmap.flip(currPos)

        part_1 = sum(hexmap.values())

        black_set = hexmap.blackTileSet()
        print(black_set)

        return (part_1, None)
