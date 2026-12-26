"""Optional thinned separation lists and minimal-counterexample clauses.
No change to the earlier certificate generator. All modes are relaxations.
"""
from .separate import Encoder
from itertools import combinations,permutations
from pathlib import Path
from collections import defaultdict
from hashlib import sha256

def encodelist(E,R,mode,full=True):
    e=Encoder(E,R)
    if mode in ('rich','all','basis','mix','short','hub'):
        return e.add_triangles(mode,full)
    assert mode in ('thin','corners','chain','sparse')
    # Relabel the priority order only to select triangles. Never change
    # input labels or use a permutation to remove assignment orbits.
    seeds=sorted(range(len(E)),key=lambda i:-sum(len(e.at[v]) for v in E[i]))
    seq=[];parent={}
    while seeds:
        r=next(k for k in seeds if not seq or any((a,k) not in e.s for a in seq))
        if seq:parent[r]=next(a for a in reversed(seq) if (a,r) not in e.s)
        seq.append(r);seeds.remove(r)
    for T in combinations(range(len(E)),3):
        k=sum((u,v) not in e.s for u,v in combinations(T,2))
        if not k:continue
        branch=any(len(row)>=3 and sum(i in row for i in T)>=2 for row in e.at.values())
        if mode=='chain':
            z=max(T,key=seq.index)
            basis=parent[z] in T
        else:
            z=max(T)
            basis=max((i for i in range(z) if (i,z) not in e.s),default=-1) in T
        keep=branch or k>=2 or basis
        if mode=='corners' and not (branch or k>=2):continue
        if mode=='sparse' and not keep:continue
        e.triangle(T,keep if mode not in ('thin','sparse') else (basis or k>=2))
    return e

def reduction(e):
    """For each eligible 3-path, require a vertex on the non-tail side.
    Input T is oriented according to the increasing cyclic order of labels.
    This function has no side effects.
    """
    for T in e.tris:
        pts=set(v for h in T for v in e.E[h])
        if len(pts)!=4:continue
        for k,a in enumerate(T):
            b=T[(k+1)%3];c=T[(k+2)%3]
            if (c,a) not in e.s or (a,b) in e.s or (b,c) in e.s:continue
            u,v=e.E[b]
            if any(len(e.at[w])!=2 for w in (u,v)):continue
            ends=pts-{u,v}
            if any(set(h)==ends for h in e.E):continue
            fwdA=int(e.E[a][1] in (u,v))
            fwdC=int(e.E[c][0] in (u,v))
            outer=-e.s[c,a] if fwdA==fwdC else e.s[c,a]
            y=[e.C.inputs['v',T,w] for w in e.at if w not in pts]
            yield T,(outer,*y)
            yield T,(-outer,*[-k for k in y])

def validreductions(E,inp):
    """Independent interface: enumerate centered paths, orient by walking
    from the first endpoint to the last, then handle either triangle order.
    """
    incident=defaultdict(list)
    for i,h in enumerate(E):
        for w in h:incident[w].append(i)
    allows={}
    for b,(u,v) in enumerate(E):
        if len(incident[u])!=2 or len(incident[v])!=2:continue
        a,=[i for i in incident[u] if i!=b]
        c,=[i for i in incident[v] if i!=b]
        x,=[w for w in E[a] if w!=u]
        y,=[w for w in E[c] if w!=v]
        if x==y or set(incident[x])&set(incident[y]):continue
        T=tuple(sorted((a,b,c)))
        outside=sorted(set(incident)-{u,v,x,y})
        if any(('v',T,h) not in inp for h in outside):continue
        C=[inp['v',T,h] for h in outside]
        # Let the raw sign of the increasing pair be positive. In the
        # (a,b,c) traversal the turn c->a is a left turn iff pos is true.
        pos=(c<a)
        if E[c]!=(v,y):pos=not pos
        if E[a]!=(x,u):pos=not pos
        # A left turn puts the unused two rays on the right. Under reverse
        # triangle direction all side labels complement.
        if T[(T.index(b)+1)%3]!=c:pos=not pos
        var=inp['s',min(a,c),max(a,c)]
        for sign in (True,False):
            interior=pos==sign
            row=[-var if sign else var]+[w if interior else -w for w in C]
            allows[frozenset(row)]=dict(path=(x,u,v,y),edges=(a,b,c),positive=sign)
    return allows

def add_reduction(e):
    checked=validreductions(e.E,e.C.inputs)
    keys=[]
    for _,row in reduction(e):
        assert frozenset(row) in checked
        keys.append(checked[frozenset(row)])
        e.C.clauses.append(row)
    return keys

def audit_plus(path,E,R,e,plus):
    """Stream a literal prefix from the physical file into the standard
    geometric checker, then independently check every remaining clause.
    """
    from .audit_cnf import audit
    if not plus:
        audit(path,E,R,e)
        return
    allows=validreductions(E,e.C.inputs)
    checks=plus['reduction']
    h=sha256()
    with open(path,'rb') as f:
        head=next(f);h.update(head)
        a,b,n,m=head.split()
        assert (a,b,n)==(b'p',b'cnf',str(e.C.n).encode())
        m=int(m)
        prefix=m-len(checks)
        assert prefix>0
        out=path.with_suffix('.prefix.cnf')
        with out.open('wb') as g:
            g.write(f'p cnf {e.C.n} {prefix}\n'.encode())
            for _ in range(prefix):
                r=next(f);g.write(r);h.update(r)
        for item in checks:
            r=next(f);h.update(r)
            *T,z=map(int,r.split())
            assert z==0 and all(0<abs(v)<=e.C.n for v in T)
            row=allows[frozenset(T)]
            assert tuple(item['path'])==row['path'] and tuple(item['edges'])==row['edges']
            assert item['positive']==row['positive']
        assert f.read()==b''
    audit(out,E,R,e)
    print('PLUS AUDIT PASS',path,h.hexdigest(),'reduction',len(checks),'needs H',len(e.at)-2)
