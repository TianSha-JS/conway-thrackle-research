from pathlib import Path
"""Spherical truth-table audit. Reads only the physical CNF, wire recipes,
group labels, the base graph, and an independent small ribbon enumerator.
"""
from .audit_four import spherical
from hashlib import sha256
import json,time

def audit(case,cnf):
    stamp=time.monotonic()
    E,R=case.make()
    labels=set(range(len(E)))
    data=json.loads(cnf.with_suffix('.wires.json').read_text(encoding='ascii'))
    wires={}
    for i,t in data['vars']:
        assert i>1 and i not in wires
        wires[i]=tuple(t)
        if t[0]=='s':
            _,a,b=t
            assert a<b and {a,b}<=labels and not set(E[a])&set(E[b])
        else:
            assert t[0]=='o'
            _,a,b,c=t
            assert b<c and {a,b,c}<=labels and not set(E[a])&(set(E[b])|set(E[c]))
    for i,t in data['gates']:
        assert i>1 and i not in wires
        assert t[0] in ('mux','and','xor')
        assert len(t)==3+(t[0]=='mux')
        assert all(0<abs(j)<i for j in t[1:])
        wires[i]=tuple(t)
    H=sha256()
    with cnf.open('rb') as stream:
        def get():
            a=next(stream);H.update(a);return a
        head=get().split()
        assert head[:2]==[b'p',b'cnf']
        N,M=map(int,head[2:]);assert set(wires)==set(range(2,N+1))
        count=0;groups=0
        def row():
            nonlocal count
            *l,z=map(int,get().split())
            assert z==0 and all(0<abs(x)<=N for x in l)
            count+=1
            return l
        # The first block consists of the unit and individual directed 3-cycles.
        def prefix(l):
            if l==[1]:return
            assert len(l)==3
            R0=set();pairs=[]
            for i in l:
                t,a,b,c=wires[abs(i)]
                assert t=='o'
                R0.add(a);pairs.append((b,c) if i>0 else (c,b))
            assert len(R0)==1 and len(set(u for u,v in pairs))==3
            assert sorted(a for a,b in pairs)==sorted(b for a,b in pairs)
        assert data['blocks'][0][1]=='order'
        first=data['blocks'][0][0]
        while count<first:prefix(row())
        for stop,I in data['blocks'][1:]:
            assert count<stop<=M
            assert len(I)==4 and I==sorted(set(I)) and set(I)<=labels
            A={}
            edges=tuple(tuple(A.setdefault(v,len(A)) for v in E[i]) for i in I)
            rot=tuple((A[v],tuple(I.index(t) for t in order if t in I))
                      for v,order in R.items() if sum(t in I for t in order)>2)
            mask,bits=spherical(edges,rot)
            cache={1:mask}
            def truth(i):
                if i<0:return mask^truth(-i)
                if i in cache:return cache[i]
                kind,*args=wires[i]
                if kind in ('s','o'):
                    tag=(kind,*(I.index(t) for t in args))
                    b=bits.get(tag,0)
                elif kind=='and':b=truth(args[0])&truth(args[1])
                elif kind=='xor':b=truth(args[0])^truth(args[1])
                else:
                    assert kind=='mux'
                    s,t,f=map(truth,args)
                    b=s&t|(mask^s)&f
                cache[i]=b
                return b
            while count<stop:
                l=row()
                valid=0
                for x in l:valid|=truth(x)
                assert valid==mask,(case,I,count,l,mask.bit_count(),valid.bit_count())
            groups+=1
        assert count==M and stream.read()==b''
    print('CUT4 AUDIT PASS',case.name,H.hexdigest(),N,'wires',M,'clauses',first,'initial',
          groups,'groups',round(time.monotonic()-stamp,3),'s')
