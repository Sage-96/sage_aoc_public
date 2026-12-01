from collections import defaultdict
class Computer:
    def __init__(self,inp=[],name='Computer',debug=False,debug_verbosity=0,
                 input_request_verbosity=False,output_request_verbosity=False,pause_after_each=False):
        self.memory=defaultdict(int)
        self.name=name
        self.debug=debug
        self.debug_verbosity=debug_verbosity
        self.input_request_verbosity=input_request_verbosity
        self.output_request_verbosity=output_request_verbosity
        self.load(inp)
        self.starting_state=self.memory.copy()
        self.pointer=0
        self.paused=False
        self.stopped=False
        self.outputs=[]
        self.awaiting_input=False
        self.pause_after_each=pause_after_each
        self.last_input=None
        
    
    def run(self):
        while not (self.paused or self.stopped):
            self.opcode=self.next_value()
            match self.opcode%100:
                case 1:
                    self.add()
                case 2:
                    self.mul()
                case 3:
                    self.in_()
                case 4:
                    self.out()
                case 5:
                    self.jnz()
                case 6:
                    self.jz()
                case 7:
                    self.setl()
                case 8:
                    self.sete()
                case 99:
                    self.hlt()
                    
                case _:
                    raise ValueError(f'{self.name}> ADDR[{self.pointer}]: Unexpected Opcode\n')
            if self.pause_after_each:
                self.paused=True
                self.dbp('{self.name}> PAUSEd AFTER INSTRUCTION')
            
    
    def load(self,code):
        for i,v in enumerate(code):
            self.memory[i]=v
            
    def reset(self):
        self.memory=self.starting_state.copy()
        self.pointer=0
        self.paused=False
        self.stopped=False
        self.outputs=[]
        self.awaiting_input=False
        return self
        
    def next_value(self):
        self.pointer+=1
        return self.memory[self.pointer-1]
    def params(self):
        opcode_str=f'{self.opcode:>05}'
        return int(opcode_str[2]),int(opcode_str[1]),int(opcode_str[0])
        
    ### OPCODE COMMANDS
    #1
    def add(self):
        param_l,param_r,_=self.params()
        l=self.next_value()
        r=self.next_value()
        
        if param_l==0:
            l_v=self.memory[l]
        else:
            l_v=l
        if param_r==0:
            r_v=self.memory[r]
        else:
            r_v=r
        o=self.next_value()
        o_v=o
        self.memory[o_v]=l_v+r_v
        
        self.dbp(f'''{self.name}> IP[{self.pointer-4}]: ADD {f"ADDR[{l}]" if param_l==0 else "IMM." if param_l==1 else "OTHER_PARAM[param_l]"}VAL{l_v}
 {f"ADDR[{r}]" if param_r==0 else "IMM." if param_r==1 else "OTHER_PARAM[param_r]"}VAL{r_v} -> ADDR[{o}]VAL{l_v+r_v}''')
    
    #2
    def mul(self):
        param_l,param_r,_=self.params()
        l=self.next_value()
        r=self.next_value()
        
        if param_l==0:
            l_v=self.memory[l]
        else:
            l_v=l
            
        if param_r==0:
            r_v=self.memory[r]
        else:
            r_v=r
        
        o=self.next_value()
        o_v=o
        self.memory[o_v]=l_v*r_v
        
        self.dbp(f'''{self.name}> IP[{self.pointer-4}]: MUL {f"ADDR[{l}]" if param_l==0 else "IMM." if param_l==1 else "OTHER_PARAM[param_l]"}VAL{l_v}
 {f"ADDR[{r}]" if param_r==0 else "IMM." if param_r==1 else "OTHER_PARAM[param_r]"}VAL{r_v} -> ADDR[{o}]VAL{l_v*r_v}''')

    
    #3
    def in_(self):
        self.paused=True
        self.awaiting_input=True
        if self.debug or self.input_request_verbosity:
            print(f'{self.name}> IP[{self.pointer}]: INPUT REQUESTED')
    def send_input(self,value):
        if not isinstance(value,int):
            raise TypeError('Inputs must be int')
        self.awaiting_input=False
        self.paused=False
        o=self.next_value()
        o_v=o
        self.memory[o_v]=value
        self.dbp(f'{self.name}> IP[{self.pointer-2}]: IN {value} -> ADDR[{o}]')
        self.run()
    
    #4
    def out(self):
        param_o,_,_=self.params()
        o=self.next_value()
        if param_o==0:o_v=self.memory[o]
        else:
            o_v=o
        self.outputs.append(o_v)
        self.dbp(f'{self.name}> IP[{self.pointer-2}]: OUT {f"ADDR[{o}]" if param_o==0 else "IMM." if param_o==1 else "OTHER_PARAM[param_o]"}VAL{o_v}')
        if self.output_request_verbosity:
            print(f'OUTPUT: {o_v}')
    
    #5
    def jnz(self):
        param_c,param_j,_=self.params()
        c=self.next_value()
        j=self.next_value()
        
        if param_c==0:c_v=self.memory[c]
        else:
            c_v=c 
        if param_j==0:j_v=self.memory[j]
        else:
            j_v=j
        if c_v!=0:
            self.dbp(f'''{self.name}> IP[{self.pointer-3}]: JNZ {f"ADDR[{c}]" if param_c==0 else "IMM." if param_c==1 else "OTHER_PARAM[param_c]"}VAL{c_v}: IP->{f"ADDR[{j}]" if param_j==0 else "IMM." if param_j==1 else "OTHER_PARAM[param_j]"}
VAL{j_v}''')
            self.pointer=j_v
        else:
            self.dbp(f'''{self.name}> IP[{self.pointer-3}]: JNZ {f"ADDR[{c}]" if param_c==0 else "IMM." if param_c==1 else "OTHER_PARAM[param_c]"}
VAL{c_v}: NO JUMP''')
        
    #6
    def jz(self):
        param_c,param_j,_=self.params()
        c=self.next_value()
        j=self.next_value()
        
        if param_c==0:c_v=self.memory[c]
        else:
            c_v=c 
        if param_j==0:j_v=self.memory[j]
        else:
            j_v=j
        if c_v==0:
            self.dbp(f'''{self.name}> IP[{self.pointer-3}]: JZ {f"ADDR[{c}]" if param_c==0 else "IMM." if param_c==1 else "OTHER_PARAM[param_c]"}
VAL{c_v}: IP->{f"ADDR[{j}]" if param_j==0 else "IMM." if param_j==1 else "OTHER_PARAM[param_j]"}VAL{j_v}''')
            self.pointer=j_v
        else:
            self.dbp(f'''{self.name}> IP[{self.pointer-3}]: JZ {f"ADDR[{c}]" if param_c==0 else "IMM." if param_c==1 else "OTHER_PARAM[param_c]"}
VAL{c_v}: NO JUMP''')
    
    #7
    def setl(self):
        param_l,param_r,_=self.params()
        l=self.next_value()
        r=self.next_value()
        
        if param_l==0:
            l_v=self.memory[l]
        else:
            l_v=l
        if param_r==0:
            r_v=self.memory[r]
        else:
            r_v=r
            
        o=self.next_value()
        o_v=o
        c_v=int(l_v<r_v)
        
        self.memory[o_v]=c_v
        
        self.dbp(f'''{self.name}> IP[{self.pointer-4}]: SETL {f"ADDR[{l}]" if param_l==0 else "IMM." if param_l==1 else "OTHER_PARAM[param_l]"}VAL{l_v}
 {f"ADDR[{r}]" if param_r==0 else "IMM." if param_r==1 else "OTHER_PARAM[param_r]"}VAL{r_v} -> ADDR[{o}]VAL{c_v}''')
    
    #8
    def sete(self):
        param_l,param_r,_=self.params()
        l=self.next_value()
        r=self.next_value()
        
        if param_l==0:
            l_v=self.memory[l]
        else:
            l_v=l
        if param_r==0:
            r_v=self.memory[r]
        else:
            r_v=r
            
        o=self.next_value()
        o_v=o
        c_v=int(l_v==r_v)
        
        self.memory[o_v]=c_v
        
        self.dbp(f'''{self.name}> IP[{self.pointer-4}]: SETE {f"ADDR[{l}]" if param_l==0 else "IMM." if param_l==1 else "OTHER_PARAM[param_l]"}VAL{l_v}
 {f"ADDR[{r}]" if param_r==0 else "IMM." if param_r==1 else "OTHER_PARAM[param_r]"}VAL{r_v} -> ADDR[{o}]VAL{c_v}''')

        
        
        
    #99
    def hlt(self):
        self.dbp(f'{self.name}> IP[{self.pointer-1}]: HLT')
        self.stopped=True
        
    def dbp(self,message):
        if self.debug:
            print(message.replace('\n',''))
        
    def get_outputs(self):
        return self.outputs
    
    def __getitem__(self,key):
        if isinstance(key,slice):
            if key.start<0 or key.stop<0:
                raise TypeError('slices must be positive')
            seq=[]
            for i in range(key.start,key.stop,key.step or 1):
                seq.append(self.memory[i])
            return seq
        elif isinstance(key,int) and key>=0:
            return self.memory[key]
        else:
            raise TypeError('indices must be positive integers or slices, not str')
    def __setitem__(self,key,value):
        if isinstance(key,int) and key>=0:
            self.memory[key]=value
        else:
            raise TypeError('indices must be positive integers')
if __name__=='__main__':"""




    inst=[
        1105,-1,80,1,
        
        0,0,1,0,
        0,0,0,0,
        0,0,0,0,
        99,0,4,4,0,0,
        
        1108,0,1,4,
        1108,0,1,5,
        1108,0,0,6,
        
        101,0,78,5,
        101,0,79,6,
        
        102,-1,6,7,
        7,5,6,12,
        1005,12,92,
        101,1,4,4,
        1,7,5,5,
        1105,1,46,
        
        4,76,4,77,
        99,0,0,0,
        0,0,0,0,
        0,0,0,3,
        103,78,
        1006,78,64,
        1108,0,0,74,
        1105,1,22,
        101,-2,4,75,
        1006,74,103,
        1,75,76,76,
        1007,75,1,73,
        1005,73,80,
        1,75,77,77,
        1108,0,1,74,
        101,0,75,78,
        1105,1,22
        
        ]
            
    '''c=Computer([
        1105,-1,32,1,
        0,0,1,0,
        0,0,0,0,
        0,0,0,0,
        99,0,4,4,
        
        1108,0,1,4,
        1108,0,1,5,
        1108,0,0,6,
        
        103,5,
        1006,5,16,
        103,6,
        1006,6,16,
        
        102,-1,6,7,
        7,5,6,12,
        1005,12,18,
        101,1,4,4,
        1,7,5,5,
        1105,1,46,
        
        0,0,0,0,
        0,0,0,0,
        0,0,0,0,
        0,0,0,3,
        
        
],debug=True)'''
    c=Computer(inst,debug=True)
    c.run()
    c.send_input(12)
    c.send_input(14)
    c.send_input(1969)
    c.send_input(100756)
    c.send_input(0)

    print(c.get_outputs())"""
c=Computer([3,15,3,16,1002,16,10,16,1,16,15,15,4,15,99,0,0],debug=True)