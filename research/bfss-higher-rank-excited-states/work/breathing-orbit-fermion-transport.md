# Breathing-orbit fermion transport

Date: 2026-10-13. Status: exact transport calculation along the classical breathing orbit, applicable to the matrix subprincipal symbol in the high-energy scaling. This is a new deduction awaiting independent review. It gives neither a BFSS eigenstate nor an absence theorem.

## Result

For every fixed SU(2) embedding in SU(N), the fermionic transport along one full period of the breathing trajectory has exactly identity monodromy in the fixed Cartesian Clifford frame. The cancellation includes all fermionic modes and passes through the collapse at zero radius without a singularity. It does not require choosing instantaneous positive-energy fermionic modes.

Consequently the fermionic subprincipal transport supplies no nontrivial full-period eigenphase that could repair the bosonic instability or select a protected state on this orbit. The orbital action, bosonic transverse dynamics, symmetry reduction and exact radiation matching remain separate requirements. The companion [orbit stability calculation](high-energy-orbit-stability.md) treats the physical bosonic perturbation.

## Actual normalization

Use Hermitian embedding generators with matrix commutator

$$
[T_i,T_j]=i\epsilon_{ijk}T_k.
\tag{1}
$$

The classical trajectory of the bosonic principal Hamiltonian is

$$
Y_i(t)=q(t)T_i\quad (i=1,2,3),\qquad Y_i(t)=0\quad (i>3),
\qquad \ddot q=-2q^3.
\tag{2}
$$

The Gauss constraint holds because each $[Y_i,\dot Y_i]$ vanishes. This is the normalization used in the [classical trapping obstruction](absence-route.md#high-energy-classical-obstruction), not the trace-orthonormal generator normalization used in some static color-frame calculations.

For $H=T+V_4+V_F$ and energy scale $E$, the coordinate dilation $X=E^{1/4}Y$ gives

$$
E^{-1}H=-\frac{h^2}{2}\Delta_Y+V_4(Y)+hV_F(Y),
\qquad h=E^{-3/4}.
\tag{3}
$$

This is a unitary equivalence after the usual volume factor. The principal symbol is scalar on the finite Clifford fiber. In fixed Cartesian coordinates the Laplacian has no matrix subprincipal contribution, so, after removing the scalar amplitude transport, the fermionic equation along a principal trajectory is

$$
i\frac{d}{dt}U(t)=V_F(Y(t))U(t),\qquad U(0)=I.
\tag{4}
$$

Equation (4) specifies the finite-dimensional transport being evaluated. It is not a uniform semiclassical approximation to every global BFSS state in the commuting valleys.

The accepted [charge-square formula](../input/openai/threshold-bound-state/sections/02-algebra.tex), equation `eq:square`, gives at unit coupling and zero mass

$$
V_F(Y)=-\frac i2\theta^t\Bigl(\sum_i\operatorname{ad}_{\mathbb R}(Y_i)\gamma^i\Bigr)\theta,
\qquad \operatorname{ad}_{\mathbb R}(T)Z=[T,Z]/i.
\tag{5}
$$

The input retains the authority assigned by [input/README.md](../input/README.md). In particular (5) is a Hermitian operator on the full finite Clifford module, linear in $Y$. Put

$$
M=V_F(T_1,T_2,T_3,0,\ldots,0).
\tag{6}
$$

Along (2), all instantaneous matrices are multiples of the same $M$:

$$
V_F(Y(t))=q(t)M,\qquad
U(t)=\exp\bigl(-iM\Theta(t)\bigr),\qquad
\Theta(t)=\int_0^tq(s)\,ds.
\tag{7}
$$

There is no time-ordering remainder in (7).

## Full-period cancellation

Choose $q(0)=A>0$, $\dot q(0)=0$. Energy conservation gives

$$
\dot q^2+q^4=A^4.
\tag{8}
$$

Existence and uniqueness, the even potential and the nonzero turning point show that the solution is periodic, with

$$
q(t+P/2)=-q(t),\qquad
P=\frac4A\int_0^1\frac{ds}{\sqrt{1-s^4}}.
\tag{9}
$$

Thus $\Theta(P)=0$ and

$$
\boxed{U(P)=I.}
\tag{10}
$$

This conclusion is independent of the embedding, amplitude and spectrum of $M$. Over the first quarter period,

$$
\Theta(P/4)
=\int_0^A\frac{q\,dq}{\sqrt{A^4-q^4}}
=\frac12\int_0^1\frac{du}{\sqrt{1-u^2}}
=\frac\pi4.
\tag{11}
$$

The four quarter-period integrals are $\pi/4,-\pi/4,-\pi/4,\pi/4$. In particular $U(P/2)=I$ in this choice of initial phase, even though $Y(P/2)=-Y(0)$ and the configuration-space trajectory has not closed. Only the full-period assertion (10) is independent of the starting point. A half-period identified using a spatial symmetry is a different reduced monodromy problem and also contains the chosen symmetry implementer.

The collapse times have $q=0$ and hence $V_F=0$. Equation (7) stays smooth there. A description based on the instantaneous filled negative-energy fermionic subspace can change its labeling across these degeneracies; that change does not create a phase in the full Clifford transport. A moving frame that is periodic over the full orbit conjugates (10) and leaves it identity. A nonperiodic frame must retain its endpoint identification.

## Exact time-circle equivalence

There is a related precise spectral statement for the auxiliary transport operator. On the time circle of length $P$, let

$$
\mathcal D_M=i\partial_t-q(t)M.
\tag{12}
$$

Since $U$ is a smooth periodic unitary and satisfies (4), multiplication by $U$ gives

$$
\mathcal D_M(Uv)=U(i\partial_tv),\qquad
U^*\mathcal D_MU=i\partial_t.
\tag{13}
$$

The identity holds on both periodic and antiperiodic $H^1$ domains. The time-circle spectra, with multiplicity, are therefore exactly free. Any determinant defined from these identical spectra has the same value, with the same convention for zero modes. Equation (13) concerns only the prescribed-background transport operator. It is not a computation of the full interacting BFSS fluctuation determinant, nor does it include the bosonic or gauge fluctuation operator.

More generally, every fixed-shape path $Y(t)=q(t)Y_*$ with $\int_0^Pq=0$ has (10) and (13), whether or not that path is a classical solution. Thus changing the fixed color or spatial shape alone cannot produce a fermionic monodromy phase as long as the path remains a zero-mean scalar multiple of that shape.

## First variation beyond fixed shape

The absence of monodromy for the reference path does not mean fermions decouple from its perturbations. For a variation $Y_\epsilon(t)=Y(t)+\epsilon Z(t)$ on the same time interval, Duhamel's formula gives

$$
\left.\frac{dU_\epsilon(P)}{d\epsilon}\right|_{\epsilon=0}
=-i\int_0^P
e^{iM\Theta(t)}V_F(Z(t))e^{-iM\Theta(t)}\,dt.
\tag{14}
$$

Here the final factor $U(P)$ is identity. The exact estimate

$$
\left\|\left.\frac{dU_\epsilon(P)}{d\epsilon}\right|_0\right\|
\le\int_0^P\|V_F(Z(t))\|\,dt
\tag{15}
$$

uses only unitarity. If $Z(t)=q(t)Z_*$, the integral in (14) vanishes: its integrand is $\dot\Theta$ times a function of $\Theta$, whose primitive has the same endpoint value. This proves the fixed-shape cancellation without a commutativity assumption between $M$ and $V_F(Z_*)$.

A genuine transverse Floquet mode instead has its own time dependence. Formula (14) need not vanish for that mode; neither a nonzero value nor a quantitative lower bound is established here. More importantly, the bosonic principal instability is an order-one feature of the rescaled classical flow. Multiplying its leading transport by a unitary fermionic factor cannot change its expanding classical Floquet multiplier. Establishing a theorem about localization or resonance widths would still require a controlled joint semiclassical construction.

## Spectral boundary

The result rules out one possible missing phase mechanism for this specific orbit. It does not decide the full quantum matching kernel $\ker A_E\cap\ker T_E$, prove that no eigenstate can concentrate near an unstable orbit, or classify other trapped classical trajectories. The high-energy fixed-rank assertion remains unresolved.
