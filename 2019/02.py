import sys
sys.path.append('../')
import utils.tools as tools
from utils.modules import Computer
from typing import Any
import unittest

class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''1,9,10,3,2,3,11,0,99,30,40,50
'''
,mode='split',splitval=',',ints=True),True,skip_part_b=True,test_mode=True),3500),
            tools.TestData(Solution(tools.mimicProcess('''1,1,1,4,99,5,6,0,99
'''
,mode='split',splitval=',',ints=True),True,skip_part_b=True,test_mode=True),30)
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
        self.cpu=Computer(inp=self.data,name=f'{"Debug" if test else ""} Computer',debug=self.debug)
        if not test:
            self.cpu[1]=12
            self.cpu[2]=2
        self.cpu.run()
        if self.debug:
            print(self.cpu.memory)
        return self.cpu[0]
    def part_b(self,test=False):
        part_b_output_expected=19690720
        
        for noun in range(0,100):
            for verb in range(0,100):
                self.cpu.reset()
                self.cpu[1]=noun
                self.cpu[2]=verb
                self.cpu.run()
                if self.cpu[0]==part_b_output_expected:
                    return noun*100 + verb
                
        
    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('02',mode='split',splitval=',',ints=True)
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

