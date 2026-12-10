import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(kw_only=True)
class Sue:
    name: str | None = attrs.field(default=None)
    children: int | None = attrs.field(default=None)
    cats: int | None = attrs.field(default=None)
    samoyeds: int | None = attrs.field(default=None)
    pomeranians: int | None = attrs.field(default=None)
    akitas: int | None = attrs.field(default=None)
    vizslas: int | None = attrs.field(default=None)
    goldfish: int | None = attrs.field(default=None)
    trees: int | None = attrs.field(default=None)
    cars: int | None = attrs.field(default=None)
    perfumes: int | None = attrs.field(default=None)

    @classmethod
    def fromLine(cls, line):
        idx = line.index(':')
        name = line[4:idx]
        vals = {
            k.strip(): int(v.strip())
            for item in line[idx + 1 :].split(',')
            for k, v in [item.split(':')]
        }
        vals['name'] = name

        return cls(**vals)

    def part1test(self, adict):
        for field_name, val in adict.items():
            myval = getattr(self, field_name)
            if myval is None:
                continue
            if val != myval:
                return False
        return True

    def part2test(self, adict):
        for field_name, val in adict.items():
            myval = getattr(self, field_name)
            if myval is None:
                continue
            match field_name:
                case 'cats' | 'trees':
                    if val >= myval:
                        return False
                case 'pomeranians' | 'goldfish':
                    if val <= myval:
                        return False
                case _:
                    if val != myval:
                        return False
        return True


class Solution(StrSplitSolution):
    _year = 2015
    _day = 16

    separator = '\n\n'

    def __aoc_post_init__(self):
        self.sueinput = self.input[0].split('\n')
        self.tickerinput = self.input[1].split('\n')

    @answer(('373', '260'))
    def solve(self):
        sues = [Sue.fromLine(line) for line in self.sueinput]

        ticker = {}
        for line in self.tickerinput:
            sp = line.split(':')
            ticker[sp[0]] = int(sp[1])

        sues[0].part1test(ticker)
        goodsues = [sue for sue in sues if sue.part1test(ticker)]
        assert len(goodsues) == 1
        part1 = goodsues[0].name

        goodsues = [sue for sue in sues if sue.part2test(ticker)]
        assert len(goodsues) == 1
        part2 = goodsues[0].name

        return (part1, part2)
