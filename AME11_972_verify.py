"""Finite checks for AME11_972_proof_CN.md. Python 3.10+, NumPy.
No floating-point calculations, external solvers, input data or randomness.
"""
from collections import Counter
from fractions import Fraction as F
from math import comb as C, prod
import numpy as np
if not __debug__:
    raise RuntimeError("Run without -O")
DELTA=(0,5,6,8,9,11)

def closure(d):
    g=[(a,b,t) for a in range(d+1) for b in range(d+1-a) for t in range(12-d)
       if d-a+t in DELTA and d-b+t in DELTA]
    h=[(i,j,k) for i in range(6) for j in range(6-i) for k in range(6-i-j)]
    # Augment the moment matrix with its prescribed right hand side.
    A=[[F(C(a,i)*C(b,j)*C(t,k)) for a,b,t in g]+
       [F(C(d,i)*C(d-i,j)*C(11-d,k)*2**k*3**(6-i-j-k))] for i,j,k in h]
    v=[F(0)]*len(g)+[F(2)]
    v[g.index((0,0,0))]=2
    if d==6:v[g.index((0,0,3))]=-5
    piv=0
    for j in range(len(g)):
        i=next((i for i in range(piv,len(A)) if A[i][j]),None)
        if i is None:continue
        A[piv],A[i]=A[i],A[piv]
        row=[x/A[piv][j] for x in A[piv]]
        for i in range(piv+1,len(A)):
            if A[i][j]:A[i]=[x-A[i][j]*y for x,y in zip(A[i],row)]
        v=[x-v[j]*y for x,y in zip(v,row)]
        piv+=1
    assert not any(v)
    print("pair",d,"allowed cells",len(g),"rank",piv,"OK")

def words(n):
    return ((np.arange(3**n)[:,None]//(3**np.arange(n)))%3).astype(np.int16)
def wt(x):
    return np.count_nonzero(x,axis=-1)
def generators(r):
    # Systematic form [I|A]. Put the shorter rows first. For r=3
    # the nonsystematic part of a row may have either 5 or 8 entries.
    n=11-r
    X=words(n)
    lengths=[5] if r==4 else [5,8]
    X=np.vstack([X[wt(X)==a] for a in lengths])
    X=X[X[np.arange(len(X)),(X!=0).argmax(axis=1)]==1]
    def extend(A,start):
        if len(A)==r:
            G=np.hstack((np.eye(r,dtype=np.int16),A))
            assert not np.any((G@G.T)%3)
            assert min(wt((words(r)@G)%3)[1:])>=6
            yield G
            return
        T=words(len(A))
        Z=T@A
        for j in np.flatnonzero(((X@A.T)%3==0).all(axis=1)):
            if j<start:continue
            if np.any(wt((Z+X[j])%3)+wt(T)<5):continue
            yield from extend(np.vstack((A,X[j])),j+1)
    for a in lengths:
        for b in lengths:
            if b<a:continue
            first=[1]*a+[0]*(n-a)
            for t in range(a+b-n,min(a,b)+1):
                for h in range((t+1)//2,t+1):
                    if (2*h-t)%3:continue
                    second=[1]*h+[2]*(t-h)+[0]*(a-t)+[1]*(b-t)+[0]*(n-a-b+t)
                    A=np.array([first,second],dtype=np.int16)
                    T=words(2)
                    if min((wt(T)+wt((T@A)%3))[1:])<6:continue
                    yield from extend(A,0 if b==5 else int(sum(wt(X)==5)))
def rank7(X):
    M=X.astype(np.int16,copy=True)%7
    h=0
    for c in range(M.shape[1]):
        J=np.flatnonzero(M[h:,c])
        if not len(J):continue
        j=h+int(J[0])
        M[[h,j]]=M[[j,h]]
        M[h]=(M[h]*pow(int(M[h,c]),-1,7))%7
        M[h+1:]=(M[h+1:]-M[h+1:,c,None]*M[h])%7
        h+=1
    return h

def quotient(G):
    r,n=G.shape
    D=(words(r)@G)%3
    X=words(n-r)
    U=np.hstack((np.zeros((len(X),r),dtype=np.int16),X))
    return U,wt((U[:,None,:]+D[None,:,:])%3).min(axis=1)

def four():
    stats=Counter()
    for G in generators(4):
        zero=np.flatnonzero((G==0).all(axis=0))
        if not len(zero):
            U,m=quotient(G)
            missing=U[m>5]
            V=np.hstack(((-U[:,4:]@G[:,4:].T)%3,U[:,4:]))
            assert np.all((V@G.T)%3==0)
            W=V[((V@missing.T)%3==0).all(axis=1)]
            assert len(missing)==4 and len(W)==243 and sum(wt(W)==11)==12
            stats['no_zero']+=1
        else:
            assert len(zero)==1 and zero[0]>=4
            B=np.delete(G,zero[0],axis=1)
            U,m=quotient(B)
            assert max(m)==5
            f=U[m>4]
            assert len(f)==4
            a=f[0]
            b=next(x for x in f if not (np.array_equal(x,a) or np.array_equal(x,(-a)%3)))
            assert {tuple(x) for x in f}=={tuple(x) for x in (a,b,(-a)%3,(-b)%3)}
            assert len({tuple((i*a+j*b)%3) for i in range(3) for j in range(3)})==9
            stats['zero']+=1
    print("rank 4",stats,flush=True)
    assert stats=={'no_zero':354,'zero':12}

def three():
    stats=Counter()
    for G in generators(3):
        stats['matrices']+=1
        U,m=quotient(G)
        V=U[((U@G.T)%3==0).all(axis=1)]
        assert len(V)==243
        q=wt(V)%3
        M=U[m>5]
        synd=(M@G.T%3)@np.array([1,3,9])
        E=np.array([1,2,4],dtype=np.int16)[(V@M.T)%3]
        lines=[u for u in V[q==2] if u[np.flatnonzero(u)[0]]==1]
        assert len(lines)==45
        bad=[(q+(V@u%3)**2)%3!=0 for u in lines]
        for a in range(1,27):
            J=synd==a
            if not J.any():continue
            Z=E[:,J]
            if rank7(Z[q==1])==Z.shape[1]:
                stats['common']+=1
            else:
                for mask in bad:
                    assert rank7(Z[mask])==Z.shape[1]
                    stats['refined']+=1
        for u,mask in zip(lines,bad):
            J=(synd==0)&(M@u%3==1)
            assert rank7(E[:,J][mask])==J.sum()
            stats['line']+=1
    print("rank 3",stats,flush=True)
    assert stats=={'matrices':381,'common':744,'refined':20250,'line':17145}

def K(j,i):
    return sum((-1)**r*2**(j-r)*C(i,r)*C(11-i,j-r) for r in range(j+1))
def arithmetic():
    assert [7*K(1,i)+K(2,i) for i in DELTA]==[374,59,23,-22,-31,-22]
    for i in [0]+list(range(4,12)):
        lower=sum(x*K(j,i) for j,x in enumerate((945,540,280,126,45,10)))+K(8,i)+10*K(11,i)
        upper=sum(x*K(j,i) for j,x in enumerate((594,350,189,90,35,9)))-K(7,i)-K(10,i)
        assert lower-688905*(i==0)==13122*(i==4)
        assert upper-433026*(i==0)==6561*(i==4)
    for n,A,B,a,b in [(8,[5,6],[],F(7,5),None),(9,[5,6,9],[3,4,9],F(7,5),10),
                       (10,[5,6,8,9],[2,3,5,6],1,12),(11,[5,6,8,9,11],[2,3,5,6,11],1,24)]:
        for R,t,val in [(A,2,a),(B,1,b)]:
            if not R:continue
            f=[F(prod(z-i for z in R),prod(R)) for i in range(n+1)]
            assert len(R)<=n-6 and min(f)>=0 and f[0]==1
            assert sum(C(n,i)*t**i*(3-t)**(n-i)*f[i] for i in range(n+1))==243*val
    print("polynomials OK")
if __name__=="__main__":
    closure(5)
    closure(6)
    arithmetic()
    four()
    three()
    print("All finite checks passed.")
