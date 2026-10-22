# Binary quotient energy transport

Date: 2026-10-23. Batch: 079. Status: an explicit energy continuity and finite interval coverage budget for the newly approved physical Hermite quotient source. The bound uses the actual finite range singular floor and a bounded integrated radiation Gram. It requires no pointwise radiation derivative at a threshold. The separate numerical capture input is linked below; no numerical radiation margin is asserted here.

The unit [ENTRY](../ENTRY.md) was read in full. The exact changed source and its conditioning are constructed in [physical range quotient](binary-physical-range-quotient.md); its spectral measure and point-capture test are in [quotient radiation Gram](binary-quotient-radiation-gram.md). The physical capture input uses [physical core to Hermite capture](physical-core-hermite-capture.md). This note does not transfer any conclusion to the original radial contact source.

## Fixed physical frame

Use the unscaled physical operator

$$
H_3=-\frac12\Delta_X+V_4(X)+V_F(X),
\qquad X\in\mathbb R^{72},
\qquad \|V_F(X)\|\le28|X|.
\tag{1}
$$

The full 128-Majorana Clifford module, color Gauss constraint, and every ordinary type remain. An explicitly declared invariant sector can instead be used throughout, provided the capture input has the same restriction. The full fermionic normalization is given in [binary potential comparison](su3-explicit-binary-potential-comparison.md) and in the range note's equation (19a).

Fix a width $\omega>0$ and a Hermite degree $L\ge4$. Let $A_L:\mathbb C^{D_L}\to\mathscr H_{\mathrm{phys}}$ be an orthonormal basis map for the complete physical polynomial Gaussians of degree at most $L$. Set

$$
N=L-4,\qquad
A_N=A_LJ,\qquad J^*J=I_{D_N},\qquad
C(E)=A_L^*(H_3-E)A_N.
\tag{2}
$$

The degree-four potential gives the exact equality
$A_LC(E)=(H_3-E)A_N$. In particular,

$$
C(E)=C(E_0)-(E-E_0)J,
\qquad C'(E)=-J,
\qquad \|C'(E)\|=1.
\tag{3}
$$

If $D_N=0$, there are no range columns and the quotient frame is constant. Below assume $D_N>0$.

For reference, the explicit physical lower bound from the range note is

$$
\begin{aligned}
b_N&=2N+72,
&Z_N&=\sqrt{b_N(b_N+2)(b_N+4)(b_N+6)},\\
s_0&=\frac1{2\omega^2},
&r_N(E)&=\frac\omega2\sqrt{b_N(b_N+2)}
+\frac{Z_N}{\omega^2}+28\sqrt{\frac{b_N}{\omega}}+|E|,\\
\gamma_N(E)&=
\frac{s_0}{\displaystyle\sum_{j=0}^{\lfloor N/2\rfloor}
\bigl(r_N(E)/s_0\bigr)^j},
&C(E)^*C(E)&\ge\gamma_N(E)^2I.
\end{aligned}
\tag{4}
$$

This positive bound comes from the pure four-creation block and a finite nilpotent lowering inverse. It is not an assumed spectral gap for $H_3-E$. On a compact target interval $I=[a,M]\subset(0,\infty)$, put

$$
\gamma_{N,I}
=\frac{s_0}{\displaystyle\sum_{j=0}^{\lfloor N/2\rfloor}
\bigl(r_N(M)/s_0\bigr)^j}>0.
\tag{5}
$$

Then $\gamma_N(E)\ge\gamma_{N,I}$ for $E\in I$. The dependence on the energy ceiling, degree and width remains explicit; no uniform large-degree or growing-energy lower bound is claimed.

## Projector derivative

Define the coefficient-space range and quotient projectors

$$
R(E)=C(E)\bigl[C(E)^*C(E)\bigr]^{-1}C(E)^*,
\qquad \Pi(E)=I_{D_L}-R(E),
\qquad C^\dagger(E)=\bigl[C(E)^*C(E)\bigr]^{-1}C(E)^*.
\tag{6}
$$

They are smooth for every real $E$, since the finite range matrix is injective everywhere. Differentiating the range projector gives

$$
R'
=\Pi C'C^\dagger+(C^\dagger)^*C'^*\Pi.
\tag{7}
$$

The first term maps $\operatorname{Ran}R$ into $\operatorname{Ran}\Pi$; the second is its adjoint. They are opposite off-diagonal blocks of a self-adjoint matrix. Consequently their sum has the norm of either block, rather than twice that norm. Equations (3)--(4) yield

$$
\boxed{
\|\Pi'(E)\|=\|R'(E)\|
\le\|C'(E)\|\,\|C^\dagger(E)\|
\le\gamma_N(E)^{-1}.
}
\tag{8}
$$

One also has an explicit bound from a single reference energy. Since $\Pi(E)C(E)=0$,

$$
\Pi(E)R(E_0)
=\Pi(E)\bigl[C(E_0)-C(E)\bigr]C(E_0)^\dagger.
\tag{9}
$$

The two range projectors have the same finite rank. Their largest principal-angle sine therefore gives

$$
\boxed{
\|\Pi(E)-\Pi(E_0)\|
=\|\Pi(E)R(E_0)\|
\le \min\left\{1,\frac{|E-E_0|}{\gamma_N(E_0)}\right\}.
}
\tag{10}
$$

This bound does not require an energy interval free of spectrum or thresholds.

## Orthonormal source transport

Choose an isometry $Z_0:\mathbb C^r\to\mathbb C^{D_L}$ onto $\operatorname{Ran}\Pi(E_0)$, with $r=D_L-D_N$. The finite-dimensional Kato transport is the ordinary differential equation

$$
U'(E)=K(E)U(E),\qquad U(E_0)=I_{D_L},
\qquad K(E)=[\Pi'(E),\Pi(E)].
\tag{11}
$$

Here $K^*=-K$ and $[K,\Pi]=\Pi'$. Hence $U$ is unitary and

$$
\Pi(E)=U(E)\Pi(E_0)U(E)^*,\qquad
Z(E)=U(E)Z_0,\qquad
B(E)=A_LZ(E).
\tag{12}
$$

The physical columns of $B(E)$ are exact orthonormal representatives of the changed quotient source. Since $\Pi\Pi'\Pi=0$,

$$
Z'=\Pi'Z,\qquad
B^*B=I_r,\qquad B^*B'=0,
\qquad
\boxed{\|B'(E)\|\le\gamma_N(E)^{-1}.}
\tag{13}
$$

There is also a direct local coefficient formula that avoids integrating (11). Put $d=\|\Pi(E)-\Pi(E_0)\|$. Whenever $d<1$, define

$$
Z_{\mathrm{pol}}(E)
=\Pi(E)Z_0\bigl[Z_0^*\Pi(E)Z_0\bigr]^{-1/2}.
\tag{14}
$$

It is an isometry onto the same quotient space, with

$$
Z_0^*\Pi(E)Z_0\ge(1-d^2)I_r,
\qquad
\|Z_{\mathrm{pol}}(E)-Z_0\|
\le\sqrt{2\bigl(1-\sqrt{1-d^2}\bigr)}
\le\sqrt2\,d.
\tag{15}
$$

For the first bound, use
$Z_0^*(I-\Pi(E))Z_0=((I-\Pi(E))Z_0)^*((I-\Pi(E))Z_0)$.
For the second, $Z_0^*Z_{\mathrm{pol}}=(Z_0^*\Pi(E)Z_0)^{1/2}$ is positive. The Kato and polar frames differ only by a finite unitary change of quotient coefficients, so their radiation Gram eigenvalues agree. An independent orthonormal basis can likewise be used at each numerical energy; the eigenvalue comparison below does not require storing the Kato frame.

## Integrated radiation variation

Let $\mathcal Q$ be any fixed physical positive contraction satisfying

$$
0\le\mathcal Q\le I,
\qquad \mathcal QP_E=0\quad(E\in I),
\qquad P_E=\mathbf1_{\{E\}}(H_3).
\tag{16}
$$

For the radiation test take $\mathcal Q=P_{\mathrm{rad}}$, where the known physical channel projection obeys $P_{\mathrm{rad}}\le P_{\mathrm{ac}}(H_3)$. A conservative finite spectral window $\mathcal J$ gives the equally admissible fixed contraction $\mathcal Q=P_{\mathrm{rad}}\mathbf1_{\mathcal J}(H_3)$. Neither the target parameter $E$ nor the source basis is substituted for the spectral integration variable.

In the Kato frame define

$$
G_{\mathcal Q}(E)=B(E)^*\mathcal QB(E),
\qquad 0\le G_{\mathcal Q}(E)\le I_r.
\tag{17}
$$

Its derivative is an ordinary derivative of bounded finite matrices:

$$
G_{\mathcal Q}'=B'^*\mathcal QB+B^*\mathcal QB'.
\tag{18}
$$

Because $B^*B'=0$ and $\|\mathcal Q-\tfrac12I\|\le\tfrac12$, each term has norm at most $\|B'\|/2$. Thus

$$
\boxed{
\|G_{\mathcal Q}'(E)\|
\le\|B'(E)\|
\le\gamma_N(E)^{-1},
\qquad
\|G_{\mathcal Q}(E)-G_{\mathcal Q}(E_0)\|
\le\left|\int_{E_0}^{E}\frac{dt}{\gamma_N(t)}\right|.
}
\tag{19}
$$

In particular every ordered Gram eigenvalue $g_j(E)$ satisfies

$$
\boxed{
|g_j(E)-g_j(E_0)|
\le\frac{|E-E_0|}{\gamma_{N,I}},
\qquad E,E_0\in I.
}
\tag{20}
$$

The proof uses only a fixed bounded radiation projection. It is valid across a channel threshold and a possible point energy. It does not assert the existence or boundedness of a derivative of the on-shell coefficient $\Gamma_{\mathrm{rad}}(E)$, whose point evaluation is not bounded on the physical Hilbert space.

## Finite interval certificate

Suppose the actual complete physical capture input has supplied a uniform direct fraction

$$
P_EA_LA_L^*P_E\ge\underline\kappa P_E,
\qquad E\in I,\qquad \underline\kappa>0.
\tag{21}
$$

The exact range identity preserves it without loss:

$$
P_EB(E)B(E)^*P_E=P_EA_LA_L^*P_E.
\tag{22}
$$

Consequently, if $m(E)=\dim\operatorname{Ran}P_E$, the integrated Gram in (17) has at least $m(E)$ eigenvalues at most $1-\underline\kappa$. This is the bounded Gram multiplicity statement derived in the radiation note; all point atoms and any unrepresented continuous component remain in the complementary mass.

Let finitely many cells $I_k\subset I$ cover $I$, with centers $E_k\in I_k$ and radii
$\delta_k=\sup_{E\in I_k}|E-E_k|$.
Suppose the actual integrated source coefficients at the centers give Hermitian approximations satisfying

$$
\|\widetilde G_k-G_{\mathcal Q}(E_k)\|\le\varepsilon_k,
\qquad
\widetilde g_{1,k}\le\cdots\le\widetilde g_{r,k}.
\tag{23}
$$

The approximation includes source-basis error, integrated channel error and finite arithmetic error. For example the radiation note gives
$\varepsilon_k\le(2+\varepsilon_{T,k})\varepsilon_{T,k}+\varepsilon_{\mathrm{mat},k}$
from an operator-norm error $\varepsilon_{T,k}$ in the integrated column map. The source basis is aligned by its finite unitary change if needed.

Equations (20)--(23) give the finite interval multiplicity bound

$$
\boxed{
m(E)\le
\#\left\{j:
\widetilde g_{j,k}
\le1-\underline\kappa+\varepsilon_k+
\frac{\delta_k}{\gamma_{N,I}}
\right\},
\qquad E\in I_k.
}
\tag{24}
$$

In particular the completely specified strict margin is

$$
\boxed{
\widetilde g_{1,k}-\varepsilon_k
-\frac{\delta_k}{\gamma_{N,I}}
>1-\underline\kappa
\quad\text{for every }k
\quad\Longrightarrow\quad
P_E=0\quad\text{for every }E\in I.
}
\tag{25}
$$

A cellwise lower bound for $\gamma_N$ or the integral in (19) can replace the coarser uniform budget. For a known center margin
$\mu_k=\widetilde g_{1,k}-\varepsilon_k-(1-\underline\kappa)>0$,
the explicit sufficient mesh condition is $\delta_k<\gamma_{N,I}\mu_k$. This remains a finite condition even when the singular floor is very small; no claim of practical matrix size or feasible mesh size follows.

If a finite spectral window is used for $\mathcal Q$, its positive omitted radiation only weakens the lower bound. A radiation tail estimate is unnecessary for the one-sided exclusion implication (25). A two-sided approximation to the full radiation Gram would additionally require its actual tail budget.

## Scope

The new quantitative facts are the actual projector derivative (8), explicit local source coefficients (14), and integrated Gram variation (19), with the physical singular floor (4). They turn eventual radiation data for this changed complete source into a finite energy-covering budget and retain every possible target threshold. They do not supply the missing radiation data.

The new [numerical physical capture](su3-numerical-physical-capture.md), equations (24)--(27), supplies one admissible complete input on $I=[1/2,1]$: $\omega=2^{-3010}$, $L=2^{27088}$ and $\underline\kappa=2^{-18037}$. The exact quotient preserves that fraction. These very large finite parameters provide no practical matrix-size guarantee. The known channel construction must still supply a certified integrated Gram with a strict margin; (25) has not excluded any actual BFSS energy interval. Neither the original Gaussian source nor the infinite-energy problem is resolved by changing the source family.

The channel scope must match the capture scope. If $P_{\mathrm{rad}}$ is only the original channel projection in $(\Lambda,C)=((6,6,6,0),-1)$, it annihilates all quotient columns in other ordinary sectors. The complete-source Gram then has zero blocks outside that sector, so its smallest-eigenvalue test cannot pass. One must either restrict both source and capture to a declared exact sector or construct an actual larger physical channel projection; the old single-sector radiation estimate does not supply the latter.
