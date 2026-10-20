"""Exact rank-three degree-four compatible-current coefficient enclosure.

Run with: uv run --with sympy python degree_four_compatible_polynomial.py
The output JSON is written beside this source. All coefficient comparisons are exact.
Variables v, X, Y, Z represent sigma, X, D X, D^2 X in the accompanying note.
"""
import json
import sympy as S
from pathlib import Path

t,H,v,X,Y,Z,u=S.symbols('t H v X Y Z u')
A=1+2*H
d=1-t*t*v/A
e=t*v/A
hr=-3*(1-u)*d
hs=-3*(1-u)*e
def Dr(f):
    return -t*S.diff(f,t)-t*t*v*S.diff(f,H)-X*S.diff(f,v)-Y*S.diff(f,X)-Z*S.diff(f,Y)-u*(1-u)*d*S.diff(f,u)
def Ds(f):
    return S.diff(f,t)+t*v*S.diff(f,H)+X/t*S.diff(f,v)+Y/t*S.diff(f,X)+Z/t*S.diff(f,Y)-u*(1-u)*e*S.diff(f,u)
def can(f):
    return S.cancel(f)

ar=A*(A-t*t*v)
ass=A*t*v
urr=can((3+hr)*ar+Dr(ar))
urs=can(hs*ar+Ds(ar))
uss=can(hs*ass+Ds(ass))
lap=can(urr+8*ar+uss+8*ass/t)
lapr=can((2+hr)*lap+Dr(lap))
laps=can(hs*lap+Ds(lap))
lap2=can((9+hr)*lapr+Dr(lapr)+(hs+8/t)*laps+Ds(laps))
lr=-S.Rational(9,2)/(1+t*t)+S.Rational(3,2)*(1-u)*d
ls=-S.Rational(9,2)*t/(1+t*t)-S.Rational(9,2)/t+S.Rational(3,2)*(1-u)*e
lrr=can(-lr+Dr(lr))
lrs=can(Ds(lr))
lss=can(Ds(ls))
rem=can(-lapr*lr-laps*ls-urr*(lrr+lr*lr)-2*urs*(lrs+lr*ls)-uss*(lss+ls*ls)-8*ar*lr-8*ass*ls/t**2-lap2/4)
Q=12+S.Rational(3,2)*u-3*u*u+S.Rational(3,4)*u**3
normal=A*((S.Rational(45,4)*v+Y/2-Z/4))/t**2
err=can(rem-A*A*Q-normal)
num,den=S.fraction(err)
print('denominator',S.factor(den),flush=True)
print('monomials',len(S.Poly(num,t,H,v,X,Y,Z,u).terms()),flush=True)
assert can(err.subs({v:0,X:0,Y:0,Z:0})).subs(t,0)==0
# t=0 is evaluated after cancellation of the isolated normal term.
poly=S.Poly(num,t,H,v,X,Y,Z,u)
out={'denominator':str(S.factor(den)),'numerator':str(num),
     'terms':[[list(m),str(c)] for m,c in poly.terms()]}
slow_v=S.Rational(0)
slow_t=S.Rational(0)
flat_v=S.Rational(0)
for monomial, coefficient in poly.terms():
    it,ih,iv,ix,iy,iz,iu=monomial
    value=abs(coefficient)*3**ix*10**iy*37**iz/4
    if iv+ix+iy+iz:
        slow_v+=value
        flat_v+=abs(coefficient)*13**ix*399**iy*20717**iz/4
    else:
        assert it>=2
        slow_t+=value
print('slow coefficient v',slow_v,'t2',slow_t,flush=True)
out['slow_v_coefficient']=str(slow_v)
out['slow_t2_coefficient']=str(slow_t)
out['flat_nu_coefficient']=str(flat_v)
delta=S.Rational(1,10**12)
B=S.Rational(1,10**20)
assert slow_v*delta**2<7
flat=2*9955*B+slow_t*delta**2+8*flat_v*B*delta**2
ramp=slow_t*delta**2
inc=2*10**8*(S.Rational(1,10**30)+S.Rational(1,10**54)+B*S.Rational(1,10**54))
loss=max(flat,ramp)+S.Rational(135,2)*S.Rational(1,10**54)+inc
assert loss<S.Rational(1,10**12)
out['parameters']={'log_length':64,'delta':'10^-12','beta':'10^36 exp(96)',
                   'eta':'10^-56 exp(-96)','beta_eta':'10^-20'}
out['bounds']={'flat_compatible_loss':str(flat),'ramp_compatible_loss':str(ramp),
               'total_loss_upper':str(loss),'certified_margin':11}
Path(__file__).with_name('degree-four-compatible-polynomial.json').write_text(json.dumps(out,indent=2))
print('flat coefficient nu',flat_v)
print('total loss < 10^-12; c4 >= 11')
print('saved')
