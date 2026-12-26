"""Strengthen every one-adjacency quartet with greedy length-six projections.
The same physical audit covers every clause.
"""
from .cut4 import two,table4,localgraph,rules,combinations,Counter

def alt(e,mode):
    assert mode=='full'
    counts=Counter()
    for ix in combinations(range(e.m),4):
        k=sum((a,b) not in e.s for a,b in combinations(ix,2))
        start=len(e.C.clauses)
        if k>=2:table4(e,ix)
        else:
            pivot=max(ix,key=lambda a:(sum((a,b) not in e.s for b in ix if b!=a),
                                      sum(len(e.at[v]) for v in e.E[a]),a))
            for b in ix:
                if pivot!=b:two(e,pivot,b,*(i for i in ix if i!=pivot and i!=b))
            if k:
                tags,clauses,_,_=rules(*localgraph(e,ix),6,True)
                match=[0]
                for t in tags:
                    key=tuple(ix[i] for i in t)
                    match.append((e.s if len(t)==2 else e.less)[key])
                for row in clauses:
                    e.C.clauses.append(tuple(match[i] if i>0 else -match[-i] for i in row))
        if len(e.C.clauses)!=start:e.blocks.append((len(e.C.clauses),ix))
        counts[k]+=len(e.C.clauses)-start
    return counts
