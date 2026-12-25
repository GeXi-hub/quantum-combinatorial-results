"""Exact verification of the eight-party six-level state; Python standard library."""
from itertools import product, combinations
from collections import defaultdict
R=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
C=("020122","100002","101200","100002","020122","211110")
A=((0,1,1,1),(-1,0,1,1),(-1,-1,0,1),(-1,-1,-1,0))
def F(r,t):
    terms=[R[(t*j+2*int(c))%6] for j,c in enumerate(C[r%6])]
    return tuple(map(sum,zip(*terms)))
def multiply_conjugate(x,y):
    a,b=x;c,d=y
    return a*c+a*d+b*d,b*c-a*d
def codeword(x):
    return x+tuple(sum(x[i]*A[i][j] for i in range(4))%6 for j in range(4))
state={}
base=[codeword(x) for x in product(range(6),repeat=4)]
for x in product(range(6),repeat=4):
    v=codeword(x)
    for t in range(6):
        k=tuple((z+t*(i in (0,2)))%6 for i,z in enumerate(v))
        f=F(x[2]-x[0],t)
        if f!=(0,0):
            assert k not in state
            state[k]=f
assert len(state)==6480
assert sum(multiply_conjugate(v,v)[0] for v in state.values())==216**2
bad={(0,1,2,7):36,(0,2,3,5):36,(0,2,4,6):324}
hits=0; pairs=0
for S in combinations(range(8),4):
    if 0 not in S: continue
    T=tuple(i for i in range(8) if i not in S)
    columns=defaultdict(list)
    for w,f in state.items():
        columns[tuple(w[i] for i in T)].append((tuple(w[i] for i in S),f))
    entries=defaultdict(lambda:[0,0])
    for column in columns.values():
        for r,f in column:
            for s,g in column:
                a,b=multiply_conjugate(f,g)
                entries[r,s][0]+=a;entries[r,s][1]+=b;pairs+=1
    diag=sum(r==s and v==[36,0] for (r,s),v in entries.items())
    success=diag==1296 and all(r==s or v==[0,0] for (r,s),v in entries.items())
    assert success==(S not in bad)
    if success:hits+=1
    else:
        assert 0 in S and 2 in S
        p=len({tuple(w[i] for i in S) for w in base})
        q=len({tuple(w[i] for i in T) for w in base})
        assert p*q%1296==0 and p*q//1296==bad[S]
        print("failed cut",S,"Schmidt rank",bad[S])
assert hits==32
print("nonzero coefficients",len(state),"balanced cuts",35,"successes",hits,"ordered marginal count",2*hits,"exact contributions",pairs)
