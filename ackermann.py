#!/usr/bin/env python3
"""ackermann - Ackermann function and recursive function explorer."""
import sys, functools

@functools.lru_cache(maxsize=None)
def ackermann(m, n):
    if m == 0: return n + 1
    if n == 0: return ackermann(m - 1, 1)
    return ackermann(m - 1, ackermann(m, n - 1))

@functools.lru_cache(maxsize=None)
def fibonacci(n):
    if n <= 1: return n
    return fibonacci(n-1) + fibonacci(n-2)

@functools.lru_cache(maxsize=None)
def collatz_len(n):
    if n == 1: return 0
    if n % 2 == 0: return 1 + collatz_len(n // 2)
    return 1 + collatz_len(3 * n + 1)

def collatz_seq(n):
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    return seq

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage:\n  ackermann.py ack M N\n  ackermann.py fib N\n  ackermann.py collatz N\n  ackermann.py table"); return
    if args[0] == 'ack':
        m, n = int(args[1]), int(args[2])
        if m > 3 and n > 10: print("Warning: may be very slow"); return
        print(f"  A({m},{n}) = {ackermann(m, n)}")
    elif args[0] == 'fib':
        n = int(args[1])
        print(f"  F({n}) = {fibonacci(n)}")
    elif args[0] == 'collatz':
        n = int(args[1])
        seq = collatz_seq(n)
        print(f"  Collatz({n}): {len(seq)-1} steps, max={max(seq)}")
        if len(seq) <= 50: print(f"  Sequence: {' → '.join(map(str, seq))}")
    elif args[0] == 'table':
        print("  Ackermann table (m=0..3, n=0..6):")
        print(f"  {'':>4}" + ''.join(f"{n:>8}" for n in range(7)))
        for m in range(4):
            row = f"  m={m}" + ''.join(f"{ackermann(m,n):>8}" for n in range(7))
            print(row)

if __name__ == '__main__': main()
