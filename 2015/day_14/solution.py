import re

import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


@attrs.define
class Reindeer:
    name: str
    speed: int = attrs.field(converter=int)
    runtime: int = attrs.field(converter=int)
    resttime: int = attrs.field(converter=int)
    distance_traveled: int = 0
    score: int = 0
    moving: bool = attrs.field(init=False)
    timer: int = attrs.field(init=False)

    def __attrs_post_init__(self):
        self.timer = self.runtime
        self.moving = True

    def timeTick(self):
        if self.moving:
            self.distance_traveled += self.speed
        self.timer -= 1
        if self.timer == 0:
            self.moving = not self.moving
            if self.moving:
                self.timer = self.runtime
            else:
                self.timer = self.resttime


@attrs.define
class Fleet:
    seconds: int = 0
    rlist: list[Reindeer] = attrs.field(factory=list)

    def addItem(self, rdeer):
        self.rlist.append(rdeer)

    def timeTick(self):
        for r in self.rlist:
            r.timeTick()
        # now add 1 to the score of the leaders
        lead_score = self.longest_runner()
        for r in self.rlist:
            if r.distance_traveled == lead_score:
                r.score += 1

    def runSeconds(self, s):
        for _ in range(s):
            self.timeTick()

    def longest_runner(self):
        return max(r.distance_traveled for r in self.rlist)

    def highest_score(self):
        return max(r.score for r in self.rlist)


class Solution(StrSplitSolution):
    _year = 2015
    _day = 14

    @answer((2655, 1059))
    def solve(self):

        regexp = re.compile(
            r'^(?P<name>\S+) can fly '
            r'(?P<speed>\d+)\skm.*\sfor\s'
            r'(?P<duration>\d+)\sseconds,.*'
            r'\s(?P<rest>\d+)\sseconds.$'
        )

        fleet = Fleet()

        for line in self.input:
            if m := regexp.search(line):
                fleet.addItem(Reindeer(m['name'], m['speed'], m['duration'], m['rest']))

        fleet.runSeconds(2503)
        for r in fleet.rlist:
            logger.debug(f'{r.name}: {r.distance_traveled}km {r.score} ')

        return (fleet.longest_runner(), fleet.highest_score())
