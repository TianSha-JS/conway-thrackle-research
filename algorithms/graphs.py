"""Cycle, handcuff, and theta graphs, labeled and directed in path order.
p,q,l and a,b,c are numbers of EDGES. 'w', 'd', 't' denote wedge, dumbbell
and theta, with the parity-allowed representative of the rotation orbits.
"""
from itertools import combinations_with_replacement
from dataclasses import dataclass
from .patterns import cycle

@dataclass(frozen=True,order=True)
class Case:
    kind:str
    dims:tuple
    @property
    def name(self):return self.kind+'_'+'_'.join(map(str,self.dims))
    @property
    def n(self):return sum(self.dims)-1
    @property
    def orbit(self):
        if self.kind=='w':return self.dims[0]*self.dims[1]%2
        if self.kind=='t':
            a,b,c=self.dims
            return 1-(a*b+b*c+c*a)%2
        return 0
    def make(self,orbit=None):
        k=self.orbit if orbit is None else orbit
        if self.kind=='w':
            p,q=self.dims
            E=cycle(p)+cycle(q,base=p)
            R={0:[0,p,p-1,p+q-1] if k else [0,p-1,p,p+q-1]}
        elif self.kind=='d':
            p,q,l=self.dims
            tail=p+l-1
            trail=[0]+list(range(p,tail+1))
            E=cycle(p)+list(zip(trail,trail[1:]))+cycle(q,tail,tail+1)
            a=p+l
            R={0:[0,p-1,p],tail:[a-1,a+q-1,a] if k else [a-1,a,a+q-1]}
        elif self.kind=='t':
            E=[]
            init=[];last=[]
            u=2
            for length in self.dims:
                path=[0]+list(range(u,u+length-1))+[1]
                u+=length-1
                init.append(len(E))
                E.extend(zip(path,path[1:]))
                last.append(len(E)-1)
            R={0:init,1:[last[0],last[2],last[1]] if k else last}
        else:raise ValueError(self.kind)
        assert len(E)==self.n+1 and set(sum((list(f) for f in E),[]))==set(range(self.n))
        assert len(set(map(frozenset,E)))==len(E)
        return E,R

def parse(s):
    kind,*ds=s.split('_')
    c=Case(kind,tuple(map(int,ds)))
    assert c in listing(c.n)
    return c

def listing(n):
    pairs=combinations_with_replacement([i for i in range(3,n) if i!=4],2)
    for p,q in pairs:
        l=n+1-p-q
        if l==0:yield Case('w',(p,q))
        elif l>0 and p*q%2==0:yield Case('d',(p,q,l))
    for a,b,c in combinations_with_replacement(range(1,n),3):
        if a+b+c!=n+1 or b==1 or 4 in (a+b,b+c,c+a):continue
        yield Case('t',(a,b,c))
