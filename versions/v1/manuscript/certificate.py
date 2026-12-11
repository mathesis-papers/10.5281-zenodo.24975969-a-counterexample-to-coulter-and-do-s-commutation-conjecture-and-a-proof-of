from collections import defaultdict
from functools import lru_cache
E = tuple(x ^ 1 for x in range(12))
T = (4,6,8,10,0,9,1,11,2,5,3,7)
def act(p, a, c):
    def s(x): return c if x == a else a if x == c else x
    return tuple(s(p[s(x)]) for x in range(12))
@lru_cache(None)
def charge(p):
    q = {}
    for root in range(11,-1,-1):
        if root in q: continue
        q[root] = 0; stack = [root]
        while stack:
            x = stack.pop()
            for y in (E[x],p[x]):
                if y not in q:
                    q[y] = 1-q[x]; stack.append(y)
                else: assert q[y] == 1-q[x]
    return tuple(q[x] for x in range(12))
def J(v, i):
    out = defaultdict(int); c = 2*i-2
    for p, coefficient in v.items():
        for a in range(c):
            n = act(p,a,c); q = charge(n)
            out[n] += coefficient*(1 if q[a] == q[c] else 2)
    return dict(out)
v = {E: 1}
for i in (3,4,5,6,6): v = J(v,i)
L = J(J(v,4),2).get(T,0)
R = J(J(v,2),4).get(T,0)
assert (L,R) == (78,81)
print(L,R)
