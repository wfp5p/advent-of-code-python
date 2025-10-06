import json
from functools import singledispatch

from aoc_base import TextSolution, answer


@singledispatch
def recurse_process(data, *, part2=False):  # noqa: ARG001
    raise TypeError


@recurse_process.register
def _(data: int, *, part2=False):  # noqa: ARG001
    return data


@recurse_process.register
def _(data: str, *, part2=False):  # noqa: ARG001
    return 0


@recurse_process.register
def _(data: list, *, part2=False):
    retval = 0
    for thing in data:
        retval += recurse_process(thing, part2=part2)
    return retval


@recurse_process.register
def _(data: dict, *, part2=False):
    tvalues = data.values()
    if part2 and 'red' in tvalues:
        return 0

    return recurse_process(list(tvalues), part2=part2)


class Solution(TextSolution):
    _year = 2015
    _day = 12

    @answer((191164, 87842))
    def solve(self) -> tuple[int, int]:
        data = json.loads(self.input)

        part_1 = sum(recurse_process(x) for x in data)

        part_2 = recurse_process(data, part2=True)

        return (part_1, part_2)
