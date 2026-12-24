import heapq

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(order=True)
class FightState:
    mana_used: int
    player_hp: int
    mana: int
    boss_hp: int = attrs.field(converter=int)
    boss_dmg: int = attrs.field(converter=int)
    # following are durations
    shield: int
    poison: int
    recharge: int

    def effect_tick(self):
        for effect in ('shield', 'poison', 'recharge'):
            value = getattr(self, effect)
            setattr(self, effect, max(0, value - 1))

    def turn_start(self):
        if self.poison:
            self.boss_hp -= 3

        if self.recharge:
            self.mana += 101

        self.effect_tick()

    @property
    def player_armor(self):
        if self.shield:
            return 7
        return 0

    def no_cast(self, spell):
        if spell.cost > self.mana:
            return True

        return (
            (spell.shield and self.shield)
            or (spell.poison and self.poison)
            or (spell.recharge and self.recharge)
        )

    def we_won(self):
        return self.boss_hp <= 0

    def state_after_spell(self, spell):
        """given a spell return a new object with updated stats"""
        return attrs.evolve(
            self,
            mana_used=self.mana_used + spell.cost,
            mana=self.mana - spell.cost,
            player_hp=self.player_hp + spell.heal,
            boss_hp=self.boss_hp - spell.damage,
            shield=spell.shield or self.shield,
            poison=spell.poison or self.poison,
            recharge=spell.recharge or self.recharge,
        )


@attrs.define
class Spell:
    name: str
    cost: int = attrs.field(converter=int)
    damage: int = attrs.field(converter=int, kw_only=True, default=0)
    heal: int = attrs.field(converter=int, kw_only=True, default=0)
    # following are durations
    shield: int = attrs.field(converter=int, kw_only=True, default=0)
    poison: int = attrs.field(converter=int, kw_only=True, default=0)
    recharge: int = attrs.field(converter=int, kw_only=True, default=0)


class Solution(StrSplitSolution):
    _year = 2015
    _day = 22

    def __aoc_post_init__(self):
        boss_hp = self.input[0].split(': ')[1]
        boss_dmg = self.input[1].split(': ')[1]
        self.startState = FightState(0, 50, 500, boss_hp, boss_dmg, 0, 0, 0)
        self.spells = (
            Spell('MM', 53, damage=4),
            Spell('Drain', 73, damage=2, heal=2),
            Spell('Shield', 113, shield=6),
            Spell('Poison', 173, poison=6),
            Spell('Recharge', 229, recharge=5),
        )

    def solveit(self):
        states = [self.startState]

        while states:
            cstate = heapq.heappop(states)

            cstate.player_hp -= self.prehit
            if cstate.player_hp <= 0:
                continue

            # effects
            cstate.turn_start()

            if cstate.we_won():
                return cstate.mana_used

            for spell in self.spells:
                if cstate.no_cast(spell):
                    continue

                tstate = cstate.state_after_spell(spell)

                tstate.turn_start()

                if tstate.we_won():
                    return tstate.mana_used

                tstate.player_hp -= max(1, tstate.boss_dmg - tstate.player_armor)
                if tstate.player_hp > 0:
                    heapq.heappush(states, tstate)

        return None

    @answer(1824)
    def part_1(self):
        self.prehit = 0
        return self.solveit()

    @answer(1937)
    def part_2(self):
        self.prehit = 1
        return self.solveit()
