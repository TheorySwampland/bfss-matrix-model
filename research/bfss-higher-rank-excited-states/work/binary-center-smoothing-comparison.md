# Binary center smoothing comparison

Date: 2026-10-25. Batch: 105. Status: a complete all-time comparison for the actual finite child compression with a quantum center, and a propagated center source norm. The full unbounded child force and the parent reconstruction are outside this theorem. The unit entry was read in full. No independent review is claimed.

## Result

Let $\mathfrak h_W$ be a fixed complete finite child point window, including its full physical multiplicity and finite center Clifford spectator. Write

$$
H_0=-\tfrac12\Delta_C+E_W,\qquad
H_R=H_0+V_R(C),\qquad
V_R=a_R(C)M_W,
\tag{CS1}
$$

on $L^2(\mathbb R^9;\mathfrak h_W)$, where $E_W=H_2|_W$ and $M_W=P_W\mathcal M P_W$ are the actual matrices. No commutation between these two matrices, sign of $M_W$, or gap between distinct eigenvalues is assumed. The same statement applies to $E_W=0$ and $M_W=G\mathcal MG$ on the finite ground space.

Use the inner-smoothed coefficient of [positive window propagation](binary-positive-window-propagation.md): $a_R$ vanishes for $|C|<cR$, equals $m(C)^{-5}$ for $|C|>CR$, and obeys

$$
|\partial_C^\beta a_R(C)|\le C_\beta(R+|C|)^{-5-|\beta|}.
\tag{CS2}
$$

The constants $c,C>0$ are fixed; there is no outer cutoff. Let $r=|C|$, $A=r^{-1}$, and

$$
B_R=r^2V_R,\qquad
b_R=\|B_R\|\le C\|M_W\|R^{-3}.
\tag{CS3}
$$

There is an absolute nine-dimensional free resolvent constant $c_9<\infty$. For $c_9b_R<1$, the following bounds hold:

$$
\sup_{z\notin\mathbb R}\|A(H_R-z)^{-1}A\|
\le c_R:=\frac{c_9}{1-c_9b_R},
\qquad
\int_{\mathbb R}\|Ae^{-itH_R}f\|^2\,dt
\le4c_R\|f\|^2,
\tag{CS4}
$$

$$
\boxed{
\sup_{t\in\mathbb R}\|e^{-itH_R}-e^{-itH_0}\|
\le4b_R\sqrt{c_9c_R}=O_W(R^{-3}).
}
\tag{CS5}
$$

In particular, this finite reference has no point spectrum. Its quantum center cannot accumulate an order-one difference from free channel evolution by remaining near radius $R$ for time $R^5$. This conclusion concerns the complete finite matrix potential, including its different-energy coherent entries.

For each fixed integer $N\ge0$, its actual propagated center derivatives also satisfy

$$
\sum_{|\beta|\le N}
\|r^{-1}p_C^\beta e^{-itH_R}f\|_{L^2(\mathbb R_t;L^2_C)}
\le C_{W,N}\|f\|_{H^N_C},
\tag{CS6}
$$

uniformly for sufficiently large $R$. This is a finite unscaled Sobolev source norm; it does not preserve an annular support condition.

## Free resolvent input

Theorem 3 of [Burq, Planchon, Stalker and Tahvildar-Zadeh, *Strichartz estimates for the Wave and Schrödinger Equations with Potentials of Critical Decay*](https://arxiv.org/abs/math/0401019), specialized to $V=0$, gives

$$
\sup_{z\notin[0,\infty)}
\|r^{-1}(-\tfrac12\Delta_C-z)^{-1}r^{-1}\|=c_9<\infty.
\tag{CS7}
$$

Their assumptions hold because the sphere operator $-\Delta_{S^8}+49/4$ is strictly positive. The factor $1/2$ is absorbed in $c_9$. Only the free case of that theorem is needed here; no scalar potential theorem is applied to a noncommuting matrix potential.

Diagonalizing the constant Hermitian matrix $E_W$ shifts $z$ by real channel energies. Taking the maximum of the scalar norms gives

$$
Q_0(z):=A(H_0-z)^{-1}A,\qquad
\sup_{z\notin\mathbb R}\|Q_0(z)\|\le c_9.
\tag{CS8}
$$

This includes every zero outer-energy fiber. Neither the number of channels nor the spacing of their thresholds enters the constant. It is also valid for an arbitrary self-adjoint internal operator by its direct integral, although the bounded $B_R$ hypothesis below is not available for the full child force.

We use the homogeneous and inhomogeneous smoothing implications of Theorems 2.2–2.3 of [D'Ancona, *Kato smoothing and Strichartz estimates for wave equations with magnetic potentials*](https://arxiv.org/abs/1403.2537). In the normalization used here, a bound $\sup\|A(H-z)^{-1}A\|\le c$ implies

$$
\|Ae^{-itH}f\|_{L^2_tL^2}\le2\sqrt c\|f\|,
\quad
\left\|A\int_0^t e^{-i(t-s)H}AF(s)\,ds\right\|_{L^2_tL^2}
\le2c\|F\|_{L^2_tL^2}.
\tag{CS9}
$$

The second estimate applies separately on each time half-line and hence on their sum. These constants are safe upper bounds, not sharp constants claimed for the free problem.

## Exact matrix perturbation

The bounded smooth potential $V_R$ makes $H_R$ self-adjoint on $H^2_C\otimes\mathfrak h_W$. Since $V_R=AB_RA$ as a form, the resolvent identity gives

$$
Q_R(z):=A(H_R-z)^{-1}A
=Q_0(z)-Q_0(z)B_RQ_R(z)
=(1+Q_0(z)B_R)^{-1}Q_0(z).
\tag{CS10}
$$

One may first use bounded cutoffs of $A$ and compactly supported form vectors; Hardy's inequality and the bounded resolvent factors then pass to the closed weighted expression. Equivalently, the right side is the standard form resolvent factorization for $AB_RA$. The Neumann inverse is bounded by $(1-c_9b_R)^{-1}$. This proves the first part of (CS4), and (CS9) proves the second.

For $t>0$, bounded-potential Duhamel and two unit vectors $f,g$ give

$$
\begin{aligned}
|\langle g,(e^{-itH_R}-e^{-itH_0})f\rangle|
&\le b_R\int_0^t
\|Ae^{-i(s-t)H_R}g\|\,
\|Ae^{-isH_0}f\|\,ds\\
&\le4b_R\sqrt{c_Rc_9}\|g\|\|f\|.
\end{aligned}
\tag{CS11}
$$

The two smoothing estimates include the needed translated time intervals. Negative time is identical. Taking the supremum over $f,g$ proves (CS5). No scalar phase, spectral averaging or adiabatic gap enters this argument.

If $H_Ru=eu$ with $u\ne0$, the integrand in (CS4) is the constant $\|Au\|^2>0$ for almost every time. This contradicts its finite integral. Thus $H_R$ has no eigenvector, at thresholds or elsewhere. This conclusion needs no dilation domain assumption.

## Propagated derivative norm

Set $u(t)=e^{-itH_R}f$. For smooth $f$, commuting a center derivative through the exact evolution gives

$$
(i\partial_t-H_R)p_C^\beta u
=[p_C^\beta,V_R]u
=\sum_{0<\gamma\le\beta}c_{\beta\gamma}
(\partial_C^\gamma V_R)p_C^{\beta-\gamma}u.
\tag{CS12}
$$

Signs and powers of $i$ in the fixed constants $c_{\beta\gamma}$ are irrelevant to the norm estimate. The constant internal matrix commutes with every center derivative. From (CS2),

$$
b_{R,j}:=\max_{|\gamma|=j}\|r^2\partial_C^\gamma V_R\|
\le C_{W,j}R^{-3-j},\qquad j\ge1.
\tag{CS13}
$$

Each forcing term in (CS12) is exactly $A(r^2\partial_C^\gamma V_R)A p_C^{\beta-\gamma}u$. Applying both parts of (CS9), first on finite intervals and then on each entire half-line, yields

$$
\|Ap_C^\beta u\|_{L^2_tL^2}
\le2\sqrt{c_R}\|p_C^\beta f\|
+2c_R\sum_{0<\gamma\le\beta}|c_{\beta\gamma}|b_{R,|\gamma|}
\|Ap_C^{\beta-\gamma}u\|_{L^2_tL^2}.
\tag{CS14}
$$

Induction on $|\beta|$ proves (CS6). Smooth bounded coefficients preserve the finite Sobolev domain on finite intervals; density then proves the bound for every $f\in H^N_C$. All constants in the induction are uniform for large $R$. There is no assumption of a globally conserved ordinary momentum derivative.

## Occupation and source budget

For any fixed annular cutoff $\chi_R$ supported in $cR<r<CR$ and bounded by one, (CS4) gives

$$
\int_{\mathbb R}\|\chi_Re^{-itH_R}f\|^2\,dt
\le C_WR^2\|f\|^2.
\tag{CS15}
$$

If its occupation is at least $\eta\|f\|^2$ on a measurable time set, that set has measure at most $C_WR^2/\eta$. In particular, its mean occupation over an interval of length $R^5$ is $O_W(R^{-3})$. The stronger potential-work estimate is

$$
\int_{\mathbb R}\langle e^{-itH_R}f,|V_R|e^{-itH_R}f\rangle\,dt
\le4c_Rb_R\|f\|^2=O_W(R^{-3})\|f\|^2.
\tag{CS16}
$$

The absolute value is the matrix absolute value, so this includes indefinite $M_W$.

Suppose an actual annular source operator $\mathcal E_R$ into any target Hilbert space has the local finite-jet estimate

$$
\|\mathcal E_Rv\|\le\varepsilon_R
\sum_{|\beta|\le N}\|\widetilde\chi_Rp_C^\beta v\|,
\tag{CS17}
$$

where the padded cutoff is supported in a fixed larger annulus. Then (CS6) proves the unconditional reference-source estimate

$$
\|\mathcal E_Re^{-itH_R}f\|_{L^2_t}
\le C_{W,N}\varepsilon_RR\|f\|_{H^N_C}.
\tag{CS18}
$$

For any self-adjoint target Hamiltonian $H_{\rm tar}$ and finite interval $[0,T]$, this implies

$$
\left\|\int_0^T e^{-i(T-s)H_{\rm tar}}
\mathcal E_Re^{-isH_R}f\,ds\right\|
\le C_{W,N}\varepsilon_RR\sqrt T\|f\|_{H^N_C}.
\tag{CS19}
$$

This is a bound for the displayed defect alone. It follows by Cauchy–Schwarz and unitarity; target smoothing is unnecessary for this finite-time statement. An error $\varepsilon_R=R^{-5-\epsilon}$ contributes at most $O(R^{-3/2-\epsilon})$ at $T=R^5$.

An actual embedding supported in that annulus also has its own source $[T_C,\chi_R]$, whose leading term is $-\nabla\chi_R\cdot\nabla_C$. That term is of size $R^{-1}p_C$, not $R^{-5-\epsilon}$. Formula (CS19) does not make it small. One must retain this current, select an outgoing class that avoids the inner collar, or construct and control a global join. A bound on (CS17) cannot be substituted for that missing argument.

## Application and scope

For the full moving-force model of [batch 104](binary-positive-window-propagation.md), combine its established comparison with (CS5). On a fixed complete positive point window,

$$
\|(e^{-it\mathbb H_R}-e^{-it(T_C+H_2)})P_Wf\|
\le C_W\left(R^{-3}+R^{-9/2}+|t|R^{-11/2}\right)
(\|f\|+\|p_Cf\|).
\tag{CS20}
$$

Thus its already proved $O(R^5)$ interval is also a comparison with the free quantum-center channel, with error $O_W(R^{-1/2})$. The all-time statement (CS5) applies only to the finite reference. The full unbounded multiplier $\mathcal M$ does not satisfy (CS3), and the full model's repeated-transition error still has the time factor shown in (CS20).

The finite ground reference obeys the same all-time theorem. This does not invalidate the [prescribed-trajectory ground phase](binary-moving-ground-evolution.md), whose center is externally specified and has different hypotheses. It prevents treating that scalar trajectory as an arbitrary freely evolving localized quantum center over the frozen phase time.

The new parent input is (CS6)–(CS19): the actual finite reference supplies all required fixed center Sobolev smoothing norms. The remaining parent obligation is the complete physical reconstruction and its inner/overlap current, including all child output. No higher-rank eigenvalue exclusion or existence follows from this finite-reference result.
