"""CNF from the separation test in proofs/README.md, no T/K dependency.
Names on the input wires use edge indices starting at zero, signs are positive
when (first oriented edge, second oriented edge) is a positive frame.
"""
from itertools import combinations
from collections import defaultdict
from pathlib import Path
import hashlib

class CNF:
    def __init__(self):
        self.n=1
        self.gates={}
        self.clauses=[(1,)]
        self.inputs={}
        self.instructions=[]
    def wire(self,key):
        assert key not in self.inputs
        self.n+=1
        self.inputs[key]=self.n
        return self.n
    def clause(self,*ls):
        if 1 in ls: return
        out=[]
        for i in ls:
            if -i in out:return
            if i!=-1 and i not in out: out.append(i)
        self.clauses.append(tuple(out))
    def eq(self,a,b):
        if a!=b:
            self.clause(-a,b)
            self.clause(a,-b)
    def AND(self,a,b):
        if a==-1 or b==-1 or a==-b:return -1
        if a==1 or a==b:return b
        if b==1:return a
        if a>b:a,b=b,a
        k=('and',a,b)
        if k in self.gates:return self.gates[k]
        self.n+=1; x=self.n
        self.gates[k]=x
        self.instructions.append((x,k))
        self.clauses.extend([(-x,a),(-x,b),(x,-a,-b)])
        return x
    def XOR(self,a,b):
        if a==b:return -1
        if a==-b:return 1
        if abs(a)==1:return -a*b
        if abs(b)==1:return -b*a
        s=1 if (a>0)==(b>0) else -1
        a,b=sorted((abs(a),abs(b)))
        k=('xor',a,b)
        if k in self.gates:return s*self.gates[k]
        self.n+=1; x=self.n
        self.gates[k]=x
        self.instructions.append((x,k))
        self.clauses.extend([(-x,a,b),(-x,-a,-b),(x,a,-b),(x,-a,b)])
        return s*x
    def mux(self,sel,a,b):
        if a==b or sel==1:return a
        if sel==-1:return b
        if a==-b:return self.XOR(sel,b)
        if a==-1:return self.AND(-sel,b)
        if b==-1:return self.AND(sel,a)
        if a==1:return -self.AND(-sel,-b)
        if b==1:return -self.AND(sel,-a)
        if sel<0:sel,a,b=-sel,b,a
        k=('mux',sel,a,b)
        if k in self.gates:return self.gates[k]
        self.n+=1; x=self.n
        self.gates[k]=x
        self.instructions.append((x,k))
        self.clauses.extend([(-sel,-a,x),(-sel,a,-x),(sel,-b,x),(sel,b,-x)])
        return x
    def eval(self,mapping):
        v=[0]*(self.n+1);v[1]=1
        for k,x in self.inputs.items(): v[x]=1 if mapping[k] else -1
        def g(i):
            assert v[abs(i)]
            return v[abs(i)] if i>0 else -v[-i]
        for x,(op,*args) in self.instructions:
            a,b,*c=map(g,args)
            if op=='and':v[x]=min(a,b)
            elif op=='xor':v[x]=-a*b
            elif op=='mux':v[x]=b if a>0 else c[0]
            else:raise ValueError(op)
        return next((j for j,C in enumerate(self.clauses) if not any(g(i)>0 for i in C)),None)
    def save(self,path):
        h=hashlib.sha256()
        with open(path,'wb') as out:
            def write(line):
                b=(line+'\n').encode('ascii'); out.write(b); h.update(b)
            write(f'p cnf {self.n} {len(self.clauses)}')
            for C in self.clauses:write(' '.join(map(str,C))+' 0')
        return h.hexdigest()

class Encoder:
    def __init__(self,edges,rot=None):
        self.E=[tuple(e) for e in edges]
        self.m=m=len(edges)
        self.at=defaultdict(list)
        self.C=C=CNF()
        for i,uv in enumerate(edges):
            for v in uv:self.at[v].append(i)
        for v,r in (rot or {}).items():
            assert sorted(r)==self.at[v]
            self.at[v]=list(r)
        assert all(u!=v for u,v in edges) and len(set(map(frozenset,edges)))==m
        # contact[e,f] is one of -1 (tail), m (head), or the label f
        self.contact={}
        self.ind=[[] for e in edges]
        self.s={}
        self.less={}
        for e,(u,v) in enumerate(edges):
            for f,pair in enumerate(edges):
                if e==f:continue
                self.contact[e,f]= -1 if u in pair else m if v in pair else f
                if self.contact[e,f]==f:
                    self.ind[e].append(f)
                    if e<f:
                        self.s[e,f]=C.wire(('s',e,f))
                        self.s[f,e]=-self.s[e,f]
        for e,I in enumerate(self.ind):
            for f,g in combinations(I,2):
                self.less[e,f,g]=C.wire(('o',e,f,g))
                self.less[e,g,f]=-self.less[e,f,g]
        for e,I in enumerate(self.ind):
            for f,g,h in combinations(I,3):
                t=self.less[e,f,g],self.less[e,g,h],self.less[e,h,f]
                C.clauses.append(t); C.clauses.append(tuple(-i for i in t))
        self.blocks=[(len(C.clauses),'order')]
        self.tris=[]
    def before(self,e,f,g):
        a,b=self.contact[e,f],self.contact[e,g]
        assert a!=b
        if (e,f,g) in self.less:return self.less[e,f,g]
        return 1 if a<b else -1
    def add_triangles(self,mode='basis',full=True):
        # A parent must occur earlier. For more general edge lists use 'all'.
        if mode=='basis':
            for e in range(1,self.m):
                a=max(i for i in range(e) if (e,i) not in self.s)
                for f in range(e):
                    if a!=f:self.triangle((a,e,f),full)
        elif mode in ('hub','mix','over','rich'):
            for tri in combinations(range(self.m),3):
                k=sum((a,b) not in self.s for a,b in combinations(tri,2))
                branch=any(len(es)>2 and len(set(tri)&set(es))>=2 for es in self.at.values())
                if k:
                    root=max(i for i in range(tri[-1]) if (tri[-1],i) not in self.s) if mode=='rich' else -1
                    self.triangle(tri,branch or (mode!='hub' and k>=2) or
                                  (mode=='over' and tri[0]<3) or root in tri)
        else:
            assert mode in ('all','short','free')
            for tri in combinations(range(self.m),3):
                k=sum((a,b) not in self.s for a,b in combinations(tri,2))
                if mode=='free' or (mode=='all' and k>0) or (mode=='short' and k>=2):
                    self.triangle(tri,full)
        return self
    def triangle(self,T,full=True):
        if set.intersection(*(set(self.E[e]) for e in T)): return
        self.tris.append(T)
        C=self.C
        ext={};corn={};side={}
        walk={e:self.before(e,T[i-1],T[(i+1)%3]) for i,e in enumerate(T)}
        prev={e:T[i-1] for i,e in enumerate(T)}
        succ={e:T[(i+1)%3] for i,e in enumerate(T)}
        # At a turn from a into e the unused outward rays are to the left
        # iff the directed turn is negative.
        for e in T:
            a=prev[e]
            if (a,e) in self.s:
                ext[a,e]=C.XOR(self.s[a,e],C.XOR(walk[a],walk[e]))
                ext[a,e]=-ext[a,e]
                ext[e,a]=ext[a,e]
            else:
                z,=set(self.E[e])&set(self.E[a])
                corn[z]=(a,e)
        for e in T:
            a,b=prev[e],succ[e]
            for idx,v in enumerate(self.E[e]):
                if v in corn:continue
                first=ext.get((a,e),1)
                last=ext.get((e,b),1)
                assert v not in side
                side[v]=C.mux(walk[e],last,first) if idx else C.mux(walk[e],first,last)
        for v in self.at:
            if v not in side and v not in corn:
                side[v]=C.wire(('v',T,v))
        def at_endpoint(e,v):
            if v in side:return side[v]
            a,b=corn[v]
            cc=self.at[v]
            return 1 if (cc.index(e)-cc.index(b))%len(cc)<(cc.index(a)-cc.index(b))%len(cc) else -1
        cross={}
        for e,(u,v) in enumerate(self.E):
            if e in T:continue
            start=at_endpoint(e,u)
            end=at_endpoint(e,v)
            hits={}; far={}
            for f in T:
                if (e,f) not in self.s:continue
                a,b=prev[f],succ[f]
                ga=self.before(f,a,e)
                gb=self.before(f,b,e)
                hits[f]=C.XOR(ga,gb)
                left=ext.get((f,a),1);right=ext.get((f,b),1)
                # If a is before e and e is outside, e lies beyond both turns.
                # Select whichever of a,b is last or first.
                if (f,a) not in ext:far[f]=right
                elif (f,b) not in ext:far[f]=left
                else:far[f]=C.mux(C.XOR(ga,walk[f]),left,right)
            def shade(g):
                c=start
                for f,h in hits.items():
                    if f!=g:
                        c=C.XOR(c,h if g is None else C.AND(h,self.less[e,f,g]))
                return c
            C.eq(shade(None),end)
            for f,h in hits.items():
                before=C.mux(h,-C.XOR(self.s[e,f],walk[f]),far[f])
                C.eq(shade(f),before)
            if full:
                for g in self.ind[e]:
                    if g in T:continue
                    c=shade(g)
                    if g<e:C.eq(c,cross[g,e])
                    else:cross[e,g]=c
        self.blocks.append((len(C.clauses),T))
    def pattern(self,model):
        from .patterns import Pattern
        def val(x):return (x>0)==(abs(x) in model)
        ss={key:(1 if val(s) else -1) for key,s in self.s.items()}
        oo=[sorted(I,key=lambda f:sum(val(self.less[e,g,f]) for g in I if g!=f))
            for e,I in enumerate(self.ind)]
        return Pattern(self.E,oo,ss,self.at)
    def pin(self,p):
        for key,x in self.C.inputs.items():
            t,e,*z=key
            if t=='s':b=p.s[e,z[0]]>0
            elif t=='o':b=p.positions[e][z[0]]<p.positions[e][z[1]]
            else:continue
            self.C.clause(x if b else -x)
        return self

def wedge(m,n):
    from .patterns import cycle
    return cycle(m)+cycle(n,base=m),{0:[0,m-1,m,m+n-1]}

def build(edges,rot,mode='basis',full=True):
    return Encoder(edges,rot).add_triangles(mode,full)
