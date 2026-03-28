#!/usr/bin/env python3
"""Integer sequences — Fibonacci, primes, triangular, Catalan, etc."""
import sys, math
def fibonacci(n): 
    a,b=0,1; r=[]
    for _ in range(n): r.append(a); a,b=b,a+b
    return r
def primes(n):
    r=[]; x=2
    while len(r)<n:
        if all(x%p for p in r): r.append(x)
        x+=1
    return r
def triangular(n): return [i*(i+1)//2 for i in range(1,n+1)]
def catalan(n):
    def c(k): return math.comb(2*k,k)//(k+1)
    return [c(i) for i in range(n)]
def factorial(n): return [math.factorial(i) for i in range(n)]
def powers(n,k=2): return [i**k for i in range(n)]
def cli():
    seq=sys.argv[1] if len(sys.argv)>1 else "fibonacci"
    n=int(sys.argv[2]) if len(sys.argv)>2 else 15
    seqs={"fibonacci":fibonacci,"primes":primes,"triangular":triangular,"catalan":catalan,"factorial":factorial,"squares":lambda n:powers(n,2),"cubes":lambda n:powers(n,3)}
    fn=seqs.get(seq)
    if not fn: print(f"Available: {list(seqs.keys())}"); sys.exit(1)
    r=fn(n); print(f"  {seq}({n}): {r}")
    print(f"  Sum: {sum(r)}")
if __name__=="__main__": cli()
