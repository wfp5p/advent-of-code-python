import itertools
import operator

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class Microwave:
    screen: str = '0'

    def clearScreen(self):
        self.screen = '0'

    def setScreen(self, val):
        if not val:
            self.clearScreen()
        else:
            self.screen = str(val)
            if len(self.screen) > 1 and self.screen[0] == '0':  # remove leading 0 maybe not needed
                x = int(self.screen)
                self.screen = str(x)

    def numberButton(self, digit):
        """press a number"""
        if self.screen == '0':
            self.screen = digit
        else:
            self.screen += digit

    def mathButton(self, button):
        match button[0]:
            case '/':
                op = operator.floordiv
            case '*':
                op = operator.mul

        self.setScreen(op(int(self.screen), int(button[1])))

    def press(self, button_pressed):
        button = button_pressed[1:-1]  # strip leading and trailing chars

        match len(button):
            case 1:  # single digit press
                self.numberButton(button)
            case 2:  # / or * digit
                self.mathButton(button)
            case 3:  # oct
                ostr = oct(int(self.screen))
                self.setScreen(ostr[2:])  # chop off leading 0o
            case 4:  # A->B or bksp
                if button == 'bksp':
                    self.setScreen(self.screen[:-1])
                else:
                    A, B = button.split('->')
                    self.setScreen(self.screen.replace(A, B))

    def buttonRun(self, buttons):
        self.clearScreen()
        for b in buttons:
            self.press(b)


def max9999(_i, _a, v):
    if int(v) > 9999:
        raise UserWarning
    return v


@attrs.define
class Microwave2(Microwave):
    screen: str = attrs.field(default='0', on_setattr=max9999)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 5

    @answer(19953)
    def part_1(self):
        buttons = self.input[0].split()

        button_combos = set()

        for x in range(1, 4):
            for combo in itertools.combinations_with_replacement(buttons, x):
                button_combos.update(itertools.permutations(combo))

        mwave = Microwave()
        results = set('0')

        for b in button_combos:
            mwave.buttonRun(b)
            results.add(mwave.screen)

        return sum(int(x) for x in list(results))

    @answer(39567867)
    def part_2(self):
        buttons = set(self.input[0].split())
        mwave = Microwave2()

        def runValue(v):
            for b in buttons:
                mwave.setScreen(v)
                try:
                    mwave.press(b)
                    yield mwave.screen
                except UserWarning:
                    yield 0  # we've always seen 0, so this is a stop

        seenValues = set()
        interestingValues = set('0')
        seenValues = set('0')

        while interestingValues:
            for v in list(interestingValues):
                for result in runValue(v):
                    interestingValues.discard(v)
                    if result not in seenValues:
                        interestingValues.add(result)
                    seenValues.add(result)

        return sum(int(x) for x in list(seenValues))
