"""Reproduce finite-g normal-order amplitude checks and bounded costs.

Run from the unit root:
  uv run --no-project --with numpy --with numba --with scipy python work/eight_charge_normal_order_benchmark.py

The known four-charge scalar certificate checks the first two-annihilator
component. The nilpotent positive charge checks complete cancellation in a
five-charge word, including its two-annihilator grade. None is an energy or
an integrated norm calculation.
"""
import json
from pathlib import Path
import resource
import sys
import time

import numpy as np

from eight_charge_common import ChargeData, adjoint_parameter, haar_frame, positive_charges
from eight_charge_high_grade import PositiveWordPoint
from eight_charge_normal_order_amplitude import (
    ComplexCharge, MemoryLimit, POSITIVE_ORDER, evaluate_word, plan,
    slater_amplitude,
)


def complex_pair(value):
    return [float(value.real),float(value.imag)]


def main():
    result={"status":"bounded_exact_recurrence_in_floating_point", "seed":800817,
            "coupling":.75,"threads":2,"normalization":"unscaled charge word, Gaussian removed",
            "limitation":"full eight-charge lower amplitudes and ninth-charge energy are not evaluated"}
    x=np.zeros((9,8));x[0,0]=x[2,1]=x[4,6]=1
    state,info=evaluate_word([3,2,0,1],x,1/np.sqrt(2),[0],threads=2)
    scalar=slater_amplitude(state[0],np.empty((64,0)))
    result['four_charge_witness']={"order":[3,2,0,1],"expected":-12,
                                   "actual":complex_pair(scalar),"absolute_error":abs(scalar+12),
                                   "diagnostic":info}
    assert abs(scalar+12)<1e-10
    rng=np.random.default_rng(result['seed']);x=rng.normal(size=(9,8))/2
    charges=positive_charges(.75)
    state,info=evaluate_word([5,8,9,0,1],x,.75,[1,3],threads=2)
    q=haar_frame(rng,3)
    actual=slater_amplitude(state[3],q)
    expected=PositiveWordPoint([charges[i] for i in (3,4,5,6,7)],x).one_annihilator_amplitude(q)
    result['five_charge']={"order":[5,8,9,0,1],"grade_three_amplitude":complex_pair(actual),
                           "closed_formula_amplitude":complex_pair(expected),"absolute_error":abs(actual-expected),
                           "grade_one_norm_squared":float(np.vdot(state[1][1],state[1][1]).real),
                           "diagnostic":info}
    assert abs(actual-expected)<1e-8
    state,info=evaluate_word([1,8,9,0,1],x,.75,[1,3],threads=2)
    zero_error=max(float(np.max(np.abs(v))) if len(v) else 0 for _,v in state.values())
    result['nilpotent_positive_charge']={"order":[1,8,9,0,1],"expected":"zero in all evaluated grades",
                                         "grade":[1,3],"maximum_component_absolute_error":zero_error,
                                         "diagnostic":info}
    assert zero_error<1e-8
    state,info=evaluate_word([4,5,8,9,0,1],x,.75,[0],threads=2,progress=True)
    value=slater_amplitude(state[0],np.empty((64,0)))
    result['six_charge']={"order":[4,5,8,9,0,1],"grade":0,"amplitude":complex_pair(value),
                          "absolute_square":abs(value)**2,"diagnostic":info}
    # Exercise a genuine adjoint as the fifth operator, at every finite coupling
    # power. This validates API coverage, not the missing nine-charge calculation.
    adjoint=adjoint_parameter(charges[-1].parameter)
    state,info=evaluate_word([adjoint,8,9,0,1],x,.75,[1],threads=2)
    result['adjoint_five_charge']={"order":"q_1^* q_8 q_9 q_0 q_1", "grade":1,
                                  "norm_squared":float(np.vdot(state[1][1],state[1][1]).real),"diagnostic":info}
    for degree in (0,2,4):
        try:
            plan([ComplexCharge.make(v,.75) for v in POSITIVE_ORDER],(degree,),3*1024**3)
        except MemoryLimit as error:
            result[f'eight_charge_grade_{degree}_memory_limit']=json.loads(str(error))
        else:
            raise AssertionError('Expected full eight-charge dense jet refusal changed; inspect new cost.')
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result['process_peak_resident_bytes']=int(rss if sys.platform=='darwin' else 1024*rss)
    path=Path(__file__).with_name('eight-charge-normal-order-benchmark.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'saved':str(path),'six_charge_amplitude':complex_pair(value),
                      'six_charge_seconds':result['six_charge']['diagnostic']['seconds'],
                      'array_peak_bytes':result['six_charge']['diagnostic']['array_peak_bytes'],
                      'process_peak_resident_bytes':result['process_peak_resident_bytes'],
                      'nilpotent_error':zero_error},indent=2))


if __name__=='__main__':
    main()
