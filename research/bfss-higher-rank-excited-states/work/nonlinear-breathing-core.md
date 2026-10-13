# Nonlinear confinement in the principal breathing core

Batch 033 continuation: [nonlinear perpendicular extension](nonlinear-perpendicular-extension.md) includes the complete diagonal shear core and two genuine perpendicular color-spin-two modes in an exact constrained subsystem. Its positive quartic normal form retains the fast-action correction and gives every-prescribed-polynomial-time confinement. This remains distinct from the [actual quantum core construction](polynomial-time-core-quasimode.md), which obtains a quantitative residual from the complete ambient linear flow without a nonlinear stability premise.

Batch 034 continuation: [mixed perpendicular polarization](nonlinear-mixed-polarization.md) gives an exact two-spatial-polarization subsystem with negative averaged quartic coefficient $-16/21$ and orbital Lyapunov instability of the breathing orbit. The positive confinement statement below remains restricted to its stated subsystem; it does not extend to the full bosonic model.

## Result and scope

The five principal-embedding shear directions that are free particles at linear order acquire a positive quartic averaged energy inside an exact invariant bosonic ansatz. At fixed positive breathing action, an explicit canonical transformation removes the oscillatory cubic coupling. Its action backreaction begins at weighted degree six, while the degree-four averaged Hamiltonian is

\[
\mathcal H_4(S,\Pi)
=\frac14\operatorname{tr}\Pi^2
+\kappa\bigl(\operatorname{tr}S^2\bigr)^2,
\qquad
\kappa=\frac14+\frac32\langle Q^2\rangle>0.
\]

Here $S,\Pi$ are real symmetric traceless $3\times3$ matrices, with weights $w(S)=1$, $w(\Pi)=2$. Finite-order averaging then gives the following statement: for every fixed $M>0$, sufficiently small initial data satisfying $\|S\|=O(\varepsilon)$ and $\|P_S\|=O(\varepsilon^2)$ remain of these sizes for $|t|\leq\varepsilon^{-M}$. The smallness threshold and constants may depend on $M$ and on a compact positive-action interval. The proof is given below; it does not assert one uniform threshold valid for every $M$, or stability for infinite time.

This is a restricted nonlinear result, not a stability theorem for the full BFSS system. The ansatz omits the other color and spatial directions and all fermionic dynamics. It supplies neither a quantum quasimode nor a normalizable eigenstate. The prior [orbit calculation](high-energy-orbit-stability.md) identifies the five shear blocks; the derivation here develops their nonlinear core independently of the other Floquet blocks.

## Exact invariant ansatz

Use principal SU(2) generators in SU(3), normalized by

\[
[T_i,T_j]=i\epsilon_{ijk}T_k,
\qquad \operatorname{Tr}(T_iT_j)=2\delta_{ij}.
\]

Capital $\operatorname{Tr}$ denotes the BFSS color trace and lowercase $\operatorname{tr}$ the trace of a real $3\times3$ coefficient matrix. Set

\[
X_i=\sum_{j=1}^3 A_{ij}T_j\quad(i=1,2,3),
\qquad X_a=0\quad(a=4,\ldots,9),
\]

with the same restriction on velocities. The Lie algebra closes, so this is an exact invariant ansatz for the bosonic Hamiltonian. Its canonical coefficient momentum is $\mathsf P=2\dot A$, rather than $\dot A$, and its Hamiltonian is

\[
H(A,\mathsf P)
=\frac14\operatorname{tr}(\mathsf P\mathsf P^{\mathsf T})
+\frac12\left[
  \bigl(\operatorname{tr}AA^{\mathsf T}\bigr)^2
  -\operatorname{tr}\bigl((AA^{\mathsf T})^2\bigr)
\right].
\]

Indeed the quartic potential is $\sum_{i<j}|A_i\times A_j|^2$. The equations imply

\[
\ddot A=AA^{\mathsf T}A
-\bigl(\operatorname{tr}AA^{\mathsf T}\bigr)A.
\]

The symmetric subspace $A=A^{\mathsf T}$, $\mathsf P=\mathsf P^{\mathsf T}$ is therefore invariant. Decompose it canonically as

\[
A=q\mathbf1+S,
\qquad
\mathsf P=\frac{p_q}{3}\mathbf1+P_S,
\qquad
\operatorname{tr}S=\operatorname{tr}P_S=0.
\]

The canonical one-form is $p_q\,dq+\operatorname{tr}(P_S\,dS)$, so $p_q=6\dot q$ and $P_S=2\dot S$. Write $s_2=\operatorname{tr}S^2$ and $s_3=\operatorname{tr}S^3$. The traceless $3\times3$ identity $\operatorname{tr}S^4=s_2^2/2$ gives the exact Hamiltonian

\[
\boxed{
H=\frac{p_q^2}{12}+3q^4
+\frac14\operatorname{tr}P_S^2
-2q\,s_3+\frac14s_2^2.
}
\tag{1}
\]

For reference, its equations are

\[
\ddot q=-2q^3+\frac13s_3,
\qquad
\dot S=\frac12P_S,
\qquad
\dot P_S=6q(S^2)_0-s_2S,
\tag{2}
\]

where $(S^2)_0=S^2-s_2\mathbf1/3$. These equations establish invariance directly; no approximation has yet been made.

## Constraint and shape quotient

Within the coefficient ansatz, the color Gauss constraint says that $A^{\mathsf T}\mathsf P$ is symmetric. The physical angular momentum in the occupied spatial plane is

\[
L=A\mathsf P^{\mathsf T}-\mathsf P A^{\mathsf T}.
\]

On the symmetric subspace, zero Gauss and zero occupied-plane angular momentum are therefore the same exact condition:

\[
\mu=[A,\mathsf P]=[S,P_S]=0.
\tag{3}
\]

The angular momenta involving the six unoccupied spatial directions vanish as well. Equation (2) conserves $\mu$. Simultaneous conjugation

\[
(S,P_S)\longmapsto(RSR^{\mathsf T},RP_SR^{\mathsf T}),
\qquad R\in\mathrm{SO}(3),
\]

is the remaining rotation action on this representative; its moment map is proportional to $\mu$. The rotation quotient being discussed here includes fixing physical angular momentum to zero and identifying spatial orientations, in addition to the BFSS gauge constraint. It is not merely the unreduced five-coordinate shear slice.

When $\mu=0$, the two real symmetric matrices can be simultaneously diagonalized. Their diagonal entries each sum to zero, leaving two shape coordinates and two conjugate shape momenta, modulo the common permutation group $S_3$. Diagonal initial representatives remain diagonal under the exact equations. Thus the generic reduced shape phase space is four dimensional.

At the breathing orbit $S=P_S=0$, both the moment map and its first derivative vanish, and the entire simultaneous rotation group fixes the point. Linearization consequently sees five unconstrained shear configuration directions with five free-particle momenta. It does not see the quadratic constraint or the singular rotation quotient. The five linear shear blocks and the two generic nonlinear shape axes are compatible statements about different local structures.

All normal forms below are constructed in the smooth ambient space of symmetric traceless matrices and are rotation invariant. They preserve (3) and descend to the quotient without choosing eigenvectors or dividing by eigenvalue differences. This also avoids any coordinate singularity when $q$ crosses zero.

## Fast action and a bounded primitive

For the unperturbed fast Hamiltonian $h=p_q^2/12+3q^4$, let $a>0$ be the amplitude and $K=K(1/2)$ the complete elliptic integral. Its action, frequency and energy are

\[
I=\frac1{2\pi}\oint p_q\,dq
=\gamma a^3,
\qquad
\gamma=\frac{4\sqrt2K}{\pi},
\qquad
h(I)=3\left(\frac I\gamma\right)^{4/3},
\]

\[
\omega(I)=h'(I)=\frac{\pi a}{\sqrt2K}.
\tag{4}
\]

Choose the canonical angle $\theta\in\mathbb R/2\pi\mathbb Z$ so that

\[
q(I,\theta)=a\operatorname{cn}\left(\frac{2K}{\pi}\theta\,\middle|\,\frac12\right),
\qquad \dot\theta=\omega(I).
\]

This action-angle cylinder is regular on every compact interval $I\in[I_-,I_+]\subset(0,\infty)$, including the turning points and the zero crossings of $q$.

Define the real periodic function

\[
Q(\theta)=\arcsin\left[
\frac1{\sqrt2}\operatorname{sn}\left(\frac{2K}{\pi}\theta\,\middle|\,\frac12\right)
\right].
\tag{5}
\]

The principal real arcsine is smooth here because its argument lies in $[-1/\sqrt2,1/\sqrt2]$. Direct differentiation gives

\[
\omega(I)Q_\theta(\theta)=q(I,\theta),
\qquad Q(\theta+\pi)=-Q(\theta),
\qquad \langle Q\rangle=0,
\qquad |Q|\leq\frac\pi4.
\tag{6}
\]

In physical time on the unperturbed orbit, (5) is $Q(t)=\arcsin[\operatorname{sn}(\sqrt2at\mid1/2)/\sqrt2]$ and $\dot Q=q$. Crucially, expressed in the normalized angle, $Q$ is independent of $I$. This homogeneity property makes the first canonical transformation exact and particularly simple.

## Exact removal of the cubic coupling

Use the type-two generating function

\[
\mathcal F(\theta,S;J,\Pi)
=\theta J+\operatorname{tr}(S\Pi)+2Q(\theta)s_3.
\tag{7}
\]

The new angle and configuration matrix equal the old ones. The old momenta are

\[
I=J+\delta,
\qquad \delta=2Q_\theta s_3,
\qquad
P_S=\Pi+6Q(S^2)_0.
\tag{8}
\]

These signs follow directly from differentiating (7). Equivalently, the new variables are obtained from the old ones by the time-one Hamiltonian flow of $G=2Q(\theta)s_3$; expressing the old Hamiltonian in the new variables uses the inverse flow. There is no change in the angle because $Q_I=0$.

Since the added momentum is a polynomial in $S$,

\[
[S,P_S]=[S,\Pi]
\]

exactly. The generating function is rotation invariant, so the transformation also respects the quotient. Its momentum shift has the same weighted size as $P_S$: both are $O(\varepsilon^2)$ when $S=O(\varepsilon)$. It need not be small relative to the slow momentum, even though it is an ordinary local canonical transformation near the orbit.

Substituting (8) into (1), and using $q(I,\theta)=h'(I)Q_\theta$, gives

\[
H'=h(J)+H_4(\theta,S,\Pi)+R_6(J,\theta,S),
\tag{9}
\]

where

\[
H_4
=\frac14\operatorname{tr}\left(\Pi+6Q(S^2)_0\right)^2
+\frac14s_2^2
\tag{10}
\]

and the fast-action remainder is exactly

\[
\begin{aligned}
R_6
&=h(J+\delta)-\delta h'(J+\delta)-h(J)\\
&=-\delta^2\int_0^1 v\,h''(J+v\delta)\,dv\\
&=-2h''(J)Q_\theta^2s_3^2+O_w(9).
\end{aligned}
\tag{11}
\]

Here and below $O_w(d)$ means weighted degree at least $d$ in the slow variables, uniformly with the required derivatives on a fixed compact positive-action interval. Formula (11) proves the cubic cancellation and locates the first action backreaction at degree six. It also shows why freezing the original fast action before performing the momentum shift would be incorrect: the $O_w(3)$ change in action is what cancels the original cubic energy.

The displayed sextic term is the contribution from this first transformation. Subsequent averaging of (10) can contribute other higher-degree terms; (11) is not a claim to have computed the complete sextic normal form.

## Positive averaged quartic energy

Expanding (10) yields

\[
H_4
=\frac14\operatorname{tr}\Pi^2
+3Q\operatorname{tr}\bigl(\Pi(S^2)_0\bigr)
+9Q^2\operatorname{tr}\bigl((S^2)_0^2\bigr)
+\frac14s_2^2.
\]

For a traceless $3\times3$ matrix,

\[
\operatorname{tr}\bigl((S^2)_0^2\bigr)
=\operatorname{tr}S^4-\frac13s_2^2
=\frac16s_2^2.
\]

Averaging over the fast angle, with $J,S,\Pi$ fixed, therefore gives

\[
\boxed{
\langle H_4\rangle
=\frac14\operatorname{tr}\Pi^2
+\left(\frac14+\frac32\langle Q^2\rangle\right)s_2^2.
}
\tag{12}
\]

No averaging approximation enters the algebra behind its coefficient. In particular $\kappa>1/4$, and positivity does not require numerical integration. A 50-digit `mpmath` quadrature gives

\[
\langle Q^2\rangle
=0.317734955958950812299707860052134781140063052\ldots,
\]

\[
\kappa
=0.726602433938426218449561790078202171710094577\ldots.
\]

These are floating-point values, not interval enclosures. The calculation can be reproduced with:

```sh
uv run --with mpmath python -c 'import mpmath as m; m.mp.dps=50; K=m.ellipk(m.mpf("0.5")); f=lambda u: m.asin(m.ellipfun("sn",u,m.mpf("0.5"))/m.sqrt(2))**2; q2=m.quad(f,[0,K,2*K,3*K,4*K])/(4*K); print(m.nstr(q2,45)); print(m.nstr(m.mpf("0.25")+m.mpf("1.5")*q2,45))'
```

The leading averaged equations are

\[
\dot S=\frac12\Pi,
\qquad
\dot\Pi=-4\kappa s_2S,
\qquad
\ddot S=-2\kappa s_2S.
\]

On the zero-moment quotient, this is a positive central quartic potential on the two-dimensional diagonal shape plane, modulo permutations. Its oscillation time is of order $\varepsilon^{-1}$. This is the scale at which the linear free-shear approximation ceases to be adequate for data with momentum of order $\varepsilon^2$.

## Finite-order averaging

The following elementary weighted normal-form argument is enough for a polynomial-time result. It uses a single nonzero fast frequency and does not require nonresonance of any slow frequency.

On a fixed compact positive-action interval, assign weights one to each entry of $S$ and two to each entry of $\Pi$. The slow part of the Poisson bracket of homogeneous terms of degrees $d,e$ has degree $d+e-3$; the fast part has degree $d+e$. Bracketing with $h(J)$ instead preserves degree and differentiates in the fast angle.

Suppose the angle dependence has already been removed below degree $d\geq4$, and let $F_d$ be the degree-$d$ term. Choose a periodic, zero-mean, rotation-invariant generator $g_d$ solving

\[
\omega(J)\,\partial_\theta g_d
=-\left(F_d-\langle F_d\rangle\right).
\tag{13}
\]

The right-hand side has zero mean and $\omega$ is bounded away from zero, so a bounded periodic solution exists uniformly. Expressing the Hamiltonian in the new variables by the inverse Hamiltonian flow of $g_d$ adds $\{g_d,h\}=\omega\partial_\theta g_d$ and cancels this oscillatory term. Any other new slow bracket has degree at least $d+1$: the lowest existing slow degree is four and $d+4-3=d+1$. Further fast brackets also have higher degree. Thus this procedure advances the normalization by one weighted degree.

Averaging and taking the periodic primitive preserve rotation invariance. The associated canonical maps preserve $\mu$ exactly. The argument therefore works before reduction and remains valid on its singular zero-moment level.

For every finite integer $N\geq5$, induction produces a canonical transformation and a Hamiltonian

\[
H_N=h(\mathcal J)
+\mathcal H_4(Y,\mathcal P)
+\sum_{d=5}^{N-1}Z_d(\mathcal J,Y,\mathcal P)
+\mathcal R_N(\vartheta,\mathcal J,Y,\mathcal P),
\tag{14}
\]

where every $Z_d$ is angle independent and homogeneous of weighted degree $d$. The quartic term is exactly (12). With

\[
\rho=\left(\|Y\|^4+\|\mathcal P\|^2\right)^{1/4},
\qquad \|Y\|^2=\operatorname{tr}Y^2,
\]

the remainder satisfies

\[
|\mathcal R_N|+|\partial_\vartheta\mathcal R_N|
\leq C_N\rho^N
\tag{15}
\]

on a sufficiently small weighted neighborhood, uniformly in the angle and compact action interval. These estimates follow from finite Taylor expansion and finitely many smooth canonical flows; no convergence of an infinite normal-form series is asserted.

The additional transformations after (8) satisfy

\[
Y=S+O_w(2),
\qquad \mathcal P=\Pi+O_w(3),
\qquad \mathcal J=J+O_w(4).
\tag{16}
\]

Together with (8), they and their inverses preserve the sizes $S=O(\varepsilon)$, $P_S=O(\varepsilon^2)$. They also show that $\mathcal J-I=O(\varepsilon^3)$ in this neighborhood.

## Polynomial-time confinement

**Proposition.** Fix a compact interval $\mathcal I_0\subset(0,\infty)$ of unperturbed fast actions, a constant $B>0$, and an exponent $M>0$. There exist $\varepsilon_0>0$ and $C>0$ such that every solution of (1) with

\[
I(0)\in\mathcal I_0,
\qquad \|S(0)\|\leq B\varepsilon,
\qquad \|P_S(0)\|\leq B\varepsilon^2,
\qquad 0<\varepsilon<\varepsilon_0,
\]

satisfies

\[
\|S(t)\|\leq C\varepsilon,
\qquad \|P_S(t)\|\leq C\varepsilon^2,
\qquad |I(t)-I(0)|\leq C\varepsilon^3
\tag{17}
\]

for $|t|\leq\varepsilon^{-M}$. If (3) holds initially, it continues to hold and the same statement descends to the zero-angular-momentum rotation quotient.

**Proof.** Choose an integer $N>M+4$ in (14), and a slightly larger compact positive-action interval around $\mathcal I_0$. Positivity of (12), together with the higher weighted degrees of the remaining terms, gives constants $c_*,C_*>0$ such that

\[
c_*\rho^4
\leq H_N-h(\mathcal J)
\leq C_*\rho^4
\tag{18}
\]

throughout a sufficiently small weighted neighborhood. This includes the angle-dependent remainder. The transformed initial weighted radius is at most $B_1\varepsilon$, for a constant $B_1$ depending on $B$ and the chosen normalization.

Since the normal-form terms are angle independent, (15) gives

\[
|\dot{\mathcal J}|
=|\partial_\vartheta\mathcal R_N|
\leq C_N\rho^N.
\tag{19}
\]

Bootstrap $\rho(t)\leq L\varepsilon$ on the stated time interval, for a fixed sufficiently large $L$. Then

\[
|\mathcal J(t)-\mathcal J(0)|
\leq C_NL^N\varepsilon^{N-M}
=o(\varepsilon^4).
\tag{20}
\]

For sufficiently small $\varepsilon$, this keeps $\mathcal J$ inside the larger positive-action interval. Conservation of the exact Hamiltonian and a uniform bound for $h'$ give

\[
\begin{aligned}
c_*\rho(t)^4
&\leq H_N(0)-h(\mathcal J(t))\\
&\leq C_*B_1^4\varepsilon^4
+C\varepsilon^{N-M}.
\end{aligned}
\tag{21}
\]

Choose $L$ with $c_*L^4>2C_*B_1^4$ and then shrink $\varepsilon_0$ to make the final term smaller than the available margin. The solution cannot first reach $\rho=L\varepsilon$, so the bootstrap closes in both time directions. Equations (8) and (16) transfer the bounds back to $S,P_S$. Finally $I-\mathcal J=O(\varepsilon^3)$ at both endpoints and (20) prove the last bound in (17). Constraint preservation was established above. This completes the finite-order argument.

The result controls distance to the breathing family with freely varying fast phase. It does not control the accumulated phase relative to one prescribed unperturbed trajectory over these long times. The modified action $\mathcal J$ and the permissible smallness threshold depend on the chosen finite order.

## Research consequence

The shear Jordan blocks do not by themselves establish nonlinear escape from the principal breathing orbit. Within the exact zero-Gauss, zero-angular-momentum core, a positive averaged quartic energy confines small shears for every fixed polynomial time. This supplies a concrete nonlinear alternative to interpreting linear secular growth as instability.

The outstanding classical step is to couple this core to the omitted BFSS modes, whose own linear equations are degenerate. The present positivity argument does not extend automatically across those modes. Even a successful extension would leave the separate spectral problem of distinguishing metastable states or quasimodes from exact embedded point spectrum.
