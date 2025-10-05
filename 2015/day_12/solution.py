import json
import re

from aoc_base import TextSolution, answer
from loguru import logger


def process_thing(data):
    retval = 0
    for x in re.findall(r'-*\d+', json.dumps(data)):  # yes, this is a dumb way to do it
        retval += int(x)
    return retval


def recurse_process(data):
    retval = 0

    for thing in data:
        match thing:
            case int():
                logger.debug(f'add: {thing}')
                retval += thing
            case str():
                pass
            case list():
                logger.debug(f'recurse: {thing}')
                retval += recurse_process(thing)
            case dict():
                tvalues = thing.values()
                if 'red' in tvalues:
                    continue
                retval += recurse_process(list(tvalues))
            case _:
                raise TypeError

    return retval


class Solution(TextSolution):
    _year = 2015
    _day = 12

    @answer((191164, 87842))
    def solve(self) -> tuple[int, int]:
        data = json.loads(self.input)

        part_1 = sum(process_thing(x) for x in data)

        part_2 = recurse_process(data)

        return (part_1, part_2)
