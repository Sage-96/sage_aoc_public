import sys
sys.path.append('../')
import utils.tools as tools
from typing import Any
import unittest
from itertools import permutations
from utils.modules import Computer

class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''3,15,3,16,1002,16,10,16,1,16,15,15,4,15,99,0,0
'''
,mode='split',splitval=',',ints=True),True,test_mode=True),43210),
            tools.TestData(Solution(tools.mimicProcess('''3,23,3,24,1002,24,10,24,1002,23,-1,23,101,5,23,23,1,24,23,23,4,23,99,0,0
'''
,mode='split',splitval=',',ints=True),True,test_mode=True),54321),
            tools.TestData(Solution(tools.mimicProcess('''3,31,3,32,1002,32,10,32,1001,31,-2,31,1007,31,0,33,1002,33,7,33,1,33,31,31,1,32,31,31,4,31,99,0,0,0
'''
,mode='split',splitval=',',ints=True),True,test_mode=True),65210),
                        tools.TestData(Solution(tools.mimicProcess('''3,26,1001,26,-4,26,3,27,1002,27,2,27,1,27,26,27,4,27,1001,28,-1,28,1005,28,6,99,0,0,5
'''
,mode='split',splitval=',',ints=True),True,test_mode=True),-26,139629729),
                        tools.TestData(Solution(tools.mimicProcess('''3,52,1001,52,-5,52,3,53,1,52,56,54,1007,54,5,55,1005,55,26,1001,54,-5,54,1105,1,12,1,53,54,53,1008,54,0,55,1001,55,1,55,2,53,55,53,4,53,1001,56,-1,56,1005,56,6,99,0,0,0,0,10
'''
,mode='split',splitval=',',ints=True),True,test_mode=True),20)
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
            self.part_b_solution=self.part_b()
        if self.debug:print('\033[0m')
        
    def part_a(self,test):
        self.amps:list[Computer]=[Computer(self.data,name=f'Computer {i}',debug=False) for i in range(5)]
        self.signals={}
        for p in permutations(range(5),5):
            for i,com in enumerate(self.amps):
                com.run()
                com.send_input(p[i])
                if i==0:
                    com.send_input(0)
                else:
                    com.send_input(self.amps[i-1].get_outputs()[-1])
            self.signals[p]=self.amps[-1].get_outputs()[-1]
            for com in self.amps:
                com.reset()
        return max(self.signals.values())
    def part_b(self):
        self.signals_b={}
        for p in permutations(range(5,10),5):
            for i,com in enumerate(self.amps):
                com.run()
                com.send_input(p[i])
                
            self.amps[0].send_input(0)
            index=1
            while not self.amps[-1].stopped:
                self.amps[index].send_input(self.amps[index-1].get_outputs()[-1])
                index=(index+1)%5
            self.signals_b[p]=self.amps[-1].get_outputs()[-1]
            for com in self.amps:
                com.reset()
        return max(self.signals_b.values())
    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('07',mode='split',splitval=',',ints=True)
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

