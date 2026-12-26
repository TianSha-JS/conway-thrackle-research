"""Second census by ordered partitions and a reverse walk along labelled chains."""
from itertools import product, combinations
from collections import defaultdict

def census(n):
    U=set()
    # Take all ordered compositions and only then forget branch identities
    for i,j in product(range(1,n+1),repeat=2):
        k=n+1-i-j
        m,l=sorted((i,j))
        if m>=3 and 4 not in (m,l):
            if k==0:U.add(('w',m,l))
            if k>0 and m*l%2==0:U.add(('d',m,l,k))
        if k>0 and min(i+j,i+k,j+k)>=3 and 4 not in (i+j,i+k,j+k):
            U.add(('t',*sorted((i,j,k))))
    return {'_'.join(map(str,z)) for z in U}

def reconstruct(n,E,R):
    # Read the graph backwards by maximal chains through degree-two vertices.
    E=list(map(tuple,E));V=defaultdict(list);seen=set()
    assert len(E)==n+1
    for i,(u,v)in enumerate(E):
        assert u!=v and frozenset((u,v))not in seen
        seen.add(frozenset((u,v)))
        V[u].append(i);V[v].append(i)
    assert sorted(V)==list(range(n)) and min(map(len,V.values()))==2
    H=sorted(x for x in V if len(V[x])>2)
    assert H==sorted(R) and all(sorted(R[x])==V[x] for x in R)
    W=set();L=[];arm={}
    for u in H:
        for j in V[u]:
            if j in W:continue
            v=u;k=j;m=0
            while True:
                assert k not in W
                W.add(k);m+=1
                v=sum(E[k])-v
                if v in R:break
                k=sum(V[v])-k
            arm[u,j]=arm[v,k]=len(L)
            L.append((u,v,m))
    assert W==set(range(n+1))
    A=[p for u,v,p in L if u==v];B=[p for u,v,p in L if u!=v]
    if len(H)==1:
        assert len(A)==2 and not B
        Q=[arm[H[0],i]for i in R[H[0]]]
        alt=int(Q[0]==Q[2]);assert alt==A[0]*A[1]%2
        t=('w',*sorted(A));orb=alt
    elif A:
        assert len(A)==2 and len(B)==1 and not A[0]*A[1]%2
        t=('d',*sorted(A),B[0]);orb=0
    else:
        assert len(B)==3
        X,Y=([arm[u,i]for i in R[u]]for u in H)
        i=Y.index(X[0])
        orb=int(Y[i:]+Y[:i]!=X)
        assert (orb+sum(x*y for x,y in combinations(B,2)))%2==1
        t=('t',*sorted(B))
    return '_'.join(map(str,t)),orb
