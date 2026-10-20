"""Batch066: new frame cubic contraction, using shared constructed engine."""
from pathlib import Path
import importlib.util
import itertools
import time

base=Path(__file__).resolve().parent

def load(name, filename):
    spec=importlib.util.spec_from_file_location(name,base/filename)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

c=load('geometric_cubic','late-triangle-geometric-cubic.py')
f=load('frame_connection','late-triangle-frame-connection.py')
e=c.e

if __name__=='__main__':
    start=time.monotonic()
    print('Fresh frame contraction: complete bosonic and fermionic connection.',flush=True)
    for a,w in itertools.product(range(3),(1,2)):
        AB,AF=f.connection_parts(e,a,w)
        cb=c.source_contract(lambda k:e.bracket_coefficient(AB.get,c.RV,k,2))
        cf=c.source_contract(lambda k:e.bracket_coefficient(AF.get,c.RV,k,2))
        print('a,w',a+1,w,'bosonic frame=',e.output(cb),'fermionic frame=',e.output(cf),'total=',e.output(cb+cf),flush=True)
    print('Fresh contraction runtime',round(time.monotonic()-start,3),flush=True)
