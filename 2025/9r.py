import sys
sys.path.append('../')
import utils.tools as tools
from typing import Any
import unittest
from itertools import combinations
import numpy as np
from PIL import Image

class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
            tools.TestData(Solution(tools.mimicProcess('''7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
'''
,mode='linesplit',splitval=',',ints=True),True),50,24)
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
        self.data=list(map(tuple,self.data))
        self.points={p:True for p in self.data}
        self.pairs=list(combinations(self.data,2))
        self.areas={p:abs((p[0][0]-p[1][0])+1)*(abs(p[0][1]-p[1][1])+1) for p in self.pairs}
        return max(self.areas.values())
    
    def part_b(self):
        
        max_x=max([c[1] for c in self.data])+1
        max_y=max([c[0] for c in self.data])+1
        print("Hold for array")
        self.tiles=np.full((max_x+2,max_y+2),0,dtype='uint8')
        print('Array built')
        
        self.up={}
        self.down={}
        self.horiz={}
        facing={(1,0):self.horiz,(0,1):self.down,(-1,0):self.horiz,(0,-1):self.up}
        for i,(x,y) in enumerate(self.data):
            ox,oy=x,y
            if self.points.get((x+1,y+1)) or self.points.get((x+1,y-1)):
                print('Diag')
            if self.points.get((x-1,y+1)) or self.points.get((x-1,y-1)):
                print('Diag')
            if self.debug:print(i)
            if i==len(self.data)-1:
                i=-1
            nx,ny=self.data[i+1]
            
            dx=tools.sign(nx-x)
            dy=tools.sign(ny-y)
            x+=dx
            y+=dy
            facing[(dx,dy)][ox,oy]=True
            
            while (x,y)!=(nx,ny):
                
                if dy==0:#horiz
                    if self.points.get((x,y+1)) or self.points.get((x,y-1)):
                        print("Adjacent")
                elif dx==0:#vert
                    if self.points.get((x+1,y)) or self.points.get((x-1,y)):
                        print("Adjacent")
                    
                facing[(dx,dy)][x,y]=True
                self.points[(x,y)]=True
                x+=dx
                y+=dy
            facing[(dx,dy)][x,y]=True
        
        for x,y in self.points.keys():
            self.tiles[y,x]=1

        
        
        for i,(x,y) in enumerate(self.up.keys()):
            if i%1000==0:print(f'{i}/{len(self.up.keys())}')
            if self.tiles[y,x+1]==1:
                if self.debug:print('skip')
                continue
            while not self.down.get((x,y)):
                x+=1
                self.tiles[y,x]=1
        print('done with array')
                
            
        
        for i,(pair,a) in enumerate(sorted(self.areas.items(),key=lambda p:p[1],reverse=True)):
            bad=False
            
            if self.debug:print(f'{i}/{len(self.areas)}:{pair}')
            elif i%1000==0:print(f'{i}/{len(self.areas)}')
            
            ys=(pair[0][0],pair[1][0])
            xs=(pair[0][1],pair[1][1])
            lx,hx=min(xs),max(xs)
            ly,hy=min(ys),max(ys)
            

            
            if not self.tiles[lx,ly]==1:
                bad=True
                if self.debug:print(f'{pair}: missing corner ({ly},{lx})')
            if not self.tiles[hx,hy]==1:
                bad=True
                if self.debug:print(f'{pair}: missing corner ({hy},{hx})')
            if not self.tiles[lx,hy]==1:
                bad=True
                if self.debug:print(f'{pair}: missing corner ({hy},{lx})')
            if not self.tiles[hx,ly]==1:
                bad=True
                if self.debug:print(f'{pair}: missing corner ({ly},{lx})')
            if bad:
                continue
            x,y=lx,ly
            while x<hx:
                if not self.tiles[x,y]==1:
                    
                    if self.debug:print(f'Missing {y},{x}')
                    bad=True
                    break
                x+=1
            if bad:
                continue
            
            while y<hy:
                if not self.tiles[x,y]==1:
                    if self.debug:print(f'Missing {y},{x}')
                    bad=True
                    break
                y+=1
            if bad:
                continue
            
            
            x,y=lx,ly
            while y<hy:
                if not self.tiles[x,y]==1:
                    
                    if self.debug:print(f'Missing {y},{x}')
                    
                    bad=True
                    break
                y+=1
            if bad:
                continue
            while x<hx:
                if not self.tiles[x,y]==1:
                    
                    if self.debug:print(f'Missing {y},{x}')
                    bad=True
                    break
                x+=1
            if bad:
                continue

                    
            
            print(f'{pair}: Success')
            return a
                
            
            
            
            
            
        
            
        
                

    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('09',mode='linesplit',splitval=',',ints=True)
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)


