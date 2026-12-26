"""Audit every small projection clause directly by reconstructing rotation systems.
Uses no pattern library or subgraph writer. A dart is denoted by its origin
and the label of the oriented ray (+ for forward, - for backward, 1-based).
"""
from itertools import product,permutations,combinations
from functools import lru_cache
from collections import defaultdict

@lru_cache(maxsize=None)
def spherical(E,R):
    incident=defaultdict(list)
    n=len(E)
    for i,(u,v) in enumerate(E,1):
        incident[u].append(i)
        incident[v].append(-i)
    for u,order in R:
        incident[u]=[(i+1) if E[i][0]==u else -i-1 for i in order]
    pairs=[(i,k) for i,k in combinations(range(n),2) if not(set(E[i])&set(E[k]))]
    def cross(i,k):return (min(i,k),max(i,k))
    around=[[k for k in range(n) if cross(i,k) in pairs] for i in range(n)]
    count=0;truth=defaultdict(int)
    for perm in product(*(permutations(row) for row in around)):
        opposite={}
        for i,row in enumerate(perm):
            chain=[E[i][0]]+[cross(i,h) for h in row]+[E[i][1]]
            for u,v in zip(chain,chain[1:]):
                opposite[u,i+1]=(v,-i-1)
                opposite[v,-i-1]=(u,i+1)
        for bits in product((True,False),repeat=len(pairs)):
            cycles=incident.copy()
            for (i,k),b in zip(pairs,bits):
                # In CCW order the two forward rays are consecutive when positive.
                a=i+1; c=k+1 if b else -k-1
                cycles[i,k]=[a,c,-a,-c]
            succ={}
            for z,ray in cycles.items():
                for a,b in zip(ray,ray[1:]+ray[:1]):
                    succ[opposite[z,a]]=z,b
            faces=0
            while succ:
                d=next(iter(succ))
                while d in succ:d=succ.pop(d)
                faces+=1
            chi=len(cycles)-len(opposite)//2+faces
            assert chi<=2 and chi%2==0
            if chi!=2:continue
            for pair,b in zip(pairs,bits):
                if b:truth['s',*pair]|=1<<count
            for i,o in enumerate(perm):
                for a,b in combinations(o,2):
                    if a<b:truth['o',i,a,b]|=1<<count
            count+=1
    return (1<<count)-1,dict(truth)

def extra(stream,H,E,R,inp,info):
    bynum={v:k for k,v in inp.items()}
    n=0
    for line in stream:
        H.update(line)
        *cl,z=map(int,line.split())
        assert z==0
        names=[bynum[abs(i)] for i in cl]
        assert all(k[0] in ('s','o') for k in names)
        labels=sorted({j for key in names for j in key[1:]})
        assert 2<=len(labels)<=4
        def forced(L):
            ren={}
            edges=tuple(tuple(ren.setdefault(v,len(ren)) for v in E[i]) for i in L)
            rotations=tuple((ren[v],tuple(L.index(e) for e in row if e in L)) for v,row in R.items()
                            if sum(e in L for e in row)>2)
            mask,truth=spherical(edges,rotations)
            yes=0
            for lit,key in zip(cl,names):
                local=tuple([key[0]]+[L.index(i) for i in key[1:]])
                bits=truth.get(local,0)
                yes |= bits if lit>0 else mask^bits
            return yes==mask
        if not forced(labels):
            # A short clause can be a consequence of the presence of a fourth
            # edge whose variables projected out. Exhibit an actual subgraph.
            assert len(labels)<4
            candidates=(sorted(labels+list(gap)) for gap in
                        combinations([i for i in range(len(E)) if i not in labels],4-len(labels)))
            assert any(forced(L) for L in candidates
                       if sum(bool(set(E[i])&set(E[j])) for i,j in combinations(L,2))>=2), (cl,labels)
        n+=1
    info['small rotation systems']=n
    return n
