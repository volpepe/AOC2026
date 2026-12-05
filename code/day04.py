from collections import defaultdict
import numpy as np

from solution import Solution
from example_inputs import DAY_04 as EXAMPLE_INPUT

CORE_PATTERN = '^({})+$'
COLORS = 'roygbv'

class Day4(Solution):
    def __init__(self):
        super().__init__(day=4, year=2026)

    def parse_input(self):
        # self.inp = EXAMPLE_INPUT.splitlines()
        return super().parse_input() 

    def _get_minimum(self, bcode):
        set_of_letters = set([c for c in bcode if c != '?'])
        return sum([1 for c in set_of_letters])

    def _get_splits(self, bcode, split_at):
        base = [bcode[i*split_at : i*split_at+split_at] 
                for i in range(len(bcode) // split_at)]
        if len(bcode) % split_at != 0:
            ## Add the remaining
            base += [bcode[-(len(bcode) % split_at):]]
        return base

    def _check_feasibility(self, splits):
        constraints = {}
        for split in splits:
            for idx_c, c in enumerate(split):
                if c != '?':
                    if idx_c in constraints:
                        if constraints[idx_c] != c:
                            return False
                    else:
                        constraints[idx_c] = c
        return True

    def _solve_for_barcode(self, bcode):
        min_solution = self._get_minimum(bcode)
        current_solution = min_solution
        if min_solution == 0:
            # No letters
            return 1
        while current_solution <= len(bcode):
            splits = self._get_splits(bcode, current_solution)
            if self._check_feasibility(splits):
                break
            current_solution += 1
        return current_solution

    def problem_1(self):
        res = 0
        for ln in self.inp:
            best_len = self._solve_for_barcode(ln)
            res += best_len
        return res
    
    def problem_2(self):
        large_bcode = ""
        for ln in self.inp:
            large_bcode += ln
        best_len = self._solve_for_barcode(large_bcode)
        return best_len

    
if __name__ == '__main__':
    print(Day4())

