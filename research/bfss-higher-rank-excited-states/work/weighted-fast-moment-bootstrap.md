# Weighted fast moment bootstrap

Date: 2026-10-12. Status: a new weighted extension of the covariant fast-complement estimate, conditional only on the indicated moment of an actual eigenfunction. The deduction has not been independently reviewed. It supplies the fast-complement step of a decay bootstrap; it does not prove the corresponding moment for the retained slow coefficient.

## Result

Write $\rho(X)=(1+|X|^2)^{1/2}$ and let $H_3\zeta=E\zeta$, with $E\ge0$. Fix any finite $a\ge0$ and assume

$$
\rho^a\zeta\in L^2.
\tag{1}
$$

Use a fixed sufficiently small invariant SU(3) $2+1$ tube, the exact intrinsic slice, and the covariant fast projection $P_{\mathrm{cov}}$ of [covariant-fast-moment.md](covariant-fast-moment.md). For real smooth dyadic localizers $a_R$, $R=2^j\ge1$, supported at $|X|\asymp R$ in that tube, let $u_R$ be the unitary flat-slice pullback of $a_R\zeta$. Assume bounded overlap and $|\nabla a_R|\le C/R$. Then

$$
\boxed{\quad
\sum_R R^{2a+1}\|(1-P_{\mathrm{cov}})u_R\|^2
\le C_{a,E}\|\rho^a\zeta\|^2<\infty.
\quad}
\tag{2}
$$

For the single physical extraction and projection of [high-superspin-first-moment.md](high-superspin-first-moment.md#one-global-extraction), the corresponding full fast complement belongs to $D(\rho^{a+1/2})$. This includes its fast-fiber tails. A smooth cutoff returning the fiber projection to the actual physical tube changes it by a vector with every prescribed finite spatial moment.

The same gain holds for the fast complement in a fixed regular $1+1+1$ region. If its scalar extraction vanishes by the ordinary Spin(9) labels, the entire regular component has this gain. In particular this applies when the ordinary support has $\lambda_3>4$, and hence to the finite normalized-charge orbit in the high-superspin setting $\kappa_3\ge13$.

Assumption (1) for one positive-energy eigenvector automatically holds for every vector of its finite normalized-charge orbit. Thus it is unnecessary to add a separate moment hypothesis for that orbit.

## Weighted charge form

For every compactly supported real smooth multiplier $f$, the eigenfunction localization identity is

$$
q_3[f\zeta]
=E\|f\zeta\|^2+\frac12\||\nabla f|\zeta\|^2.
\tag{3}
$$

Choose ordinary radial cutoffs $\chi_L$ and put $f_L=\rho^a\chi_L$. The estimate $|\nabla\rho^a|\le a\rho^{a-1}$, together with $|\nabla\chi_L|\le C/L$ on $\rho\asymp L$, makes the right side of (3) uniformly bounded by $C_{a,E}\|\rho^a\zeta\|^2$. Apply (3) also to $f_L-f_M$. The function and gradient tails tend to zero by (1), so $f_L\zeta$ is Cauchy in the physical form norm. Closedness yields the exact identity

$$
\rho^a\zeta\in D(q_3),\qquad
q_3[\rho^a\zeta]
=E\|\rho^a\zeta\|^2
+\frac12\||\nabla\rho^a|\zeta\|^2
\le C_{a,E}\|\rho^a\zeta\|^2.
\tag{4}
$$

Here $D(q_3)$ is the common physical charge domain. No finite unweighted kinetic or quartic expectation was assumed.

The charge Leibniz rule and $\|[Q_\alpha,f](X)\|=|\nabla f(X)|/\sqrt2$ now imply

$$
\rho^aQ_\alpha\zeta
=Q_\alpha(\rho^a\zeta)-[Q_\alpha,\rho^a]\zeta\in L^2.
\tag{5}
$$

Each $Q_\alpha\zeta$ is again an $E$-eigenvector. Iterating (4)–(5) proves (1) for every finite charge word. At $E>0$, normalization by $\sqrt E$ only changes constants. There are finitely many Clifford words in the normalized-charge orbit, so all later estimates hold for the whole orbit with one finite constant. At $E=0$, the charges annihilate the eigenvector.

## Weighted separate energy

Apply the physical-domain inverse-radius estimate, equation (3) of [weighted-moment-regularity.md](weighted-moment-regularity.md), to $w=\rho^a\zeta$. Equations (4) and that estimate give

$$
\boxed{\quad
\int\rho^{2a-1}V_4(X)|\zeta(X)|^2\,dX
\le C_{a,E}\|\rho^a\zeta\|^2.
\quad}
\tag{6}
$$

Expanding $\nabla(\rho^a\zeta)$ also gives the corresponding bound for $\int\rho^{2a-1}|\nabla\zeta|^2$. The error has weight $\rho^{2a-3}$ and is controlled by (1). Equivalently, (6) is the $m=2a$ case of the direct eigenfunction identity in [eigenfunction-moment.md](eigenfunction-moment.md#first-moment-implication).

Write

$$
n_R=\|a_R\zeta\|=\|u_R\|,
\qquad d_R^2=q_3[a_R\zeta].
$$

Bounded overlap, (1), and the localization identity (3) imply

$$
\sum_R R^{2a}(d_R^2+n_R^2)
\le C_{a,E}\|\rho^a\zeta\|^2.
\tag{7}
$$

The cutoff-gradient term is bounded by a constant times $\int\rho^{2a-2}|\zeta|^2$. Thus (7) does not consume the extra half-power sought in (2).

## Covariant complement

The local concentration estimate, equation (7) of [positive-energy-projection.md](positive-energy-projection.md), gives for every fixed unit spinor $v$

$$
\|(1-P_v)u_R\|
\le CR^{-1/2}(d_R+n_R).
$$

Multiplication by $R^{2a+1}$ and summation, using (7), proves

$$
\sum_R R^{2a+1}\|(1-P_v)u_R\|^2
\le C_{a,E}\|\rho^a\zeta\|^2.
\tag{8}
$$

For the covariant correction, write the physical slow block as $B=Rb$. The commutator-sized projection estimate and the pointwise quartic comparison on the tube, equations (1) and (10) of the covariant-line note, yield

$$
\begin{aligned}
R^{2a+1}\|(P_{\mathrm{cov}}-P_v)u_R\|^2
&\le CR^{2a-3}\int
\sum_{i<j}|[B_{\mathrm{int},i},B_{\mathrm{int},j}]|^2
|a_R\zeta|^2\,dX\\
&\le CR^{2a-3}\int V_4|a_R\zeta|^2\,dX.
\end{aligned}
\tag{9}
$$

On the annulus, $R^{2a-3}\le C_a\rho^{2a-1}$ because $R\ge1$. Bounded overlap and (6) therefore make the sum of (9) finite, with the bound in (2). Combining (8) and (9) proves (2). The correction has two spare inverse powers of radius relative to the available quartic estimate.

## Physical moment and fiber tail

Use the single physical conic section $\chi_B(Y)$ obtained by exact dilation covariance, as established in the global-extraction construction. Put $r=\langle y\rangle$ for the mass-normalized center radius. On the slow support, $|B_{\mathrm{int}}|\le C\delta r$ and $r$ is bounded away from zero. If $u$ is the flat pullback of a single tube-localized $\zeta$, write

$$
u=\chi_B f+u_\perp,
\qquad u_\perp=(1-P_{\mathrm{cov}}(B))u.
$$

Choose dyadic $\beta_R(r)$ with $\sum_R\beta_R^2=1$ and bounded overlap. These multipliers depend only on the slow base and commute with the physical fiber projection. Exact dilation covariance identifies their localized projections with those used in (2). Hence

$$
\int r^{2a+1}\|u_\perp(B,\cdot)\|_f^2\,dB<\infty.
\tag{10}
$$

This argument reconstructs one global complement; it does not sum incompatible dyadic projections.

On the original fast support, $|Y|\le Cr$, so $\rho(X)\le C'r$. More generally the formal physical radius in the fast bundle obeys

$$
\rho(X)\le C(r+|Y|).
$$

Outside a slightly larger fast support, $u=0$ and therefore $u_\perp=-\chi_Bf$. Put $t=r^{1/2}Y$. The normalized fast sections have uniformly bounded oscillator moments of every prescribed finite order. Their exact scaling consequently gives, for each fixed $a\ge0$ and each desired finite $N$,

$$
\int_{|Y|\ge Cr}\rho(X)^{2a+1}|\chi_B(Y)|^2\,dY
\le C_{a,N}r^{-N}.
\tag{11}
$$

Indeed, on this tail $|t|\gtrsim r^{3/2}$. A uniform moment $\int\langle t\rangle^{2M}|\chi_{B/r}(t)|^2dt\le C_M$, with $M$ chosen sufficiently large, bounds the left side by $C_{a,M}r^{2a+1-3M}$. Only finitely many oscillator orders are used for any fixed $a,N$.

Combining (10), the comparable-radius inner region, (11), and $f\in L^2$ proves

$$
\boxed{\rho^{a+1/2}u_\perp\in L^2}
\tag{12}
$$

in the intrinsic bundle. Returning to the actual physical tube uses its exact positive slice density and a smooth enlarged-tube cutoff. The omitted projection tail is of the form covered by (11), so it has every prescribed finite spatial moment. There is no assumption of higher oscillator moments for the full vector $u$ or for $u_\perp$: the only newly created tails belong to the known rank-one projection.

## Regular component and noncommuting component

On a fixed regular $1+1+1$ region, the normalized pair separations have a positive lower bound depending on the fixed tube size. Its common neutral scalar fast projection $P_0$ is exactly covariant and independent of $v$. The regular normal-slice concentration estimate established in [su3-exterior-threshold.md](su3-exterior-threshold.md#annular-partition) has the same form as the estimate used in (8). Thus

$$
\sum_RR^{2a+1}\|(1-P_0)u_R^{\mathrm{reg}}\|^2<\infty.
\tag{13}
$$

The same physical-support and finite-oscillator-tail argument proves a full $\rho^{a+1/2}$ moment for this complement. There is no covariant correction term (9), because its slow block is Cartan and commutes identically.

If the scalar extraction is zero, then $(1-P_0)u_R^{\mathrm{reg}}=u_R^{\mathrm{reg}}$, so (13) controls the entire regular component. Exact equivariance makes that extraction zero on ordinary total types $\lambda_3>4$, since the free $1+1+1$ channel has no such type. For a positive superspin $\kappa$ the finite charge orbit has ordinary support in $\kappa\otimes F_{16}$, with $\lambda_3\ge\kappa_3-2$; thus $\kappa_3\ge13$ is more than sufficient. Without a representation-theoretic vanishing condition, (13) controls only the regular fast complement, and no moment is asserted for its retained free coefficient.

The remaining invariant partition component stays away from the commuting set on the normalized sphere. Homogeneity and compactness give $V_4(X)\ge c\rho^4$ there outside a fixed ball. Equation (6) then gives the stronger estimate

$$
\int_{\mathrm{away}}\rho^{2a+3}|\zeta|^2<\infty.
\tag{14}
$$

Thus neither that component nor the forbidden regular scalar channel obstructs the $a\mapsto a+1/2$ bootstrap.

## Scope

The argument is valid for every finite $a\ge0$, with constants and the finite oscillator order depending on $a$. Its substantive inputs are the existing local concentration estimate, the commutator-sized covariant projection, the tube quartic comparison, and the actual eigenfunction localization identity. It invokes no transverse exponential decay or unproved unweighted separate-energy expectation.

The resulting gain concerns the discarded physical component. A full eigenfunction moment bootstrap still requires a matching gain for the retained slow coefficient from its coupled equation. This note supplies that complement estimate for each step and propagates each already obtained moment to the finite charge orbit. It does not remove an internal channel threshold exclusion or establish an absence theorem.
