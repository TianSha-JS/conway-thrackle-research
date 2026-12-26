"""Compact four-edge CNF for the local theorem. No primal topology arguments
are needed at the physical-clause audit: all spherical projections suffice.
"""
from itertools import combinations
from collections import Counter
from .separate import Encoder
from .local4 import rules,localgraph

def two(E,a,b,e,f):
    if any(len(set(E.E[a])&set(E.E[b])&set(E.E[t]))>0 for t in (e,f)):return
    C=E.C
    def orient(r,s):
        X=E.before(r,s,e);Y=E.before(r,s,f)
        same=-C.XOR(X,Y)
        if E.contact[r,e]==E.contact[r,f]: # distinct outside rays at the outer endpoint
            v,=set(E.E[r])&set(E.E[e])&set(E.E[f])
            R=E.at[v]
            i=R.index(r)
            order=1 if (R.index(e)-i)%len(R)<(R.index(f)-i)%len(R) else -1
        else:
            def left(t,u):
                if (r,t) not in E.s:return 1
                return C.XOR(E.s[r,t],C.XOR(u,E.before(t,r,s)))
            near=-C.XOR(X,E.before(r,e,f))
            order=C.mux(near,-left(e,X),left(f,Y))
        return X,same,order
    X,S,g=orient(a,b)
    Y,T,h=orient(b,a)
    positive=C.XOR(E.s[a,b],C.XOR(X,Y)) if (a,b) in E.s else 1
    L=C.AND(S,-C.XOR(positive,g))
    R=C.AND(T,C.XOR(positive,h))
    # chords of e,f meet precisely if the two central segments meet
    hit=-1
    if (e,f) in E.s:
        def inter(i,j):
            return C.XOR(E.before(i,a,j),E.before(i,b,j))
        hit=C.AND(inter(e,f),inter(f,e))
    C.eq(C.XOR(L,R),hit)

def table4(e,ix):
    E,R=localgraph(e,ix)
    tags,clauses,good,bad=rules(E,R,None,True)
    match=[None]
    for d in tags:
        key=tuple(ix[j] for j in d)
        match.append((e.s if len(d)==2 else e.less)[key])
    for cl in clauses:
        e.C.clauses.append(tuple(match[l] if l>0 else -match[-l] for l in cl))

def cut4(e,mode='full',tables=True):
    assert mode in ('full','edge','min','six','two')
    C=e.C
    q=Counter()
    for ix in combinations(range(e.m),4):
        k=sum((a,b) not in e.s for a,b in combinations(ix,2))
        if mode=='edge' and not k:continue
        if mode=='two' and k<2:continue
        lo=len(C.clauses)
        if tables and k>=2:table4(e,ix)
        else:
            if mode=='six':P=combinations(ix,2)
            else:
                a=max(ix,key=lambda i:sum((i,j) not in e.s for j in ix if j!=i))
                P=[(a,b) for b in ix if b!=a]
                if mode=='min' and not k:P=P[:1]
            for a,b in P:
                i,j=[x for x in ix if x not in (a,b)]
                two(e,a,b,i,j)
        if len(C.clauses)>lo:e.blocks.append((len(C.clauses),ix))
        q[k]+=len(C.clauses)-lo
    return q
