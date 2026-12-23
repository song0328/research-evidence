#!/usr/bin/env python3
"""Construct and verify the 30-vertex example with exact integer arithmetic."""
from fractions import Fraction

N = 30

def construct():
    A = [[0]*N for _ in range(N)]
    def add(i,j):
        A[i][j] = A[j][i] = 1
    for i in range(11):
        for j in range(i+1,11):
            add(i,j)
        for j in range(11):
            if (j-i)%11 in {1,3,4,5,9}:
                add(i,11+j)
        for j in range(22,30):
            add(i,j)
    for i in range(8):
        for j in range(i+1,8):
            if (i^j).bit_count() >= 2:
                add(22+i,22+j)
    return A

def comp(A):
    return [[0 if i==j else 1-v for j,v in enumerate(row)]
            for i,row in enumerate(A)]

def connected(A):
    seen={0}
    todo=[0]
    while todo:
        i=todo.pop()
        for j,yes in enumerate(A[i]):
            if yes and j not in seen:
                seen.add(j)
                todo.append(j)
    return len(seen)==N

def strict_certificate(A,p,q):
    d=[sum(row) for row in A]
    s=sum(d)
    M=[[p*s*d[i]*(i==j)+(q-p)*d[i]*d[j]-q*s*A[i][j]
        for j in range(N)] for i in range(N)]
    if any(map(sum,M)):
        raise ValueError("row sums are not zero")
    M=[row[:-1] for row in M[:-1]]
    prev=1
    for k in range(N-1):
        pivot=M[k][k]
        if pivot<=0:
            return False
        for i in range(k+1,N-1):
            for j in range(i,N-1):
                z=M[i][j]*pivot-M[i][k]*M[k][j]
                v,rem=divmod(z,prev)
                if rem:
                    raise ValueError("inexact division")
                M[j][i]=M[i][j]=v
        prev=pivot
    return True

def main():
    A=construct()
    graphs=[A,comp(A)]
    if not all(connected(H) for H in graphs):
        raise SystemExit("connectivity failed")
    counts=[sum(map(sum,H))//2 for H in graphs]
    if counts!=[214,221]:
        raise SystemExit("edge counts differ")
    for t in (Fraction(1,7), Fraction(141232,1000000)):
        if not all(strict_certificate(H,t.numerator,t.denominator) for H in graphs):
            raise SystemExit(f"failed for {t}")
    if strict_certificate(A,141231,1000000):
        raise SystemExit("unexpected certificate on the lower threshold")
    print("30 connected vertices on both sides; edges: 214 and 221")
    print("Exact certificate: worse deficit in [0.141231, 0.141232), below 1/7")

if __name__=='__main__':
    main()
