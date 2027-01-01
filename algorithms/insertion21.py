"""Enumerate oriented spherical maps by inserting one simple edge at a time.
A slot h is the gap immediately clockwise after a dart leaving a vertex.
No canonicalization or quotient by reflections is used.
"""
from collections import Counter
from .patterns import Pattern

class Map:
    def __init__(self):
        # First edge 0->1.
        self.opp = [1,0]
        self.cw = [0,1]
        self.label = [0,0]
        self.direction = [1,-1]
        self.first = [0]
        self.ends = [(0,1)]
        self.slots = {0:0,1:1}
        self.sign = {}
        self.stats = Counter()

    def face(self,h):
        # The face traversed with the face on the left, from the slot h.
        start = h
        while True:
            d=self.cw[h]
            yield d
            h=self.opp[d]
            if h==start: return

    def cross(self,h,d,e):
        # Directed new edge e leaves slot h and crosses dart d left to right.
        o,r,w,g=self.opp,self.cw,self.label,self.direction
        p=len(o); q,D,E=p+1,p+2,p+3
        f=o[d]; j=w[d]
        o.extend((q,p,d,f))
        o[d]=D; o[f]=E
        r.extend((r[h],E,q,D)); r[h]=p
        w.extend((e,e,j,j)); g.extend((1,-1,-g[d],g[d]))
        self.sign[e,j]=g[d]
        self.sign[j,e]=-g[d]
        return E

    def undo_cross(self,h,d,e):
        o,r,w,g=self.opp,self.cw,self.label,self.direction
        p=len(o)-4; j=w[d]; f=o[-1]
        del self.sign[e,j],self.sign[j,e]
        o[d]=f; o[f]=d
        r[h]=r[p]
        del o[p:],r[p:],w[p:],g[p:]

    def line(self,h,k,e):
        # Last segment, either ends at a fresh vertex or in an existing slot k.
        p=len(self.opp); q=p+1
        self.opp.extend((q,p))
        self.cw.extend((self.cw[h],q if k is None else self.cw[k]))
        self.cw[h]=p
        if k is not None: self.cw[k]=q
        self.label.extend((e,e)); self.direction.extend((1,-1))
        return q

    def undo_line(self,h,k):
        self.cw[h]=self.cw[-2]
        if k is not None: self.cw[k]=self.cw[-1]
        del self.opp[-2:],self.cw[-2:],self.label[-2:],self.direction[-2:]

    def insert(self,u,v,slot=None,end=None):
        h=self.slots[u] if slot is None else slot
        k=self.slots.get(v) if end is None else end
        assert k!=h
        e=len(self.ends)
        mask=sum(1<<j for j,ab in enumerate(self.ends) if u not in ab and v not in ab)
        self.ends.append((u,v))
        self.first.append(len(self.opp))
        yield from self.follow(h,k,mask,e,v)
        self.first.pop()
        self.ends.pop()

    def follow(self,h,k,mask,e,v):
        self.stats[e]+=1
        if not mask:
            if k is None or self.cw[k] in self.face(h):
                q=self.line(h,k,e)
                if k is None: self.slots[v]=q
                yield q
                if k is None: del self.slots[v]
                self.undo_line(h,k)
            return
        for d in self.face(h):
            bit=1<<self.label[d]
            if mask & bit:
                t=self.cross(h,d,e)
                yield from self.follow(t,k,mask^bit,e,v)
                self.undo_cross(h,d,e)

    def pattern(self):
        order=[]
        for e,h in enumerate(self.first):
            row=[]
            while True:
                t=self.opp[h]
                a=self.cw[t]
                h=self.cw[a]
                if self.label[h]!=e or h==t: break
                row.append(self.label[a])
            order.append(row)
        rot={}
        for u,k in self.slots.items():
            a=[self.label[k]]
            h=self.cw[k]
            while h!=k:
                a.append(self.label[h]); h=self.cw[h]
            if len(a)>2: rot[u]=a[::-1]
        return Pattern(self.ends,order,self.sign.copy(),rot)
