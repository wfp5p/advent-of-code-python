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

    @answer((607, 0))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for row in self.splitter():
            if row.isValid():
                part_1 += 1

        return (part_1, part_2)
