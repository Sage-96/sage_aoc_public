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
            tools.TestData(Solution(tools.mimicProcess('''107,101
111,101
111,107
109,107
109,105
102,105
102,103
107,103
'''
,mode='linesplit',splitval=',',ints=True),True),50,24),
            
            tools.TestData(Solution(tools.mimicProcess('''4,10
7,10
7,7
10,7
10,4
13,4
13,1
35,1
35,3
37,3
37,9
40,9
40,12
43,12
43,14
46,14
46,19
48,19
48,34
43,34
43,37
40,37
40,40
37,40
37,43
31,43
31,48
13,48
13,45
7,45
7,42
4,42
4,36
1,36
1,30
21,30
21,24
1,24
1,16
4,16
'''
,mode='linesplit',splitval=',',ints=True),True),1360,476)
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
        min_x=min([c[1] for c in self.data])-1
        min_y=min([c[0] for c in self.data])-1
        #self.data=[(p[0]-min_y,p[1]-min_x) for p in self.data]

        
        self.pairs=list(combinations(self.data,2))
        self.areas={p:abs((p[0][0]-p[1][0])+1)*(abs(p[0][1]-p[1][1])+1) for p in self.pairs}
        return max(self.areas.values())
    def part_b(self):
        palette=[240,240,240,   204,76,76,   153,153,153,    242,178,204,   127,204,25, 127,102,76, 242,178,51]+([0]*(768-21))

        max_x=max([c[1] for c in self.data])+1
        max_y=max([c[0] for c in self.data])+1
        
        min_x=min([c[1] for c in self.data])
        min_y=min([c[0] for c in self.data])
        print("Hold for array")
        self.tiles=np.full((max_x+1,max_y+1),3,dtype='uint8')
        print('Array built')

        
        '''
        for i,(y,x) in enumerate(self.data):
            self.tiles[x,y]=1
        '''
        
        horiz=[]
        for i,(y,x) in enumerate(self.data):
            if i==len(self.data)-1:
                i=-1
            ny,nx=self.data[i+1]
            
            dy=tools.sign(ny-y)
            dx=tools.sign(nx-x)
            
            if y!=ny:
                horiz.append((y,ny,x))
                continue
            
            if dx==-1:m=1
            elif dx==1:m=1
            self.tiles[x,y]=m
            while x!=nx:
                x+=dx
                self.tiles[x,y]=m
        


        '''
        for r,row in enumerate(self.tiles):
            if r%1000==0:print(f'{r}/{self.tiles.shape[0]}')
            
            up_indices=list(map(int,np.where(row==1)[0]))
            down_indices=list(map(int,np.where(row==2)[0]))

            if up_indices:
                if down_indices[0]<up_indices[0]:print('Down first')
            i=0
            while up_indices:
                if i>0 and self.debug:print('split')
                nxt=up_indices.pop(0)
                down_indices=[x for x in down_indices if x>nxt]
                nxt_d=down_indices.pop(0)
                self.tiles[r,nxt+1:nxt_d]=3
                up_indices=[x for x in up_indices if x>nxt_d]
                i+=1
        '''
        for y1,y2,x in horiz:
            dy=tools.sign(y1-y2)
            y=y2
            while y!=y1:
                y+=dy
                self.tiles[x,y]=1
        first=True
            
        '''if self.debug:
            print('image')
            t=Image.fromarray(self.tiles)
            t.putpalette(palette)
            t.show()
            t.close()'''
        
        
        if min_y>=2:
            self.tiles[0:max_x+1,0:min_y-1]=5

        if min_x>=2:
            self.tiles[0:min_x-1,0:max_y+1]=6
        
        for r,row in enumerate(self.tiles):
            if r<min_x-1:
                continue
            walls=list(map(int,np.where(row==1)[0]))
            lefts=[]
            rights=[]
            if walls:
                lefts.append(walls[0])
                rights.append(walls[-1])
            if r>0:
                prev_walls=list(map(int,np.where(self.tiles[r-1]==1)[0]))
                if prev_walls:
                    lefts.append(prev_walls[0])
                    rights.append(prev_walls[-1])
                
            if r<max_x:
                next_walls=list(map(int,np.where(self.tiles[r+1]==1)[0]))
                if next_walls:
                    lefts.append(next_walls[0])
                    rights.append(next_walls[-1])
            left=min(lefts)
            right=max(rights)
            if first:
                start_flood=(left-1,r)
            if min_y<2:min_y=2
            self.tiles[r,min_y-2:left-1]=0
            self.tiles[r,right+2:max_y+1]=0
            first=False
        self.tiles[start_flood[1],start_flood[0]]=10
        
        if self.debug:
            print('image')
            t=Image.fromarray(self.tiles)
            t.putpalette(palette)
            t.show()
            t.close()
        print('Flooding')
        
        '''
        for (ox,oy),v in np.ndenumerate(self.tiles):
            if v==0:
                x=ox
                y=oy
                print(ox,oy,v)
                dx=-1
                prev=self.tiles[x,y]
                rt=0
                while x>0:
                    x+=dx
                    nxt=self.tiles[x,y]
                    if nxt==1:
                        rt+=1
                    elif nxt==2 and (prev==0 or prev==3):
                        rt+=1
                    prev=nxt
                if rt%2==1:
                    self.tiles[ox,oy]=3
                    print(rt)'''
        
        '''if (self.tiles[x,y+1]==0 and self.tiles[x+1,y]==0) or (self.tiles[x,y-1]==0 and self.tiles[x-1,y]==0):
            flood_checks=[(y+1,x+1),(y-1,x-1)]
        else:
            flood_checks=[(y+1,x-1),(y-1,x+1)]
        
        
        
        check=flood_checks[0]
        print(check)'''
        
        y,x=(min_y+1,min_x+1)
        
        queue=[start_flood]
        done=[]
        i=0
        while queue:
            pt=queue.pop(0)
            y,x=pt
            if (x<max_x and
                 self.tiles[x+1,y]==3 and
                (y,x+1) not in queue):
                queue.append((y,x+1))
            if (x>0 and
                 self.tiles[x-1,y]==3 and
                (y,x-1) not in queue):
                queue.append((y,x-1))
            if (y<max_y and 
                 self.tiles[x,y+1]==3 and
                (y+1,x) not in queue):
                queue.append((y+1,x))
            if (y>0 and
                 self.tiles[x,y-1]==3 and
                (y-1,x) not in queue):
                queue.append((y-1,x))
            
            self.tiles[x,y]=0
            i+=1
            if i%1000000==0:print(len(queue),i)
            if (x-min_x+1)%2500==0 and (y-min_y+1)%2500==0:
                print(f'{x-min_x+1}/{max_x-min_x},{y-min_y+1}/{max_y-min_y}')
        for y,x in done:
            self.tiles[x,y]=0
        print('Flooding done')
        
        
        if self.debug:
            print('image')
            t=Image.fromarray(self.tiles)
            t.putpalette(palette)
            t.show()
            t.close()
        
        
        '''
        self.corner_ranges={}
        for pt in self.data:
            y,x=pt
            ty,tx=pt
            
            while self.tiles[tx,ty]!=0:
                ty+=1
            y_max=ty-1
            ty=y
            while self.tiles[tx,ty]!=0:
                ty-=1
            y_min=ty+1
            ty=y
            
            while self.tiles[tx,ty]!=0:
                tx+=1
            x_max=tx-1
            tx=x
            while self.tiles[tx,ty]!=0:
                tx-=1
            x_min=tx+1
            tx=x
            self.corner_ranges[pt]=(range(y_min,y_max+1),range(x_min,x_max+1))
        
        def validate(p):
            l,r=p
            if l[0] not in self.corner_ranges[r][0]:return False
            if r[0] not in self.corner_ranges[l][0]:return False
            if l[1] not in self.corner_ranges[r][1]:return False
            if r[1] not in self.corner_ranges[l][1]:return False
            return True
        
        disp=self.data.copy()
        
        self.trimmed_pairs=[]
        while disp:
            l=disp.pop(0)
            for r in disp:
                if l[0] not in self.corner_ranges[r][0]:continue
                if r[0] not in self.corner_ranges[l][0]:continue
                if l[1] not in self.corner_ranges[r][1]:continue
                if r[1] not in self.corner_ranges[l][1]:continue
                self.trimmed_pairs.append((l,r))
        

        
        
        
        self.trimmed_areas={k:v for k,v in self.areas.items() if k in self.trimmed_pairs}
        '''
        for i,(pair,a) in enumerate(sorted(self.areas.items(),key=lambda p:p[1],reverse=True)):
            bad=False
            ys=[pair[0][0],pair[1][0]]
            xs=[pair[0][1],pair[1][1]]
            
            tl_corner=(min(xs),min(ys))
            br_corner=(max(xs),max(ys))
            tx,ty=tl_corner
            bx,by=br_corner
            if i%100==0:print(f'{i}/{len(self.pairs)} : {a}')
            #if 0 not in self.tiles[min(xs):max(xs)+1,min(ys):max(ys)+1]: return a
            #for x in range(tx,bx+1):
                #if x%10000==0:print(x)
            #    if 0 in self.tiles[x,ty:by+1]:
             #       bad=True
            #        break
            #if bad:continue
            #print(a)
            #return a
            
            if 0 in self.tiles[tx,ty:by+1] or 0 in self.tiles[bx,ty:by+1]:
                continue
            if 0 in self.tiles[tx:bx+1,ty] or 0 in self.tiles[tx:bx+1,by]:
                continue
            
            while tx<bx:
                tx+=1
                if self.tiles[tx,ty]==0:
                    bad=True
                    break
            if bad:continue
            tx,ty=tl_corner
            
            while ty<by:
                ty+=1
                if self.tiles[tx,ty]==0:
                    bad=True
                    break
            if bad:continue
            tx,ty=tl_corner
        
            while bx>tx:
                bx-=1
                if self.tiles[bx,by]==0:
                    bad=True
                    break
            if bad:continue
            bx,by=br_corner
            while by>ty:
                by-=1
                if self.tiles[bx,by]==0:
                    bad=True
                    break
            if bad:continue
            bx,by=br_corner
            
            
            print(pair)
            return(a)
            
            if 0 not in self.tiles[min(xs):max(xs)+1,min(ys):max(ys)+1]: return a
                

    
if __name__=='__main__':
    result=unittest.main(verbosity=1,exit=False).result
    if result.wasSuccessful():
        inp=tools.process('09',mode='linesplit',splitval=',',ints=True)
        print('\n\n')
        sol=Solution(inp)
        tools.output(sol.part_a_solution,sol.part_b_solution)

