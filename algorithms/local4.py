"""Propagation lemmas: exact projection on four edges with >=2 adjacent pairs.
Enumerate every choice of crossing order and sign on those four edges.
Coordinates for the projection are only the original sign and comparison wires.
"""
from .patterns import Pattern
from itertools import combinations,product,permutations
from collections import Counter
from functools import lru_cache

def table(E,R):
    """Local input descriptors and list of good bit vectors, using just Euler."""
    n=len(E)
    ind=[[j for j,g in enumerate(E) if set(f).isdisjoint(g)] for f in E]
    X=[(i,j) for i,row in enumerate(ind) for j in row if i<j]
    Y=[(i,j,k) for i,row in enumerate(ind) for j,k in combinations(row,2)]
    ok=[];bad=[]
    for P in product(*(permutations(row) for row in ind)):
        suffix=tuple(p[j]<p[k] for i,j,k in Y for p in [{h:v for v,h in enumerate(P[i])}])
        for signs in product((False,True),repeat=len(X)):
            s={k:1 if sign else -1 for k,sign in zip(X,signs)}
            s.update({(j,i):-s[i,j] for i,j in X})
            p=Pattern(E,P,s,dict(R))
            (bad if p.genus() else ok).append(signs+suffix)
    return X+Y,ok,bad

def project(ok,bad,n,limit=None,greedy=True):
    """Return clauses satisfied by every good row. Optionally remove redundant ones."""
    rows=ok+bad
    good=(1<<len(ok))-1
    allbits=(1<<len(rows))-1
    badbits=allbits^good
    masks=[sum(1<<j for j,row in enumerate(rows) if row[i]) for i in range(n)]
    M={i+1:allbits^mask for i,mask in enumerate(masks)}
    M.update({-(i+1):mask for i,mask in enumerate(masks)})
    candidates=[]
    def rec(i,cl,mask):
        if not (mask&badbits):return
        if not (mask&good):
            # If a shorter valid clause exists, this one is unnecessary.
            for k in range(len(cl)):
                m=good
                for j,x in enumerate(cl):
                    if k!=j: m &= M[x]
                if not m:return
            candidates.append((cl,mask));return
        if limit is not None and len(cl)>=limit:return
        for k in range(i,n+1):
            rec(k+1,cl+(k,),mask&M[k])
            rec(k+1,cl+(-k,),mask&M[-k])
    rec(1,(),allbits)
    if not greedy:return tuple(c for c,m in candidates)
    uncovered=badbits
    picked=[]
    while uncovered:
        cl,m=max(candidates,key=lambda p:((p[1]&uncovered).bit_count(),-len(p[0])))
        if not (m&uncovered):break
        picked.append(cl)
        uncovered &= ~m
    if limit is None: assert not uncovered
    return tuple(picked)

@lru_cache(maxsize=None)
def rules(E,R,limit,greedy):
    vars,ok,bad=table(E,R)
    return vars,project(ok,bad,len(vars),limit,greedy),len(ok),len(bad)

def localgraph(e,ix):
    ren={}
    E=tuple(tuple(ren.setdefault(v,len(ren)) for v in e.E[i]) for i in ix)
    R=tuple((w,tuple(ix.index(j) for j in e.at[v] if j in ix)) for v,w in ren.items()
            if len(e.at[v])>=3 and sum(j in ix for j in e.at[v])>=3)
    return E,R

def add4(e,greedy=True):
    counts=Counter()
    for ix in combinations(range(e.m),4):
        k=sum((a,b) not in e.s for a,b in combinations(ix,2))
        if k<2:continue
        E,R=localgraph(e,ix)
        vars,clauses,good,bad=rules(E,R,None,greedy)
        match=[None]
        for d in vars:
            key=tuple(ix[j] for j in d)
            match.append((e.s if len(d)==2 else e.less)[key])
        for cl in clauses:
            e.C.clauses.append(tuple(match[l] if l>0 else -match[-l] for l in cl))
        counts[(k,len(vars),good,bad,len(clauses))]+=1
    return counts
