from collections import defaultdict
import numpy as np

from solution import Solution
from example_inputs import DAY_05 as EXAMPLE_INPUT

import re
import functools
import itertools

# The screen initially displays the value 0.
# Inputs:
# [A]: appends A to the displayed value (if it's 0 it is replaced with A)
# [*A]: multiplies the displayed value by A
# [/A]: divides the displayed value by A, rounding down
# [A->B]: replaces all instances of A with B
# [oct]: replaces the values with the digits of its octal representation
# [bksp]: removes the rightmost digit of the displayed value. if it had only
#         one digit, it becomes 0

class Day5(Solution):
    def __init__(self):
        super().__init__(day=5, year=2026)

    def parse_input(self):
        # self.inp = EXAMPLE_INPUT
        self.inp = self.inp[0]
        return super().parse_input() 

    def _append(self, x: str, screen: str) -> str:
        return x if screen == '0' else screen + x

    def _multiply(self, x: str, screen: str) -> str:
        return str(int(screen) * int(x))

    def _divide(self, x: str, screen: str) -> str:
        return str(int(screen) // int(x))

    def _subst(self, a: str, b: str, screen: str) -> str:
        return screen.replace(a, b)

    def _octal(self, screen: str) -> str:
        return oct(int(screen))[2:]

    def _backspace(self, screen: str) -> str:
        return '0' if len(screen) == 1 else screen[:-1]

    def _nuffin(self, screen: str) -> str:
        return screen

    def _parse_instructions(self, buttons_str):
        buttons = buttons_str.split(' ')
        instructions = {}
        for butt in buttons:
            if re.match(r'\[\d\]', butt):
                append_val = re.search(r'\[(\d)\]', butt).groups()[0]
                instructions[butt] = functools.partial(self._append, append_val)
            elif re.match(r'\[\*\d\]', butt):
                mult_val = re.search(r'\[\*(\d)\]', butt).groups()[0]
                instructions[butt] = functools.partial(self._multiply, mult_val)
            elif re.match(r'\[/\d\]', butt):
                mult_val = re.search(r'\[/(\d)\]', butt).groups()[0]
                instructions[butt] = functools.partial(self._divide, mult_val)
            elif re.match(r'\[\d->\d\]', butt):
                (a_val, b_val) = re.search(r'\[(\d)->(\d)\]', butt).groups()
                instructions[butt] = functools.partial(self._subst, a_val, b_val)
            elif butt == '[oct]':
                instructions[butt] = self._octal
            elif butt == '[bksp]':
                instructions[butt] = self._backspace
        instructions['[null]'] = self._nuffin
        return instructions

    def problem_1(self):
        res = 0
        instructions = self._parse_instructions(self.inp)
        possible_screens = set()
        # All groups of 3 instructions:
        instructions_sets = itertools.product(instructions.keys(), repeat=3)
        for instr_set in instructions_sets:
            screen = '0'
            for instr in instr_set:
                screen = instructions[instr](screen)
            possible_screens.add(screen)
        return sum([int(x) for x in possible_screens])
    
    def problem_2(self):
        res = 0
        return res

    
if __name__ == '__main__':
    print(Day5())

