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

    def _solve(self, instructions:dict, limit:int|None=None):
        possible_screens = set('0')
        screens_from_last_button = set('0')
        idx = 0
        checker = (lambda idx_: True) if limit is None else (lambda idx_: idx_ < limit)
        while checker(idx):
            screens_from_this_button = set()
            added_screens = 0

            # Perform button operation on all screens reached in last button press
            for screen in screens_from_last_button:
                for instr in instructions:
                    res = instructions[instr](screen)
                    # Only add if can be displayed on screen
                    if len(res) <= 4:
                        screens_from_this_button.add(res)

            # Add reached screens to list of possible screens
            # If no new screen is added, stop
            for reached_screen in screens_from_this_button:
                if reached_screen not in possible_screens:
                    added_screens += 1
                    possible_screens.add(reached_screen)
            if added_screens == 0:
                break
            screens_from_last_button = screens_from_this_button
            idx += 1

        # Done!
        return sum([int(x) for x in possible_screens])

    def problem_1(self):
        instructions = self._parse_instructions(self.inp)
        return self._solve(instructions, limit=3)
    
    def problem_2(self):
        instructions = self._parse_instructions(self.inp)
        return self._solve(instructions, limit=None)
 

    
if __name__ == '__main__':
    print(Day5())

