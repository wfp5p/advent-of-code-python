from aoc_base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2022
    _day = 4

    def splitter(self):
        def elf_range(elf):
            x = elf.split('-')
            return range(int(x[0]), int(x[1]) + 1)

        for item in self.input:
            x = item.split(',')
            yield (elf_range(x[0]), elf_range(x[1]))

    @answer((490, 921))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0
        for e in self.splitter():
            elf1 = set(e[0])
            elf2 = set(e[1])

            if elf1.issubset(elf2) or elf2.issubset(elf1):
                part_1 += 1

            if elf1.intersection(elf2):
                part_2 += 1

        return (part_1, part_2)
