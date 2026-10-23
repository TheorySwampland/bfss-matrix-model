# Quantum child stress removal

Date: 2026-10-23. Batch: 090. Status: exact full-fermion stress identities for the physical child Hamiltonian, a complete-output first-order oscillatory bound on the accepted child point window, and an explicit quantum removal of a specified stress perturbation. The unit [ENTRY](../ENTRY.md) was read fully. No assertion identifies an incompletely calculated physical band coefficient with this stress.

The [bosonic velocity quadrupole](su2-one-loop-velocity-quadrupole.md) left quantum fermions and actual time dependence unresolved. Here the tensor identity is derived directly from the specified quantum Hamiltonian. The [high-row child graph](su2-high-row-collar-graph.md) supplies a concrete finite spectral domain on which all needed polynomial operators are bounded. The same-energy cancellation is stronger than a scalar expectation identity and does not require a gap from the child continuum.

## Exact physical tensor

Use the input normalization, at any fixed child rank $n$, and write

$$
H=T+V+Y,\qquad
T=\tfrac12\sum_{i,a}(p_i^a)^2,\qquad
V=-\tfrac14\sum_{i,j}\operatorname{Tr}[X_i,X_j]^2,
\tag{1}
$$

where $Y$ is the complete linear Clifford-valued Yukawa potential. Its derivative $Y_j^a=\partial_{x_j^a}Y$ is a constant finite Clifford matrix. All color coordinates use $\operatorname{Tr}(t^at^b)=\delta_{ab}$. Put

$$
Q_{ij}=\sum_a x_i^a x_j^a=\operatorname{Tr}(X_iX_j),
\qquad D_{ij}=i[H,Q_{ij}],\qquad F_{ik}=i[X_i,X_k].
\tag{2}
$$

On the ambient Schwartz core,

$$
D_{ij}=\sum_a(p_i^a x_j^a+x_i^a p_j^a),
\tag{3}
$$

and the exact symmetric stress is

$$
\boxed{
\begin{aligned}
S_{ij}
&=\sum_a p_i^a p_j^a
-\sum_k\operatorname{Tr}(F_{ik}F_{jk})
-\tfrac12\sum_a(x_i^aY_j^a+x_j^aY_i^a)\\
&=\frac{i}{2}[H,D_{ij}]
=-\frac12[H,[H,Q_{ij}]].
\end{aligned}}
\tag{4}
$$

To check the coefficient of the quartic term, its spatial variation gives

$$
\sum_a x_i^a\partial_{x_j^a}V
=\sum_k\operatorname{Tr}(F_{ik}F_{jk}).
\tag{5}
$$

The right side is symmetric in $i,j$. The two derivatives of $Q_{ij}$ under the kinetic term give $2\sum_a p_i^ap_j^a$. The potential part gives minus $x_i\cdot\partial_j(V+Y)+x_j\cdot\partial_i(V+Y)$. These observations prove (4), including the full Yukawa term, without using a bosonic equation of motion or replacing the Clifford fiber by a classical spin value. There is no ordering correction: the coordinates commute with $Y_j^a$, and the momenta in the first term commute with one another.

All three tensors commute with the gauge action, so the identities restrict to the physical Hilbert space. They transform as spatial tensors; a fixed anisotropic contraction need not preserve a single rotation type. Tensoring with an arbitrary spectator Clifford or Hilbert space preserves every identity.

The finite-matrix stress and its first-moment conservation law are already present in [Taylor–Van Raamsdonk, hep-th/9812239v3, equations (38) and (40)](https://arxiv.org/pdf/hep-th/9812239). The symmetric part of its momentum first moment is $D_{ij}/2$; the additional fermionic spin moment is antisymmetric. Equation (4) realizes its symmetric conservation law directly in the input Hamiltonian normalization. The new use below is the spectral-source identity and its quantitative action on the prepared quantum window, rather than the general conservation law.

## Spectral source with no small denominator

Let $P_\lambda$ be a finite physical eigenspace whose vectors are Schwartz. This applies, in particular, to an eigenspace in the accepted ordinary SU(2) high-row window. For a real symmetric spatial matrix $A$, use $Q_A=\sum_{ij}A_{ij}Q_{ij}$, and similarly for $D_A,S_A$. Then

$$
\boxed{
S_A P_\lambda=-\tfrac12(H-\lambda)^2Q_A P_\lambda,
\qquad
P_\lambda S_A P_\lambda=0.}
\tag{6}
$$

For two such eigenspaces,

$$
P_\mu S_A P_\lambda
=-\tfrac12(\mu-\lambda)^2P_\mu Q_A P_\lambda.
\tag{7}
$$

Degeneracies are retained as whole blocks. More generally the spectral theorem applied to (6) retains the entire target spectrum, including the continuum. In particular

$$
\|\mathbf1_{\{|H-\lambda|\le d\}}S_A P_\lambda\|
\le\tfrac12d^2\|Q_A P_\lambda\|.
\tag{8}
$$

The actual full child resolvent also has a norm limit on this source. For $\eta>0$,

$$
\boxed{
\left\|(H-\lambda\mp i\eta)^{-1}S_A P_\lambda
+\tfrac12(H-\lambda)Q_A P_\lambda\right\|
\le\tfrac12\eta\|Q_A P_\lambda\|.}
\tag{9}
$$

Indeed, $t^2/(t\mp i\eta)-t=\pm i\eta t/(t\mp i\eta)$ has modulus at most $\eta$. No limiting absorption estimate, spectral gap or inverse level spacing is used. The solution at the real energy can be chosen as $-(H-\lambda)Q_A P_\lambda/2$, in the actual Hilbert space.

For the upper boundary value, the positive absorptive quadratic form obeys

$$
0\le (S_AP_\lambda)^*\operatorname{Im}(H-\lambda-i\eta)^{-1}
(S_AP_\lambda)
\le\frac\eta4\bigl((H-\lambda)Q_AP_\lambda\bigr)^*
\bigl((H-\lambda)Q_AP_\lambda\bigr).
\tag{10}
$$

Thus a completed stress source has zero on-shell absorptive limit at its own child energy. This is a specific cancellation for that source; it is not a statement that the child has no continuum or that an arbitrary kinetic tensor has no transitions. In particular its potential and Yukawa partners in (4) cannot be dropped before applying (6)–(10).

## Complete prepared window

For a concrete uniform input space take the accepted projection

$$
P_L=\mathbf1_{[0,8L]}(H_2|_{\mu_2>2}),\qquad L\ge1,
\tag{11}
$$

extended by zero on the complementary physical space. The linked fixed-order graph estimates imply that its range is Schwartz and that every fixed polynomial differential operator times $P_L$ is bounded. Define finite constants

$$
C_Q(L)=\max_{i,j}\|Q_{ij}P_L\|,\qquad
C_D(L)=\max_{i,j}\|D_{ij}P_L\|.
\tag{12}
$$

No uniformity in $L\to\infty$ is asserted here. The range of $Q_{ij}P_L$ or $S_{ij}P_L$ is not projected back into the high-row subspace. It may contain other rotation types, point energies and the continuum.

Write $Q_{ij}^{I}(t)=e^{itH_2}Q_{ij}e^{-itH_2}$, with the same notation for $D,S$. On this input,

$$
\partial_tQ_{ij}^{I}=D_{ij}^{I},\qquad
\partial_t^2Q_{ij}^{I}=2S_{ij}^{I},\qquad
\|Q_{ij}^{I}(t)P_L\|=\|Q_{ij}P_L\|,
\tag{13}
$$

and the analogous norm equality holds for $D$. Differentiation is legitimate in norm on the finite-dimensional input, using its Schwartz graph. The output is the complete physical Hilbert space.

## Actual time-dependent coefficient

Let $A(t)$ be a real symmetric $C^2$ matrix on $[a,b]$. Put $\|A\|_1=\sum_{ij}|A_{ij}|$. Twice integrating (13) gives the exact complete-output identity

$$
\boxed{
\begin{aligned}
\int_a^b e^{itH_2}S_{A(t)}e^{-itH_2}P_L\,dt
&=\tfrac12\left[D_{A(t)}^{I}(t)
-Q_{\dot A(t)}^{I}(t)\right]_a^bP_L\\
&\quad+\tfrac12\int_a^bQ_{\ddot A(t)}^{I}(t)P_L\,dt.
\end{aligned}}
\tag{14}
$$

Consequently its operator norm is at most

$$
\begin{aligned}
&\tfrac12C_D(L)\bigl(\|A(a)\|_1+\|A(b)\|_1\bigr)\\
&\quad+\tfrac12C_Q(L)\left(
\|\dot A(a)\|_1+\|\dot A(b)\|_1
+\int_a^b\|\ddot A(t)\|_1\,dt\right).
\end{aligned}
\tag{15}
$$

For constant $A$ the bound has no duration factor. This controls the first interaction-picture insertion even when its absolute integrand norm has a nonintegrable constant majorant. It keeps the full transition output and all child degeneracies. For a moving physical coefficient, the endpoint and acceleration terms in (15) remain and must be estimated on the actual trajectory; a frozen coefficient cannot be substituted into that bound.

There is an explicit unitary realization of the same first-order removal. On the Schwartz core consider $H_\varepsilon(t)=H_2+\varepsilon S_{A(t)}$, and set

$$
G(t)=\tfrac12\bigl(D_{A(t)}-Q_{\dot A(t)}\bigr),
\qquad U_\varepsilon(t)=e^{-i\varepsilon G(t)}.
\tag{16}
$$

The real quadratic generator is essentially self-adjoint and gives a linear canonical transformation of the child coordinates and momenta, acting as the identity on the Clifford fiber. In coordinates it is the symmetrized spatial dilation generated by $A$, plus the scalar quadratic multiplication $-Q_{\dot A}/2$. Its unitary preserves the Schwartz core and the gauge-singlet space. Direct first-order conjugation yields

$$
\boxed{
U_\varepsilon^*H_\varepsilon U_\varepsilon
-iU_\varepsilon^*\dot U_\varepsilon
=H_2+\frac\varepsilon2Q_{\ddot A}+\mathcal R_\varepsilon.}
\tag{17}
$$

The signs follow from $i[G,H_2]=-S_A+D_{\dot A}/2$ and $-\dot G=-D_{\dot A}/2+Q_{\ddot A}/2$.

For $K=\|A\|_1+\|\dot A\|_1$, $K_1=\|\dot A\|_1+\|\ddot A\|_1$, and $|\varepsilon|K\le1$, the finite prepared graph gives

$$
\|\mathcal R_\varepsilon(t)P_L\|
\le C_L\varepsilon^2\bigl(K(t)^2+K(t)K_1(t)\bigr).
\tag{18}
$$

One way to see the uniform bound is to conjugate the coordinate and momentum arrays by their finite-dimensional linear canonical matrix. The kinetic, quartic and Yukawa polynomials remain polynomial differential operators of degree at most four. Their second Taylor remainders are bounded by fixed Schwartz seminorms on $P_L$; the derivative of the unitary contributes the additional $KK_1$ term. The exponential coefficients are uniformly bounded under the stated smallness condition. This is a graph bound on the specified finite input, not a bounded-operator expansion on all coefficient $L^2$.

The remainder in (18) can still accumulate on an exponentially long interval. Neither the exact first insertion nor this finite-order conjugation proves that the complete compressed evolution preserves $P_L$. A second-order term cannot be declared integrable merely because the first-order stress was removed.

## Velocity-squared consequence and limitation

There is one precise connection to the earlier one-loop calculation. In the leading current-current term, take the component with no probe background fermions and retain degree two in its prescribed center velocity $v$. At compactification normalization $R=1$, the child currents are $T^{+-}=H$ and $T^{ij}=S_{ij}$; the point probe has $t^{+-}=|v|^2/2$, $t^{ij}=v_iv_j$ and zero stress trace. The stress contraction in equation (35) of the cited primary source therefore gives, in the preceding convention $\mathcal V_1=-15\mathcal I/(16m^7)$,

$$
\mathcal I_{v^2}=4H|v|^2+4\sum_{ij}v_iv_jS_{ij}.
\tag{19}
$$

The displayed currents have unambiguous quantum ordering in the specified Hamiltonian normalization. Their bosonic SU(2) specialization is exactly the quadratic-velocity term recorded in batch 089. For any Schwartz child eigenspace,

$$
\boxed{P_\lambda\mathcal I_{v^2}P_\lambda
=4\lambda|v|^2P_\lambda.}
\tag{20}
$$

This includes the internal Clifford fiber and every degeneracy. It neither quantizes the unknown static $T^{--}$ coefficient by a positive bosonic polynomial nor removes terms with probe fermions or the other velocity degrees. It also does not identify the fully reconstructed physical quantum band Hamiltonian with the background one-loop action. The actual anisotropic time weight is proportional to $m(t)^{-7}v(t)v(t)^T$; using (14) retains its first and second derivatives.

The other prospective application is the physical child kinetic correction in the true binary chart. Its kinetic principal tensor alone does not determine whether the full coefficient has the potential and Yukawa partners of (4). If it does, (6)–(18) give a removal with no inverse child gap and no resonant absorption at that order. If it does not, the remaining coefficient must be computed and estimated. No such completion is assumed here, and the main higher-rank spectral assertion remains unresolved. These deductions await independent review.
