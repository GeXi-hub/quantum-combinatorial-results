#!/usr/bin/env python3
"""Exact finite certificates for the AME Schmidt spectrum constructions.
Run with Python 3.9+ without -O. No imports outside the standard library.
Positions are zero-based. A string lists first rows of circulant blocks,
one full row for each block row, separated by spaces. With n strings
the array is literal. Field digits a,...,g denote 10,...,16.
The infinite ranges use an exponent-difference certificate, not sampling.
Continuous parameter arguments and the all-odd-order theorem are analytic.
"""
from collections import Counter
from itertools import combinations
from math import comb, isqrt

if not __debug__:
    raise RuntimeError("Assertions are required. Run again without -O.")

# (n,s) : graph, label
BASE = {
    (11, 3): ('01010010202 10000110022 00000101112 10000020222 00000120121 01101022000 11022202021 00100220022 20121000022 02122022201 22221012210',
        '01120220121'),
    (15, 3): ('001100122101001 012210200222002 010012200201001',
        '000001111100000'),
    (15, 4): ('010010103321312 033010200213111 221311111303113',
        '000001111122222'),
    (15, 5): ('012124403323041 104340230421133 240143103200221 131011322110310 244103113101400 403130221030212 421312003023440 030212000411123 303231300304301 342110043042034 220103210400330 310010314200240 012342413032004 432101420334002 131002031400420',
        '214121213331001'),
}

# (n,s,q) : graph, label, T, i, count of singular D_q cuts
SMALL = {
    (11, 3, 4): ('00012222100',
        '12320212000', (0, 1, 3, 8, 9), 2, 105),
    (11, 3, 5): ('01220000221',
        '34412234040', (0, 1, 2, 3, 5), 4, 87),
    (11, 3, 7): ('01120000211',
        '53526153513', (0, 1, 4, 8, 10), 2, 66),
    (11, 3, 8): ('01320000231',
        '44424746107', (0, 1, 2, 3, 5), 4, 38),
    (15, 3, 8): ('032235654636742 564560322324763 324762367400000',
        '666662222211111', (0, 1, 2, 3, 6, 13, 14), 4, 710),
    (15, 3, 11): ('092296286160a49 6168209229a0694 694a0a496008668',
        '999991111111111', (0, 1, 2, 5, 7, 10, 14), 3, 445),
    (15, 3, 13): ('00440c332723383 c72330044032383 238333383203773',
        '000002222211111', (0, 1, 2, 5, 6, 9, 12), 3, 435),
    (15, 3, 17): ('07447eg2dc882fd ecd2g0744788df2 8df2882fd809bb9',
        '22222aaaaa11111', (0, 1, 2, 3, 10, 11, 13), 5, 385),
    (15, 4, 7): ('060061143634116 163410544510126 361141621005445',
        '111116666611111', (0, 1, 2, 5, 6, 12, 14), 3, 955),
    (15, 4, 11): ('02992662186409a 6812602992a9046 6a904a640906886',
        '111113333300000', (0, 1, 2, 7, 8, 10, 14), 3, 515),
    (15, 4, 13): ('00440c332723383 c72330044032383 238333383203773',
        '111118888800000', (0, 1, 2, 3, 6, 9, 10), 4, 490),
    (15, 4, 17): ('07447eg2dc882fd ecd2g0744788df2 8df2882fd809bb9',
        '1111155555fffff', (0, 1, 2, 5, 7, 8, 10), 3, 345),
    (15, 5, 7): ('000012155121000',
        '150666602053331', (0, 1, 2, 3, 4, 6, 12), 5, 878),
    (15, 5, 8): ('000120277202100',
        '150140373671403', (0, 1, 2, 3, 4, 5, 12), 7, 790),
    (15, 5, 11): ('092296286160a49 6168209229a0694 694a0a496008668',
        '933a058653a5589', (0, 1, 2, 3, 5, 6, 11), 4, 576),
    (15, 5, 13): ('00440c332723383 c72330044032383 238333383203773',
        'a9b8a517141575c', (0, 1, 2, 3, 5, 9, 11), 4, 501),
    (15, 5, 17): ('07447eg2dc882fd ecd2g0744788df2 8df2882fd809bb9',
        '49153a4e5a67g0f', (0, 1, 2, 4, 6, 7, 10), 3, 371),
}

# n, s, lower bound, upper bound or None, mask(T), i, exponents skipping i
LARGE = [
    (11,3,11,None,47,4,'9658702134'),
    (15,3,19,19,734,5,'58d476ca0b2391'),
    (15,3,23,None,971,5,'d38c0ab1476529'),
    (15,4,19,None,967,5,'94db576281ca03'),
    (15,5,19,None,351,5,'a829b1dc364570'),
]

def prime(x):
    return x >= 2 and all(x % t for t in range(2, isqrt(x)+1))

def decode(pair,r):
    def digits(w):
        z=[int(x,17) for x in w]
        assert max(z)<r
        return z
    G,L=pair
    rows=list(map(digits,G.split()))
    L=digits(L)
    n=len(L)
    h=n//len(rows)
    assert n%len(rows)==0 and all(len(v)==n for v in rows) and any(L)
    M=[[rows[i//h][j//h*h+(j-i)%h] for j in range(n)] for i in range(n)]
    assert M==list(map(list,zip(*M))) and all(not M[i][i] for i in range(n))
    return M,L

def ranker(q):
    assert prime(q) or q in (4,8)
    def mul(x,y):
        if q not in (4,8):
            return x*y%q
        z=0
        while y:
            if y&1: z^=x
            x<<=1
            if x&q: x^={4:7,8:11}[q]
            y>>=1
        return z
    times=[[mul(x,y) for y in range(q)] for x in range(q)]
    diff=[[x^y if q in (4,8) else (x-y)%q for y in range(q)] for x in range(q)]
    inv=[0]+[row.index(1) for row in times[1:]]
    def rank(A):
        rows=[list(a) for a in A]
        t=0
        for j in range(len(rows[0])):
            k=next((i for i in range(t,len(rows)) if rows[i][j]),None)
            if k is None: continue
            rows[t],rows[k]=rows[k],rows[t]
            v=rows[t]
            for i in range(t+1,len(rows)):
                a=rows[i]
                if a[j]:
                    tab=times[times[a[j]][inv[v[j]]]]
                    for b in range(j,len(v)):
                        a[b]=diff[a[b]][tab[v[b]]]
            t+=1
            if t==len(rows): break
        return t
    return rank

def mask(X):
    return sum(1<<j for j in X)

def cuts(n,r,data,first):
    rank=ranker(r)
    M,L=data
    m=n//2
    bad=set()
    for X in combinations(range(n),m):
        Y=[j for j in range(n) if j not in X]
        A=[[M[j][k] for k in X] for j in Y]
        assert rank(A+[[L[k] for k in X]] if first else A)==m
        D=[row+[L[j]] for j,row in zip(Y,A)]
        if rank(D)<m+1: bad.add(mask(X))
    return bad

def singleton(data,i,r):
    M,L=data
    assert ranker(r)([[v[i],L[j]] for j,v in enumerate(M) if j!=i])==2

def differences(s,q):
    def sub(a,b,r):
        return a^b if r in (4,8) else (a-b)%r
    c=([0,1,2] if s==3 else [0,1,2,4] if s==4 else
       [0,1,2,3,4] if q==8 else [0,1,2,4,3])
    H={}
    for k in range(s):
        for j in range(s):
            if k!=j:
                key=sub(k,j,s),sub(c[k],c[j],q)
                H.setdefault(key,[]).append((k,j))
    cnt=Counter(map(len,H.values()))
    N1,N2=cnt[1],cnt[2]
    assert N1+2*N2==s*(s-1)
    target={(3,4):(6,0),(3,8):(6,0),(5,7):(12,4),(5,8):(12,4)}
    assert (N1,N2)==target.get((s,q),{3:(2,2),4:(12,0),5:(16,2)}[s])
    for a in H.values():
        if len(a)==2: assert sum(0 in edge for edge in a)==1
    R0=q*(1+s*(N1+N2))
    assert R0-q*N2>s*s*q
    return R0

def main():
    E={}
    for (n,s),data in BASE.items():
        M,L=decode(data,s)
        assert len(L)==n
        E[n,s]=cuts(n,s,(M,L),True)
        assert len(E[n,s])=={(11,3):30,(15,3):535,(15,4):255,(15,5):150}[n,s]
    assert len(SMALL)==17
    for (n,s,q),(G,b,T,i,num) in SMALL.items():
        m=n//2
        M,L=decode((G,b),q)
        assert len(L)==n and len(set(T))==m and i not in T
        B=cuts(n,q,(M,L),False)
        assert len(B)==num and not B&E[n,s]
        U=[x for x in range(n) if x not in T]
        F=[x for x in U if x!=i]
        assert len(F)==m and mask(T) in B and mask(F) not in B|E[n,s]
        D=[[M[j][k] for k in T]+[L[j]] for j in U]
        assert ranker(q)(D+[[L[k] for k in T]+[0]])==m
        singleton((M,L),i,q)
        singleton(decode(BASE[n,s],s),i,s)
        print('finite',n,s,q,'singular sets',len(E[n,s]),len(B),'R(0)',differences(s,q))
    for n,s,lo,hi,t,i,w in LARGE:
        m=n//2
        f=((1<<n)-1)^t^(1<<i)
        assert bin(t).count('1')==bin(f).count('1')==m
        assert t not in E[n,s] and f not in E[n,s]
        singleton(decode(BASE[n,s],s),i,s)
        v=[int(x,16) for x in w]
        assert sorted(v)==list(range(n-1)) and lo>=n
        v.insert(i,0)
        def val(x):return sum(a for j,a in enumerate(v) if x>>j&1)
        delta={abs(val(t)-val(x)) for x in E[n,s]|{f} if not x>>i&1}
        assert 0 not in delta
        for q in range(lo,max(delta)+2):
            if prime(q) and (hi is None or q<=hi):
                assert all(z%(q-1) for z in delta)
        print('unbounded' if hi is None else 'fixed',n,s,lo,'Delta',sorted(delta))
    for (n,s),q0 in zip([(11,3),(15,3),(15,4),(15,5)],[5,11,7,7]):
        assert any((n,s)==a[:2] and a[3] is None and a[2]<=100 for a in LARGE)
        for q in range(q0,101):
            if not prime(q): continue
            assert int((n,s,q) in SMALL)+sum((n,s)==a[:2] and a[2]<=q and
                (a[3] is None or q<=a[3]) for a in LARGE)==1
            differences(s,q)
    for n,t,expected in [(11,8,-4),(15,12,-30)]:
        b=sum((-1)**j*comb(t,j)*comb(n-t,k)*(1<<(n//2-min(j+k,n-j-k)))
              for j in range(t+1) for k in range(n-t+1))
        assert b==expected
    print('PASS: all finite rank, difference, coverage and binary checks.')


def construct(n,s,q):
    """Return both matrices, both columns, T, i and injection c for a theorem row."""
    A,L=decode(BASE[n,s],s)
    if (n,s,q) in SMALL:
        w,b,T,i,_=SMALL[n,s,q]
        G,B=decode((w,b),q)
    else:
        assert prime(q)
        _,_,_,_,maskT,i,exp=next(z for z in LARGE if (n,s)==z[:2] and
                                      z[2]<=q and (z[3] is None or q<=z[3]))
        T=tuple(j for j in range(n) if maskT>>j&1)
        F=[j for j in range(n) if j not in T and j!=i]
        g=next(a for a in range(2,q) if all(pow(a,(q-1)//p,q)!=1
                    for p in range(2,q) if (q-1)%p==0 and prime(p)))
        y=[pow(g,int(e,16),q) for e in exp]
        y.insert(i,0)
        assert len(set(y))==n
        G=[[0]*n for _ in range(n)]
        for j in F:
            for k in T+(i,):
                G[j][k]=G[k][j]=pow(y[j]-y[k],-1,q)
        B=[int(j in T) for j in range(n)]
    c=([0,1,2] if s==3 else [0,1,2,4] if s==4 else
       [0,1,2,3,4] if q==8 else [0,1,2,4,3])
    return A,L,G,B,T,i,c

def small_parameters():
    for n,s,lo in [(11,3,5),(15,3,11),(15,4,7),(15,5,7)]:
        for q in range(lo,100//s+1):
            if prime(q): yield n,s,q
    yield from [(11,3,4),(11,3,8),(15,3,8),(15,5,8)]

def check31():
    count=0
    for n,s,q in sorted(small_parameters(),key=lambda z:(z[0],z[1]*z[2])):
        A,L,G,B,T,i,c=construct(n,s,q)
        R=differences(s,q)
        if (n,s,q) not in SMALL:
            # Direct, independent cut check of the Cauchy recipe, even for q=19.
            E=cuts(n,s,(A,L),True)
            H=cuts(n,q,(G,B),False)
            f=((1<<n)-1)^mask(T)^(1<<i)
            assert not E&H and mask(T) in H and f not in H|E
            assert all(not B[k] for k in range(n) if k not in T)
            singleton((G,B),i,q)
            singleton((A,L),i,s)
        print('AME(%d,%d) s=%d q=%d T=%d i=%d u=%d R(0)=%d'%
              (n,s*q,s,q,mask(T),i,q,R))
        count+=1
    assert count==31
    print('PASS: 31 parameters, including direct checks of the large-field graphs.')


def source11():
    """Reproduce the change of Pauli labels from Pandya (v2), Appendix H."""
    A,L=decode(BASE[11,3],3)
    D=[0,1,1,2,0,2,1,0,0,1,0]
    rows=[]
    for j,w in enumerate(['057511','217704','226022','177226','120121']):
        v=[int(k==j) for k in range(5)]+[int(a) for a in w]
        a=[x%3 for x in v]
        b=[x//3 for x in v]
        for x,z in [(a.copy(),b.copy()),([(-c)%3 for c in b],a.copy())]:
            for k in (0,4): x[k],z[k]=z[k],(-x[k])%3
            assert sum(t*c for t,c in zip(x,L))%3==0
            assert all((sum(A[k][j]*x[j] for j in range(11))+D[k]*x[k]-z[k])%3==0
                       for k in range(11))
            rows.append(x)
    assert ranker(3)(rows)==10
    print('PASS: ternary Pauli label space from Pandya, Appendix H.')

if __name__=='__main__':
    source11()
    main()
    check31()
