import sys
sys.path.append('../')
import utils.tools as tools
from typing import Any
import unittest
from itertools import product
class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''[9] [*9] [/2] [1->9] [oct] [bksp]
'''
,mode='split',splitval=' '),True),4268,35332647)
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
        self.setup()
        if not skip_part_a:
            if self.debug:print('Part A:')
            self.part_a_solution=self.part_a()
        if not skip_part_b:
            if self.debug:print('\nPart B:')
            self.part_b_solution=self.part_b()
        if self.debug:print('\033[0m')
    
    def setup(self):
        self.functions=[]
        for fxn in self.data:
            fxn=fxn[1:-1]
            if fxn=='oct':
                self.functions.append(lambda inp:f'{int(inp):o}')
            elif fxn=='bksp':
                self.functions.append(lambda inp:inp[:-1] if len(inp)>1 else '0')
            elif fxn[0]=='*':
                m=int(fxn[1:])
                self.functions.append(lambda inp,mult=m:str(int(inp)*mult))
            elif fxn[0]=='/':
                d=int(fxn[1:])
                self.functions.append(lambda inp,div=d:str(int(inp)// div))
            elif fxn.isdigit():
                v=fxn
                self.functions.append(lambda inp,val=v:inp+val)
            else:
                l,r=fxn.split('->')
                self.functions.append(lambda inp,left=l,right=r:inp.replace(left,right))
        return
        
        
    def part_a(self):
        self.targets={0}
        self.zero={'0'}
        self.one=set()
        self.two=set()
        for entry in self.zero:
            for fxn in self.functions:
                nxt=fxn(entry)
                if nxt!='0': nxt=nxt.lstrip('0')
                if int(nxt) not in self.targets:
                    self.targets|={int(nxt)}
                    self.one|={nxt}
        for entry in self.one:
            for fxn in self.functions:
                nxt=fxn(entry)
                if nxt!='0': nxt=nxt.lstrip('0')
                if int(nxt) not in self.targets:
                    self.targets|={int(nxt)}
                    self.two|={nxt}
        for entry in self.two:
            for fxn in self.functions:
                nxt=fxn(entry)
                if nxt!='0': nxt=nxt.lstrip('0')
                self.targets|={int(nxt)}
        
        return sum(self.targets)
        
        
    def part_b(self):
        self.targets_b=set()
        self.queue=list(map(str,self.targets))
        while self.queue:
            entry=self.queue.pop()
            self.targets_b|={int(entry)}
            for fxn in self.functions:
                nxt=fxn(entry)
                
                if nxt!='0': nxt=nxt.lstrip('0')
                if len(nxt)>4: continue
                if int(nxt) not in self.targets_b and nxt not in self.queue:
                    self.queue.append(nxt)
                    
        return sum(self.targets_b)

        
        
    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('05',mode='split',splitval=' ')
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

