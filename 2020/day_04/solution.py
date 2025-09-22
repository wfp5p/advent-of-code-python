import re

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class _MinMaxValid:
    minV: int
    maxV: int

    def __call__(self, _inst, _attrib, value):
        x = int(value)
        if not (self.minV <= x <= self.maxV):
            raise ValueError


def int_within(minV, maxV):
    return _MinMaxValid(minV, maxV)


@attrs.define(kw_only=True)
class Passport:
    byr: str = attrs.field(validator=int_within(1920, 2002))
    iyr: str = attrs.field(validator=int_within(2010, 2020))
    eyr: str = attrs.field(validator=int_within(2020, 2030))

    hgt: str = attrs.field()

    @hgt.validator
    def _check_hgt(self, _attrib, value):
        m = re.match(r'^(\d+)(cm|in)$', value)
        if not m:
            raise ValueError

        x = int(m.group(1))
        if m.group(2) == 'in':
            if not (59 <= x <= 76):
                raise ValueError
        elif not (150 <= x <= 193):
            raise ValueError

    hcl: str = attrs.field()

    @hcl.validator
    def _check_hcl(self, _attrib, value):
        m = re.match(r'^#[0-9a-f]{6}$', value)
        if not m:
            raise ValueError

    ecl: str = attrs.field(
        validator=attrs.validators.in_([
            'amb',
            'blu',
            'brn',
            'gry',
            'grn',
            'hzl',
            'oth',
        ])
    )
    pid: str = attrs.field()

    @pid.validator
    def _check_pid(self, _attrib, value):
        m = re.match(r'^\d{9}$', value)
        if not m:
            raise ValueError

    @classmethod
    def from_colon_str(cls, s):
        adict = {k: v for item in s.split() for k, v in (item.split(':'),)}
        adict.pop('cid', None)
        return cls(**adict)


class Solution(StrSplitSolution):
    _year = 2020
    _day = 4

    separator = '\n\n'

    @answer((228, 175))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        for line in self.input:
            try:
                with attrs.validators.disabled():
                    pp = Passport.from_colon_str(line.replace('\n', ' '))
                part_1 += 1
            except TypeError:
                continue

            try:
                attrs.validate(pp)
                part_2 += 1
            except ValueError:
                continue

        return (part_1, part_2)
