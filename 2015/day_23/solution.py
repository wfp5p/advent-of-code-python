from aoc_base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2015
    _day = 23

    def run_program(self, regs):
        lino = 0

        while -1 < lino < len(self.input):
            offset = 1
            match self.input[lino].split():
                case ['hlf', reg]:
                    regs[reg] //= 2
                case ['tpl', reg]:
                    regs[reg] *= 3
                case ['inc', reg]:
                    regs[reg] += 1
                case ['jmp', oset]:
                    offset = int(oset)
                case ['jie', reg, oset]:
                    offset = int(oset) if regs[reg[0]] % 2 == 0 else offset
                case ['jio', reg, oset]:
                    offset = int(oset) if regs[reg[0]] == 1 else offset
                case _:
                    raise ValueError

            lino += int(offset)

        return regs

    @answer(307)
    def part_1(self):
        results = self.run_program({'a': 0, 'b': 0})

        return results['b']

    @answer(160)
    def part_2(self):
        results = self.run_program({'a': 1, 'b': 0})

        return results['b']
