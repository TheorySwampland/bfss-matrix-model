"""Exact new longitudinal B p_B Clifford connection slice, batch 097.

Fixed normal plane and fermion projection; finite Gaussian/Sylvester jets
through the first child coefficient. Reuses vertex definitions only.
"""

import importlib.util
import json
from pathlib import Path

import sympy as s

base = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("quartic_vertex", base/"binary-neutral-quartic-contraction.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
sp = s.SparseMatrix
kron = lambda a,b: sp(s.kronecker_product(a,b))
gamma = [sp(g.tolist()) for g in v.gamma]
j = v.j_color
cov = sp((s.eye(64)+kron(gamma[8],j))/2)
zero = lambda: sp(64,64,{})
K = [[kron(gamma[i], a) for a in v.a_color] for i in range(8)]
h, u = v.neutral[2], v.neutral[0]  # h x u points in child color 2.
rh = sp(j*v.ad(h,v.fast,v.fast))
ru = sp(j*v.ad(u,v.fast,v.fast))
dh = kron(gamma[8],v.ad(h,v.fast,v.fast))
du = kron(gamma[8],v.ad(u,v.fast,v.fast))
nh = kron(gamma[8],v.ad(h,v.neutral,v.neutral))
nu = kron(gamma[8],v.ad(u,v.neutral,v.neutral))


def E(columns, r, d, n):
    return [[sum((r[a,b]*row[b] for b in range(4)),zero())+d*row[a]-row[a]*n
             for a in range(4)] for row in columns]


eh = E(K,rh,dh,nh)
eu = E(K,ru,du,nu)
eheu = E(eu,rh,dh,nh)
eueh = E(eh,ru,du,nu)
z0 = [[k/2 for k in row] for row in K]
zh = [[-x/4 for x in row] for row in eh]
zu = [[-x/4 for x in row] for row in eu]
zhu = [[(eheu[i][a]+eueh[i][a])/8 for a in range(4)] for i in range(8)]

# X=-sum y_mu chi^T Z_mu eta I; the Gaussian derivative contributes
# only the Hermitian part of X* dX and hence no connection.
first_raw = zero()
for i in range(8):
    for a in range(4):
        first_raw += (z0[i][a].H*cov*zhu[i][a]+zh[i][a].H*cov*zu[i][a])/2
        for b in range(4):
            first_raw -= rh[a,b]*z0[i][a].H*cov*zu[i][b]/2


def source(columns):
    return [[[(
        K[i][a].T*cov*columns[i][b]+K[i][b].T*cov*columns[i][a]
    )/2 for b in range(4)] for a in range(4)] for i in range(8)]


t0, th = source(z0), source(zh)
second_raw = zero()
for i in range(8):
    for a in range(4):
        for b in range(4):
            et = sum((rh[a,c]*t0[i][c][b]+t0[i][a][c]*rh[c,b] for c in range(4)),zero())
            et += nh*t0[i][a][b]-t0[i][a][b]*nh
            q0 = -t0[i][a][b]/2
            qh = -th[i][a][b]/2+et/4
            second_raw -= ru[a,b]*qh.H/4
            second_raw += (rh*ru+ru*rh)[a,b]*q0.H/4


def grade2(matrix):
    return sp((matrix-matrix.T)/2).applyfunc(s.simplify)


first = grade2(-s.I*(first_raw-first_raw.H)/2)
second = grade2(-s.I*(second_raw-second_raw.H))
static = sp(first+second).applyfunc(s.simplify)

# Four complete longitudinal invariant bilinears, with f(A)=i eta^T A eta/2.
e_color = sp(v.ad(v.neutral[1],v.neutral,v.neutral)/(s.I*s.sqrt(2)))
child_i = kron(s.eye(16),e_color)*s.I/2
child_e = kron(gamma[8],e_color)*s.I/2
cross_color = s.zeros(4)
cross_color[1,3],cross_color[3,1]=1,-1
cross_i = kron(s.eye(16),cross_color)*s.I/2
cross_e = kron(gamma[8],cross_color)*s.I/2
basis = [child_i,child_e,cross_i,cross_e]
labels=["J dot (h cross u)","J_chiral dot (h cross u)","cross I","cross Gamma_e"]
gram=s.Matrix([[s.trace(a.H*b) for b in basis] for a in basis])


def expand(matrix):
    rhs=s.Matrix([s.trace(a.H*matrix) for a in basis])
    coeff=[s.simplify(x) for x in gram.inv()*rhs]
    residual=sp(matrix-sum((x*b for x,b in zip(coeff,basis)),zero())).applyfunc(s.simplify)
    assert residual==zero(),residual
    return coeff


# Newly required even momentum graph: two common-Yukawa insertions.
even = grade2(-s.I*(nh*nu-nu*nh)/8)
# Canonical graph conversion from the established kappa_parallel=F_parallel/4.
canonical = grade2(-s.I*(nh*nu-nu*nh)/8)
total=sp(static+even+canonical).applyfunc(s.simplify)
records={name:[str(x) for x in expand(matrix)] for name,matrix in [
    ("first_static_graph",first),("second_static_graph",second),
    ("static_Berry_sum",static),("two_common_Yukawa_insertions",even),
    ("canonical_force_frame",canonical),("sum",total)]}
print(json.dumps({
    "date":"2026-10-25","batch":97,
    "slice":"B_i=h delta_i,e; p_i=u delta_i,e; h=q3,u=q1",
    "normal_frame":"fixed; true Y_e=0",
    "basis":labels,
    "coefficient_in_m^-5":records,
    "all_full_neutral_matrix_residuals":0,
    "scope":"longitudinal slice only; other spatial tensor sectors and full source inventory separate",
    "previous_coefficient_calculations_rerun":False,
},indent=2))
