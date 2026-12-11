"""Exact finite checks of the alternating-cycle and power-sum coefficients."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial


def matchings(labels):
    if not labels:
        yield ()
        return
    a = labels[0]
    for j in range(1, len(labels)):
        for tail in matchings(labels[1:j] + labels[j+1:]):
            yield ((a, labels[j]),) + tail


def partner(pairs, n):
    p = [0] * n
    for a, c in pairs:
        p[a], p[c] = c, a
    return tuple(p)


def graph_data(p):
    q, parts = {}, []
    for root in reversed(range(len(p))):
        if root in q:
            continue
        q[root] = 0
        stack, size = [root], 0
        while stack:
            x = stack.pop()
            size += 1
            for y in (x ^ 1, p[x]):
                if y not in q:
                    q[y] = 1 - q[x]
                    stack.append(y)
                else:
                    assert q[y] != q[x]
        parts.append(size // 2)
    return tuple(sorted(parts)), q


@lru_cache(None)
def coset_type(p):
    return graph_data(p)[0]


def swap(p, a, c):
    def s(x):
        return c if x == a else a if x == c else x
    return tuple(s(p[s(x)]) for x in range(len(p)))


def occurrence_row(rho, b):
    out = defaultdict(Q)
    for u, r in enumerate(rho):
        rest = rho[:u] + rho[u+1:]
        for d in range(1, r):
            out[tuple(sorted(rest + (d, r-d)))] += Q(r, 2)
        out[rho] += b * Q(r * (r-1), 2)
        for v, s in enumerate(rho):
            if u != v:
                tail = tuple(x for j, x in enumerate(rho) if j not in (u, v))
                out[tuple(sorted(tail + (r+s,)))] += Q((1+b) * r * s, 2)
    return {x: y for x, y in out.items() if y}


def differential_column(rho, b):
    # Literal monomial derivatives, including the repeated-index factors.
    m, out, k = Counter(rho), defaultdict(Q), sum(rho)
    def emit(changes, coefficient):
        if not coefficient:
            return
        n = m.copy()
        for i, delta in changes:
            n[i] += delta
        assert all(x >= 0 for x in n.values())
        lam = tuple(sorted(i for i in n for _ in range(n[i])))
        out[lam] += coefficient
    for i in range(1, k+1):
        emit([], b * Q(i*(i-1)*m[i], 2))
        for j in range(1, k+1):
            emit([(i,-1),(j,-1),(i+j,1)],
                 Q((1+b)*i*j*m[i]*(m[j]-(i==j)), 2))
            emit([(i,1),(j,1),(i+j,-1)], Q((i+j)*m[i+j], 2))
    return {x: y for x, y in out.items() if y}


def norm(rho, b):
    out = (1+b)**len(rho)
    for r, m in Counter(rho).items():
        out *= r**m * factorial(m)
    return out


def main():
    matching_checks = 0
    for k in range(1, 6):
        ps = [partner(x, 2*k) for x in matchings(tuple(range(2*k)))]
        types = sorted({coset_type(p) for p in ps})
        for b in (0, 1, 2):
            rows = {rho: occurrence_row(rho, b) for rho in types}
            for p in ps:
                rho, q = graph_data(p)
                actual = Counter()
                for c in range(0, 2*k, 2):
                    for a in range(c):
                        actual[coset_type(swap(p,a,c))] += 1 if q[a] == q[c] else b
                assert {x:y for x,y in actual.items() if y} == rows[rho]
                matching_checks += 1
            for rho in types:
                assert differential_column(rho,b) == rows[rho]
                for lam in types:
                    assert rows[lam].get(rho,0) * norm(rho,b) == rows[rho].get(lam,0) * norm(lam,b)
        print(f'k={k}: {len(ps)} matchings, {len(types)} coset types; b=0,1,2: PASS')
    print(f'{matching_checks} matching/parameter checks; exact cycle counts and normalized differential coefficients: PASS')


if __name__ == '__main__':
    main()
