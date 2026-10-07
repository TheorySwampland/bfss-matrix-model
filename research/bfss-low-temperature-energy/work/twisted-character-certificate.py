#!/usr/bin/env python3
"""Exact scalar character of the SU(2) large-mass effective fermion Hamiltonian."""
from pathlib import Path
from collections import Counter
import json
import math

rows=json.loads(Path(__file__).with_name('twisted-character-decomposition.json').read_text())
# chi_j(x)=U_j(x)+U_{j-1}(x), x=cos(theta)=2u-1.
chi=[[1],[-1,4]]
for j in range(2,9):
    v=[0]*(j+1)
    for k,a in enumerate(chi[j-1]):
        v[k]-=2*a
        v[k+1]+=4*a
    for k,a in enumerate(chi[j-2]):
        v[k]-=a
    chi.append(v)
coeff=[Counter() for _ in range(9)]
for row in rows:
    j=row['j']
    for rep in row['irreps']:
        gap=720-rep['C']
        assert gap%4==0
        n=gap//4
        for k,c in enumerate(chi[j]):
            coeff[k][n]+=c*rep['mult']*rep['dimension']

def divide_one_minus_q(poly):
    result={}
    s=0
    for j in range(max(poly)):
        s+=poly.get(j,0)
        if s: result[j]=s
    assert s+poly.get(max(poly),0)==0
    return result

certificate=[]
for k,p in enumerate(coeff):
    p={j:c for j,c in p.items() if c}
    order=0
    while sum(p.values())==0:
        p=divide_one_minus_q(p)
        order+=1
    assert order==8-k
    prefix=0
    prefix_values=[]
    for j in range(max(p)+1):
        prefix+=p.get(j,0)
        prefix_values.append(prefix)
    # Abel certificate: R(q)=(1-q) sum_{j<d} S_j q^j + S_d q^d.
    assert min(prefix_values)>=0
    assert sum(p.values())>0
    if k>=2:
        assert min(p.values())>0
    data=dict(u_power=k,order=order,degree=max(p),negative_coefficients=sum(c<0 for c in p.values()),prefix_min=min(prefix_values),at_one=sum(p.values()))
    certificate.append(data)
    print(data)
assert coeff[0].get(0)==1
print('Exact integer certificate: effective character is strictly positive for a>0, all SU(2) angles.')
Path(__file__).with_name('twisted-character-polynomial.json').write_text(json.dumps([{str(j):c for j,c in p.items() if c} for p in coeff],indent=2)+'\n')
Path(__file__).with_name('twisted-character-certificate.json').write_text(json.dumps(certificate,indent=2)+'\n')
