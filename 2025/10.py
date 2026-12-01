import sys
sys.path.append('../')
import utils.tools as tools
from typing import Any
import unittest
from itertools import combinations, combinations_with_replacement as cwr


class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
'''
,mode='lines'),True),7,33)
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
        self.parse_data()
        if not skip_part_a:
            if self.debug:print('Part A:')
            self.part_a_solution=self.part_a()
        if not skip_part_b:
            if self.debug:print('\nPart B:')
            self.part_b_solution=self.part_b()
        if self.debug:print('\033[0m')
        
    def parse_data(self):
        parsed=[]
        for line in self.data:
            ln=[]
            lights,*buttons,joltage=line.split(' ')
            ln.append(tuple(map(lambda ch:ch=='#',lights[1:-1])))
            btn=[]
            for button in buttons:
                button=button[1:-1].split(',')
                button=tuple(map(int,button))
                btn.append(button)
            ln.append(tuple(btn))
            ln.append(tuple(map(int,joltage[1:-1].split(','))))
            parsed.append(tuple(ln))
        self.data=parsed.copy()
            
            
    def part_a(self):
        line_costs=[]
        for line in self.data:
            lights,buttons,_ = line
            start=[False]*len(lights)
            for i in range(len(buttons)):
                brk=False
                count=i+1
                cbn=combinations(buttons,r=count)
                for btns in cbn:
                    state=start.copy()
                    for button in btns:
                        for val in button:
                            state[val] = not state[val]
                    if tuple(state)==lights:
                        brk=True
                        break
                if brk:
                    line_costs.append(count)
                    break
        return sum(line_costs)
    def part_b(self):
        line_costs=[]
        for j,line in enumerate(self.data):
            print(j)
            _,buttons,jolts = line
            start=[0]*len(jolts)
            brk=False
            i=0
            while not brk:
                brk=False
                count=i+1
                i=count
                if i%5==0:print(i)
                cbn=cwr(buttons,r=count)
                for btns in cbn:
                    state=start.copy()
                    for button in btns:
                        for val in button:
                            state[val]=state[val]+1
                    if tuple(state)==jolts:
                        brk=True
                        break
                if brk:
                    line_costs.append(count)
                    break
        return sum(line_costs)
    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('10')
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

