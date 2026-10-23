# Survivor one-loop radial symbol

Date: 2026-10-23. Batch: 087. Status: an exact finite-color evaluation of the leading on-shell one-loop interaction on the two-Pauli child, including relative radial velocity and sharp intrinsic energy bounds. This is a coefficient in a prescribed bosonic-background effective action. It is not an all-order physical low-band Hamiltonian or a long-time comparison theorem. The unit [ENTRY](../ENTRY.md) was read fully.

The new input is the primary one-loop interaction formula, rather than another expansion of the previously computed Floquet frequencies. The new [symbolic source](survivor-one-loop-radial-symbol.py) and [record](survivor-one-loop-radial-symbol.json) evaluate its complete relative-velocity polynomial and exact positive decompositions. The [accepted Floquet coefficient](anisotropic-survivor-fast-floquet-series.md) is not rerun.

## Primary input and convention

Taylor and Van Raamsdonk give the leading bosonic on-shell term, with symmetrized color trace, in equation (21) of [hep-th/9812239](https://arxiv.org/pdf/hep-th/9812239). Their on-shell cancellation includes terms below inverse separation seven. The complete result also has background-fermion terms at that same leading order. We use only its bosonic part. Minkowski field-strength conventions and the equivalent leading potential appear in equations (4)–(6) of [hep-th/9712159](https://arxiv.org/pdf/hep-th/9712159):

$$
\mathcal V_1=-\frac{15}{16m^7}\mathcal I,\qquad
\mathcal I=\operatorname{STr}\left(
F^\mu{}_\nu F^\nu{}_\lambda F^\lambda{}_\sigma F^\sigma{}_\mu
-\frac14F_{\mu\nu}F^{\mu\nu}F_{\lambda\sigma}F^{\lambda\sigma}
\right).
\tag{1}
$$

The signature is $(-,+,\ldots,+)$, $F_{0i}=\dot K_i$ and $F_{ij}=i[K_i,K_j]$. Thus a scalar relative velocity has $\mathcal I=s^4$ per color pair, fixing the sign and normalization in (1). The first-loop Lagrangian contribution is $-\mathcal V_1$.

Use the exact block-diagonal reference of the [anisotropic family](anisotropic-valley-action.md), with its interblock coordinate $u=0$:

$$
B_3=v\sigma_3,\qquad B_4=d\sigma_1,\qquad
m=\sqrt3\,e>0,\qquad
a=\dot v,\quad b=\dot d,\quad s=\dot m.
\tag{2}
$$

The $2\times2$ block and rank-one spectator have center separation $m$. Their center-of-mass-free radial kinetic energy is $s^2/3$. The unperturbed child energy is

$$
H_{\mathrm c}=a^2+b^2+4v^2d^2.
\tag{3}
$$

The unperturbed child equations are $\ddot v=-4d^2v$, $\ddot d=-4v^2d$, and the center has constant $s$. These supply the on-shell background for the first-loop coefficient. Equation (2) does not impose $v=d$ or periodicity.

Relabeling the three occupied spatial directions as $1,2,3$, the only independent field strengths are

$$
F_{01}=a\sigma_3,\qquad F_{02}=b\sigma_1,\qquad
F_{03}=sI_2,\qquad F_{12}=-2vd\sigma_2.
\tag{4}
$$

The sign of the scalar velocity column does not affect the result below.

## Complete finite-color contraction

The symmetrized Pauli traces needed here are

$$
\operatorname{STr}(\sigma_i\sigma_j)=2\delta_{ij},\qquad
\operatorname{STr}(\sigma_i\sigma_j\sigma_k\sigma_l)
=\frac23(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}
+\delta_{il}\delta_{jk}).
\tag{5}
$$

Odd traces vanish. Identity factors commute and are retained. One may therefore perform the Lorentz contractions with commuting color symbols and apply (5) afterward. This preserves the symmetrized ordering in (1); it is not replacement by an unsymmetrized matrix product.

Set $q=v^2d^2$. Direct contraction of (4) gives

$$
\boxed{\mathcal I=\mathcal I_{\mathrm c}+4H_{\mathrm c}s^2+2s^4,}
\tag{6}
$$
$$
\boxed{\mathcal I_{\mathrm c}
=2(a^4+b^4)+\frac43a^2b^2
-\frac{16}{3}q(a^2+b^2)+32q^2.}
\tag{7}
$$

In particular, the relative-velocity terms are determined by the conserved child energy, without a large-rank membrane limit. The intrinsic coefficient has the exact decomposition

$$
\mathcal I_{\mathrm c}
=\frac43(a^2+b^2-2q)^2
+\frac23(a^2-b^2)^2+\frac{80}{3}q^2.
\tag{8}
$$

It is strictly positive whenever $H_{\mathrm c}>0$. More quantitatively,

$$
\begin{aligned}
\mathcal I_{\mathrm c}-\frac{10}{21}H_{\mathrm c}^2
&=\frac67\left(a^2+b^2-\frac{16}{3}q\right)^2
+\frac23(a^2-b^2)^2,\\
2H_{\mathrm c}^2-\mathcal I_{\mathrm c}
&=\frac83a^2b^2+\frac{64}{3}q(a^2+b^2).
\end{aligned}
\tag{9}
$$

Therefore

$$
\boxed{\frac{10}{21}H_{\mathrm c}^2
\le\mathcal I_{\mathrm c}\le2H_{\mathrm c}^2.}
\tag{10}
$$

Both constants are attained by admissible instantaneous data: the lower one by $a^2=b^2=8q/3$, and the upper one by $a=b=0$, $q>0$. These are exact pointwise classical-symbol bounds. They do not require averaging or a conserved transverse oscillator action. They are not operator inequalities on the full neutral Clifford module.

The archived script contracts the Minkowski tensor directly, proves (6)–(9) as polynomial identities, and retains the free-block limit $\mathcal I=2s^4$. It evaluates no earlier Floquet coefficient.

## Periodic child and fixed-action symbol

For the accepted periodic reference $v=d=w$, $a=b=\dot w$, let $A>0$ be the turning amplitude:

$$
\ddot w=-4w^3,\qquad
\dot w^2+2w^4=2A^4,\qquad H_{\mathrm c}=4A^4.
\tag{11}
$$

The known quartic-orbit averages $\langle w^4\rangle=A^4/3$ and $\langle w^8\rangle=5A^8/21$ reduce (7) to

$$
\langle\mathcal I_{\mathrm c}\rangle
=\frac{160}{9}A^8=\frac{10}{9}H_{\mathrm c}^2.
\tag{12}
$$

Consequently the averaged leading interaction is

$$
\boxed{
\langle\mathcal V_1\rangle
=-\frac1{m^7}\left(
\frac{25}{24}H_{\mathrm c}^2
+\frac{15}{4}H_{\mathrm c}s^2+\frac{15}{8}s^4
\right).
}
\tag{13}
$$

At zero relative velocity, (13) identifies the accepted $-50A^8/(3m^7)$ Floquet coefficient with the actual finite-color on-shell interaction tensor. The new information is its complete velocity incidence and the pointwise energy bounds for arbitrary two-Pauli child data.

At first order in a formal loop parameter, Legendre transformation gives $H_1=-L_1$ evaluated at the unperturbed velocity. The change of velocity cancels between $p\dot q$ and the unperturbed Lagrangian. Averaging this Hamiltonian at fixed unperturbed child action then gives (13), with $s=3p_m/2$ and $H_{\mathrm c}=h(I_{\mathrm c})$. No equality between fixed velocity and fixed momentum is assumed beyond this first-order rule.

This distinction matters even in the scalar truncation. If only the static term of (13) were retained at zero radial energy, then

$$
\frac{s^2}{3}-\frac{25H_{\mathrm c}^2}{24m^7}=0,
\qquad
s=\frac{5H_{\mathrm c}}{2\sqrt2}m^{-7/2},
\qquad m(t)\asymp t^{2/9}.
\tag{14}
$$

Equation (14) is a diagnostic of this specified truncated symbol. It is neither a constructed BFSS quantum trajectory nor a modification of the established classical survivor. It shows why adding the first-loop phase to a prescribed exponentially slow center cannot be justified without controlling its dynamical backreaction.

## Limit of nonrenormalization

Paban, Sethi and Stern's [hep-th/9805018](https://arxiv.org/pdf/hep-th/9805018), sections 2–4, constrain an abelian effective theory with nine bosons and sixteen fermions and prove the familiar four-velocity nonrenormalization result. The noncommuting child in (2) retains additional interacting variables and a complete neutral Clifford fiber. It does not meet that field-content hypothesis. This theorem therefore does not, as stated, promote (13) to an exact interacting operator.

Several obligations remain distinct. The background calculation sets the classical neutral fermions to zero; this is not a projection of the quantum Clifford module to a zero-fermion vector. The primary action has neutral-fermion terms at the same inverse-separation order. Higher loops, off-shell field changes, and slow differential operators must be compared with the [physical band reconstruction](survivor-physical-first-graph.md), which currently has a much larger source error. A finite-order large-separation expansion supplies no exponential-window remainder bound.

Nor is the actual survivor exactly the block-diagonal reference: its nonzero interblock component and changing center must be retained in any uniform comparison. The scalar positivity in (10) gives a useful leading-symbol constraint and a precise interaction target, but no radial force theorem for the full state and no spectral conclusion. The original higher-rank positive-point-spectrum assertion remains open.
