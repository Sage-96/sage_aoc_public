import sys
sys.path.append('../')
import utils.tools as tools
from typing import Any
import unittest

class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
'''
,mode='lines'),True),16),
            tools.TestData(Solution(tools.mimicProcess('''rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
'''
,mode='lines'),True),31,16)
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
        
    def calc_line(self,line):
        l=len(line)
        for modulo in range(1,l+1):
            bad=False
            chars={}
            for pos,char in enumerate(line):
                test=chars.get(pos%modulo,'?')
                if test=='?' and char!='?':
                    chars[pos%modulo]=char
                elif char==test or char=='?':
                    continue
                else:
                    bad=True
                    break
            if bad:continue
            return modulo
        
    def part_a(self):
        self.total=0
        for line in self.data:
            self.total+=self.calc_line(line)
        return self.total
        
    def part_b(self):
        self.oneline=''.join(self.data)
        return self.calc_line(self.oneline)
    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('04')
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

