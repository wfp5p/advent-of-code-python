import re

import attrs
import sympy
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


@attrs.define
class LocationSymbols:
    locations = attrs.field(init=False, factory=dict)

    def getSymbol(self, s):
        if s not in self.locations:
            self.locations[s] = sympy.symbols(s)
        return self.locations[s]


linere = re.compile(r'^(?P<loc>\w+) is (?P<inst>.+)$')


class Solution(StrSplitSolution):
    _year = 2026
    _day = 7

    @answer('16535,17531')
    def part_1(self):

        locations = {}

        for line in self.input:
            if m := linere.search(line):
                if m['inst'].startswith('at '):
                    locations[m['loc']] = Point(*m['inst'][3:].split(','))
                else:
                    locations[m['loc']] = m['inst']

        return resolvePoint(locations, 'SHOVEL').asStr()

    @answer('13630,11827')
    def part_2(self):
        """fine we'll cheat by using sympy"""
        locations = LocationSymbols()
        Xvals = []
        Yvals = []

        for line in self.input:
            if m := linere.search(line):
                loc = locations.getSymbol(m['loc'])
                if m['inst'].startswith('at '):
                    p = Point(*m['inst'][3:].split(','))
                    Xvals.append(sympy.Eq(loc, p.x))
                    Yvals.append(sympy.Eq(loc, p.y))
                    continue

                if m2 := re.search(r'^between (\S+) and (\S+)', m['inst']):
                    s1 = locations.getSymbol(m2[1])
                    s2 = locations.getSymbol(m2[2])
                    Xvals.append(sympy.Eq(2 * loc, s1 + s2))
                    Yvals.append(sympy.Eq(2 * loc, s1 + s2))
                    continue

                if m2 := re.search(r'^([+-]\d+),([+-]\d+) from (\S+)$', m['inst']):
                    p = Point(m2[1], m2[2])
                    s1 = locations.getSymbol(m2[3])
                    Xvals.append(sympy.Eq(loc, s1 + p.x))
                    Yvals.append(sympy.Eq(loc, s1 + p.y))
                    continue

        allLocs = list(locations.locations.keys())
        allSymbols = list(locations.locations.values())

        if self.use_test_data:
            print('part_2 using test data, solving for SHOVEL')
            idx = allLocs.index('SHOVEL')
        else:
            idx = allLocs.index('X')

        A, b = sympy.linear_eq_to_matrix(Xvals, allSymbols)
        sol = list(sympy.linsolve((A, b), allSymbols))[0]  # noqa: RUF015 this is more readable
        x = sol[idx]

        A, b = sympy.linear_eq_to_matrix(Yvals, allSymbols)
        sol = list(sympy.linsolve((A, b), allSymbols))[0]  # noqa: RUF015 this is more readable
        y = sol[idx]

        return f'{x},{y}'
