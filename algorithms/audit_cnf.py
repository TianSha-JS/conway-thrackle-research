"""Audit a DIMACS instance under an independent assignment from a drawing.
The writer supplies wire names, straight-line gate proposals, block boundaries.
We do not assume any clause was emitted correctly. Every physical clause must
be a transitivity, a truth-table tautology under its proposed gate assignment,
a consequence of a geometric equality (checked using canonical ROBDDs), or a
verified four-edge restriction. The last class is absent for all612.
No SAT calls. Run with asserts enabled.
"""
from itertools import combinations,product
from collections import defaultdict,Counter
from pathlib import Path
import sys, hashlib, time

class DD:
    def __init__(self):
        self.nodes=[(10**10,0,0),(10**10,1,1)]
        self.intern={}
        self.done={}
    def node(self,k,a,b):
        if a==b:return a
        t=(k,a,b)
        if t not in self.intern:
            self.intern[t]=len(self.nodes)
            self.nodes.append(t)
        return self.intern[t]
    def atom(self,k):return self.node(k,0,1)
    def ite(self,t,y,n):
        if t==1 or y==n:return y
        if t==0:return n
        if y==1 and n==0:return t
        k=t,y,n
        if k in self.done:return self.done[k]
        v=min(self.nodes[t][0],self.nodes[y][0],self.nodes[n][0])
        def branch(x,b):
            return self.nodes[x][b] if self.nodes[x][0]==v else x
        lo=self.ite(branch(t,1),branch(y,1),branch(n,1))
        hi=self.ite(branch(t,2),branch(y,2),branch(n,2))
        z=self.node(v,lo,hi)
        self.done[k]=z
        return z
    def neg(self,a):return self.ite(a,0,1)
    def xor(self,a,b):return self.ite(a,self.neg(b),b)
    def eq(self,a,b):return self.ite(a,b,self.neg(b))

def truth_clauses(gates):
    # For every gate, explicitly verify each clause claimed to be its definition.
    # Cache allowed sets as integer tuples. No trust in the emitter.
    byshape={}
    for x,desc in gates.items():
        op,*inp=desc
        assert all(0<abs(a)<x for a in inp)
        if op not in byshape:
            n=len(inp)
            ok=[]
            for bits in product((False,True),repeat=n):
                if op=='and':v=all(bits)
                elif op=='xor':v=bits[0]!=bits[1]
                elif op=='mux':v=bits[1] if bits[0] else bits[2]
                else:raise ValueError(op)
                ok.append(bits+(v,))
            good=set()
            for pat in product((-1,0,1),repeat=n+1):
                if all(any(s and (s>0)==b for s,b in zip(pat,row)) for row in ok):
                    good.add(tuple((i+1)*s for i,s in enumerate(pat) if s))
            byshape[op]=good
    return byshape

def taut(clause,x,gate,allow):
    # Gate inputs can repeat. Truth on independent slots is sufficient.
    op,*inp=gate
    slots=inp+[x]
    expr=[]
    for lit in clause:
        if lit in slots:expr.append(slots.index(lit)+1)
        elif -lit in slots:expr.append(-slots.index(-lit)-1)
        else:return False
    return tuple(sorted(expr,key=abs)) in allow[op]

class AuditBlock:
    def __init__(self,E,rot,inputs,gates,t):
        self.E=E
        self.rot=rot
        self.inp=inputs
        self.gates=gates
        self.t=t
        self.d=DD()
        self.val={1:1}
        self.allowed={1}
        self.obligations()
    def atom(self,*k):
        return self.d.atom(self.inp[k])
    def wire(self,i):
        if i<0:return self.d.neg(self.wire(-i))
        if i not in self.val:
            if i in self.gates:
                op,*ins=self.gates[i]
                a,b,*c=map(self.wire,ins)
                v={'and':lambda:self.d.ite(a,b,0),'xor':lambda:self.d.xor(a,b),
                   'mux':lambda:self.d.ite(a,b,c[0])}[op]()
            else:v=self.d.atom(i)
            self.val[i]=v
        return self.val[i]
    def pos(self,e,f):
        assert set(self.E[e]).isdisjoint(self.E[f])
        if e<f:return self.atom('s',e,f)
        return self.d.neg(self.pos(f,e))
    def earlier(self,e,f,g):
        # At most one contact can involve any specific endpoint here.
        assert f!=g and not (set(self.E[e])&set(self.E[f])&set(self.E[g]))
        a,b=self.E[e]
        if a in self.E[f] or b in self.E[g]:return 1
        if a in self.E[g] or b in self.E[f]:return 0
        if f<g:return self.atom('o',e,f,g)
        return self.d.neg(self.earlier(e,g,f))
    def obligations(self):
        # Traverse the chosen sides, allowing a fixed or reversed edge direction.
        # Store the outward sector on all unused continuations of a turn.
        d=self.d; E=self.E; t=self.t
        add=lambda u,v:self.allowed.add(d.eq(u,v))
        assert len(set(t))==3 and not set.intersection(*(set(E[i]) for i in t))
        ends={i:(t[k-1],t[(k+1)%3]) for k,i in enumerate(t)}
        forward={i:self.earlier(i,*ends[i]) for i in t}
        unused={}
        corner={}
        for i in t:
            j=ends[i][1]
            common=set(E[i])&set(E[j])
            if common:
                z,=common
                ring=self.rot.get(z,[l for l,uv in enumerate(E) if z in uv])
                rays=ring[ring.index(j):]+ring[:ring.index(j)]
                corner[z]={e:int(e in rays[1:rays.index(i)]) for e in ring if e not in t}
            else:
                # Choose the value 1 precisely at a right turn.
                s=self.pos(i,j)
                neg=d.neg(s)
                unused[i,j]=unused[j,i]=d.ite(forward[i],d.ite(forward[j],neg,s),
                                              d.ite(forward[j],s,neg))
        low={};high={}
        for i,(p,q) in ends.items():
            if (i,p) not in unused:low[i]=high[i]=unused.get((i,q),0)
            elif (i,q) not in unused:low[i]=high[i]=unused[i,p]
            else:
                low[i]=d.ite(forward[i],unused[i,p],unused[i,q])
                high[i]=d.ite(forward[i],unused[i,q],unused[i,p])
        def color(z,l):
            if z in corner:return corner[z][l]
            for i in t:
                if E[i][0]==z:return low[i]
                if E[i][1]==z:return high[i]
            return self.atom('v',t,z)
        points={}
        for edge,(x,y) in enumerate(E):
            if edge in t:continue
            hits={}
            for i,(a,b) in ends.items():
                if x in E[i] or y in E[i]:continue
                # Toggling when exactly one endpoint of the side is earlier.
                left=self.earlier(i,a,edge)
                right=self.earlier(i,b,edge)
                hits[i]=d.xor(left,right)
            for f,w in enumerate(E):
                if x in w or y in w:continue
                now=color(x,edge)
                for i in reversed(t):
                    if i!=f and i in hits:
                        earlier=self.earlier(edge,i,f)
                        now=d.ite(earlier,d.ite(hits[i],d.neg(now),now),now)
                if f in t:
                    # A hit has incoming color 1 for a left-to-right crossing.
                    z=d.ite(forward[f],self.pos(edge,f),self.pos(f,edge))
                    outside=d.ite(self.earlier(f,ends[f][1],edge),high[f],low[f])
                    add(now,d.ite(hits[f],z,outside))
                elif (f,edge) in points:add(now,points[f,edge])
                else:points[edge,f]=now
            end=color(x,edge)
            for h in hits.values():end=d.ite(h,d.neg(end),end)
            add(end,color(y,edge))
    def require(self,cl):
        assert len(cl) in (1,2), (self.t,cl)
        # For l∨r, the stronger equality l ≠ r suffices.
        v=self.wire(cl[0])
        if len(cl)==2:v=self.d.xor(v,self.wire(cl[1]))
        assert v in self.allowed,(self.t,cl,v)

def audit(path,E,R,manifest):
    assert __debug__
    t0=time.monotonic()
    inp=manifest.C.inputs
    gates=dict(manifest.C.instructions)
    used=set(inp.values())
    assert len(used)==len(inp) and len(gates)==len(manifest.C.instructions)
    assert used.isdisjoint(gates) and (used | set(gates))==set(range(2,manifest.C.n+1))
    for v in set(sum((list(uv) for uv in E),[])):
        incident=[i for i,uv in enumerate(E) if v in uv]
        if len(incident)>2:assert sorted(R[v])==incident
    allow=truth_clauses(gates)
    trans={(1,)}
    for i,f in enumerate(E):
        I=[j for j,g in enumerate(E) if set(f).isdisjoint(g)]
        for a,b,c in combinations(I,3):
            u,v,w=inp['o',i,a,b],inp['o',i,b,c],inp['o',i,a,c]
            trans.update([(u,v,-w),(-u,-v,w)])
    info=Counter()
    H=hashlib.sha256()
    with open(path,'rb') as stream:
        header=next(stream)
        H.update(header)
        magic,cnf,n,total=header.split()
        assert (magic,cnf,int(n))==(b'p',b'cnf',manifest.C.n)
        j=0
        for end,tag in manifest.blocks:
            if tag!='order':block=AuditBlock(E,R,inp,gates,tag)
            while j<end:
                line=next(stream)
                H.update(line)
                row=tuple(map(int,line.split()))
                j+=1
                assert row[-1]==0 and all(0<abs(x)<=int(n) for x in row[:-1])
                cl=row[:-1]
                if tag=='order':
                    assert cl in trans
                    info['transitive or unit']+=1
                    continue
                x=max(map(abs,cl))
                if x in gates and taut(cl,x,gates[x],allow):
                    info['gate']+=1
                else:
                    block.require(cl)
                    info['geometric']+=1
        if j<int(total):
            from .audit_four import extra
            j+=extra(stream,H,E,R,inp,info)
        assert j==int(total) and stream.read()==b''
    print('AUDIT PASS',path,H.hexdigest(),j,dict(info),'seconds',round(time.monotonic()-t0,3))
