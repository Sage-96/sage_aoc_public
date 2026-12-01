import sys
sys.path.append('../')
import utils.tools as tools
from typing import Any
import unittest

class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''12
'''
,mode='lines',ints=True),True),2,2),
            
            tools.TestData(Solution(tools.mimicProcess('''14
'''
,mode='lines',ints=True),True),2,2),
            
            tools.TestData(Solution(tools.mimicProcess('''1969
'''
,mode='lines',ints=True),True),654,966),
            
            tools.TestData(Solution(tools.mimicProcess('''100756
'''
,mode='lines',ints=True),True),33583,50346)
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
    
    
    def fuel_value(self,weight:int,recursive:bool=False)->int:
        if weight<=0:
            return
        fuel=(weight//3)-2
        if fuel<0: fuel=0
        if recursive and fuel>0:
            fuel+=self.fuel_value(fuel,True)
        return fuel
            
        
    def part_a(self):
        total_fuel=0
        for module in self.data:
            total_fuel+=self.fuel_value(module)
        return total_fuel
            
    def part_b(self):
        total_fuel=0
        for module in self.data:
            total_fuel+=self.fuel_value(module,recursive=True)
        return total_fuel




if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('01',ints=True)
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

