import operator

import attrs


@attrs.define
class Int_Computer:
    """Intcode computer"""

    memory: list[int] = attrs.field(factory=list)
    mptr: int = 0

    def read_next(self):
        """read and advance pointer"""
        retval = self.peek(self.mptr)
        self.mptr += 1
        return retval

    def peek(self, x):
        """return value at x"""
        return self.memory[x]

    def poke(self, x, z):
        """set location x to z"""
        self.memory[x] = z

    def run_op(self):
        """run operation at current memory pointer return False code is 99"""
        opcode = self.read_next()

        match opcode:
            case 99:
                return False
            case 1:
                self.simple_op(operator.add)
            case 2:
                self.simple_op(operator.mul)

        return True

    def simple_op(self, op):
        x = self.peek(self.read_next())
        y = self.peek(self.read_next())
        zloc = self.read_next()

        self.poke(zloc, op(x, y))

    def run_program(self):
        while self.run_op():
            pass
