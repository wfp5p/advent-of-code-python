import itertools
import math
import re
from collections import defaultdict

import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


@attrs.define
class Ingredient:
    name: str
    capacity: int = attrs.field(converter=int)
    durability: int = attrs.field(converter=int)
    flavor: int = attrs.field(converter=int)
    texture: int = attrs.field(converter=int)
    calories: int = attrs.field(converter=int)

    def score(self, field_name, tsp):
        return getattr(self, field_name) * tsp


@attrs.define
class Pantry:
    items: list = attrs.field(factory=list)

    def addItem(self, x):
        self.items.append(x)

    def calories(self, alist):
        """just the calories for this recipe"""
        return sum(self.items[idx].score('calories', tsp) for idx, tsp in enumerate(alist))

    def scoreRecipe(self, alist):
        """alist is list of int as teaspons"""
        assert len(alist) == len(self.items)
        assert sum(alist) == 100

        scores = defaultdict(list)
        for q in ('capacity', 'durability', 'flavor', 'texture'):
            for idx, tsp in enumerate(alist):
                scores[q].append(self.items[idx].score(q, tsp))

        for x in scores:
            val = sum(scores[x])
            scores[x] = val

        if any(x < 0 for x in scores.values()):
            return 0

        return math.prod(scores.values())


class Solution(StrSplitSolution):
    _year = 2015
    _day = 15

    @answer((222870, 117936))
    def solve(self):

        regexp = re.compile(r'^(\S+):\s(.*)$')
        pantry = Pantry()

        for line in self.input:
            if m := regexp.search(line):
                iname = m[1]
                x = [s.removesuffix(',') for s in m[2].split()]
                pantry.addItem(Ingredient(iname, x[1], x[3], x[5], x[7], x[9]))

        scores = []
        cal500 = []
        combos = [
            c
            for c in itertools.combinations_with_replacement(range(101), len(pantry.items))
            if sum(c) == 100
        ]

        logger.debug(f'{len(combos)=}')

        seenSet = set()
        for combo in combos:
            for x in itertools.permutations(combo):
                if x not in seenSet:
                    rscore = pantry.scoreRecipe(x)
                    scores.append(rscore)
                    if pantry.calories(x) == 500:
                        cal500.append(rscore)
                seenSet.add(x)

        return (max(scores), max(cal500))
