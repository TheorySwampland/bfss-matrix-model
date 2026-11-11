import importlib.util
from pathlib import Path
import sympy as s

source=Path("/Users/Reiko/Project/Research/Topic/bfss-matrix-model/research/bfss-higher-rank-excited-states/work/spectator-planar-attachment-model.py")
spec=importlib.util.spec_from_file_location("model",source)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
q=m.qs
mu,k=m.mu,m.kappa
v=s.symbols("vA vP vz vb vr vh")
generators=(*q,*v,mu,k)
ginv=(1,1,-2/(3*mu),2,-1/mu,-1/mu)
acc=[-g*s.diff(m.V,qi) for g,qi in zip((1,1,-3*mu/2,s.Rational(1,2),-mu,-mu),q)]
coefficients=[]
def coefficient(c):
    if c not in coefficients:coefficients.append(c)
    return f"c{coefficients.index(c)}"
def expr(poly):
    terms=[]
    for powers,c in s.Poly(s.expand(poly),*generators).terms():
        term=[coefficient(c)]
        for var,power in zip(generators,powers):
            if power:term.append(str(var) if power==1 else f"{var}^{power}")
        terms.append("*".join(term))
    return "+".join(terms) if terms else "0"
vector=[str(x) for x in v]+[expr(x) for x in acc]
potential=expr(m.V)
gradient=[expr(s.diff(m.V,qi)) for qi in q[:2]]
theta=s.Symbol("theta")
bu,bv,cr,ch,cv,cw=[s.Rational(x) for x in [
    "0.008490199947299744","0.005283607182112562",
    "0.00021590978325867893","0.00036592247805495776",
    "-0.0008258162339923141","0.00037082509788586404"]]
initial_base={q[0]:s.cos(theta),q[1]:s.sin(theta),q[2]:0,q[3]:bu,q[4]:cr,q[5]:ch}
eother=k/2+bv*bv-(cv*cv+cw*cw)/(2*mu)+m.V.subs(initial_base)
d=s.Rational(8,25)*mu*bu*bu+s.Rational(8,35)*cr*cr+s.Rational(8,175)*ch*ch
zinit=s.sqrt((-d+s.sqrt(d*d+s.Rational(16,75)*eother))*s.Rational(75,8))
initexpr=[s.cos(theta),s.sin(theta),zinit,bu,cr,ch,-s.sqrt(k)*s.sin(theta),s.sqrt(k)*s.cos(theta),s.Integer(0),bv,cv,cw,mu,k,theta]
def general(e):
    if e.is_number:return coefficient(e)
    if e.is_Symbol:return str(e)
    if e.is_Add:return "("+"+".join(general(a) for a in e.args)+")"
    if e.is_Mul:return "("+"*".join(general(a) for a in e.args)+")"
    if e.is_Pow:
        base,power=e.args
        if power==s.Rational(1,2):return "sqrt("+general(base)+")"
        if power==s.Rational(1,4):return "sqrt(sqrt("+general(base)+"))"
        if power.is_Integer and power<0:return "(1/("+general(base)+")^"+str(-power)+")"
        if power.is_Integer:return "("+general(base)+")^"+str(power)
        raise ValueError(e)
    if e.func in (s.sin,s.cos):return str(e.func)+"("+general(e.args[0])+")"
    raise ValueError(e)
inittext=",".join(general(e) for e in initexpr)
def cexpr(c):
    if c.is_Rational:
        return f'(exact("{int(c.p)}")/exact("{int(c.q)}"))'
    if c.is_Add:return "("+"+".join(cexpr(a) for a in c.args)+")"
    if c.is_Mul:return "("+"*".join(cexpr(a) for a in c.args)+")"
    if c.is_Pow and c.args[1]==s.Rational(1,2):return "sqrt("+cexpr(c.args[0])+")"
    raise ValueError(c)
parameters="mu,kappa,"+",".join(f"c{i}" for i in range(len(coefficients)))
variables=",".join(map(str,(*q,*v)))
maps={
    "vf":"par:"+parameters+";var:"+variables+";fun:"+",".join(vector)+";",
    "potential":"par:"+parameters+";var:"+variables+";fun:"+potential+";",
    "gradAP":"par:"+parameters+";var:"+variables+";fun:"+",".join(gradient)+";",
}
text='// Generated exact rational/algebraic polynomial map. No binary64 coefficients.\n'
for name,value in maps.items():
    text+=f'const char* {name}_text = "{value}";\n'
text+="template<class Map> void set_parameters(Map& f,I mu,I kappa){\nf.setParameter(0,mu);f.setParameter(1,kappa);\n"
for i,c in enumerate(coefficients):
    text+=f"f.setParameter({i+2},{cexpr(c)});\n"
text+="}\n"
Path("/tmp/spectator-capd-model-069.hpp").write_text(text)
extended=",".join(f"c{i}" for i in range(len(coefficients)))
paramtext='// Exact 15-dimensional field with mu, kappa, theta retained as constants of motion.\n'
paramtext+=f'const char* extended_vf_text = "par:{extended};var:{variables},mu,kappa,theta;fun:{",".join(vector)},0,0,0;";\n'
paramtext+=f'const char* initial_map_text = "par:{extended};var:theta,mu,kappa;fun:{inittext};";\n'
paramtext+="template<class Map> void set_constants(Map& f){\n"
for i,c in enumerate(coefficients):
    paramtext+=f"f.setParameter({i},{cexpr(c)});\n"
paramtext+="}\n"
Path("/tmp/spectator-capd-parameter-model-069.hpp").write_text(paramtext)
print("Generated",len(coefficients),"exact constant coefficients")
