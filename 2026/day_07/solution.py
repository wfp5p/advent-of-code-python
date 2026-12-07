import re

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class Point:
    x: int = attrs.field(converter=int)
    y: int = attrs.field(converter=int)

    def addPoint(self, p):
        """return new Point p away"""
        if isinstance(p, tuple):
            p = Point(p[0], p[1])
        return Point(self.x + p.x, self.y + p.y)

    def midPoint(self, p):
        """return new Point halfway between self and p"""
        if isinstance(p, tuple):
            p = Point(p[0], p[1])
        return Point((self.x + p.x) // 2, (self.y + p.y) // 2)

    def negate(self):
        return Point(-self.x, -self.y)

    def asStr(self):
        return f'{self.x},{self.y}'


def resolvePoint(locations, loc):
    """find location of loc"""
    p = locations[loc]

    if isinstance(p, Point):
        return p

    if m := re.search(r'^between (\S+) and (\S+)', p):
        p1 = resolvePoint(locations, m[1])
        return p1.midPoint(resolvePoint(locations, m[2]))

    if m := re.search(r'^([+-]\d+),([+-]\d+) from (\S+)$', p):
        return resolvePoint(locations, m[3]).addPoint(Point(m[1], m[2]))

    raise UserWarning


class Solution(StrSplitSolution):
    _year = 2026
    _day = 7

    @answer('16535,17531')
    def part_1(self):
        linere = re.compile(r'^(?P<loc>\w+) is (?P<inst>.+)$')
        locations = {}

        for line in self.input:
            if m := linere.search(line):
                if m['inst'].startswith('at '):
                    locations[m['loc']] = Point(*m['inst'][3:].split(','))
                else:
                    locations[m['loc']] = m['inst']

        return resolvePoint(locations, 'SHOVEL').asStr()

    @answer(None)
    def part_2(self):
        pass
