import attrs
from cattrs import structure

from aoc_base import StrSplitSolution, answer

VALID_SET_1 = {'byr', 'iyr', 'eyr', 'hgt', 'hcl', 'ecl', 'pid'}


@attrs.define(kw_only=True)
class Passport:
    byr: str = ''
    iyr: str = ''
    eyr: str = ''
    hgt: str = ''
    hcl: str = ''
    ecl: str = ''
    pid: str = ''
    cid: str = ''

    def is_valid(self):
        adict = attrs.asdict(self, filter=lambda _k, val: val)
        not_empty = set(adict.keys())
        return VALID_SET_1.issubset(not_empty)


class Solution(StrSplitSolution):
    _year = 2020
    _day = 4

    separator = '\n\n'

    @answer((228, None))
    def solve(self) -> tuple[int, int]:
        passports = []

        for line in self.input:
            line = line.replace('\n', ' ')  # noqa: PLW2901
            passports.append(
                structure(
                    {k: v for item in line.split() for k, v in (item.split(':'),)},
                    Passport,
                )
            )

        part_1 = sum(1 for p in passports if p.is_valid())

        return (part_1, None)
