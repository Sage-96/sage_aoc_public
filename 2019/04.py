import sys
sys.path.append('../')
import utils.tools as tools
from typing import Any
import unittest

class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''111111-111111

'''
,mode='split',splitval='-',ints=True),True),1,0),
            tools.TestData(Solution(tools.mimicProcess('''223450-223450

'''
,mode='split',splitval='-',ints=True),True),0,0)
            ,
            tools.TestData(Solution(tools.mimicProcess('''123789-123789

'''
,mode='split',splitval='-',ints=True),True),0,0),
            tools.TestData(Solution(tools.mimicProcess('''111122-111122

'''
,mode='split',splitval='-',ints=True),True),1,1)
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
        count=0
        self.part_b_data=[]
        for password in range(self.data[0],self.data[1]+1):
            broken=False
            password=str(password)
            for char in set(password):
                if char*2 in password:
                    break
            else:
                broken=True
            if broken:continue
            for i in range(len(password)-1):
                if password[i]>password[i+1]:
                    broken=True
                    break
            if broken:continue
            count+=1
            self.part_b_data.append(password)
        return count
                
            
    def part_b(self):
        count=0
        for password in self.part_b_data:
            bad=True
            for char in set(password):
                if char*3 in password:
                    continue
                if char*2 in password:
                    bad=False
                    break
            else:
                continue
            count+=1
        return count
                
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('04',mode='split',splitval='-',ints=True)
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

