"""Exact polynomial coefficients for the degree-six commutator witness."""
from collections import defaultdict
from verify_counts import graph_data, swap


def apply(vector, i):
    out = defaultdict(lambda: defaultdict(int))
    c = 2*i-2
    for p, coefficients in vector.items():
        for a in range(c):
            target = swap(p, a, c)
            _, charge = graph_data(target)
            shift = int(charge[a] != charge[c])
            for degree, coefficient in coefficients.items():
                out[target][degree+shift] += coefficient
    return {p: dict(c) for p, c in out.items()}


def main():
    identity = tuple(x ^ 1 for x in range(12))
    target = (4,6,8,10,0,9,1,11,2,5,3,7)
    v = {identity: {0: 1}}
    for i in (3,4,5,6,6):
        v = apply(v, i)
    left = apply(apply(v,4),2)[target]
    right = apply(apply(v,2),4)[target]
    assert left == {0:8,1:7,2:14}
    assert right == {0:7,1:7,2:15}
    difference = {d: left.get(d,0)-right.get(d,0) for d in left.keys() | right.keys()}
    assert {d:c for d,c in difference.items() if c} == {0:1,2:-1}
    print('[J2 J4 v]_T = 8 + 7*b + 14*b^2')
    print('[J4 J2 v]_T = 7 + 7*b + 15*b^2')
    print('difference = 1 - b^2')


if __name__ == '__main__':
    main()
