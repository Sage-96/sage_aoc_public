import sys
sys.path.append('../')
import utils.tools as tools
from utils.tools import Vector
from typing import Any
import unittest
from collections import defaultdict

class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''R8,U5,L5,D3
U7,R6,D4,L4
'''
,mode='linesplit',splitval=','),True),6,30),
            
            tools.TestData(Solution(tools.mimicProcess('''R75,D30,R83,U83,L12,D49,R71,U7,L72
U62,R66,U55,R34,D71,R55,D58,R83
'''
,mode='linesplit',splitval=','),True),159,610),
            
            tools.TestData(Solution(tools.mimicProcess('''R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51
U98,R91,D20,R16,D67,R40,U7,R15,U6,R7
'''
,mode='linesplit',splitval=','),True),135,410)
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
    
    def run(self):
        self.wirescore=defaultdict(lambda:[False,False],{tuple(Vector(0,0)):[False,False]})
        self.wiredistance=defaultdict(lambda:[0,0],{tuple(Vector(0,0)):[0,0]})
        directions={'U':Vector(0,1),'R':Vector(1,0),'D':Vector(0,-1),'L':Vector(-1,0)}
        for i,wire in enumerate(self.data):
            point=Vector(0,0)
            distance=0
            for line in wire:
                
                d,p=tools.split_on(line,1)
                for _ in range(int(p)):
                    distance+=1
                    point+=directions[d]
                    self.wirescore[tuple(point)][i]=True
                    self.wiredistance[tuple(point)][i]=distance
        
        
        
        
        
    def part_a(self):
        self.run()
        self.crossings=[Vector(k).manhattan_length() for k,v in self.wirescore.items() if False not in v]
        return int(min(self.crossings))
        
        
    def part_b(self):
        self.crossings_distance=[sum(self.wiredistance[k]) for k,v in self.wirescore.items() if False not in v]
        return min(self.crossings_distance)
    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('03',mode='linesplit',splitval=',')
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

