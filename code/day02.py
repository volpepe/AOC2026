from collections import defaultdict
import numpy as np

from solution import Solution
from example_inputs import DAY_02 as EXAMPLE_INPUT

WAYPOINTS = "roygbv"

class Day2(Solution):
    def __init__(self):
        super().__init__(day=2, year=2026)

    def parse_input(self):
        return super().parse_input() 

    def _run_program(self, instructions):
        travel_dist = 0
        current_idx = 0 # start at 'r'
        # for instr in EXAMPLE_INPUT:
        for instr in instructions:
            travel_to_idx = WAYPOINTS.index(instr)
            if travel_to_idx > current_idx:
                # move forward (<len(WAYPOINTS))
                travel_dist += (travel_to_idx - current_idx)
                current_idx = travel_to_idx
            else:
                # move backwards, which means moving to the end and restarting
                travel_dist += (len(WAYPOINTS) - current_idx + travel_to_idx)
                current_idx = travel_to_idx
        return travel_dist

    def _rearrange_instr(self, orig_instr):
        new_instr_str = ''
        # start with rs and then add the rest in reverse order
        new_instr_str += 'r' * sum(1 for c in orig_instr if c == 'r')
        for cw in WAYPOINTS[:0:-1]:
            new_instr_str += cw * sum(1 for c in orig_instr if c == cw)
        return new_instr_str

    def problem_1(self):
        return self._run_program(self.inp[0])
    
    def problem_2(self):
        new_instr = self._rearrange_instr(self.inp[0])
        return self._run_program(new_instr)

    
if __name__ == '__main__':
    print(Day2())

