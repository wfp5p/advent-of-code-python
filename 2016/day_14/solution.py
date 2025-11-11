import hashlib
import re
from functools import cache

import attrs
from aoc_base import TextSolution, answer


@cache
def cached_md5(txt):
    return hashlib.md5(txt.encode()).hexdigest()


@cache
def calc_md5(astr, *, stretch=False):
    md5 = cached_md5(astr)
    if not stretch:
        return md5

    for _ in range(2016):
        md5 = cached_md5(md5)
    return md5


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
    stretch: bool = attrs.field(default=False)

    @staticmethod
    def make_key(salt, idx):
        return f'{salt}{idx}'

    @property
    def key(self):
        return self.make_key(self.salt, self.idx)

    def valid(self):
        if mc := find_identical_char(
            calc_md5(self.key, stretch=self.stretch), r'\w', count=3
        ):
            for x in range(1, 1001):
                if find_identical_char(
                    calc_md5(
                        self.make_key(self.salt, self.idx + x), stretch=self.stretch
                    ),
                    mc,
                    count=5,
                ):
                    return True
        return False


def find_64_valid(salt, *, stretch=False):
    keys_found = 0
    idx = 0

    while True:
        k = Key(salt, idx, stretch=stretch)
        if k.valid():
            keys_found += 1

            if keys_found == 64:
                return idx

        idx += 1


class Solution(TextSolution):
    _year = 2016
    _day = 14

    @answer((15168, 20864))
    def solve(self) -> tuple[int, int]:
        part_1 = find_64_valid(self.input, stretch=False)
        part_2 = find_64_valid(self.input, stretch=True)

        return (part_1, part_2)
