from itertools import permutations
from collections import Counter
N=range(6);p=list(permutations(N));L=[tuple(N)];D=Counter()
def solve(i):
 if i<6:
  for w in p[120*i:120*(i+1)]:
   if all(all(x!=y for x,y in zip(w,z))for z in L):
    L.append(w);solve(i+1);L.pop()
  return
 t=[a for a in p if len({L[j][a[j]]for j in N})==6]
 D[len(t)]+=1
 if len({(j,k,a[j],a[k]) for a in t for j in N for k in range(j)})>=360: raise ArithmeticError(L)
solve(1);print(D)
if D!=Counter({8:7020,0:2100,32:180,24:108}):raise ArithmeticError(D)
for v in __import__('itertools').combinations_with_replacement([1,2,3,4,6],6):
 if sum(v)>=22 and max(v)<=4 and v.count(4) in (4,6):print(v)
print(2*6**4-36*21)
