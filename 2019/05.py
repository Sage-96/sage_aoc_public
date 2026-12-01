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
            tools.TestData(Solution(tools.mimicProcess('''3,0,4,0,99

'''
,mode='split',splitval=',',ints=True),True,test_mode=True),1,5)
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
        self.cpu.run()
        self.cpu.send_input(1)
        if sum(self.cpu.get_outputs()[:-1])!=0:
            print(self.cpu.get_outputs())
        return self.cpu.get_outputs()[-1]
    def part_b(self,test=False):
        self.cpu.reset().run()
        self.cpu.send_input(5)
        if len(out:=self.cpu.get_outputs())==1:
            return out[0]
        
        
    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('05',mode='split',splitval=',',ints=True)
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

