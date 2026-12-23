"""Count additions on an independently downloaded, fixed Matrix Market input."""
import hashlib
import struct
import sys
from pathlib import Path
from fractions import Fraction
from functools import lru_cache

def require(test):
    if not test:
        raise ValueError("check failed")

def exact(x, fmt):
    return Fraction(struct.unpack(fmt, struct.pack(fmt, float(x)))[0]) == x

def split(values):
    # A binary tree can have any nonempty subset as a subtree. A block
    # is safe in every order iff every one of those sums fits exactly.
    totals = [Fraction(0)]
    for x in values:
        totals.extend([s + x for s in totals])
    require(all(exact(x, 'd') for x in totals))
    low = [exact(x, 'f') for x in totals]
    for bit in (1 << i for i in range(len(values))):
        for mask in range(len(low)):
            if mask & bit:
                low[mask] &= low[mask ^ bit]

    @lru_cache(None)
    def blocks(mask):
        if not mask:
            return 0
        if low[mask]:
            return 1
        # The block containing the first remaining position is unique.
        first = mask & -mask
        sub = mask ^ first
        best = len(values)
        while True:
            group = sub | first
            if low[group]:
                best = min(best, 1 + blocks(mask ^ group))
            if not sub:
                return best
            sub = (sub - 1) & (mask ^ first)
    return blocks(len(low) - 1)

def main(filename):
    raw = Path(filename).read_bytes()
    require(hashlib.sha256(raw).hexdigest() ==
            'e2a34f2243bac0d2a130e1447658cdd63a0ed79c18ab4a3bd41055b232ea16a4')
    lines = iter(line.split() for line in raw.decode().splitlines() if line.strip() and not line.startswith('%'))
    m, n, nnz = map(int, next(lines))
    rows = [[] for _ in range(m)]
    for a, b, value in lines:
        i, j = int(a)-1, int(b)-1
        x = Fraction(struct.unpack('f', struct.pack('f', float(value)))[0])
        rows[i].append(x)
        if i != j:
            rows[j].append(x)
    groups = sum(map(split, rows))
    terms = sum(map(len, rows))
    require((m, n, terms, groups) == (48, 48, 400, 222))
    print('groups', groups, 'binary64 adds', groups-m, 'binary32 adds', terms-groups,
          'all binary64 baseline', terms-m)

if __name__ == '__main__':
    main(sys.argv[1])
