from collections import defaultdict
import numpy as np

from solution import Solution
from example_inputs import DAY_01 as EXAMPLE_INPUT


class Day1(Solution):
    def __init__(self):
        super().__init__(day=1, year=2026)
        self.countr = self._make_count_dict()

    def parse_input(self):
        return super().parse_input() 

    def _make_count_dict(self, example:bool=False):
        countr = {}
        for ln in (self.inp if not example else EXAMPLE_INPUT.split('\n')):
            if ln not in countr:
                countr[ln] = 0
            countr[ln] += 1
        return countr

    def _sort_counts(self, countr, reverse:bool=False):
        return sorted(countr, key=lambda x: (-countr[x] if not reverse else countr[x]))

    def problem_1(self):
        countr = [int(a) for a in self._sort_counts(self.countr)]
        return [countr[0] * countr[1] * countr[2]]
    
    def problem_2(self):
        countr = [int(a) for a in self._sort_counts(self.countr, reverse=True)]
        return [countr[0] * countr[1] * countr[2]]

    
if __name__ == '__main__':
    print(Day1())

