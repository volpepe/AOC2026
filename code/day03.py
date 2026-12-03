from collections import defaultdict
import numpy as np

from solution import Solution
from example_inputs import DAY_03 as EXAMPLE_INPUT

class Day3(Solution):
    def __init__(self):
        super().__init__(day=3, year=2026)

    def parse_input(self):
        # self.inp = EXAMPLE_INPUT.splitlines()
        return super().parse_input(type='str_map') 

    def _in_range(self, map, y, x):
        return 0 <= y < map.shape[0] and 0 <= x < map.shape[1]

    def _check_hash_at_pos(self, map, y, x):
        return self._in_range(map, y, x) and map[y, x] == '#'

    def problem_1(self):
        squares = 0
        map_copy = self.map.copy()
        for y in range(map_copy.shape[0]):
            for x in range(map_copy.shape[1]):
                if self._check_hash_at_pos(map_copy, y, x):
                    # look forward in the line
                    for lx in range(x + 1, map_copy.shape[1]):
                        if self._check_hash_at_pos(map_copy, y, lx):
                            # found a possible square
                            offset = lx - x
                            # look around
                            if self._check_hash_at_pos(map_copy, y + offset, x) and \
                               self._check_hash_at_pos(map_copy, y + offset, lx):
                                squares += 1
                map_copy[y, x] = '.'
        return squares

    def _compute_forward_range(self, map, y, x):
        diag_range = []
        for lx in range(x + 1, map.shape[1]):
            for ly in range(y, map.shape[1]):
                if self._in_range(map, ly, lx):
                    diag_range.append((ly, lx))
        return diag_range

    def problem_2(self):
        squares = 0
        map_copy = self.map.copy()
        for y in range(map_copy.shape[0]):
            for x in range(map_copy.shape[1]):
                if self._check_hash_at_pos(map_copy, y, x):
                    # we need to look in the whole forward diagonal space
                    for (ly, lx) in self._compute_forward_range(map_copy, y, x):
                        if self._check_hash_at_pos(map_copy, ly, lx):
                            # check at offsets 
                            offset_y = ly - y
                            offset_x = lx - x
                            # look around
                            if self._check_hash_at_pos(map_copy, ly + offset_x, lx - offset_y) and \
                               self._check_hash_at_pos(map_copy,  y + offset_x , x - offset_y):
                                squares += 1
                map_copy[y, x] = '.'
        return squares

    
if __name__ == '__main__':
    print(Day3())

