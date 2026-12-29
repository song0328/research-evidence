#!/usr/bin/env python3
"""Independent shortest-word census for p=3,...,10. Python 3 standard library."""


def machine(p):
    """Wang & Dong, arXiv:2610.07044v2 §2. Start with loops, then add matchings."""
    n, cut = 3 * p, 2 * p
    a = list(range(n))
    b = list(range(n))

    def match(row, lo, end):
        for i in range(lo, end - 1, 2):
            row[i], row[i + 1] = i + 1, i

    match(a, 1, cut - 1)
    match(a, cut + 2, n)
    match(b, 0, cut)
    match(b, cut + 1, n)
    a[cut - 1:cut + 2] = [cut, cut + 1, 3]
    b[cut] = 2
    return {'a': a, 'b': b}


def census(rows):
    """Count all labelled paths at first arrival, including both parallel labels."""
    full = frozenset(range(len(rows['a'])))
    seen = {full}
    layer = {full: 1}
    depth = 0
    while layer:
        targets = {next(iter(s)): m for s, m in layer.items() if len(s) == 1}
        if targets:
            return depth, targets, len(seen)
        following = {}
        for s, count in layer.items():
            for row in rows.values():
                image = frozenset(row[i] for i in s)
                # Only discard strictly earlier layers. A longer prefix to the
                # same subset could be shortened without changing its suffix.
                if image not in seen:
                    following[image] = following.get(image, 0) + count
        seen.update(following)
        layer = following
        depth += 1
    raise ValueError('No reset word')


def candidates(p):
    c, u = 'ba', 'ab'
    start = c * p + u * (p - 1)
    finish = c * (p - 2)
    for j in range(2 * p - 2, p - 1, -1):
        finish += 'a' + c * j
    finish += u * p
    return [start + middle + finish for middle in ('aaaa', 'abba')]


def check(p):
    rows = machine(p)
    depth, targets, visited = census(rows)
    if depth != 3 * p * p + 4 * p - 1 or targets != {2: 2}:
        raise AssertionError((p, depth, targets))
    words = candidates(p)
    if len(set(words)) != 2:
        raise AssertionError('Duplicate candidates')
    for word in words:
        # Replay each origin separately, without the subset BFS.
        for origin in range(3 * p):
            state = origin
            for letter in word:
                state = rows[letter][state]
            if state != 2 or len(word) != depth:
                raise AssertionError((p, word, origin, state))
    print(p, depth, sum(targets.values()), *targets, visited, 'aaaa+abba PASS')


if __name__ == '__main__':
    print('p rt shortest_words target subsets_through_rt replay')
    for p in range(3, 11):
        check(p)
