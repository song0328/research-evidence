"""Check scratch.md on all binary 3x3 matrices and all write orders."""
from itertools import permutations, product

def span(rows):
    values = {0}
    for row in rows:
        values |= {x ^ row for x in values}
    return values

def required(target, order):
    visible = [1, 2, 4]
    peak = 0
    for j in order:
        visible[j] = target[j]
        peak = max(peak, len(span(visible + list(target))).bit_length()
                   - len(span(visible)).bit_length())
    return peak

def possible(target, order, slots):
    visible = [1, 2, 4]
    states = {(0,) * slots}
    for j in order:
        pending = list(states)
        while pending:
            state = pending.pop()
            for value in span(visible + list(state)):
                for i in range(slots):
                    candidate = state[:i] + (value,) + state[i+1:]
                    if candidate not in states:
                        states.add(candidate)
                        pending.append(candidate)
        states = {s for s in states if target[j] in span(visible + list(s))}
        visible[j] = target[j]
    return bool(states)

if __name__ == '__main__':
    counts = [0, 0]
    for matrix in product(range(8), repeat=3):
        for order in permutations(range(3)):
            k = required(matrix, order)
            if not possible(matrix, order, k) or (k and possible(matrix, order, k-1)):
                raise ValueError((matrix, order))
            counts[k] += 1
    print('zero and one temporary word:', counts)
