"""Six-qutrit purity certificate and conditional constants. Python 3.9+, NumPy."""
from math import comb
from fractions import Fraction as Q
from collections import defaultdict
import numpy as np
def check(ok):
    if not ok: raise ArithmeticError('certificate failed')
ORDINARY = [(1,1,1,1,1,1),(1,1,1,-1,-1,-1),
            (2,-1,-1,2,-1,-1),(0,3,-3,0,3,-3),
            (0,-3,3,0,3,-3),(6,-3,-3,-6,3,3)]
PPT = [(4,-1,-1,4,-1,-1),(2,1,1,-2,-1,-1),
       (0,1,1,0,1,1),(0,1,-1,0,1,-1),
       (0,-1,1,0,1,-1),(0,-1,-1,0,1,1)]
def operators(kind):
 Ps=[]
 for s in [(0,1,2),(1,2,0),(2,0,1),(1,0,2),(2,1,0),(0,2,1)]:
  A=np.eye(27,dtype=int).reshape([3]*6).transpose((*s,3,4,5))
  if kind:A=A.swapaxes(2,5)
  Ps.append(A.reshape(27,27))
 return [sum(x*y for x,y in zip(row,Ps))for row in [ORDINARY,PPT][kind]]
def mul(A,B):
    R=defaultdict(int)
    for x,v in A.items():
        for y,w in B.items():
            R[tuple(a+b for a,b in zip(x,y))]+=v*w
    return {k:v for k,v in R.items() if v}
def add(A,B,c):
    T=defaultdict(int,A)
    for k,v in B.items(): T[k]+=c*v
    return {k:v for k,v in T.items() if v}
def lin(L):
    return {tuple(int(q==j) for q in range(6)):v for j,v in enumerate(L) if v}

cert=[(((0, 0, 0, 2), [1, 0, 0]), 1093230278380738711, 24854693958721913531904), (((1, 0, 0, 2), [-1, 0, 1]), 418657599498057942069, 44186122593283401834496), (((1, 0, 0, 4), [-1, 0, 0, 1, 0]), 837304433050741202345, 88372245186566803668992), (((1, 0, 0, 4), [0, 1, 0, 1, 0]), 1848494894064120979733, 530233471119400822013952), (((1, 0, 0, 4), [0, -2, 0, 1, 0]), 8627943417815888261, 265116735559700411006976), (((1, 0, 0, 6), [0, 0, 1, 0, 1, 0, 0]), 15441160407604688869, 20712244965601594609920), (((1, 0, 0, 6), [0, 0, -1, 0, 0, 0, 1]), 2269826758509867729, 1380816331040106307328), (((1, 0, 1, 3), [1, 0, 1, 0]), 9989445373722215721, 1380816331040106307328), (((1, 0, 1, 3), [0, -1, 1, 0]), 1945177955849533501, 1380816331040106307328), (((1, 0, 1, 5), [0, -1, 0, 0, 0, 1]), 38276178108262747167, 27616326620802126146560), (((1, 0, 1, 5), [0, -2, 0, 0, 0, 1]), 186608030359938579, 690408165520053153664), (((1, 0, 1, 5), [0, 0, 0, 1, 0, 1]), 9827450959665121497, 6904081655200531536640), (((1, 0, 3, 3), [0, 1, 0, 1]), 57984910377059781, 345204082760026576832), (((1, 1, 0, 1), [1, 0]), 1990600143143253477, 2761632662080212614656), (((1, 1, 0, 3), [-1, 0, 0, 1]), 14292628030082262135, 5523265324160425229312), (((1, 1, 0, 3), [0, 1, 0, 1]), 69052297205156543271, 11046530648320850458624), (((1, 1, 0, 5), [0, 0, -1, 0, 1, 0]), 58223168318444247, 1380816331040106307328), (((1, 1, 1, 2), [1, 0, 1]), 24498852627309979563, 5523265324160425229312), (((1, 1, 2, 3), [1, 0, 1, 0]), 24699991412005089, 21575255172501661052), (((1, 2, 0, 2), [-1, 1, 0]), 7297853391182686431, 2761632662080212614656), (((1, 2, 0, 4), [0, 0, -1, 0, 1]), 48055220744874261, 1380816331040106307328), (((1, 2, 1, 3), [-1, 1, 0, 0]), 765364705819648959, 1380816331040106307328), (((1, 2, 1, 3), [0, 2, 0, 1]), 274616021222377197, 690408165520053153664), (((1, 2, 3, 1), [-1, 1]), 123257152461562563, 690408165520053153664), (((1, 3, 0, 1), [-1, 1]), 2380485285428882823, 5523265324160425229312)]
from itertools import product,permutations
from math import prod
def canon(x):
    a,b=sorted([tuple(sorted(x[:3])),tuple(sorted(x[3:]))])
    return a+b
def term(t):
    (kind,a,b,m),z=t
    check(kind in [0,1] and min(a,b,m)>=0 and len(z)==m+1)
    f,g,u,v,w,r=map(lin,[ORDINARY,PPT][kind])
    h=(6-a-b-m)//2
    check(h>=0 and a+b+m+2*h==6)
    det=add(mul(u,r),mul(v,w),-1)
    P={(0,)*6:1}
    for L in [f]*a+[g]*b+[det]*h:P=mul(P,L)
    out=defaultdict(int)
    for i,j,k in product(range(m+1),repeat=3):
        if not (max(0,i+j-m)<=k<=min(i,j)) or not z[i]*z[j]:continue
        B=P
        for L in [u]*(m-i-j+k)+[v]*(j-k)+[w]*(i-k)+[r]*k:B=mul(B,L)
        c=z[i]*z[j]*comb(m,i)*comb(i,k)*comb(m-i,j-k)
        for x,y in B.items():out[canon(x)]+=c*y
    return out
for kind,factors in enumerate([(6,6,24),(8,4,12)]):
    f,g,u,v,w,z=operators(kind)
    for H,k in zip([f,g,np.block([[u,v],[w,z]])],factors):
        check(np.array_equal(H,H.T) and np.array_equal(H@H,k*H))
out=defaultdict(Q)
for tag,p,q in cert:
    check(p>0 and q>0)
    for j,t in term(tag).items():out[j]+=Q(p,q)*t
for j,b in enumerate([3,12,-15]):
    out[canon((6-j,0,0,j,0,0))]-=b
check(len(cert)==25 and not any(out.values()))
s=Q('0.75884');t=s*(1+s);m=t/(5-s)
L=s*t+t*t/(3*(1-m))
check(L>Q('1.87926') and 1-L/243<Q('0.992267'))
b=9240*Q('1.87926')/27
check(Q('4.33768')*b>Q('2789.66'))
r=b/(Q('4.5')*84480)
print('25 rows verified. Deficit lower bound:',L)
print(float(-Q(7,4)+Q(3,56)*r),float(Q(33,20)-Q(3,20)*r))
