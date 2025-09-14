import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class Position:
    Hpos: int = 0
    Vpos: int = 0

    def update(self, movement):
        match movement:
            case ('forward', x):
                self.Hpos += x
            case ('down', x):
                self.Vpos += x
            case ('up', x):
                self.Vpos -= x
            case _:
                print(f'{movement=}')

    @property
    def result(self):
        return self.Hpos * self.Vpos


@attrs.define
class PostionWithAim(Position):
    Aim: int = 0

    def update(self, movement):
        match movement:
            case ('forward', x):
                self.Hpos += x
                self.Vpos += self.Aim * x
            case ('down', x):
                self.Aim += x
            case ('up', x):
                self.Aim -= x
            case _:
                print(f'{movement=}')


class Solution(StrSplitSolution):
    _year = 2021
    _day = 2

    def splitter(self):
        for item in self.input:
            x = item.split()
            yield (x[0], int(x[1]))

    @answer((2117664, 2073416724))
    def solve(self) -> tuple[int, int]:
        currPos = Position()
        currAim = PostionWithAim()

        for item in self.splitter():
            currPos.update(item)
            currAim.update(item)

        return (currPos.result, currAim.result)
