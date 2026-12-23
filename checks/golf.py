"""Exhaustive inverse-pair exact cover for the 30/5 and 42/6 upper bounds.
See golf.md for the reduction. Standard Python, no solver or saved search tree.
"""
from itertools import permutations, combinations
from math import comb


def exclude(n):
    coords = list(combinations(range(n), 2))
    rows, masks = {}, {}
    for p in permutations(range(n)):
        if any(p[p[i]] == i for i in range(n)):
            continue
        inv = tuple(p.index(i) for i in range(n))
        if p > inv:
            continue
        idx = len(rows)
        row = [(i, j, f[i], f[j]) for f in (p, inv) for i, j in coords]
        assert len(set(row)) == 2 * len(coords)
        rows[p] = row
        for t in row:
            masks[t] = masks.get(t, 0) | (1 << idx)
    assert len(masks) == (n-1)*(n-2)*comb(n, 2)
    # Each inverse pair occupies two slots in each pair of coordinates.
    slots = {key: 1 << i for i, key in enumerate(masks)}
    covers = [sum(slots[s] for s in row) for row in rows.values()]
    incompatible = []
    for row in rows.values():
        conflicts = 0
        for s in row:
            conflicts |= masks[s]
        incompatible.append(conflicts)
    choices = list(masks.values())
    nodes = 0

    def exists(need, allowed):
        nonlocal nodes
        nodes += 1
        if need == 0:
            return True
        todo, best = need, allowed
        while todo:
            bit = todo & -todo
            todo ^= bit
            option = allowed & choices[bit.bit_length()-1]
            if not option:
                return False
            if option.bit_count() < best.bit_count():
                best = option
        while best:
            bit = best & -best
            best ^= bit
            r = bit.bit_length()-1
            if exists(need ^ covers[r], allowed & ~incompatible[r]):
                return True
        return False

    # Conjugacy types of the forced first row, up to relabeling.
    representatives = {}
    for idx, p in enumerate(rows):
        unseen = set(range(n))
        lengths = []
        while unseen:
            a = min(unseen)
            length = 0
            while a in unseen:
                unseen.remove(a)
                length += 1
                a = p[a]
            lengths.append(length)
        representatives.setdefault(tuple(sorted(lengths)), idx)
    assert set(representatives) == ({(7,), (3,4)} if n == 7 else {(8,), (3,5), (4,4)})
    for typ, idx in representatives.items():
        if exists(((1<<len(slots))-1) ^ covers[idx], ((1<<len(rows))-1) & ~incompatible[idx]):
            raise ValueError(('cover found', typ))
    print(n, 'rounds excluded, inverse pairs', len(rows), 'slots', len(slots), 'nodes', nodes)


if __name__ == '__main__':
    # Seven rounds on 42 players. Each pair within a group has a unique slope.
    pairs = set()
    for r in range(7):
        groups = [[(x, (y+r*x)%7) for x in range(6)] for y in range(7)]
        assert len({p for group in groups for p in group}) == 42
        for group in groups:
            pairs.update(combinations(group, 2))
    assert len(pairs) == 735
    for size in [7, 8]:
        exclude(size)
