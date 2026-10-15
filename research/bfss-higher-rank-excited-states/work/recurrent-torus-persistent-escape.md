# Recurrent torus persistent escape

Date: 2026-10-16. Batch: 053. Status: an exact invariant spatial submanifold and a precise obstruction to deriving a smooth persistent center manifold from the currently selected hyperbolic pair; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully and the current result in [STATUS](../STATUS.md) was consulted. Inputs are the [actual recurrent torus](zero-charge-recurrent-torus.md), its [physical hyperbolic pair](recurrent-torus-instability.md), and the [exact spectator separation](recurrent-torus-spectator-threshold.md). No old coefficient certificate or Floquet calculation is rerun.

## Result

The full scalar Hamiltonian has an exact symplectic invariant submanifold containing the recurrent torus and every spectator coordinate and momentum. It is obtained by setting all five unused spatial columns of $b$ and their momenta to zero. Along trajectories in this submanifold that remain close to the recurrent torus, the unused-column variational equation is a uniformly small perturbation of its accepted periodic equation. Its finite hyperbolic/center splitting therefore has a robust exponential trichotomy along each such complete trajectory.

This result does not supply a smooth invariant manifold tangent to the full retained complement. The missing issue is regularity with respect to spectator initial data. A concrete Hamiltonian with the same local $\operatorname{SO}(5)$ representation pattern and literal spectator-configuration-square coupling has the selected hyperbolic pair but no $C^3$ invariant graph eliminating it. Thus those structural inputs alone do not justify the proposed smooth-manifold step.

The counterexample below is not the actual coefficient tensor, and it proves no obstruction to an eventual fixed-neighborhood quantum gap for the actual operator. It identifies an implication that cannot be used without additional dynamics. The actual two-frequency spectator cocycle, or an appropriate quantitative domination estimate for it, remains necessary for this persistence route.

## Exact spatial fixed set

Fix a unit occupied spatial vector $u\in\mathbb R^6$. Write

$$
b=B\otimes u+b_\perp,
\qquad
p_b=P\otimes u+p_\perp,
\qquad
b_\perp,p_\perp\in\operatorname{Sym}_0(3)\otimes u^\perp.
\tag{1}
$$

The subgroup $\operatorname{Spin}(5)$ fixing $u$ acts trivially on $a,s,c,B$ and by its vector representation on the unused spatial factor. The Hamiltonian and its symplectic form are invariant. Hence the fixed set

$$
\mathcal M_u=\{b_\perp=p_\perp=0\}
\tag{2}
$$

is invariant: an invariant vector field at a fixed point is tangent to the fixed set. Its restricted symplectic form is the ordinary canonical form in

$$
(a,B,s,c,p_a,P,p_s,p_c).
$$

Thus $\mathcal M_u$ has twenty configuration variables and forty phase-space dimensions. No spectator coordinate or momentum has been set to zero. The original recurrent torus lies in the further submanifold $s=c=p_s=p_c=0$ of (2). Spatial rotations carry (2) to the corresponding invariant submanifold for another occupied line.

This is a scalar dynamical statement. It does not produce a quantum reducing subspace, and it does not restrict a Clifford state.

## Robust normal equation and its limit

Let $W=(s,c)$. Exact quartic parity gives

$$
H=H_{ab}+H_W+\sum_{r,s}W_rW_sV_{rs}(a,b).
\tag{3}
$$

At a point of (2), the unused spatial representation has no invariant vector. Its linearized equation consequently separates from the tangent variables. By the same symmetry the five unused copies have a common coefficient matrix. In particular the spectator correction to this normal matrix is quadratic in $W$; spectator momenta do not occur in it.

Let $\theta_b$ denote the accepted occupied-column phase. In a fixed local tube about the compact torus saturation, a trajectory in $\mathcal M_u$ with $ab$ phase distance at most $\delta$ and $|W|\le\delta$ has normal equation

$$
\dot Z=\bigl(A_0(\theta_b(t))+E_0(t)\bigr)Z,
\qquad
\|E_0(t)\|\le C\bigl(\delta+|W(t)|^2\bigr),
\qquad
\dot\theta_b=\omega+O(\delta).
\tag{4}
$$

Changing a compact symmetry frame adds another $O(\delta)$ coefficient. All these statements are local uniform Taylor estimates on the fixed tube. They do not require a bound on $p_W$; a trajectory with large $p_W$ may leave the configuration tube rapidly, in which case (4) is used only while it remains there.

The matrix $A_0$ is the actual periodic unused-column equation. Its finite return has at least the certified positive reciprocal pair. For its fixed actual coefficients, put every off-unit generalized spectral subspace into the expanding or contracting bundle and retain every unit-circle Jordan block as center. No numerical multiplier catalog is needed for this qualitative splitting.

On a finite Floquet cover, a real smooth frame changes (4) into

$$
\dot z=(B+E(t))z,
\qquad \|E\|_\infty\le C\delta.
\tag{5}
$$

The constant matrix $B$ has a finite positive separation between its nonzero real spectral parts and its imaginary-axis spectrum. Its center flow is polynomially bounded. The replacement of $\omega$ by $\dot\theta_b$ in the frame derivative contributes only to $E$.

For completeness, robustness can be seen without differentiating $E(t)$. Shift $B$ by each of two small real numbers of opposite signs lying strictly between the center and the nonzero real spectrum. The shifted systems have exponentially decaying Green kernels. For sufficiently small $\|E\|_\infty$, their perturbed Green equations are solved by a convergent Neumann series. The two dichotomies give a trichotomy, with separated expanding, contracting, and slower center bounds. The construction applies on the whole real line to a complete trajectory that stays in the tube; on a finite segment it gives the corresponding finite-segment estimate after a bounded coefficient extension.

The projections in this construction depend on the coefficient history. The argument gives no differentiability of those projections with respect to a spectator initial condition. That derivative samples the tangent spectator evolution over arbitrarily long times. This is precisely the information needed to turn a trajectorywise splitting into smooth invariant defining functions on a fixed neighborhood.

The conclusion is therefore stronger than a frozen instantaneous Hessian calculation and weaker than a normally hyperbolic invariant-manifold theorem for the full retained variables.

## A symmetry-compatible graph obstruction

Consider the following local Hamiltonian over any compact angle torus:

$$
\mathcal H
=\omega\cdot I+\gamma x\cdot\xi
+\frac12(p^2-\mu^2q^2)
+c q^2\,\xi\cdot z,
\qquad \gamma=2\mu>0,\quad c\ne0.
\tag{6}
$$

Here $(x,\xi)$ and $(z,\zeta)$ are canonical pairs of vectors in $\mathbb R^5$, and $(q,p)$ is a scalar canonical pair. The same $\operatorname{SO}(5)$ acts on all four vectors and fixes $q,p$. The coupling in (6) is invariant and has exactly two spectator configuration factors. The dependence on the other canonical momenta is permitted after an $ab$-only canonical change, just as in the finite-order construction.

The zero section is an invariant recurrent torus. Its selected normal block $(x,\xi)$ has the exact exponents $\gamma,-\gamma$, independently of the spectator block. The plane on which both unused vector pairs vanish is invariant, as in the fixed-set construction. The model therefore respects the local symmetry and product inputs used above.

Suppose that there is a $C^3$ invariant graph eliminating the selected pair,

$$
x=f(\theta,w),\qquad \xi=g(\theta,w),
\qquad w=(q,p,z,\zeta,I),\qquad f,g=O(|w|^2).
\tag{7}
$$

Its tangency is to the full retained plane at the torus. The equations include

$$
\dot x=\gamma x+cq^2z,\qquad
\dot\xi=-\gamma\xi,\qquad
\dot q=p,\qquad
\dot p=\mu^2q-2cq\,\xi\cdot z,
\qquad
\dot z=0,\qquad
\dot\zeta=-cq^2\xi.
\tag{8}
$$

On the graph, the nonlinear changes to the retained equations begin at degree four. Since $Df=O(|w|)$, their contribution to the graph invariance equation starts at degree five. Thus no choice of the quadratic graph coefficient can cancel the cubic equation

$$
\left(\omega\cdot\partial_\theta
+p\partial_q+\mu^2q\partial_p-\gamma\right)f_3
=cq^2z.
\tag{9}
$$

Use the canonical spectator coordinates

$$
y=\frac{p+\mu q}{\sqrt{2\mu}},\qquad
\eta=\frac{p-\mu q}{\sqrt{2\mu}}.
\tag{10}
$$

Then the spectator Hamiltonian is $\mu y\eta$, and

$$
q^2=\frac{(y-\eta)^2}{2\mu},\qquad
\mathcal L_W=\mu y\partial_y-\mu\eta\partial_\eta,
\qquad
\mathcal L_W(y^2z)=2\mu y^2z=\gamma y^2z.
\tag{11}
$$

The coefficient $A(\theta)$ of $y^2z$ in $f_3$ must therefore satisfy

$$
\omega\cdot\partial_\theta A(\theta)
=\frac{c}{2\mu}I_5.
\tag{12}
$$

Integrating over the angle torus contradicts $c\ne0$. Thus there is no graph (7), even without requiring the graph itself to be equivariant. The obstruction is a finite cubic resonance; it is not a small-divisor or formal-series convergence issue.

Equation (6) is a counterexample to an inference from the available structural hypotheses. It does not assert that the actual spectator equation has the rate $\gamma/2$, a neutral vector center of this particular type, or a nonzero coefficient in this resonant channel. Classifying the actual spectator evolution could place the offending spectator pair into the hyperbolic bundle and remove this obstruction to a different construction.

## Actual spectator obstruction

The new [spectator coefficient calculation](recurrent-torus-spectator-dynamics.md#spin-three-coefficient) gives a separate obstruction to an instantaneous-Hessian construction in the actual system. With $D=B^2-\sigma^2I/3$ and the Hermitian spin-three matrices $L_i$, the potential matrix in $V_c=c^{\mathsf T}M_cc$ is

$$
M_c=-\frac{12\mu}{25}\sum_{i,j}D_{ij}\frac{L_iL_j+L_jL_i}{2}
-\frac4{175}\left(|a|^2I+(a\cdot L)^2\right),
\qquad \ddot c=2\mu M_c(t)c.
$$

The matrix has at least two positive and two negative eigenvalues at every phase. More decisively, that calculation proves inertia $(2+,5-)$ at $B=\sigma F$ for every phase of $a$, and $(3+,4-)$ at $B=\sigma E$, $a\parallel e_x$. Continuity forces a zero crossing on the two-angle torus. Thus the full instantaneous positive eigenspace cannot define a continuous constant-rank bundle on that torus.

This is an obstruction to selecting the hyperbolic bundle by the sign of the frozen potential. It is not an obstruction to a dynamical exponential trichotomy, whose invariant bundles need not coincide with those instantaneous eigenspaces. The same new calculation makes the shear equation periodic and finds positive shear potential; neither that sign nor the numerical shear multiplier diagnostic is used here as a proof of bounded spectator evolution.

## What would repair the persistence argument

A sufficient finite-regularity input for the usual graph construction is a smooth invariant splitting with normal rate $\gamma_*>0$ and a uniform retained tangent bound

$$
\|\Phi_{\mathrm{ret}}(t)\|\le C e^{\beta|t|},
\qquad \gamma_*>r\beta,
\tag{13}
$$

for the prescribed differentiability order $r$. Appropriate smoothness and a sufficiently small neighborhood are also required. The rate factor in (13), rather than the existence of one expanding solution, is the relevant regularity condition. See [Eldering, Definition 1.11](https://www.jaapeldering.nl/files/NHIM-noncompact-book.pdf). A fixed finite number of controlled derivatives may suffice for a chosen quantum construction; it must be specified and proved. Even a polynomial center bound only permits choosing a sufficiently small neighborhood for each finite $r$ separately, without automatically producing one smooth manifold on a common neighborhood; see Remark 1.12 in the same source.

For the actual spectator block, another possible input is a proved smooth bounded reduction of its cocycle to a constant matrix,

$$
\Phi_W(t,\theta)
=B_W(\theta+\omega t)e^{tK_W}B_W(\theta)^{-1}.
\tag{14}
$$

Then all nonzero-real-part modes can be included in the full hyperbolic bundle, while imaginary-axis Jordan blocks have polynomial growth. A directly established uniform exponential trichotomy with sufficiently slow retained center growth can serve the same purpose. Neither reducibility nor this full trichotomy follows from the symmetry and exact degree pattern (3).

The actual $c$ coefficient can depend on both torus phases. A common monodromy is therefore not available without an additional reduction. Lyapunov exponents or eigenvalues of individual finite-time transfer matrices would not, by themselves, prove the required uniform splitting. Likewise, signs or crossings of a frozen potential Hessian do not determine the growth of its time-dependent equation.

## Fixed time and the quantum target

The distinction between fixed time and logarithmic time remains even if one tries to bypass an invariant manifold. Let $\chi$ equal one on a fixed neighborhood of the compact torus. Choose a bounded self-adjoint auxiliary operator with the same full local symbol as $P_h$ on a larger compact phase neighborhood. Its local unitary propagator does not select a self-adjoint extension of the actual minimal operator.

A coherent tube state initially centered on the torus remains microlocally inside $\chi=1$ for every fixed time interval as $h\to0$. The accepted equivariant tube model permits the corresponding construction in any nontrivial inherited tube sector, retaining the complete matrix transport. Consequently, for each fixed $T$,

$$
\|\chi e^{-iTQ_h/h}\chi\|\ge1-o(1).
\tag{15}
$$

This uses only fixed-time propagation. It says that a definite norm loss per fixed time cannot be deduced on the whole tube from the selected hyperbolic pair. Wave packets of transverse size $\sqrt h$ have not yet reached its fixed boundary. Iterating a fixed-time estimate may still be useful, but the required iteration count diverges.

Duhamel's formula shows the relevant scale: a definite local loss at total time $T_h$ can give a residual lower bound of order $h/T_h$, with the localization commutator retained. The desired $h/\log(1/h)$ scale therefore calls for control over $T_h$ comparable to $\log(1/h)$, or an equivalent static logarithmic observable. The present trajectorywise trichotomy does not supply the uniform derivative or quantum dispersion estimates over that interval.

If such a bounded scalar observable $A_h$ were constructed on a fixed full phase tube, the useful actual-domain conclusion would have the form

$$
\frac{ch}{\log(1/h)}\|\chi u\|^2
\le C\|P_hu\|\,\|u\|
+Ch\|\Gamma u\|^2
+o\!\left(\frac h{\log(1/h)}\right)\|u\|^2,
\tag{16}
$$

where $\Gamma$ is the enlarged exterior collar. A properly supported bounded observable with bounded full commutator admits the same minimal–maximal adjoint pairing as in the preceding batch. The full Clifford term and all spectator momenta remain in that identity. The missing part of (16) is its positive commutator estimate, not a choice of operator extension.

No fixed-neighborhood estimate (16) is claimed here. The new result separates the exact invariant geometry and robust normal splitting from the additional dynamical regularity needed to remove the spectator and collar alternatives. It is compatible with a separate outgoing-cone estimate, which need not prove contraction on the whole recurrent neighborhood.
