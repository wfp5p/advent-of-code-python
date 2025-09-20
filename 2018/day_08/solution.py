from collections import deque

from aoc_base import IntSplitSolution, answer


class Process1:
    def __init__(self, inarray):
        self.data = deque(inarray)
        self.state = [[self.data.popleft(), self.data.popleft()]]
        self.metalist = []

    def process(self):
        while self.state:
            s = self.state.pop()
            if s[0] == 0:  # we want to read s[1] metas
                for _ in range(s[1]):
                    self.metalist.append(self.data.popleft())
                continue

            # we have more sub nodes to read
            s[0] -= 1
            self.state.append(s)
            self.state.append([self.data.popleft(), self.data.popleft()])


class Solution(IntSplitSolution):
    separator = ' '
    _year = 2018
    _day = 8

    @answer((45865, None))
    def solve(self) -> tuple[int, int]:
        p1 = Process1(self.input)
        p1.process()

        part_1 = sum(p1.metalist)

        return (part_1, None)
