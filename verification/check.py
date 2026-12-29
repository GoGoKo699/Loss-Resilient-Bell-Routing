"""Grid checks in GF(8), followed by exhaustive endpoint incidences."""
from itertools import product,combinations

def multiply(a,b):
    v=0
    while a:
        if a&1: v^=b
        a>>=1
        b<<=1
        if b&8: b^=0b1011
    return v

for a in range(1,8):
    assert len({multiply(a,b) for b in range(8)})==8
D=[[(i+j)%5 for j in range(1,5)] for i in range(5)]
for i,j in product(range(5),repeat=2):
    assert D[j].count(i)==int(i!=j)
    assert all((x==y)==(i==j) for x,y in zip(D[i],D[j]))

def line(w,i,col):
    x,y=w[:4],w[4:]
    slopes=D[i] if col else [i]*4
    return tuple(v^multiply(a,u) for a,u,v in zip(slopes,x,y))

u=(0,)*8
v=(1,2,3,4,5,6,7,0)
for h in range(1,8):
    for w in [(h,)*8,(h,0,0,0,h,0,0,0),tuple(multiply(x,h) for x in range(8))]:
        bad={i for i in range(5) for c in (0,1) for z in (u,v)
             if line(w,i,c)==line(z,i,c)}
        assert len(bad)<=4
sites=list(product(range(4),repeat=2))
for a,b in combinations(sites,2):
    def row(p): return {u for u in sites if u[0]==p[0]}|{"helper"}
    def col(p): return {u for u in sites if u[1]==p[1]}|{"helper"}
    assert ((row(a)&col(a))^(row(b)&col(b)))=={a,b}
print("Five-grid slope and sample-loss tests passed. Checked 120 endpoint pairs.")
