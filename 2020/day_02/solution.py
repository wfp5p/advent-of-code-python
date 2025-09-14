import re

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class Password:
    min: int
    max: int
    char: str
    password: str

    def isValid(self):
        return self.min <= self.password.count(self.char) <= self.max

    def isValid2(self):
        pos1 = self.password[self.min - 1]
        pos2 = self.password[self.max - 1]

        if pos1 == pos2:
            return False

        return pos1 == self.char or pos2 == self.char  # noqa: PLR1714


class Solution(StrSplitSolution):
    _year = 2020
    _day = 2

    def splitter(self):
        parser = re.compile(
            r'^(?P<min>\d+)-(?P<max>\d+)\s(?P<char>\S):\s(?P<password>\S+)$'
        )
        for item in self.input:
            m = re.search(parser, item)
            if not m:
                raise ValueError
            yield Password(
                int(m.group('min')),
                int(m.group('max')),
                m.group('char'),
                m.group('password'),
            )

    @answer((607, 321))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for row in self.splitter():
            if row.isValid():
                part_1 += 1

            if row.isValid2():
                part_2 += 1

        return (part_1, part_2)
