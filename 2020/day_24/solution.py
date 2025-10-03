import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Hextile:
    q: int
    r: int

    def move(self, ht):
        if not isinstance(ht, Hextile):
            raise TypeError('Can only add 2 Hextile')
        return Hextile(self.q + ht.q, self.r + ht.r)

    def adjacent(self):
        yield from [self.move(x) for x in DIRMAP.values()]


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

    def isWhite(self, ht):
        return not self.hexmap.get(ht)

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


def part2Flips(hexmap):
    black_set = hexmap.blackTileSet()
    white_set = set()
    flip_set = set()

    for ht in black_set:
        black_adj = 0
        for tile in ht.adjacent():
            if hexmap.isWhite(tile):
                white_set.add(tile)
            else:
                black_adj += 1
        if black_adj == 0 or black_adj > 2:
            flip_set.add(ht)

    for ht in white_set:
        black_adj = 0
        for tile in ht.adjacent():
            if not hexmap.isWhite(tile):
                black_adj += 1

        if black_adj == 2:
            flip_set.add(ht)

    for ht in flip_set:
        hexmap.flip(ht)

    return hexmap


class Solution(StrSplitSolution):
    _year = 2020
    _day = 24

    @answer((263, 3649))
    def solve(self):
        hexmap = HexMap()

        for line in self.input:
            currPos = Hextile(0, 0)
            for d in getDirection(line):
                currPos = currPos.move(DIRMAP[d])
            hexmap.flip(currPos)

        part_1 = sum(hexmap.values())

        for idx in range(100):
            hexmap = part2Flips(hexmap)
            if self.is_debugging:
                print(f'Day {idx + 1}: {sum(hexmap.values())}')

        return (part_1, sum(hexmap.values()))
