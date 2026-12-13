import itertools

import attrs
from aoc_base import StrSplitSolution, answer
from loguru import logger


@attrs.define
class Item:
    name: str
    cost: int = attrs.field(converter=int)
    damage: int = attrs.field(converter=int)
    armor: int = attrs.field(converter=int)


@attrs.define
class ItemStore:
    weapons: list[Item] = attrs.field(factory=list)
    armors: list[Item] = attrs.field(factory=list)
    rings: list[Item] = attrs.field(factory=list)


@attrs.define
class Fighter:
    hp: int = attrs.field(converter=int, default=0)
    damage: int = attrs.field(converter=int, default=0)
    armor: int = attrs.field(converter=int, default=0)


def p1_wins(p1, p2):
    p1_hp = p1.hp
    p2_hp = p2.hp
    logger.debug(f'p1 has {p1_hp} hp p2 has {p2_hp}')

    dt1 = max(1, p2.damage - p1.armor)
    dt2 = max(1, p1.damage - p2.armor)
    logger.debug(f'p1 takes {dt1} p2 takes {dt2}')

    while p1_hp > 0 and p2_hp > 0:
        p2_hp -= dt2  # p1 goes first
        if p2_hp <= 0:
            break

        p1_hp -= dt1

        logger.debug(f'p1 has {p1_hp} hp p2 has {p2_hp}')

    if p1_hp > p2_hp:
        logger.debug(f'Winner: {p1_hp} vs {p2_hp}')
        return True

    logger.debug(f'Loser: {p1_hp} vs {p2_hp}')
    return False


class Solution(StrSplitSolution):
    _year = 2015
    _day = 21
    separator = '\n\n'

    def __aoc_post_init__(self):
        def make_item_list(item_list, astr):
            for line in astr.split('\n')[1:]:
                name = line[:11].strip()
                cost, damage, armor = line[12:].split()
                item_list.append(Item(name, cost, damage, armor))

        self.itemstore = ItemStore(
            [],
            [Item('No Armor', 0, 0, 0)],
            [Item('Ringless1', 0, 0, 0), Item('Ringless2', 0, 0, 0)],
        )
        make_item_list(self.itemstore.weapons, self.input[0])
        make_item_list(self.itemstore.armors, self.input[1])
        make_item_list(self.itemstore.rings, self.input[2])

        if self.use_test_data:
            self.player = Fighter(8, 5, 5)
        else:
            self.player = Fighter(100, 0, 0)

        self.boss = Fighter()
        stats = self.input[3].split('\n')
        for idx, sname in enumerate(('hp', 'damage', 'armor')):
            setattr(self.boss, sname, stats[idx].split(':')[1])

    @answer((111, 188))
    def solve(self):
        winCosts = []
        loseCosts = []
        for p in itertools.product(
            self.itemstore.weapons,
            self.itemstore.armors,
            itertools.combinations(self.itemstore.rings, 2),
        ):
            *items, rings = p
            items.extend(rings)

            self.player.damage = sum(x.damage for x in items)
            self.player.armor = sum(x.armor for x in items)
            cost = sum(x.cost for x in items)

            if p1_wins(self.player, self.boss):
                winCosts.append(cost)
            else:
                loseCosts.append(cost)

        part1 = min(winCosts)
        part2 = max(loseCosts)

        return (part1, part2)
