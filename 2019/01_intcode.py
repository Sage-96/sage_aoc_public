import sys
sys.path.append('../')
import utils.tools as tools
from typing import Any
import unittest
from utils.modules import Computer

class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''12
14
1969
100756
'''
,mode='lines',ints=True),True,test_mode=True),34241,51316)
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
    def __init__(self, inp:Any,debug=False,skip_part_a=False,skip_part_b=False,test_mode=False):
        self.data=inp
        
        if debug: self.debug=True
        else:self.debug=False
        self.part_a_solution=self.part_b_solution=None
        if self.debug:print('\033[96mDebugger On')
        if not skip_part_a:
            if self.debug:print('Part A:')
            self.part_a_solution=self.part_a(test=test_mode)
        if not skip_part_b:
            if self.debug:print('\nPart B:')
            self.part_b_solution=self.part_b(test=test_mode)
        if self.debug:print('\033[0m')
        
    def part_a(self,test=False):
        
        inst=[
        1105,-1,80,1,
        
        0,0,1,0,
        0,0,0,0,
        0,0,0,0,
        99,0,4,4,0,0,
        
        1108,0,1,4,
        1108,0,1,5,
        1108,0,0,6,
        
        101,0,78,5,
        101,0,79,6,
        
        102,-1,6,7,
        
        7,5,6,12,
        1005,12,92,
        101,1,4,4,
        1,7,5,5,
        1105,1,46,
        
        4,76,4,77,
        99,0,0,0,
        0,0,0,0,
        0,0,0,3,
        
        103,78,
        1006,78,64,
        1108,0,0,74,
        1105,1,22,
        
        101,-2,4,75,
        1006,74,103,
        
        1,75,76,76,
        
        1007,75,1,73,
        1005,73,80,
        
        1,75,77,77,
        1108,0,1,74,
        101,0,75,78,
        1105,1,22
        ]
        
        self.cpu=Computer(inp=inst,name=f'{"Debug" if test else ""} Computer')
        self.cpu.run()
        for i,val in enumerate(self.data):
            if i%10==0 and self.debug: print(f'{i} / {len(self.data)}')
            self.cpu.send_input(val)
        self.cpu.send_input(0)
        return self.cpu.get_outputs()[0]
    def part_b(self,test=False):
        return self.cpu.get_outputs()[1]
    
if __name__=='__main__':

    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('01',ints=True)
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

