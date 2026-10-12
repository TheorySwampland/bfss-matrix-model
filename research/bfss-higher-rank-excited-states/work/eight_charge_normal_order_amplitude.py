"""Deterministic finite-coupling normal-order amplitudes with bounded memory.

This is a direct recurrence in the exterior algebra, with compressed symmetric
bosonic derivatives. It does not sample an inner amplitude or expand derivative
forests. Complex coordinates (Z, bar Z, Y), structural fermion supports, final
exterior grade reachability, and polynomial group degrees remove identically
zero entries. A memory cap is checked before arrays are allocated.

The returned value is the Gaussian-stripped ordered charge word; pass prefactor
1/16 for the physical eight-charge trial. The code accepts an adjoint ninth
charge as a general complex spinor. A memory refusal is not an amplitude.

Run from the research-unit root:
  uv run --no-project --with numpy --with numba python work/eight_charge_normal_order_amplitude.py --length 4 --grade 0
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations_with_replacement, product
import json
import math
import time

import numpy as np
from numba import njit, prange, set_num_threads

from eight_charge_normal_order_coefficient import build_charge, spinor_vector

POSITIVE_ORDER = (2, 3, 4, 5, 8, 9, 0, 1)


def complex_point(x):
    x = np.asarray(x).reshape(9, 8)
    z = (x[:6:2] + 1j * x[1:6:2]).reshape(-1)
    zb = (x[:6:2] - 1j * x[1:6:2]).reshape(-1)
    return np.concatenate((z, zb, x[6:].reshape(-1))).astype(complex)


def coordinate_expansion(mu, derivative=False):
    spatial, color = divmod(mu, 8)
    if spatial >= 6:
        return ((48 + 8 * (spatial - 6) + color, 1.0),)
    z = 8 * (spatial // 2) + color
    if derivative:
        return ((z, 1j if spatial % 2 else 1.0),
                (24 + z, -1j if spatial % 2 else 1.0))
    return ((z, -0.5j if spatial % 2 else 0.5),
            (24 + z, 0.5j if spatial % 2 else 0.5))


def transformed_polynomial(poly):
    result = defaultdict(complex)
    for monomial, value in poly.items():
        for expanded in product(*(coordinate_expansion(mu) for mu in monomial)):
            index = tuple(sorted(mu for mu, _ in expanded))
            coefficient = value
            for _, factor in expanded:
                coefficient *= factor
            result[index] += coefficient
    # The change of variables uses only exact binary factors and signed phases;
    # do not drop small coupling-dependent coefficients by a numeric tolerance.
    return {key: value for key, value in result.items() if value != 0}


@dataclass
class ComplexCharge:
    u: dict
    v: dict
    d: dict
    e: dict
    parameter: np.ndarray

    @classmethod
    def make(cls, parameter, g):
        source = build_charge(parameter, g=g)
        polynomial = [{mode: transformed_polynomial(poly)
                       for mode, poly in entry.items()} for entry in (source.u, source.v)]
        polynomial = [{mode: poly for mode, poly in entry.items() if poly}
                      for entry in polynomial]
        derivative = []
        for entry in (source.d, source.e):
            value = defaultdict(complex)
            for (mode, mu), coefficient in entry.items():
                for new_mu, factor in coordinate_expansion(mu, derivative=True):
                    value[mode, new_mu] += coefficient * factor
            derivative.append({key: z for key, z in value.items() if z != 0})
        return cls(*polynomial, *derivative, source.spinor)

    def coefficient(self, creation, point):
        source = self.u if creation else self.v
        result = {}
        for mode, poly in source.items():
            for monomial, value in poly.items():
                if not monomial:
                    result.setdefault((), np.zeros(64, complex))[mode] += value
                elif len(monomial) == 1:
                    mu = monomial[0]
                    result.setdefault((), np.zeros(64, complex))[mode] += value * point[mu]
                    result.setdefault((mu,), np.zeros(64, complex))[mode] += value
                else:
                    mu, nu = monomial
                    result.setdefault((), np.zeros(64, complex))[mode] += value * point[mu] * point[nu]
                    result.setdefault((mu,), np.zeros(64, complex))[mode] += value * point[nu]
                    result.setdefault((nu,), np.zeros(64, complex))[mode] += value * point[mu]
                    result.setdefault((mu, nu), np.zeros(64, complex))[mode] += value * (2 if mu == nu else 1)
        return result


def group_degree(monomial):
    count = [0, 0, 0]
    for mu in monomial:
        count[mu // 24] += 1
    return tuple(count)


def degree_maxima(patterns):
    """Delete dominated group-degree bounds, since jets only use downsets."""
    result = []
    for item in sorted(set(patterns), key=sum, reverse=True):
        if not any(all(a <= b for a, b in zip(item, old)) for old in result):
            result.append(item)
    return tuple(result)


def jet_groups(maximum, degree):
    return tuple((a, b, c) for a in range(degree + 1)
                 for b in range(degree - a + 1) for c in range(degree - a - b + 1)
                 if any(a <= p[0] and b <= p[1] and c <= p[2] for p in maximum))


def jet_count(maximum, degree):
    return sum(math.comb(23+a, a)*math.comb(23+b, b)*math.comb(23+c, c)
               for a, b, c in jet_groups(maximum, degree))


def jet_list(maximum, degree):
    by_group = {(group, order): tuple(combinations_with_replacement(range(24*group,24*(group+1)), order))
                for group in range(3) for order in range(degree + 1)}
    result = []
    for a, b, c in jet_groups(maximum, degree):
        for x, y, z in product(by_group[0,a], by_group[1,b], by_group[2,c]):
            result.append(x + y + z)
    result.sort(key=lambda item: (len(item), item))
    return tuple(result)


@dataclass
class Stage:
    mask: dict
    maximum: dict
    derivative_order: int
    bytes: int
    step: int


class MemoryLimit(RuntimeError):
    pass


def plan(charges, final_grades, max_bytes):
    n = len(charges)
    stages = [Stage({0: (0,)}, {0: ((0,0,0),)}, 0, 16, 0)]
    for step, charge in enumerate(reversed(charges), 1):
        remaining = n-step
        old = stages[-1]
        masks = defaultdict(set)
        maximum = defaultdict(set)
        for creation, poly, derivative in ((True,charge.u,charge.d),(False,charge.v,charge.e)):
            mode = sorted(set(poly) | {r for r, _ in derivative})
            poly_degree = {group_degree(monomial) for p in poly.values() for monomial in p}
            derivative_group = {mu//24 for _,mu in derivative}
            for grade, source in old.mask.items():
                target = grade + (1 if creation else -1)
                if target < 0 or not any(abs(target-k) <= remaining and (remaining-target+k)%2==0 for k in final_grades):
                    continue
                for mask in source:
                    for r in mode:
                        bit = 1 << r
                        if bool(mask & bit) != creation:
                            masks[target].add(mask ^ bit)
                for old_degree in old.maximum[grade]:
                    for p in poly_degree:
                        maximum[target].add(tuple(a+b for a,b in zip(old_degree,p)))
                    for group in derivative_group:
                        if old_degree[group]:
                            value = list(old_degree); value[group] -= 1
                            maximum[target].add(tuple(value))
        masks = {k: tuple(sorted(v)) for k,v in masks.items() if v}
        maximum = {k: degree_maxima(maximum[k]) for k in masks}
        if (step == 2 and 0 in maximum
                and np.array_equal(charges[-2].parameter, spinor_vector(0))
                and np.array_equal(charges[-1].parameter, spinor_vector(1))):
            # Exact top-pair reduction: its scalar is -3 i g W(Z).
            maximum[0] = ((3,0,0),)
        degree = min(remaining, 2*step)
        size = sum(16*len(masks[k])*jet_count(maximum[k],degree) for k in masks)
        if size + old.bytes > max_bytes:
            raise MemoryLimit(json.dumps({"step": step, "length": n,
                "requested_grades": sorted(final_grades), "state_bytes": size,
                "previous_state_bytes": old.bytes, "array_peak_bytes": size+old.bytes,
                "cap_bytes": max_bytes, "fermion_count": {k:len(v) for k,v in masks.items()},
                "jet_count": {k:jet_count(maximum[k],degree) for k in masks}}, sort_keys=True))
        stages.append(Stage(masks, maximum, degree, size, step))
    return stages


def transition(source, target, creation):
    lookup = {mask:i for i,mask in enumerate(target)}
    index = np.full((64,len(source)), -1, np.int32)
    sign = np.zeros((64,len(source)), np.int8)
    for column,mask in enumerate(source):
        for mode in range(64):
            bit=1<<mode
            if bool(mask & bit) != creation:
                destination=lookup.get(mask^bit)
                if destination is not None:
                    index[mode,column]=destination
                    sign[mode,column]=1-2*((mask & (bit-1)).bit_count()%2)
    return index,sign


def action_table(jets, source_lookup, coefficient, derivative):
    """CSR list of scalar mode actions for each requested output derivative."""
    offset=[0]; source=[]; mode=[]; value=[]
    for alpha in jets:
        combined=defaultdict(complex)
        count=Counter(alpha)
        def insert(beta, vector, factor=1):
            row=source_lookup.get(beta)
            if row is not None:
                for r in np.flatnonzero(vector):
                    combined[row,int(r)]+=factor*vector[r]
        if () in coefficient:
            insert(alpha,coefficient[()])
        for mu in count:
            key=(mu,)
            if key in coefficient:
                beta=list(alpha); beta.remove(mu)
                insert(tuple(beta),coefficient[key],count[mu])
        for mu,nu in combinations_with_replacement(count,2):
            key=(mu,nu)
            if key not in coefficient or (mu==nu and count[mu]<2):
                continue
            factor=count[mu]*count[nu] if mu!=nu else count[mu]*(count[mu]-1)//2
            beta=list(alpha);beta.remove(mu);beta.remove(nu)
            insert(tuple(beta),coefficient[key],factor)
        for (r,mu),coefficient_value in derivative.items():
            beta=tuple(sorted(alpha+(mu,)))
            row=source_lookup.get(beta)
            if row is not None:
                combined[row,r]+=coefficient_value
        for (row,r),z in combined.items():
            if z:
                source.append(row);mode.append(r);value.append(z)
        offset.append(len(value))
    return np.asarray(offset,np.int64),np.asarray(source,np.int32),np.asarray(mode,np.int8),np.asarray(value,complex)


@njit(parallel=True, cache=True)
def accumulate(output, source, index, sign, offset, input_row, mode, value):
    for row in prange(output.shape[0]):
        for term in range(offset[row],offset[row+1]):
            r=mode[term];source_row=input_row[term];coefficient=value[term]
            for column in range(source.shape[1]):
                destination=index[r,column]
                if destination>=0:
                    entry=source[source_row,column]
                    if entry!=0:
                        output[row,destination]+=coefficient*sign[r,column]*entry


def evaluate_word(order, x, g=1.0, final_grades=(0,), max_bytes=3*1024**3,
                  prefactor=1.0, threads=2, progress=False):
    """Return complete requested exterior components at one bosonic point.

    Return ({grade: (mode_masks, complex_coefficients)}, diagnostics). This is
    sufficient for any deterministic Slater amplitude, including lower grades.
    Parameters are listed in left-to-right operator order and applied rightmost
    first. `order` accepts basis indices or complex 16-component spinors.
    """
    set_num_threads(threads)
    begin=time.perf_counter()
    charges=[ComplexCharge.make(parameter,g) for parameter in order]
    stages=plan(charges,tuple(final_grades),max_bytes)
    point=complex_point(x)
    states={0:np.ones((1,1),complex)}; old_jets={0:((),)}
    detail=[]
    for stage,charge in zip(stages[1:],reversed(charges)):
        start=time.perf_counter()
        jets={grade:jet_list(stage.maximum[grade],stage.derivative_order) for grade in stage.mask}
        old_lookup={grade:{alpha:i for i,alpha in enumerate(entry)} for grade,entry in old_jets.items()}
        result={grade:np.zeros((len(jets[grade]),len(mask)),complex) for grade,mask in stage.mask.items()}
        action_terms=0
        for creation in (True,False):
            coefficient=charge.coefficient(creation,point)
            derivative=charge.d if creation else charge.e
            for grade,output in result.items():
                incoming=grade-(1 if creation else -1)
                if incoming not in states:
                    continue
                index,sign=transition(stages[stage.step-1].mask[incoming],stage.mask[grade],creation)
                # Build short blocks, so temporary Python action lists cannot
                # grow in proportion to the complete high-order jet array.
                for chunk_start in range(0,len(jets[grade]),512):
                    end=min(chunk_start+512,len(jets[grade]))
                    table=action_table(jets[grade][chunk_start:end],old_lookup[incoming],coefficient,derivative)
                    action_terms+=len(table[-1])
                    accumulate(output[chunk_start:end],states[incoming],index,sign,*table)
                del table
        states=result;old_jets=jets
        item={"step":stage.step,"seconds":time.perf_counter()-start,
              "state_bytes":stage.bytes,"fermion_count":{k:len(v) for k,v in stage.mask.items()},
              "jet_count":{k:len(v) for k,v in jets.items()},"scalar_mode_actions":action_terms}
        detail.append(item)
        if progress:
            print(json.dumps(item,sort_keys=True),flush=True)
    value={grade:(np.asarray(stages[-1].mask.get(grade,()),dtype=np.uint64),
                  states[grade][0]*prefactor if grade in states else np.empty(0,complex))
           for grade in final_grades}
    diagnostics={"seconds":time.perf_counter()-begin,"length":len(order),
                 "grade":list(final_grades),"array_peak_bytes":max(a.bytes+b.bytes for a,b in zip(stages,stages[1:])),
                 "step":detail}
    return value,diagnostics


def slater_amplitude(component, frame):
    """Inner product with Q1 wedge ... wedge Qk; Q need not be normalized."""
    masks,value=component
    q=np.asarray(frame,dtype=complex)
    if q.shape[0]!=64:
        raise ValueError("A Slater frame has 64 rows.")
    grade=q.shape[1]
    if grade==0:
        return complex(value[0]) if len(value) else 0j
    result=0j
    for mask,coefficient in zip(masks,value):
        if coefficient!=0:
            modes=[r for r in range(64) if int(mask)&(1<<r)]
            result+=coefficient*np.linalg.det(q[modes,:].conj())
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--length',type=int,default=4)
    parser.add_argument('--grade',type=int,nargs='+',default=[0])
    parser.add_argument('--g',type=float,default=.75)
    parser.add_argument('--seed',type=int,default=800817)
    parser.add_argument('--cap-gib',type=float,default=3)
    parser.add_argument('--threads',type=int,default=2)
    parser.add_argument('--plan-only',action='store_true')
    args=parser.parse_args()
    order=POSITIVE_ORDER[-args.length:]
    rng=np.random.default_rng(args.seed)
    x=rng.normal(size=(9,8))/2
    try:
        if args.plan_only:
            charges=[ComplexCharge.make(v,args.g) for v in order]
            stage=plan(charges,tuple(args.grade),int(args.cap_gib*1024**3))
            print(json.dumps([{"step":s.step,"bytes":s.bytes,"fermion_count":{k:len(v) for k,v in s.mask.items()},
                               "jet_count":{k:jet_count(s.maximum[k],s.derivative_order) for k in s.mask}} for s in stage],indent=2))
            return
        value,info=evaluate_word(order,x,args.g,args.grade,max_bytes=int(args.cap_gib*1024**3),threads=args.threads,progress=True)
        info['order']=list(order);info['g']=args.g;info['seed']=args.seed
        info['result']={}
        for grade,component in value.items():
            raw=rng.normal(size=(64,grade))+1j*rng.normal(size=(64,grade))
            frame=np.linalg.qr(raw)[0]
            amp=slater_amplitude(component,frame)
            info['result'][grade]={"slater_amplitude":[amp.real,amp.imag],
                "component_norm_squared":float(np.vdot(component[1],component[1]).real),
                "nonzero_coefficients":int(np.count_nonzero(abs(component[1])>1e-11))}
        print(json.dumps(info,indent=2))
    except MemoryLimit as error:
        print(json.dumps({'status':'memory_limit','diagnostic':json.loads(str(error))},indent=2))
        raise SystemExit(2)


if __name__=='__main__':
    main()
