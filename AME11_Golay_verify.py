"""Exact checks for the four-coset obstruction to AME(11,3).
Python 3.10+ with NumPy. All arithmetic is integral. Run without -O.
G generates the ternary Golay code C. A word of C is xG. enc is base 3.
E contains the 243 unique coset representatives of weight at most 2.
"""
import numpy as np
from itertools import combinations,permutations
from collections import defaultdict,Counter
if not __debug__: raise RuntimeError("assertions must be enabled")
def enc(U):
 return U@3**np.arange(U.shape[-1]-1,-1,-1)
def wt(U):return np.count_nonzero(U,axis=-1)
G=np.array([np.roll([1,0,2,2,2,1]+[0]*5,i)for i in range(6)])
Y=np.indices((3,)*6).reshape(6,-1).T
V=np.indices((3,)*11,dtype=np.int16).reshape(11,-1).T
E=V[np.count_nonzero(V,axis=1)<=2]
def sym(X):
 yield np.roll(X,1,axis=-1)*[-1,1,1,1,1,1,1,1,1,1,1]%3
 yield -X%3
 yield X[..., [0,1,2,4,9,8,10,3,6,7,5]]*[1,-1,1,-1,1,-1,1,1,-1,-1,1]%3
 yield X[..., [1,0,2,3,6,7,4,5,10,9,8]]*[1,1,1,1,1,-1,1,-1,-1,1,-1]%3
 yield X[..., [0,4,7,8,6,1,2,3,5,10,9]]*[1,-1,1,1,-1,1,-1,1,-1,1,-1]%3
C=Y@G%3
assert len(set(enc(C)))==729 and min(wt(C[1:]))==5
D=np.zeros(3**11,dtype=int)-1
for i,e in enumerate(E): D[enc((C+e)%3)]=i
assert len(E)==243 and D.min()==0
add=D[enc((E[:,None]+E[None])%3)]
sub=D[enc((E[:,None]-E[None])%3)]
neg=sub[0]
assert all(np.all(D[enc(x)]==0) for x in sym(C))
def perms(U,images):
 loc={x:i for i,x in enumerate(enc(U))}
 return [np.array([loc[z]for z in enc(im)])for im in images]
def orbit(n,actions):
 done=set()
 for i in range(n):
  if i in done:continue
  L=[i];done.add(i)
  for j in L:
   for a in actions:
    if a[j] not in done: L.append(a[j]);done.add(a[j])
  yield L
ES=perms(E,sym(E))
assert [l[0] for l in orbit(243,ES)]==[0,1,4]
def check_code(M,two):
 words=Y@M%3
 assert np.min(wt(words[1:]))>=5
 full=words[(wt(words)==11)&(words[:,0]==1)]
 if two:full=full[full[:,9]==full[:,10]]
 assert len(full)>=4
 for a,b in combinations(full[:4],2):
  u,v=(a+b)%3,(a-b)%3
  if wt(u)!=5:u,v=v,u
  assert wt(u)==5 and wt(v)==6 and (u*v==0).all()
  if two:assert (u[-1]==0)==(u[-2]==0)
  assert (wt(words[:,u!=0])==0).sum()==3
  assert (wt(words[:,v!=0])==0).sum()==3
 print("four full-weight words",[''.join(map(str,w)) for w in full[:4]])
check_code(G,True)
Z=enc(V@G.T%3)
I=np.unique(Z,return_index=True)[1]
def proj(m,r):return set(Z[(wt(V[:,:m])<=r)&(wt(V[:,m:])==0)])
assert len(proj(10,5))==len(proj(9,5))==729
missing=sorted(set(range(729))-proj(10,4))
assert missing==[1,2,455,637]
for i in [1,455]: check_code(np.column_stack((G[:,:10],Y[i])),False)
a,b=G[:,-2:].T
assert len(set(enc(C[:,-2:])))==9
# For each d=x.(a-b), the three pair labels are (d+j,j).
# Every matrix element between these labels has frequencies outside
# span(a,b) killed by tracing over the other 9 sites.
span=set(enc((np.indices((3,3)).reshape(2,-1).T@G[:,-2:].T)%3))
# Direct test on C + <t>, t=e9+e10: frequencies (h,r), s being the shift.
t=E[4]
assert list(t)==[0]*9+[1,1]
for k in (0,1):
 mask=(wt(V)<=5) if k==0 else (wt(V[:,:9])<=3)
 missing=set(range(2187))-set(Z[mask]+729*(V[mask]@t%3))
 assert all(i%729 in span for i in missing)
 print("missing frequencies on C+<t>, shift type",k,len(missing))
# Every nonzero shift u of weight <=4 admits all 729 restrictions
# from phase labels v with |supp(u) union supp(v)| <=5.
B=V[wt(V)<=4]
for l in orbit(len(B),perms(B,sym(B))):
 u=B[l[0]]
 assert len(set(Z[wt(V[:,u==0])<=5-wt(u)]))==729
print("low-weight shifts checked",len(B)-1)
# Check low-weight phase conditions separately for each h != 0.
# Avoid floating point by sending a primitive third root to 2 in F_7.
# Translate the occupied set so one coset is 0. With 0 and a fixed,
# quotient by their columns. Extra zero columns must complete the line.
# Proportional pairs of nonzero columns give all other exceptional sets.
HS=[enc(x@G.T%3) for x in sym(V[I])]
assert all(len(set(h))==729 for h in HS)
actions=list(zip(HS,ES))
bad=set()
inv=np.array([0,1,4,5,2,3,6])
for l in orbit(729,HS):
 h=l[0]
 if not h:continue
 X=V[(Z==h)&(wt(V)<=5)]
 M=(1<<(X@E.T%3)).T
 for a in range(1,243):
  # Evaluate at the first row, then eliminate the column for a.
  H=(M-M[:,:1])%7
  j=np.flatnonzero(H[a])[0]
  P=(H*H[a,j]-H[:,j:j+1]*H[a])%7
  zero=set(np.flatnonzero(~P.any(1)))
  assert zero in ({0,a},{0,a,neg[a]})
  nz=np.argmax(P!=0,axis=1)
  N=(P*inv[P[np.arange(243),nz]][:,None]%7).astype(np.uint8)
  groups=defaultdict(list)
  for b in range(1,243):
   if b not in zero:groups[N[b].tobytes()].append(b)
  for group in groups.values():
   for b,c in combinations(group,2):
    assert neg[a] not in (b,c)  # independent outsider for a full line
    if neg[add[b,c]] in [0,a]:continue
    bad.add((h,tuple(sorted((a,b,c)))))
# Symmetry closure of all anchored exceptional four-sets; using a
# different lift of a frequency only rescales rows or columns.
Q=list(bad)
for h,p in Q:
 for hs,es in actions:
  e=(hs[h],tuple(sorted(es[list(p)])))
  if e not in bad:bad.add(e);Q.append(e)
cases=defaultdict(set)
for h,p in bad:cases[p].add(h)
print("exceptional anchored four-sets and frequency counts",Counter(map(len,cases.values())))
# The matching differences between distinct cosets are tested for
# every exceptional case, using the phase labels obtained above.
for p,J in cases.items():
 T=(0,)+p
 assert all(neg[add[a,b]] not in T for a,b in combinations(T,2))
 cnt=Counter(sub[i,j] for i,j in permutations(T,2))
 assert all(enc((-Y[j])%3) in J for j in J)
 assert len(J) in (2,4)
 for a,b in combinations(T,2):
  if cnt[sub[a,b]]!=1:continue
  U=Y[wt((C+E[a]-E[b])%3)<=4]
  if all(len(set(U@Y[j]%3))==3 for j in J):break
 else:raise AssertionError(p)
print("PASS: exact finite checks for at most four Golay cosets")

# Tight bound on 5-site marginals within C. The 12 full-support
# directions give 66 distinct 5-sets. Test every off-diagonal block
# in Z[omega], by exact equality of the three phase multiplicities.
F=C[(wt(C)==11)&(C[:,0]==1)]
assert len(F)==12
special=set()
for a,b in combinations(F,2):
 u,v=(a+b)%3,(a-b)%3
 if wt(u)!=5:u,v=v,u
 support=tuple(np.flatnonzero(u))
 assert wt(u)==5 and wt(v)==6 and (u*v==0).all()
 special.add(support)
assert len(special)==66
phase=(C[:,2]*C[:,4]+C[:,0]*C[:,5])%3
hits=np.zeros(729,int)
good=0
for S in combinations(range(11),5):
 T=sorted(set(range(11))-set(S))
 hits[enc(np.indices((3,)*5).reshape(5,-1).T@G[:,S].T%3)]+=1
 r=enc(C[:,S]);c=enc(C[:,T])
 assert np.all(np.bincount(r,minlength=243)==3)
 ix=np.argsort(c)
 ok=True
 if S in special:
  assert np.all(np.unique(c,return_counts=True)[1]==3)
  ix=ix.reshape(-1,3)
  # all pairs with matching traced labels, including diagonals
  p=np.repeat(ix,3,axis=1).ravel();q=np.tile(ix,(1,3)).ravel()
  key=(243*r[p]+r[q])*3+(phase[p]-phase[q])%3
  count=np.bincount(key,minlength=243*243*3).reshape(243,243,3)
  assert np.all(count[np.arange(243),np.arange(243)]==[3,0,0])
  count[np.arange(243),np.arange(243)]=0
  ok=bool(np.all(count==count[:,:,:1]))
 else:assert len(set(c))==729
 good+=int(ok)
assert hits[1:].min()==66 and good==444
print("Minimum nonconstant frequency coverage", hits[1:].min())
print("Golay phase example: good",good,"bad",462-good)

# Optional AME(11,6) check: shortened dodecacode coupled to Golay labels.
# The graph on twelve qubits is the one in Magma Handbook, ex-d4d3a5.
from math import factorial
G2=np.zeros((12,12),int)
for k in range(3):
 for i in range(4):
  a=4*k+i
  for b in [4*k+(i+1)%4,4*k+(i+2)%4,4*((k+1)%3)+(i+1)%4]:
   G2[a,b]=G2[b,a]=1
X=np.indices((2,)*12).reshape(12,-1).T
P=X+2*(X@G2%2)
assert wt(P[1:]).min()==6
J=P[(wt(P)==6)&(P[:,11]>0)]
supports=np.array([np.array([np.flatnonzero(v[:11])for v in J[J[:,11]==j]]) for j in [1,2,3]])
assert supports.shape==(3,66,5)
# Signed automorphisms act transitively on ordered quadruples.
gens=[np.argmax(v!=0,axis=1)for v in sym(np.eye(11,dtype=int))]
seen={(0,1,2,3)}
todo=list(seen)
for x in todo:
 for g in gens:
  y=tuple(g[list(x)])
  if y not in seen:seen.add(y);todo.append(y)
assert len(seen)==7920
# Thus any pairing may send the first four binary sites to sites 0,1,2,3.
perm=np.array([(0,1,2,3)+p for p in permutations(range(4,11))])
cover=np.zeros((2048,729),np.uint8)
for S in combinations(range(11),5):
 cover[sum(1<<i for i in S),enc(np.indices((3,)*5).reshape(5,-1).T@G[:,S].T%3)]=1
for A in supports:
 pos=np.sum(1<<perm[:,A],axis=-1)
 # intersection of allowed frequencies is the complement of this union
 full=np.zeros((len(perm),729),np.uint8)
 for j in range(66):full|=cover[pos[:,j]]
 assert full.all()
print("Dodecacode + Golay: all 3 logical Pauli functions vanish for all",factorial(11),"pairings")
