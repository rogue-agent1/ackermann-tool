#!/usr/bin/env python3
"""ackermann - Ackermann function calculator."""
import sys
def ackermann(m, n, memo={}):
    if (m, n) in memo: return memo[(m, n)]
    if m == 0: r = n + 1
    elif n == 0: r = ackermann(m - 1, 1, memo)
    else: r = ackermann(m - 1, ackermann(m, n - 1, memo), memo)
    memo[(m, n)] = r; return r
if __name__ == "__main__":
    sys.setrecursionlimit(100000)
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    print(f"A({m},{n}) = {ackermann(m, n)}")
