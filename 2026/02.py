import sys
sys.path.append('../')
import utils.tools as tools
from typing import Any
import unittest
from collections import Counter

class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''obbvb
'''
,mode='chars'),True),16),
            tools.TestData(Solution(tools.mimicProcess('''roygbv
'''
,mode='chars'),True),11),
            tools.TestData(Solution(tools.mimicProcess('''vbgyor
'''
,mode='chars'),True),30),
            tools.TestData(Solution(tools.mimicProcess('''vvvvvv
'''
,mode='chars'),True),35),
            tools.TestData(Solution(tools.mimicProcess('''rybryb
'''
,mode='chars'),True),None,32),
            tools.TestData(Solution(tools.mimicProcess('''vrvbvg
'''
,mode='chars'),True),None,33),
            tools.TestData(Solution(tools.mimicProcess('''groovyyoyo
'''
,mode='chars'),True),None,55),
            tools.TestData(Solution(tools.mimicProcess('''roygbvroygbvroygbv
'''
,mode='chars'),True),None,103)
            ]
    def test_part_a(self):
        for case in self.cases:
            if case.part_a_expected==None:continue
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
        self.order={'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}
        self.pos='r'
        self.distance=0
        for char in self.data:
            delta=self.order[char]-self.order[self.pos]
            self.distance+=(delta if delta>0 else delta+6)
            self.pos=char
        
        
        return self.distance
    def part_b(self):
        self.char_count=Counter(self.data)
        self.max_distance=0
        self.max_distance+=self.char_count['r']*6
        if all(char not in self.data for char in 'vbgoy'): return self.max_distance
        self.max_distance+=self.char_count['v']*6 - 1
        if all(char not in self.data for char in 'bgoy'): return self.max_distance
        self.max_distance+=self.char_count['b']*6 - 1
        if all(char not in self.data for char in 'goy'): return self.max_distance
        self.max_distance+=self.char_count['g']*6 - 1
        if all(char not in self.data for char in 'oy'): return self.max_distance
        self.max_distance+=self.char_count['y']*6 - 1
        if all(char not in self.data for char in 'o'): return self.max_distance
        self.max_distance+=self.char_count['o']*6 - 1
        return self.max_distance

    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('02',mode='chars')
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

