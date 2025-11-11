import re
from functools import cache

import attrs

from aoc_base import TextSolution, answer
from ...utils.wfp import get_md5_digest


@cache
def cached_md5(astr):
    return get_md5_digest(astr)


@cache
def find_identical_char(astr, mc, *, count=3):
    x = count - 1
    if m := re.search(rf'({mc})\1{ {x} }', astr):
        return m[1]
    return False


@attrs.define
class Key:
    salt: str
    idx: int

    @staticmethod
    def make_key(salt, idx):
        return f'{salt}{idx}'

    @property
    def key(self):
        return self.make_key(self.salt, self.idx)

    def valid(self):
        if mc := find_identical_char(cached_md5(self.key), r'\w', count=3):
            for x in range(1, 1001):
                if find_identical_char(
                    cached_md5(self.make_key(self.salt, self.idx + x)), mc, count=5
                ):
                    return True
        return False


class Solution(TextSolution):
    _year = 2016
    _day = 14

    @answer((15168, None))
    def solve(self) -> tuple[int, int]:
        salt = self.input

        validKeys = []
        idx = 0

        while True:
            k = Key(salt, idx)
            if k.valid():
                validKeys.append(k)

            if len(validKeys) >= 64:
                break

            idx += 1

        part_1 = idx

        return (part_1, None)
