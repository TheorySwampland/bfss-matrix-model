# Quartic growing probe seminorm

Date: 2026-10-16. Batch: 047. Status: the exact forced outgoing tails and their differential images have uniform transverse amplitude bounds of every finite order. Their expanding compact probes satisfy explicit weighted Sobolev and pointwise Schwartz bounds, including the $\sqrt L$ annular commutator norm. These estimates quantify the profile factors in the periodic corrector and weighted Taylor remainder and permit arbitrary fixed powers of normal momentum-cutoff decay. The physical Fourier-integral and symbol remainder bounds remain a separate input when using the stated power-law transfer rates. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the [complete maximal-domain construction](quartic-escape-maximal-domain.md), its [physical boundary detector](quartic-physical-boundary-detector.md), and the [weighted quartic operator and periodic correction](weighted-quartic-core-operator.md#finite-profile-transfer). All 45 normal coordinates, the full Clifford matrix, the fixed ordinary type, canonical-conjugation sign, and half-return character are retained. No deficiency-space projection or scalar-ray restriction enters the estimates.

## Uniform amplitude

Use the established cone coordinates $r,\omega$, the 25 narrow coordinates $x=r^{-1/2}w$, and the seven unscaled coordinates $c$. Put $\tau=\log r$. The outgoing tail is

$$
u=\mathcal T\bigl[e^{i\varphi(r)}r^{-1}V(\tau,w,c,\omega)\bigr],
\qquad
\varphi(r)=\frac{2r^3}{3\sqrt{21}},
\tag{1}
$$

where the lower-radius and invariant tube cutoffs are included in $V$. The exact map $\mathcal T$ has physical amplitude $r^{1/4}j^{-1/2}$ before the displayed $r^{-1}$, so the physical pointwise amplitude in (1) is $r^{-3/4}j^{-1/2}$. The transformed norm has slice measure $r^{-2}dr$.

The forced quadratic transport provides uniform bounds for every fixed collection of $w$ moments and derivatives, $c$ derivatives, logarithmic-radial derivatives, and invariant-frame angular derivatives. The $c$ support lies in one fixed compact set. The same statement holds after the tube cutoff: its transition has $|w|\asymp r^{3/2}$, and arbitrarily high uniform moments absorb every fixed power of $r$ introduced by differentiation of that cutoff.

The differential image has the stronger representation

$$
\boxed{
Ku=\mathcal T\bigl[e^{i\varphi(r)}r^{-1}
V_K(\tau,w,c,\omega)\bigr],
}
\tag{2}
$$

where $V_K$ has the same uniform bounds in every finite seminorm and the same compact $c$ support. This strengthens the previously used $L^2$ bound on $Ku$.

To verify (2), use the exact eikonal, quadratic, Clifford, dilation, and forced-linear cancellations from the maximal-domain construction. The remaining scalar terms are finite sums of nonpositive half-integer powers of $r$ times polynomials in $(w,c)$ and derivatives of $V$. The leading examples are the order-one $c$ kinetic and quartic terms and the $rx^2c$ term. The previously dangerous $r^{1/2}c^2w_b$ term has been canceled by the exact forcing. Remaining linear Clifford terms are $O(r^{-1/2})$ in these seminorms.

The geometric terms are $r^{-2}$ times differential operators with coefficients smooth in $r^{-3/2}w_b$ and uniformly bounded derivatives on the tube. Their horizontal normal-rotation fields preserve the same seminorm class. Applying $\partial_\tau$ differentiates powers of $r$ and the bounded argument $r^{-3/2}w_b$ and introduces no positive radial power. Arbitrarily many fixed $c$, angular, and $w$ derivatives have the same property. Tube-cutoff errors are $O(r^{-N})$ in any prescribed finite seminorm, with $N$ arbitrary; lower-cutoff errors have compact radial support. These observations prove (2) without applying $K$ to an uncontrolled remainder.

For bookkeeping, a profile of amplitude order $\sigma$ means a function of the form (1) with an additional factor $r^\sigma$ and with a uniformly controlled amplitude of the stated kind. Its slice $L^2$ norm is $O(r^{\sigma-1})$, and its pointwise size is $O(r^{\sigma-3/4})$ with arbitrary transverse decay. Both $u$ and $Ku$ have amplitude order zero.

## Derivative cost

In adapted cone coordinates the first-order costs are

| Derivative | Radial factor |
| --- | ---: |
| Radial derivative | $r^2$ |
| Massive normal derivative | $r^{1/2}$ |
| Free $c$ derivative | $1$ |
| Unit-length orbit-tangential derivative | $r^{-1}$ |

The radial cost is the exact phase derivative $\varphi'=2r^2/\sqrt{21}$; logarithmic transport and dilation derivatives cost only $r^{-1}$ relative to the amplitude. Massive derivatives become $r^{1/2}D_w$ plus lower half-density terms. Horizontal angular derivatives act by bounded normal-rotation fields and the fixed finite equivariance matrices before the unit-length factor $r^{-1}$.

Repeated ambient Cartesian components cannot be assigned these four costs independently: differentiating their moving frames introduces radial components. For example the tangential Hessian of the radial phase has order $r$. The safe ambient estimate is that each Cartesian derivative raises the amplitude order by at most two. Repeated differentiation of the frame, Jacobian, tube cutoff, and coordinate coefficients preserves this bound. Thus, for any fixed multi-index $\beta$ with $m=|\beta|$ and any nonnegative real $a$,

$$
\|\langle y\rangle^aD_y^\beta p\|_{\text{slice }r}
\le C_{a,\beta}r^{a+2m-1},
\qquad p=u\text{ or }Ku.
\tag{3}
$$

Here slice norm uses the actual normal measure after integrating all transverse and orbit variables. On the tube $\langle y\rangle\le Cr$ for large $r$, because the massive tube cutoff bounds $|x|$ by a fixed multiple of $r$ and $c$ stays compact. Uniform transverse pointwise bounds also give

$$
\sup_{\text{slice }r}\langle y\rangle^a|D_y^\beta p(y)|
\le C_{a,\beta}r^{a+2m-3/4}.
\tag{4}
$$

All fiber norms here are on the complete finite Clifford and source spaces. Their dimensions and fixed representation matrices affect constants, not powers of $r$.

## Expanding compact probe

Fix a real smooth radial cutoff $\zeta$, equal to one below $1$ and zero above $2$, and put $\chi_L=\zeta(r/L)$, $L\ge L_0$. For $z$ in a fixed compact subset of the nonreal plane define

$$
a_L=\chi_Lu,\qquad
b_L(z)=\chi_L(K-\overline z)u,\qquad
j_L=[K,\chi_L]u.
\tag{5}
$$

They are actual compact smooth sections in the inherited domain, supported in $|y|\le C L$. The first two are cutoff profiles of amplitude order zero. The annular source $j_L$ is supported in $L\le r\le2L$ and has amplitude order one there. Indeed, in the exact half-density coordinates,

$$
\mathcal T^{-1}[K,\chi_L]\mathcal T
=-\frac i2\chi_L'
\left(D_r+\frac{A_w}{2r}\right)-\frac14\chi_L'',
\tag{6}
$$

whose leading action is $-ir^2\chi_L'/\sqrt{21}$ times the outgoing profile. Since $r\asymp L$ on the support of $\chi_L'$, this costs $L$. Its derivatives have the same annular bounds. The phase and transport remainder terms in (6) are lower order.

Put $q=a+2m$. Equations (3) and (5), including derivatives of $\chi_L$, give

$$
\boxed{
\|\langle y\rangle^aD_y^\beta p_L\|
\le C_{a,\beta,z}F_q(L),\qquad p_L=a_L\text{ or }b_L(z),
}
\tag{7}
$$

where

$$
F_q(L)=
\begin{cases}
1,&q<1/2,\\
(1+\log L)^{1/2},&q=1/2,\\
L^{q-1/2},&q>1/2.
\end{cases}
$$

For integer $a,m\ge0$, only the bounded case $a=m=0$ and the third case occur. The annular bound is

$$
\boxed{
\|\langle y\rangle^aD_y^\beta j_L\|
\le C_{a,\beta}L^{a+2m+1/2}.
}
\tag{8}
$$

For clarity, (7) follows by integrating $r^{2a+4m-2}dr$ from the fixed lower cutoff to $2L$. For (8), the amplitude has the additional factor $L$ and the integration interval has length $O(L)$. Derivatives falling on $\chi_L$ cost $L^{-1}$ instead of the allowed $L^2$, so they fit the same bounds.

The corresponding pointwise Schwartz seminorms satisfy

$$
\boxed{
\begin{aligned}
\|\langle y\rangle^aD_y^\beta p_L\|_\infty
&\le C\bigl(1+L^{a+2m-3/4}\bigr),
&&p_L=a_L,b_L(z),\\
\|\langle y\rangle^aD_y^\beta j_L\|_\infty
&\le C L^{a+2m+1/4}.
\end{aligned}
}
\tag{9}
$$

These hold for every fixed order, with constants independent of $L$. They use the uniform transverse amplitude bounds directly and do not incur a dimension-dependent Sobolev-embedding loss in the exponent.

The commutator growth is sharp at order zero:

$$
\|j_L\|^2
=\frac{L\|v\|^2}{21}
\int_1^2s^2|\zeta'(s)|^2ds+o(L).
\tag{10}
$$

Thus $j_L$ cannot be treated as a uniformly normalized compact test. In contrast, $a_L$ and $b_L$ have uniformly bounded norms because the full cancellations in (2) have already occurred.

## Polynomial operator

Let $P_d$ be a finite matrix-valued polynomial differential operator whose monomials $y^\gamma D_y^\delta$ satisfy

$$
|\gamma|+2|\delta|\le d.
\tag{11}
$$

Its coefficients may depend smoothly on the compact fast-time circle; bounds for any prescribed finite number of time derivatives are assumed. Products satisfy the additive bound $P_dP_e$ of weighted degree at most $d+e$. Derivatives hitting polynomial coefficients only decrease that bound. The full Clifford coefficients may be noncommuting; the estimate uses their norms and needs no diagonalization.

For nonnegative integer $a,m$, (7)–(8) imply

$$
\begin{aligned}
\|\langle y\rangle^aD_y^\beta P_dp_L\|
&\le C F_{a+2m+d}(L),&&p_L=a_L,b_L,\\
\|\langle y\rangle^aD_y^\beta P_dj_L\|
&\le C L^{a+2m+d+1/2}.
\end{aligned}
\tag{12}
$$

One may use the largest actual monomial degree instead of $d$ when it is smaller. The analogous pointwise bounds replace the exponents $-1/2,+1/2$ by $-3/4,+1/4$, with a bounded interior contribution for the first family.

The actual weighted-degree-four periodic operator and its first corrector have the structure (11) with $d=4$ and differential order at most two. This uses the weight-four expansion, not merely separate statements that coefficient degree is at most four and differential order at most two; those two statements alone would permit weighted degree eight. The matrix-linear term has smaller normal weighted degree and is included without alteration.

Writing $C_4(t)=-D_t^{-1}(K_4(t)-K)$ on the prescribed zero-average and half-return component gives the first corrector $C_4(t)p_L$. The finite-period inverse acts on the coefficient functions and preserves the polynomial weighted degree. Hence every fixed time derivative obeys the same bounds. The useful order-zero powers are

| Operator applied | $a_L$ or $b_L$ | $j_L$ |
| --- | ---: | ---: |
| Identity | $O(1)$ | $O(L^{1/2})$ |
| $P_4$, including $C_4(t)$ | $O(L^{7/2})$ | $O(L^{9/2})$ |
| $P_5$ | $O(L^{9/2})$ | $O(L^{11/2})$ |
| $P_4P_4$ | $O(L^{15/2})$ | $O(L^{17/2})$ |
| $P_5P_4$ | $O(L^{17/2})$ | $O(L^{19/2})$ |

Every additional weight $a$ and derivative order $m$ adds at most $a+2m$ to the displayed exponent. These conservative bounds keep products intact and require no second corrector or commutator cancellation.

## Consequence for a power law

Put $\epsilon=h^{1/3}$. The first corrected coefficient is $p_L+\epsilon C_4p_L$. A physical transfer estimate whose remainder is bounded by the indicated weight-five term and first-corrector products has the profile factors

$$
\begin{aligned}
\operatorname{Err}(a_L),\operatorname{Err}(b_L)
&\le C\left[\epsilon L^{15/2}
+\epsilon^2L^{17/2}\right],\\
\operatorname{Err}(j_L)
&\le C\left[\epsilon L^{17/2}
+\epsilon^2L^{19/2}\right].
\end{aligned}
\tag{13}
$$

The lower weight-five terms are absorbed into the first terms for $L\ge1$. Formula (13) records the seminorm contribution; proving that the actual BFSS symbol and Fourier-integral remainder have this uniform operator bound is a separate step. Fixed-profile transfer alone does not establish that premise.

Once that premise is supplied, every power

$$
L=h^{-\alpha},\qquad 0<\alpha<\frac2{51},
\tag{14}
$$

makes all three errors tend to zero. The simple choice $\alpha=1/30$ gives

$$
\boxed{
\operatorname{Err}(a_L),\operatorname{Err}(b_L)=O(h^{1/12}),
\qquad
\operatorname{Err}(j_L)=O(h^{1/20}),
\qquad
\|j_L\|\asymp h^{-1/60}.
}
\tag{15}
$$

For the same choice, the normal detector truncation error is $O(L^{-1/2})=O(h^{1/60})$. The correction itself has bounds $\epsilon\|C_4p_L\|=O(h^{13/60})$ for $p_L=a_L,b_L$, and $O(h^{11/60})$ for $p_L=j_L$. These are absolute bounds, so the growing commutator norm has been retained.

## Phase cutoff

The normal position and outgoing momentum scales are

$$
Q=\epsilon y=O(\epsilon L),\qquad
P_s=\epsilon^2D_y=O(\epsilon^2L^2).
\tag{16}
$$

For $\alpha=1/30$, they are $O(h^{3/10})$ and $O(h^{3/5})$. A fixed configuration cutoff equal to one on a sufficiently small normal ball therefore equals one on the compact profiles for all small $h$.

There is also an explicit arbitrary-order momentum estimate before the physical Fourier-integral transfer. For a fixed $\delta>0$ and every integer $N\ge1$, the Fourier spectral cutoff and (7)–(8) give

$$
\boxed{
\begin{aligned}
\|\mathbf1_{|\epsilon^2D_y|\ge\delta}p_L\|
&\le C_{N,\delta}(\epsilon^2L^2)^N L^{-1/2},
&&p_L=a_L,b_L,\\
\|\mathbf1_{|\epsilon^2D_y|\ge\delta}j_L\|
&\le C_{N,\delta}(\epsilon^2L^2)^N L^{1/2}.
\end{aligned}
}
\tag{17}
$$

For $P_dp_L$ or $P_dj_L$, add $L^d$ on the right. Thus any fixed polynomial loss in $L$ can be overcome by choosing $N$ sufficiently large whenever $\alpha<1/3$. The same bound applies to a bounded smooth Fourier multiplier supported in this high-momentum region.

Multiplication by the exact real cubic normal gauge $e^{ig_3(t,y)}$ preserves these weighted degree bounds: each derivative of the gauge phase has degree at most two, so conjugation replaces $D_y$ by $D_y+\partial_yg_3$ without increasing weight two. Finite fast-time derivatives of that phase cost degree three per derivative, while derivatives of the corrector's periodic coefficient functions preserve their degree. Fixed Clifford transport and fixed-type angular matrices are bounded. Hence the profile seminorms required for any prescribed finite order of the phase-cutoff argument are explicit; none is assumed uniform merely because the original profile was fixed.

These normal momentum estimates do not on their own establish a uniform Fourier-integral remainder after transfer. They supply the expanding-profile bounds for that argument, including the exact differential image $Ku$ and the growing annular source $j_L$.
