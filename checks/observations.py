"""Exact empirical feature-read counts. Run with Python 3 and an internet connection.
An optional directory argument points to local copies named robot and slump.
"""
import csv
from itertools import combinations
from urllib.request import urlopen
from hashlib import sha256
from decimal import Decimal
from pathlib import Path
import sys

BASE = 'https://archive.ics.uci.edu/ml/machine-learning-databases/'


def read(name, path, checksum):
    if len(sys.argv) == 2:
        data = (Path(sys.argv[1])/name).read_bytes()
    else:
        with urlopen(BASE + path, timeout=30) as response:
            data = response.read()
    if sha256(data).hexdigest() != checksum:
        raise ValueError('input changed: ' + name)
    return data.decode('ascii').splitlines()


def report(records, expected):
    # A deterministic decision tree can stop only on single-label buckets.
    # For each root, mixed rows give a lower bound on additional queries.
    # If one fixed second column resolves every mixed row we attain that bound.
    X, y = zip(*records)
    cols = range(len(X[0]))
    def mixed(js):
        labels = {}
        keys = [tuple(row[j] for j in js) for row in X]
        for key, label in zip(keys, y):
            labels.setdefault(key, set()).add(label)
        return sum(len(labels[k]) > 1 for k in keys)
    singles = [mixed([j]) for j in cols]
    assert min(singles) > 0 and len(set(y)) > 1
    pairs = [pair for pair in combinations(cols, 2) if mixed(pair)==0]
    root, second = expected[-2:]
    assert singles[root]==min(singles) and tuple(sorted((root,second))) in pairs
    metrics = (len(records),len(pairs),len(records)*2,len(records)+singles[root],root,second)
    if metrics != expected:
        raise ValueError(metrics)
    print('rows, valid pairs, fixed total, adaptive total, root, fallback', metrics)


def robot():
    lines=read('robot','robotfailure-mld/lp2.data',
               '565096a67cc8b9e4cef299316b3ab769054215a6342636e208611eafa780f950')
    parts=iter(line.strip() for line in lines if line.strip())
    rows=[]
    for label in parts:
        values=tuple(v for _ in range(15) for v in map(int,next(parts).split()))
        assert len(values)==90
        rows.append((values,label))
    report(rows,(47,1882,94,52,27,0))


def slump():
    lines=read('slump','concrete/slump/slump_test.data',
               '78cea9fbb28ad8fc17f389e216e724dc04642c6c363143e67f6bcb97e74525ee')
    rows=[(tuple(map(Decimal,r[1:8])),Decimal(r[8])>=15) for r in csv.reader(lines[1:]) if r]
    report(rows,(103,8,206,109,5,0))


if __name__=='__main__':
    robot()
    slump()
