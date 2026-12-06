"""Exhaustive verification for M_4(F_2); Python 3, standard library only.

Each row is a 4-bit integer; a matrix is a 16-bit integer in row order.
The symplectic form uses basis (e1, e2, f1, f2). Addition is XOR.
"""
from collections import Counter

SIZE = 1 << 16

def rows(a):
    return [(a >> (4*i)) & 15 for i in range(4)]

def pack(rs):
    return sum(r << (4*i) for i, r in enumerate(rs))

def transpose(a):
    rs = rows(a)
    return pack([sum(((rs[i] >> j) & 1) << i for i in range(4)) for j in range(4)])

def multiply(a,b):
    br = rows(b)
    lookup = [0]*16
    for mask in range(1,16):
        bit = mask & -mask
        lookup[mask] = lookup[mask ^ bit] ^ br[bit.bit_length()-1]
    return pack([lookup[r] for r in rows(a)])

def rank(a):
    rs = rows(a)
    d = 0
    for j in range(4):
        pivot = next((i for i in range(d,4) if (rs[i] >> j) & 1),None)
        if pivot is None:
            continue
        rs[d],rs[pivot] = rs[pivot],rs[d]
        for i in range(d+1,4):
            if (rs[i] >> j) & 1:
                rs[i] ^= rs[d]
        d += 1
    return d

J = pack([4,8,1,2])
I = pack([1,2,4,8])

def adjoint(a):
    return multiply(multiply(J,transpose(a)),J)

def main():
    rank_cache = [rank(a) for a in range(SIZE)]
    adj = [adjoint(a) for a in range(SIZE)]
    group = [a for a in range(SIZE) if multiply(adj[a],a)==I]
    pair_sums = {s ^ t for s in group for t in group}
    assert len(group)==720
    assert len(pair_sums)==61936
    # Compare exact pairwise sums with the power-rank criterion for every matrix.
    totals, pair_counts = Counter(), Counter()
    for a in range(SIZE):
        b,c = multiply(adj[a],a),multiply(a,adj[a])
        criterion = (rank_cache[b] == rank_cache[c] and
                     rank_cache[multiply(b,b)] == rank_cache[multiply(c,c)])
        assert criterion == (a in pair_sums), f"Mismatch at {a:#06x}"
        r = rank_cache[a]
        totals[r] += 1
        pair_counts[r] += int(criterion)
    # Verify exact three-summand coverage for every A, not just the complement.
    assert all(any((a ^ s) in pair_sums for s in group) for a in range(SIZE))
    print(f"|Sp(4,2)| = {len(group)}")
    print("rank  total  in_Sigma2  not_in_Sigma2")
    for r in range(5):
        print(f"{r:4} {totals[r]:6} {pair_counts[r]:10} {totals[r]-pair_counts[r]:13}")
    assert set(group) <= pair_sums
    print("Positive additive lengths:",len(group),len(pair_sums)-len(group),SIZE-len(pair_sums))
    print("All 65,536 matrices satisfy the two-summand criterion and exact three-summand coverage.")

if __name__ == '__main__':
    main()
