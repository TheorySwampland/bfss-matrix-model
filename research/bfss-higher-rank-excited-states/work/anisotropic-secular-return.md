# Secular radial loss and finite pulse excursion

Date: 2026-10-20. Batch: 062. Status: uniform corrected-action and radial-work estimates; a complete later-gap area bound; and finite radial return for the previously constructed growing–decaying pulse family. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

The [four-gap continuation](anisotropic-pulse-following-block.md) left open what happens after a very long stable corridor. The new result resolves that question for the constructed pulse family: its remaining positive action eventually produces secular radial loss and a finite turn. Small total gap area permits a long excursion, but does not remove the radial work done by that action.

Fix the first growing–decaying pulse across gaps $1,2$, with incoming speed $v$, loss $0<\Delta\le v/2$, and outgoing speed $v-\Delta$. For a sufficiently thin fixed choice of matching strips and sufficiently small $v$, **every nonzero selected pulse in this family has a finite-time radial turn**. Its maximum separation satisfies

$$
\boxed{
 c\frac v\Delta e^{c/v}
 \le e_{\mathrm{turn}}\le
 C\frac v\Delta e^{C/v}.
}
$$

Constants depend on the fixed energy and pulse family, but not on its selected phases or on $\Delta$. In particular, a half-speed pulse has an exponentially long but finite excursion. Infinite logarithmic escape cannot occur by continuing this selected outward passage. The result does not classify every possible outward initial state or the trajectory's later excursions after the turn.

## Corrected action across all high gaps

Use the symmetric exact system

$$
u''=-(3e^2+2w^2+u^2)u,\qquad
w''=-4w^3-2u^2w,\qquad s=e',\quad s'=-6eu^2,
$$

with fixed energy $H$. Put

$$
\lambda=\sqrt3e,\qquad b=2w^2,\qquad q=\lambda^2+b,
$$

$$
A=u'^2+qu^2+\tfrac12u^4,\qquad Q=A+\tfrac12s^2.
$$

Here $w$ always denotes the child coordinate; radial speeds below are denoted by $v$ or $\sigma$. The child coordinate and its velocity are bounded by the energy in this invariant subfamily.

Start an outward interval at $e=R\gg1$, with $s=v>0$. Let $f_N(y,\lambda)$ be the finite optimized frozen-child multiplier from the [terminal normal form](anisotropic-terminal-child-dynamics.md), with $N$ proportional to $R$ and held fixed throughout the interval. Its accepted bounds are

$$
f_N=1-\frac b{2\lambda^2}+O_{C_y^3}(\lambda^{-4}),
$$

$$
\mathcal R_N=2qD_0f_N+(D_0b)f_N+\tfrac12D_0^3f_N,
\qquad |\mathcal R_N|\le C_H e^{-cR}.
$$

The corresponding bounds on three radial derivatives are uniform in $N$ and every future height $e\ge R$. Define

$$
a_N=f_N/\lambda,
\qquad
\mathcal I_R=a_NA-a_N'uu'+\tfrac12a_N''u^2.
$$

This normalization gives

$$
\boxed{\mathcal I_R=\frac{A}{\sqrt3e}
\bigl[1+O_H(e^{-2})\bigr]>0}
$$

for nonzero transverse states. It differs by a harmless normalization and lower-order correction from the usual stable Floquet action. Its definition and positivity do not require a stable frozen parameter: they hold inside every high gap as well.

### Defect estimate

For any scalar multiplier $a(t)$, direct differentiation gives

$$
\frac d{dt}\left(aA-a'uu'+\tfrac12a''u^2\right)
=\left(2qa'+q'a+\tfrac12a'''\right)u^2
+\tfrac32a'u^4.
$$

For $a=a_N$, division by $\lambda$ cancels the leading radial defect:

$$
a_N=\lambda^{-1}-\frac b{2\lambda^3}+O_{C_y^3}(\lambda^{-5}),
\qquad
2q\partial_\lambda a_N+2\lambda a_N=O_H(\lambda^{-4}).
$$

The frozen defect becomes $\mathcal R_N/\lambda$. The remaining radial terms in the third derivative, writing $p=\lambda'$, are

$$
3pD_0^2a_\lambda+3p'D_0a_\lambda
+3p^2D_0a_{\lambda\lambda}+p''a_\lambda
+3pp'a_{\lambda\lambda}+p^3a_{\lambda\lambda\lambda}.
$$

The exact equations give $p'=O_H(eu^2)$ and $p''=O_H(A)$. These terms are bounded by $C_H(s/e^4+A/e^2)$. The terms from the actual child feedback $u^2D_1$ and the quartic derivative fit the same bound after multiplication by $u^2$. Consequently,

$$
|\mathcal I_R'|
\le C_H\left[\frac{e^{-cR}}e+\frac{s}{e^4}
+\frac A{e^2}\right]u^2.
$$

Since $A\asymp e\mathcal I_R$ and $u^2\le C_H\mathcal I_R/e$, this has two useful forms:

$$
\boxed{
|\mathcal I_R'|\le
C_H\left(\frac{s}{e^5}+\frac{u^2}{e}\right)\mathcal I_R
+C_H e^{-cR}\frac{u^2}{e},
}
$$

$$
\boxed{
| (\log\mathcal I_R)' |\le
C_H\left(\frac{s}{e^5}+\frac{u^2}{e}
+\frac{e^{-cR}}{e^2}\right).
}
$$

These are estimates along the actual coupled solution. Their constants do not depend on the number of subsequently crossed gaps.

### Additive and relative transfer

On any outward interval, without a positive lower bound on its speed,

$$
\int\frac{s}{e^5}dt\le\frac1{4R^4},\qquad
\int\frac{u^2}{e}dt
=\frac16\int\frac{-ds}{e^2}\le\frac v{6R^2}.
$$

Thus, with $\delta_R=C_H(R^{-4}+v/R^2)$ and $I_0=\mathcal I_R(0)$,

$$
\boxed{I_-\le\mathcal I_R(t)\le I_+,}
$$

$$
I_-=e^{-\delta_R}I_0-C_H\frac{ve^{-cR}}{R^2},
\qquad
I_+=e^{\delta_R}I_0+C_H\frac{ve^{-cR}}{R^2}.
$$

On an interval where $s\ge v/2$, there is also a relative estimate uniform in its final height:

$$
\boxed{
\left|\log\frac{\mathcal I_R(t)}{I_0}\right|
\le C_H\left(R^{-4}+\frac v{R^2}
+\frac{e^{-cR}}{vR}\right).
}
$$

The last term follows from $\int dt/e^2\le2/(vR)$. This is the estimate needed to follow an exponentially small action through an arbitrarily long interval while the radial speed remains comparable to its initial value.

## Exact secular radial work

Set

$$
W=uu',\qquad r=\frac{3eW}{q},\qquad p=s-r.
$$

Direct differentiation gives

$$
p'=-\frac{3eA}{q}+\frac{9e}{2q}u^4
-\left(\frac{3e}{q}\right)'W
=-\sqrt3\mathcal I_R\,[1+O_H(R^{-2})],
$$

$$
|r|\le C_H\mathcal I_R/e.
$$

Thus the corrected speed decreases at the actual transverse-action scale. This identity includes the child and radial feedback and does not average over a prescribed external motion.

Using $B=s^2-2sr$, one has $B'=2sp'-2s'r$. Integration gives

$$
\boxed{
\left|v^2-s(e)^2-2\sqrt3\int_R^e\mathcal I_R(z)\,dz\right|
\le\frac{C_H}{R^2}\int_R^e\mathcal I_R(z)\,dz
+C_H\frac{I_+v}{R}.
}
$$

The last term includes both endpoint oscillations and $\int s'r\,dt$. This makes the secular length scale $v^2/I_0$ explicit.

Two consequences apply to arbitrary outward states in this subfamily:

* Every actual monotone crossing from $R$ to $2R$ satisfies
  $$
  I_0\le C_H\left(\frac{v^2}{R}
  +\frac{ve^{-cR}}{R^2}\right).
  $$
* If $I_0\ge C_*ve^{-cR}/R^2$ for a sufficiently large fixed $C_*$, then the outward leg ends at a finite-time turn, with
  $$
  T_{\mathrm{turn}}\le C_H(v/I_0+1/R),\qquad
  e_{\mathrm{turn}}-R\le C_H(v^2/I_0+v/R).
  $$

For the second assertion the additive estimate gives $\mathcal I_R\asymp I_0$. Then $p'\le-c_HI_0$, whereas $s>0$ would imply $p\ge-C_HI_0/R$. For the first assertion, either $I_0$ is already below the additive error scale, or the work identity controls the full slab integral from below by a constant times $RI_0$.

These statements hold across arbitrarily many gaps. Finite-height asymptotic gap approaches, if present, must lie below the stated action threshold.

## Bound on the entire later gap area

The Fourier–Schur analysis in Batch 061 extends uniformly to the full high-index tail. Retain its centered period-$\pi$ Hill operator and coefficients

$$
v_m=-\frac{4|m|q^{|m|}}{1-q^{2|m|}},\qquad q=e^{-\pi}.
$$

Define

$$
M_2=\sum_{m\ne0}|v_m|e^{2|m|}
=8\sum_{m\ge1}\frac{m\rho^m}{1-q^{2m}},\qquad
\rho=e^{2-\pi}.
$$

Elementary rational bounds give $q<1/23$, $\rho<13/40$, and

$$
M_2\le\frac{8\rho}{(1-\rho)^2(1-q^2)}<6.
$$

For example, $\pi>157/50$ and the degree-four exponential sum at $57/50$ show $\rho<13/40$.

For $n\ge5$, the complementary free spectral distance is

$$
d_n=4(n-1)-2/5\ge78/5>2M_2.
$$

On the Fourier lattice $j=(k+n)/2$, use the weighted norm with weight $e^{2j}$. Convolution by the potential has norm at most $M_2$ in this space; the free diagonal and complementary projection commute with the weight. The complementary resolvent Neumann series therefore has norm at most $(d_n-M_2)^{-1}$. Its matrix entries agree with the usual resolvent series, so no unbounded-conjugation assertion is needed.

The Schur offdiagonal between $j=0$ and $j=n$ satisfies

$$
|\beta_n(\lambda)|
\le e^{-2n}\left[M_2+\frac{M_2^2}{d_n-M_2}\right]
<12e^{-2n}.
$$

The same real-even symmetry and monotone diagonal equation used in Batch 061 imply

$$
\boxed{g_n<24e^{-2n}\qquad(n\ge5).}
$$

The previous physical-area estimate $\mathcal S_n<(1/20)a_H^2g_n^2$ holds unchanged for every $n\ge3$: its discriminant curvature and denominator bounds only improve beyond the third spectral window. Hence

$$
\sum_{n\ge5}\mathcal S_n
<\frac{a_H^2}{20}\frac{576e^{-20}}{1-e^{-4}}
<\frac{a_H^2}{15000000}.
$$

The last comparison is wholly rational using $e^4>54$. Together with the previously certified bounds for gaps $2,3,4$, this gives

$$
\boxed{
B:=\mathcal S_2,\qquad
T_\infty:=\sum_{n\ge3}\mathcal S_n<B/5,
\qquad B-T_\infty>9\times10^{-7}a_H^2.
}
$$

The displayed rational comparisons were evaluated with exact fractions. This is a new infinite-tail estimate, not an extrapolation from the first few numerical gaps. It bounds area; it does not claim uniformly conditioned Floquet frames at all band edges.

## Return of the constructed pulse family

Fix a sufficiently thin first-pulse family from Batch 059, using an exponent margin smaller than $B-T_\infty$. Let

$$
s_{\mathrm{in}}=v,\qquad
0<\Delta\le v/2,\qquad s_{\mathrm{out}}=v-\Delta.
$$

Every finite block beyond the second gap has total area below $B$. The finite-block theorem therefore carries every pulse output to any one fixed large stable section $R$. At that section, put $\sigma=s(R)$. Then $\sigma\asymp v$ and, after changing fixed constants,

$$
 c_Rv\Delta e^{-C_0/\sigma}
 \le\mathcal I_R(R)\le
 C_Rv\Delta e^{-c_0/\sigma},\qquad c_0>0.
$$

Only this one finite-block transfer is used. Its constants may depend on $R$; no limit of individual high-gap Floquet matrices is taken.

Choose $R$ once, large enough that the relative-action error coefficient

$$
\beta_R:=C_H e^{-cR}/R
$$

is much smaller than $c_0$. On every subsequent interval with $s\ge\sigma/2$, the uniform relative estimate then gives positive constants $c_1,C_1$ such that

$$
\boxed{
 I_{\min}:=c_Rv\Delta e^{-C_1/\sigma}
 \le\mathcal I_R(t)\le
 C_Rv\Delta e^{-c_1/\sigma}=:I_{\max}.
}
$$

These bounds hold at arbitrary heights, uniformly in the pulse root and $\Delta>0$.

### First substantial loss is exponentially far away

Let $e_{1/2}$ be the first section where $s=\sigma/2$. This section exists at finite time: otherwise $p'\le-c_HI_{\min}<0$ forever, while $s\ge\sigma/2$ and $|p-s|\le C_HI_{\max}/R$ keep $p$ positive for small $v$.

The pointwise inequality $-s'\le C_H\mathcal I_R$ and the corrected-speed drift give

$$
\boxed{
 c\frac{\sigma^2}{I_{\max}}
 \le e_{1/2}-R\le
 C\frac{\sigma^2}{I_{\min}}.
}
$$

For the lower bound, the half-speed interval lasts at least $c\sigma/I_{\max}$ and has speed at least $\sigma/2$. For the upper bound, $p'\le-cI_{\min}$ bounds its duration by $C\sigma/I_{\min}$.

In particular, before this loss the trajectory reaches

$$
E_\sigma=R+L\log(1/\sigma)
$$

for any fixed $L>0$, with $s(E_\sigma)=\sigma[1+o(1)]$. Fixed units at energy $H$ are understood in the logarithm. The coasting error is bounded by a constant times $(E_\sigma-R)e^{-c_1/\sigma}$.

### Radial-plus-transverse energy freezes before the loss

At the logarithmic section, build the optimized multiplier for $Q=A+s^2/2$ with starting radius $E_\sigma$. Its exact identity from Batch 055, now bounded on a finite outward interval, gives

$$
|Q(t)-Q_0|\le
C_H\left[
\frac{Q_0+\sigma^2}{E_\sigma^2}
+\frac{\sigma e^{-cE_\sigma}}{E_\sigma}
\right],
$$

where $Q_0=Q(E_\sigma)$. To see the duration-independent bound, use

$$
|L_Q'|\le C_H\left(\frac{s}{e}+e^{-cE_\sigma}
+\frac A{e^2}\right)u^2,
$$

$$
\int\frac{s}{e}u^2dt\le\frac{\sigma^2}{12E_\sigma^2},
\qquad
\int u^2dt\le\frac\sigma{6E_\sigma},
\qquad
\int\frac{u^2}{e^2}dt\le\frac\sigma{6E_\sigma^3}.
$$

The last integral absorbs the $A$ term by an integrating factor, and $L_Q=Q+O_H(A/e^2)$ accounts for the endpoint correction.

Choose $L>2/c$. Since $A(E_\sigma)\le C_HE_\sigma I_{\max}$ and $\Delta\le v/2$, it is negligible relative to $\sigma^2$. Therefore

$$
\boxed{Q(t)=\tfrac12\sigma^2[1+o(1)]}
$$

throughout the entire remaining outward leg. This conclusion is uniform in its duration, final height, pulse phase, and $\Delta$.

### Finite turn after the loss

After $e_{1/2}$ one has $s\le\sigma/2$, and the preceding $Q$ bound gives

$$
A=Q-\tfrac12s^2\ge c\sigma^2,\qquad Q\le C\sigma^2.
$$

Thus

$$
p'\le-c\frac{\sigma^2}{e},\qquad
|p-s|\le C\frac{\sigma^2}{e^2}.
$$

As long as the motion remains outward, $dt\ge2\,de/\sigma$. If it reached a later radius $E$, integration would give

$$
p(E)\le p(e_{1/2})-c\sigma\log(E/e_{1/2}).
$$

But $s>0$ requires $p(E)\ge-C\sigma^2/E^2$. The two inequalities prohibit reaching more than a fixed multiple of $e_{1/2}$. Staying outward forever below that bound is also impossible, because then $p'$ is bounded above by a strictly negative constant. Hence a finite-time turn occurs, with

$$
e_{1/2}\le e_{\mathrm{turn}}\le C e_{1/2}.
$$

Combining the two action bounds and $\sigma\asymp v$ proves

$$
\boxed{
 c\frac v\Delta e^{c/v}
 \le e_{\mathrm{turn}}\le
 C\frac v\Delta e^{C/v}.
}
$$

For $\Delta=v/2$ the prefactor is fixed. For $\Delta\downarrow0$ the return distance may diverge. The excluded endpoint $\Delta=0$ has $u\equiv0$ and is the exact freely escaping channel, so the result is consistent with that singular limit.

## Consequence for the escape problem

The constructed low-action pulse family does not concatenate into infinite logarithmic escape along its current outward leg. Its later gap area is insufficient to remove the carried action before the trajectory reaches a region where the radial-plus-transverse energy is effectively conserved. The action then consumes the radial kinetic energy over a very long but finite distance.

More generally, the slab inequality and finite-turn threshold give joint radius, speed, and action constraints on any candidate nonturning end. Below that threshold, the relative-action estimate still rules out sufficiently small-action coasting states by the mechanism above. Neither assertion proves that every possible outward state lies in one of these turning regimes.

The remaining alternatives include trajectories that never enter the selected pulse family or a comparable small-action coasting region, and phase-dependent attenuation patterns outside the proved estimates. Subsequent excursions after the proved turn are not classified. No compatible infinite logarithmic escape trajectory has been constructed, and no universal exclusion for the full symmetric system has been proved. The higher-rank quantum BFSS spectral question remains unresolved.
