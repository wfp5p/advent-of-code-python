import json
import re

from aoc_base import TextSolution, answer


def process_thing(data):
    retval = 0
    for x in re.findall(r'-*\d+', json.dumps(data)):  # yes, this is a dumb way to do it
        retval += int(x)
    return retval


class Solution(TextSolution):
    _year = 2015
    _day = 12

    @answer((191164, None))
    def solve(self) -> tuple[int, int]:
        data = json.loads(self.input)

        part_1 = sum(process_thing(x) for x in data)

        return (part_1, None)
