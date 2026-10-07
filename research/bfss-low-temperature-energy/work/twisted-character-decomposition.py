#!/usr/bin/env python3
"""Exact SU(2) x Spin(9) decomposition of the 48-Majorana Fock module."""
from collections import Counter
from itertools import product, combinations
from fractions import Fraction
import json
from pathlib import Path

ZERO = (0, 0, 0, 0)
def add(a, b):
    return tuple(x + y for x, y in zip(a, b))
def mul(a, b):
    out = Counter()
    for x, nx in a.items():
        for y, ny in b.items():
            out[add(x, y)] += nx * ny
    return {w: n for w, n in out.items() if n}
def summand(a, b, scale=1):
    out = Counter(a)
    for w, n in b.items():
        out[w] += scale * n
    return {w: n for w, n in out.items() if n}
def exterior(weights, degree):
    es = [Counter({ZERO: 1})] + [Counter() for _ in range(degree)]
    for ix, w in enumerate(weights):
        for p in range(min(degree, ix + 1), 0, -1):
            for v, n in es[p-1].items():
                es[p][add(w, v)] += n
    return es

# All weights are scaled by two. The Spin(9) vector has weights 0,+/-e_i.
vector_weights = [ZERO]
for i in range(4):
    for s in (-2, 2):
        v = [0]*4
        v[i] = s
        vector_weights.append(tuple(v))
spin_weights = list(product((-1, 1), repeat=4))
vector = Counter(vector_weights)
spinor = Counter(spin_weights)
sym2 = Counter(add(a,b) for i,a in enumerate(vector_weights) for b in vector_weights[i:])
char44 = summand(sym2, {ZERO:1}, -1)
char84 = exterior(vector_weights, 3)[3]
char128 = summand(mul(vector,spinor), spinor, -1)
color_fermion = summand(summand(char44, char84), char128)
assert sum(color_fermion.values()) == 256
# Independently obtain the local Clifford character from its eight weight pairs.
positive_spin_weights=[w for w in spin_weights if w[0]>0]
direct_clifford=Counter()
for signs in product((-1,1),repeat=8):
    doubled=[sum(sign*w[k] for sign,w in zip(signs,positive_spin_weights)) for k in range(4)]
    assert all(v%2==0 for v in doubled)
    direct_clifford[tuple(v//2 for v in doubled)]+=1
assert direct_clifford==color_fermion
ext = exterior(spin_weights, 16)

roots = []
for i in range(4):
    e = [0]*4
    e[i] = 2
    roots.append(tuple(e))
    for j in range(i+1,4):
        for s in (-2,2):
            e=[0]*4
            e[i]=2
            e[j]=s
            roots.append(tuple(e))
assert len(roots)==16

def decompose(char):
    cur = dict(char)
    for root in roots:
        shifted = {add(w,tuple(-v for v in root)):n for w,n in cur.items()}
        cur = summand(cur, shifted, -1)
    out = {w:n for w,n in cur.items() if w[0]>=w[1]>=w[2]>=w[3]>=0}
    assert all(n>0 for n in out.values())
    return out

rho2=(7,5,3,1)
def dimension(w):
    shifted=tuple(x+y for x,y in zip(w,rho2))
    result=Fraction(1)
    for root in roots:
        result *= Fraction(sum(x*y for x,y in zip(shifted,root)),sum(x*y for x,y in zip(rho2,root)))
    assert result.denominator==1
    return int(result)
def casimir(w):
    value=Fraction(sum(x*(x+2*y) for x,y in zip(w,rho2)),4)
    return value

local_decomposition=decompose(color_fermion)
assert local_decomposition=={(4,0,0,0):1,(2,2,2,0):1,(3,1,1,1):1}
assert all(casimir(w)==18 for w in local_decomposition)

out=[]
total=0
first_moment=Fraction(0)
for j in range(9):
    difference=summand(ext[8+j],ext[9+j] if j<8 else {},-1)
    char=mul(color_fermion,difference)
    decomposition=decompose(char)
    dimsum=0
    row=[]
    for w,n in sorted(decomposition.items()):
        dim=dimension(w)
        c9=casimir(w)
        C=720-6*j*(j+1)-8*c9
        assert C.denominator==1 and C>=0
        dimsum+=n*dim
        first_moment+=(2*j+1)*n*dim*C
        row.append(dict(weight=w,mult=n,dimension=dim,c9=str(c9),C=int(C)))
    assert dimsum==sum(char.values())
    total+=(2*j+1)*dimsum
    out.append(dict(j=j,dimension=dimsum,irreps=row))
    print(f'j={j}: dimension={dimsum}, irreps={len(row)}, Cmax={max(r["C"] for r in row)}',flush=True)
assert total==2**24
assert first_moment==216*total
top=[(row['j'],rep) for row in out for rep in row['irreps'] if rep['C']==720]
assert len(top)==1 and top[0][0]==0
assert top[0][1]['weight']==(0,0,0,0) and top[0][1]['mult']==top[0][1]['dimension']==1
print('total',total,'normalized trace C',first_moment/total)
destination=Path(__file__).with_suffix('.json')
destination.write_text(json.dumps(out,indent=2)+'\n')
print('Saved',destination)
