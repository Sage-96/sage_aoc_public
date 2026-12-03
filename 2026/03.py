import sys
sys.path.append('../')
import utils.tools as tools
from typing import Any
import unittest
from itertools import combinations

class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''#.###
.##.#
##.##
.#.#.
.##.#
'''
,mode='lines'),True),1,5),
            tools.TestData(Solution(tools.mimicProcess('''.##..
.##.#
.....
#.##.
..##.
'''
,mode='lines'),True),2),
            tools.TestData(Solution(tools.mimicProcess('''#.#.#
.....
#.#.#
.....
#.#.#
'''
,mode='lines'),True),5),
            tools.TestData(Solution(tools.mimicProcess('''#####
#####
#####
#####
#####
'''
,mode='lines'),True),30)
            ]
    def test_part_a(self):
        for case in self.cases:
            self.assertEqual(case.data.part_a_solution,case.part_a_expected)
            
    def test_part_b(self):
        if set(map(lambda case:case.part_b_expected,self.cases))=={None}: self.skipTest("No part B")
        for case in self.cases:
            if case.part_b_expected!=None:
                self.assertEqual(case.data.part_b_solution,case.part_b_expected)
    
class Solution:
    def __init__(self, inp:Any,debug=False,skip_part_a=False,skip_part_b=False):
        self.data=inp
        
        if debug: self.debug=True
        else:self.debug=False
        self.part_a_solution=self.part_b_solution=None
        if self.debug:print('\033[96mDebugger On')
        if not skip_part_a:
            if self.debug:print('Part A:')
            self.part_a_solution=self.part_a()
        if not skip_part_b:
            if self.debug:print('\nPart B:')
            self.part_b_solution=self.part_b()
        if self.debug:print('\033[0m')
        
    def part_a(self):
        self.height=len(self.data)
        self.squares=0
        for row,line in enumerate(self.data[:-1]):
            for l,r in combinations([i for i,c in enumerate(line) if c=='#'],2):
                delta=r-l
                if row+delta>=self.height:continue
                if self.data[row+delta][l]=='#' and self.data[row+delta][r]=='#':
                    if self.debug>2:
                        print(f'({l},{row}):({r},{row+delta})')
                    self.squares+=1
        return self.squares
            
    def part_b(self):
        self.trees_map={}
        self.squares_b=0
        for row,line in enumerate(self.data):
            for col,char in enumerate(line):
                if char=='#':self.trees_map[(col,row)]=True
        for (x1,y1) in self.trees_map.keys():
            for (x2,y2) in [(x2,y2) for (x2,y2) in self.trees_map.keys() if (x2>x1 and y2>y1)]:
                dx=x2-x1
                dy=y2-y1
                if self.trees_map.get((x1-dy,y1+dx)) and self.trees_map.get((x2-dy,y2+dx)):self.squares_b+=1
        return self.squares_b+self.squares
                
    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('03')
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

