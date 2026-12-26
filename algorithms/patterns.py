"""Small direct checker. All orders are along oriented edges, all rotations CCW."""
from itertools import combinations, permutations
from collections import Counter, defaultdict

def cycle(k, v=0, base=1):
    vertices = [v, *range(base, base + k - 1), v]
    return list(zip(vertices, vertices[1:]))

class Pattern:
    def __init__(self, edges, orders, sign, rot=None):
        self.edges = [tuple(e) for e in edges]
        self.size = m = len(edges)
        self.orders = [list(row) for row in orders]
        self.positions = [{f:i for i,f in enumerate(row)} for row in orders]
        self.s = sign
        self.rot = defaultdict(list)
        for i, e in enumerate(edges):
            for x in e: self.rot[x].append(i)
        for v,r in (rot or {}).items():
            assert sorted(r)==self.rot[v]
            self.rot[v]=list(r)
        assert len({frozenset(e) for e in edges})==m and all(u!=v for u,v in edges)
        assert len(orders)==m
        for i,e in enumerate(edges):
            assert sorted(orders[i])==[j for j,f in enumerate(edges) if set(e).isdisjoint(f)]
            for j in orders[i]:
                assert self.s[i,j] in (-1,1) and self.s[i,j]==-self.s[j,i]

    def cut(self,r):
        x,y=self.edges[r]
        def side(e,sign):
            u,v=self.edges[e]
            return (e,u if self.s[e,r]==sign else v)
        def corner(v):
            ring=self.rot[v]
            k=ring.index(r)
            return [(e,self.edges[e][0]+self.edges[e][1]-v) for e in
                    reversed(ring[k+1:]+ring[:k])]
        ring=([side(e,1) for e in self.orders[r]] + corner(y) +
              [side(e,-1) for e in reversed(self.orders[r])] + corner(x))
        pos={p:i for i,p in enumerate(ring)}
        assert len(ring)==len(pos)==sum(len(es) for z,es in self.rot.items() if z not in (x,y))
        return ring,pos

    def K(self, r, cross=None):
        ring,pos=self.cut(r)
        L=len(ring)
        def inside(p,q,t):
            return 0 < (t-p)%L < (q-p)%L
        def hit(e,z,f):
            return (r not in self.positions[e] or
                    (self.edges[e][0]==z)==(self.positions[e][f]<self.positions[e][r]))
        def toward(e,z):
            return 1 if self.edges[e][1]==z else -1
        chords=[]
        for z,es in self.rot.items():
            if z in self.edges[r]: continue
            if cross is None:
                for a,b,c in combinations(es,3):
                    yield ('K1',r,z,a,b,c),int(inside(pos[a,z],pos[c,z],pos[b,z])),1
            for e,f in combinations(es,2):
                if cross is not None and (e<cross)!=(f<cross): continue
                chords.append((z,e,f))
        for (z,a,b),(w,c,d) in combinations(chords,2):
            if z==w or (cross is not None and (a<cross)==(c<cross)): continue
            lhs=0
            for e,dir1 in ((a,1),(b,-1)):
                for f,dir2 in ((c,1),(d,-1)):
                    if (e,f) in self.s and hit(e,z,f) and hit(f,w,e):
                        lhs+=self.s[e,f]*dir1*dir2*toward(e,z)*toward(f,w)
            rhs=inside(pos[a,z],pos[b,z],pos[c,w])-inside(pos[a,z],pos[b,z],pos[d,w])
            yield ('K2',r,z,a,b,w,c,d),lhs,rhs

    def T(self):
        # Build an undirected parity equation graph separately for each triangle.
        for z,es in self.rot.items():
            for a,b in combinations(es,2):
                for r in self.orders[a]:
                    if b not in self.positions[r]: continue
                    eq=defaultdict(list)
                    for e,(x,y) in enumerate(self.edges):
                        if e in (a,b,r): continue
                        u=('v',x) if x!=z else None
                        parity=0
                        for f in self.orders[e]+[None]:
                            if f==r:
                                p=self.positions[r]
                                parity^=(p[a]<p[e])!=(p[b]<p[e])
                            elif f in (a,b):
                                p=self.positions[f]
                                parity^=(p[e]<p[r])==(self.edges[f][0]==z)
                            else:
                                if f is None and y==z: break
                                v=('v',y) if f is None else ('c',min(e,f),max(e,f))
                                if u is not None:
                                    eq[u].append((v,parity))
                                    eq[v].append((u,parity))
                                u,parity=v,0
                    col={}
                    ok=True
                    for root in eq:
                        if root in col: continue
                        col[root]=0
                        stack=[root]
                        while stack:
                            u=stack.pop()
                            for v,p in eq[u]:
                                if v not in col:
                                    col[v]=col[u]^p
                                    stack.append(v)
                                elif col[v]!=col[u]^p: ok=False
                    yield ('T',z,a,b,r),int(ok),1

    def faces(self):
        # Darts (edge, position of segment, direction ±1), walk with face on left.
        alpha={}
        turn={}
        for e,row in enumerate(self.orders):
            for i in range(len(row)+1):
                for s in (-1,1): alpha[e,i,s]=(e,i,-s)
        def ccw(darts):
            for i,d in enumerate(darts): turn[d]=darts[i-1]
        for z,es in self.rot.items():
            ccw([(e,0,1) if self.edges[e][0]==z else (e,len(self.orders[e]),-1) for e in es])
        for (e,f),s in self.s.items():
            if e>f: continue
            i,j=self.positions[e][f],self.positions[f][e]
            # det(t_e,t_f) = sign(e,f).
            row=[(e,i+1,1),(f,j+1,1),(e,i,-1),(f,j,-1)]
            ccw(row if s==1 else row[::-1])
        assert turn.keys()==alpha.keys()
        seen=set()
        for dart in alpha:
            if dart in seen: continue
            face=[]
            d=dart
            while d not in seen:
                seen.add(d); face.append(d); d=turn[alpha[d]]
            assert d==dart
            yield face

    def genus(self):
        # Requires a connected planarization.
        chi=len(self.rot)-self.size-len(self.s)//2+sum(1 for f in self.faces())
        assert chi<=2 and chi%2==0
        return 1-chi//2

    def visits(self,part,other):
        val=0
        first={}
        for e in part:
            for f in self.orders[e]:
                if f in other:
                    val+=self.s[e,f]
                else:
                    key=tuple(sorted((e,f)))
                    if key in first: yield key,val-first[key]
                    else: first[key]=val
        yield 'closure',val
