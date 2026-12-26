"""Python 3 + NumPy. Run without -O. Matrix G3 from AME_Existence_EN_V22.
All calculations over F3. Each row is (x|z). B,H form a basis
of the symplectic centralizer, with B spanning the stabilizer.
For each projective logical label, collect stabilizer coordinates
of its representatives of weight at most eight, then check all
quadrics vanishing on those coordinates.
"""
import numpy as np, itertools as it
G=np.array([[1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 1, 1, 1, 1, 0, 1, 2],
 [0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 1, 1, 0, 1, 2, 1, 0],
 [0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 2, 2, 1, 1, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 2, 0, 2, 2, 2, 0, 0],
 [0, 0, 0, 1, 0, 0, 0, 1, 2, 2, 1, 2, 1, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2],
 [0, 0, 0, 0, 1, 0, 0, 2, 1, 1, 1, 0, 0, 2, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 2, 0, 1, 0, 1],
 [0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 2, 2, 1, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 1, 1, 1, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 1, 2, 2, 0, 1, 0, 2, 1, 2, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 1, 0, 2, 0, 1, 2],
 [0, 0, 0, 0, 0, 0, 0, 2, 1, 2, 2, 2, 2, 2, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 2, 2, 2, 0],
 [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 2, 2, 0, 2, 1, 2, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 2],
 [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 2, 2, 1, 1, 1, 2, 1],
 [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 2, 2, 1, 2, 1, 1, 1, 2, 0],
 [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 2, 0, 2, 0, 0, 0, 0, 1, 0, 0, 2, 1, 1, 1, 0, 0, 2, 0, 0, 2],
 [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 2, 2, 1, 2, 2, 0],
 [0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 2, 0, 1, 0, 2, 1, 0, 0, 0, 0, 0, 0, 1, 2, 2, 0, 1, 0, 2, 1, 2, 1, 2]])
assert not (G@np.c_[G[:,17:],-G[:,:17]].T%3).any()
def red(M):
 M=M.copy()%3;p=[]
 for i in range(M.shape[1]):
  j=len(p);w=np.flatnonzero(M[j:,i])
  if not len(w):continue
  k=w[0]+j;M[[j,k]]=M[[k,j]];M[j]*=M[j,i];M[j]%=3
  b=M[j].copy();M-=M[:,i,None]*b;M%=3;M[j]=b;p.append(i)
 return M[:len(p)],p
def null(M):
 B,p=red(M);f=sorted(set(range(M.shape[1]))-set(p));R=np.eye(M.shape[1],dtype=int)[f];R[:,p]=-B[:,f].T%3;return R
def dual(M):return np.c_[M[:,17:],-M[:,:17]]
B,p=red(G);N=null(dual(G));H,q=red(N-N[:,p]@B)
assert len(p)==14 and len(q)==6
# enumerate via batched elimination
T=np.array(list(it.combinations(range(17),8)));J=np.c_[T,T+17]
A=dual(G).T[J].transpose(0,2,1).astype('int8')%3
r=np.zeros(len(T),int);frees=[]
for i in range(16):
 u=np.arange(14)[None,:]>=r[:,None];w=(A[:,:,i]!=0)&u
 k=np.where(w.any(1))[0];h=r[k];m=w[k].argmax(1)
 A[k,h],A[k,m]=A[k,m],A[k,h]
 b=A[k,h]*A[k,h,i,None]%3;A[k]=(A[k]-A[k,:,i,None]*b[:,None,:])%3;A[k,h]=b;r[k]+=1
print(np.unique(r,return_counts=True),flush=True)
from collections import defaultdict,Counter
D=defaultdict(set)
for j,a in enumerate(A):
 piv=(a!=0).argmax(1)[:r[j]];f=sorted(set(range(16))-set(piv))
 v=np.zeros((len(f),34),int);v[:,J[j,f]]=np.eye(len(f),dtype=int);v[:,J[j,piv]]=-a[:r[j],f].T.astype(int)%3
 assert not (v@dual(G).T%3).any()
 x=v[:,p];y=(v-x@B)[:,q]%3;assert np.array_equal((x@B+y@H)%3,v) and len(red(y)[1])==len(f)
 for t in it.product(range(3),repeat=len(f)):
  z=t@y%3
  if z.any() and z[z!=0][0]==1:D[tuple(z)].add(tuple(t@x%3))
print(len(D),Counter(map(len,D.values())),flush=True)
assert len(D)==364 and sum(map(len,D.values()))==48172
assert Counter(r)=={12:134,14:24176}
# Test affine span and all nonzero quadratic relations.
c=Counter()
for d in D.values():
 a=np.array(list(d));b=np.c_[np.ones(len(a),int),a];i,j=np.triu_indices(14)
 assert len(red(b)[1])==15
 R=null(np.c_[b,a[:,i]*a[:,j]])
 if len(R):
  z=10**3
  for t in it.product(range(3),repeat=len(R)):
   if not any(t):continue
   M=np.zeros((14,14),int);M[i,j]=(t@R)[15:];z=min(z,len(red(M+M.T)[1]))
  c[len(R),z]+=1
print(c)

assert c=={(2,13):4,(4,12):4,(5,12):4,(6,12):4,(1,14):4}
print("PASS")
