# High superspin point band budget

Date: 2026-10-16. Batch: 050. Status: a polynomial upper-energy budget for the physical SU(3) weighted positive point projection on the complete high-superspin reducing sum. Exact channel admission removes the continuous-child averaging time from this source class. The proof retains every admitted internal threshold and is uniform over growing angular labels. It does not quantify the unrestricted continuous-child average. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

## Actual source class and result

On the positive-energy physical SU(3) space, define the strong orthogonal sum

$$
P_{\mathrm{hi}}=\sum_{\kappa_3>6,\ \chi=\pm1}P^W_{\kappa,\chi},
\qquad
P_{\mathrm{hi},\Lambda}^{\mathrm p}
=P_{\mathrm{hi}}P_{\mathrm p}(H_3)\mathbf1_{(0,\Lambda]}(H_3).
\tag{1}
$$

This projection commutes with $H_3$ and every physical charge. Let $\rho=\langle X\rangle$, $X\in\mathbb R^{72}$, and $L=1+\Lambda$. For every fixed $0\le q<5/2$,

$$
\boxed{\begin{aligned}
\|\rho^q\psi_E\|
&\le C_q(1+E)^{q+3/2}\|\psi_E\|,
&&H_3\psi_E=E\psi_E,\quad
E>0,\quad \psi_E\in\operatorname{Ran}P_{\mathrm{hi}},\\
\operatorname{rank}P_{\mathrm{hi},\Lambda}^{\mathrm p}
&\le C L^{180},\\
\|\rho^qP_{\mathrm{hi},\Lambda}^{\mathrm p}\|
&\le C_q L^{q+183/2}.
\end{aligned}}
\tag{2}
$$

The first bound also holds for eigenvectors with infinitely many superspin components. The constants do not depend on a highest weight, the number of labels present, point multiplicity, eigenvalue spacing, or separation from an internal threshold. No positive lower bound on $E$ is needed.

At the useful pairing weight $q=9/4$,

$$
\boxed{
\|\rho^{9/4}P_{\mathrm{hi},\Lambda}^{\mathrm p}\|
\le C L^{375/4}.
}
\tag{3}
$$

The exponents are coarse. They give a finite polynomial budget for the weighted point projection appearing in the physical source and pole-subtraction estimates, rather than a uniform high-energy inverse bound.

## Why the continuous child is absent

For every normalized charge word $c_I$ and positive eigenvector in (1), the complete ordinary support of $\zeta_I=c_I\psi$ satisfies

$$
\lambda_3\ge\kappa_3-2>4.
\tag{4}
$$

The invariant, unprojected physical $2+1$ extraction is an ordinary intertwiner. Its actual channel admission gives

$$
\mu_2\ge\lambda_3-2>2.
\tag{5}
$$

On this complete internal reducing sum, [internal valley coercivity](internal-valley-coercivity.md) proves

$$
T_B+V_{4,B}+\rho_B
\le C(H_2+1)
\tag{6}
$$

as forms, with one constant for the entire sum. Its restriction has compact resolvent and a positive gap. In particular,

$$
P_{\mathrm c}(H_2)\,\mathcal L\zeta_I=0.
\tag{7}
$$

The regular three-singleton scalar coefficient is also identically zero on ordinary third row greater than four. The geometric partitions preserve ordinary support, so these are exact vanishing statements before local frame estimates.

More generally, [closed channel coercivity](su2-closed-channel-coercivity.md), equations (15)–(17), shows that every admitted child type is outside the physical scalar-channel support whenever the signed ordinary SU(3) essential threshold is positive. That fact is useful for individual ordinary sectors. The proof of (2), however, uses the stronger uniform hypothesis that the whole normalized charge orbit satisfies (4).

A single fixed ordinary label with $\lambda_3>4$ does not by itself establish that hypothesis for all its charge partners. The statement here applies to (1), or to another reducing source class whose entire charge orbit has ordinary support above four. No closure of an arbitrary fixed ordinary sector under a supercharge is assumed.

The physical compact source frames in a selected exact superspin $\kappa_3>6$ belong to this class. Their first angular row may grow with energy. Equations (4)–(7) remain unchanged, so no angular cutoff or continuous-child time average is introduced for them.

## Threshold-uniform division at every needed weight

The following extension of [threshold channel decay](threshold-channel-decay.md), equation (U1), supplies the common weights needed below. Let $A\ge0$ be any self-adjoint internal operator, with no spectral-spacing or compactness assumption, and put

$$
K=A-\tfrac12\Delta_y,\qquad y\in\mathbb R^9.
$$

For $u\in L^2$, $0\le E\le\Lambda$, and

$$
g=(K-E)(L+K)^{-1}u,\qquad L=1+\Lambda,
\tag{8}
$$

one has, for every fixed $0\le q<5/2$,

$$
\boxed{
\|\langle y\rangle^qu\|
\le C_q L\|\langle y\rangle^{q+2}g\|.
}
\tag{9}
$$

All lower open channels, exact threshold channels, and upper closed channels are included. Equation (9) is an estimate for an already existing $L^2$ quotient; the forced zero trace at an open shell is essential.

Here is a proof of the extended weight range. The scalar Fourier assertion is

$$
(|p|^2-b)v=f,\quad v\in L^2,\quad b\in\mathbb R,
\qquad
\|v\|_{\dot H^q_p}
\le C_q\|f\|_{\dot H^{q+2}_p},
\qquad 0\le q<5/2.
\tag{10}
$$

For $b=1$, choose a fixed smooth shell cutoff $\vartheta$. On its support the $L^2$ quotient forces zero trace at $|p|=1$. Normal division maps local $H^{m+1}$ to $H^m$ for every integer $m\ge0$. Take $m=\lceil q\rceil$. The local homogeneous Sobolev estimate from the accepted division proof gives

$$
\|f\|_{H^{m+1}(U)}
\le C_q\|f\|_{\dot H^{q+2}},
\tag{11}
$$

because $m+1\le q+2<9/2$. This proves the shell part of (10), including fractional $q$, without interpolating a trace-constrained space.

For the off-shell multiplier

$$
m(p)=\frac{1-\vartheta(p)}{|p|^2-1},
$$

every fixed derivative satisfies $|\partial^\alpha m(p)|\le C_\alpha|p|^{-2-|\alpha|}$ for $p\ne0$. A dyadic decomposition and integration by parts therefore give the Fourier-kernel bound

$$
|\widehat m(\xi)|\le C|\xi|^{-7},\qquad \xi\ne0.
\tag{12}
$$

Indeed each dyadic piece contributes at most
$C_N2^{7j}(1+2^j|\xi|)^{-N}$, whose sum has the stated size when $N>7$.

After conjugating by the homogeneous Sobolev powers, the absolute kernel is bounded by

$$
C|\xi|^q|\xi-\eta|^{-7}|\eta|^{-q-2}.
\tag{13}
$$

Use the Schur weight $w(\xi)=|\xi|^{-9/2}$. Scaling reduces both Schur integrals to a fixed unit-vector integral. Their possible singularities at zero and infinity are integrable exactly in the range

$$
-\tfrac92<q<\tfrac52.
\tag{14}
$$

The singularity at $\xi=\eta$ is locally integrable because $7<9$. This proves the required off-shell map $\dot H^{q+2}\to\dot H^q$. The same argument applies to $(|p|^2+1)^{-1}$, and the zero case is the exact Riesz multiplier $|p|^{-2}$. Dilation gives (10) uniformly for positive or negative $b$ of any size.

Apply (10) at both $q$ and zero in a spectral representation of $A$. Define the measurable existing field

$$
v_\lambda(p)=
\frac{\widehat u_\lambda(p)-\widehat g_\lambda(p)}
{2(L+E)}.
$$

Equation (8) gives

$$
\bigl(|p|^2-2(E-\lambda)\bigr)v_\lambda(p)
=\widehat g_\lambda(p).
\tag{15}
$$

Square the Hilbert-valued estimates and integrate in $\lambda$. Combining the homogeneous bounds with the unweighted one proves (9). No inverse depending on the closest internal eigenvalue has appeared.

The endpoint $q=5/2$ is excluded. Its failure for a nonzero scalar threshold multipole is already explicit in the accepted threshold theorem; (9) does not change that endpoint.

## Energy-adapted regularizer

Let $S_\alpha^2=K$ be a slow physical charge. The massive operators used in (8) have, at every fixed center weight $b\ge0$,

$$
\boxed{\begin{aligned}
\|\langle y\rangle^b(L+K)^{-1}h\|
&\le C_bL^{-1}\|\langle y\rangle^bh\|,\\
\|\langle y\rangle^bS_\alpha(L+K)^{-1}h\|
&\le C_bL^{-1/2}\|\langle y\rangle^bh\|.
\end{aligned}}
\tag{16}
$$

In center momentum, every fixed derivative of $(L+A+|p|^2/2)^{-1}$ is bounded by $C_jL^{-1-j/2}$. Since $S_\alpha(p)$ is affine in $p$ and $S_\alpha(p)^2=A+|p|^2/2$, the corresponding bounds for $S_\alpha(p)(L+K(p))^{-1}$ are $C_jL^{-1/2-j/2}$. Integer product estimates and interpolation prove (16). The constants are uniform in the full nonnegative internal spectrum.

Using $L+K$ rather than the fixed shift $1+K$ keeps the displayed energy powers. There is still no change in the physical residual or its channel thresholds.

## Polynomial boundary budget

Fix the invariant geometry of [threshold complement reconstruction](threshold-complement-reconstruction.md), with the whole ordinary input sum above four and the whole internal sum above two. Choose

$$
R_0=C_0L
\tag{17}
$$

with a sufficiently large fixed $C_0$. The actual annular complementary form then obeys $L_{0,R}-E\ge cR$ whenever $R\ge R_0$. Its inverse constants are uniform in $E\le\Lambda$ and in the angular labels.

The conic boundaries require a quantitative version of that note's regular-region iteration. On a fixed regular three-singleton subcone, ordinary third row above four makes the scalar coefficient vanish, and the physical form satisfies

$$
q_H[v]\ge c\|\rho^{1/2}v\|^2.
\tag{18}
$$

Take nested invariant conic cutoffs $\eta_0,\eta_1$, with $\eta_1=1$ near the support and derivative support of $\eta_0$. Outside (17), apply the eigenfunction IMS identity to a bounded truncation of $\rho^{b+1}\eta_0\zeta_I$. The term $E\|\rho^{b+1}\eta_0\zeta_I\|^2$ is absorbed by (18). Every conic or weight derivative costs $C_b\rho^b$. Adding back the inner ball gives

$$
\|\rho^{b+3/2}\eta_0\zeta_I\|
\le C_b\left(
\|\rho^b\eta_1\zeta_I\|
+L^{b+3/2}\|\psi\|\right).
\tag{19}
$$

The inner radial cutoff contributes only the displayed power of $L$. A finite sequence of nested cones and interpolation prove, on every fixed smaller regular boundary cone,

$$
\boxed{
\|\rho^b\eta_{\mathrm{reg}}\zeta_I\|
\le C_bL^b\|\psi\|
\quad\text{for every fixed }b\ge0.
}
\tag{20}
$$

These cutoffs preserve ordinary support; they need not preserve exact superspin. Their use in (18) is therefore legitimate on the charge orbit.

On the noncommuting portion of the boundary, the full-spectral transverse induction in [noncommuting energy moment](noncommuting-energy-moment.md) gives

$$
\|\rho^b\eta_{\mathrm{nc}}\zeta_I\|
\le C_bL^{b/3}\|\psi\|.
\tag{21}
$$

Thus neither conic boundary carries the old unspecified exponential-in-energy constant. Both (20) and (21) are uniform over the entire high-superspin sum.

## Actual source recursion

Write $\zeta_I=c_I\psi$, and set

$$
M_a^2=\sum_I\|\rho^a\zeta_I\|^2.
\tag{22}
$$

There are $2^{16}$ words in the chosen finite orbit, independently of the superspin multiplicity. Their norms at $a=0$ equal $\|\psi\|$, and $Q_\alpha\zeta_I$ is $\sqrt E$ times another orbit vector.

Let $f_I=\mathcal L\zeta_I$ be the actual global retained coefficient, $g_I$ its physical complement, and $F_\alpha=S_\alpha\mathcal L-\mathcal LQ_\alpha$ the complete charge defect. The annular estimates of the reconstruction theorem, with (6), give

$$
\sum_RR^{2a}\bigl(q_K[f_{I,R}]+\|f_{I,R}\|^2\bigr)
\le C_aLM_a^2,
\tag{23}
$$

and

$$
R^3\|g_{I,R}\|^2+R^2q_H[g_{I,R}]
\le C\left(
R^{-1}q_K[f_{I,R}]+\|f_{I,R}\|^2
+n_{I,R}^2+R^{-1}d_{I,R}^2\right).
\tag{24}
$$

The enlarged mass and charge square sums are bounded by $C_aM_a^2$ and $C_aLM_a^2$, respectively. Because $L/R_0$ is bounded, (24) yields

$$
\|r^{a+3/2}g_I\|
+\|r^{a+1}g_I\|_{D(H^{1/2})}
\le C_aM_a.
\tag{25}
$$

The actual retained diagonal defect is bounded by
$Cr^{-3}q_K^{1/2}+Cr^{-5/2}\|\cdot\|$. At weight $a+5/2$, its first term costs only $\sqrt{L/R_0}M_a$. The off-diagonal bra term is controlled by (25). The inner cutoff source costs $R_0^{a+3/2}\|\psi\|$, and the regular and noncommuting conic sources have that bound by (20)–(21), since their charge commutators are $O(\rho^{-1})$. Consequently

$$
\boxed{
\|r^{a+5/2}F_\alpha\zeta_I\|
\le C_a\left(M_a+L^{a+3/2}\|\psi\|\right).
}
\tag{26}
$$

This uses the actual localized eigenfunction equation in (24). The complement is not replaced by its homogeneous minimizer, and no interface source has been discarded.

The exact two-charge identity is

$$
(K-E)f_I=S_\alpha F_\alpha\zeta_I
+F_\alpha Q_\alpha\zeta_I.
\tag{27}
$$

By (16), the massive residual
$G_I=(K-E)(L+K)^{-1}f_I$ satisfies

$$
\|r^{a+5/2}G_I\|
\le C_aL^{-1/2}
\left(M_a+L^{a+3/2}\|\psi\|\right).
\tag{28}
$$

Apply (9) with $q=a+1/2<5/2$, reconstruct using (25), and include the inner and conic pieces. This gives

$$
\boxed{
M_{a+1/2}
\le C_a\left(
L^{1/2}M_a+L^{a+2}\|\psi\|\right),
\qquad 0\le a<2.
}
\tag{29}
$$

Starting from $M_0=2^8\|\psi\|$ gives successive exponents $2,5/2,3,7/2$ at weights $1/2,1,3/2,2$. Interpolation and a final use of (29) give

$$
M_q\le C_qL^{q+3/2}\|\psi\|,
\qquad 0\le q<5/2.
\tag{30}
$$

The accepted qualitative moment theorem already supplies finiteness for this bookkeeping. Alternatively one can use its bounded-weight procedure throughout. No exact channel superspin projector, weighted recoupling map, or minimum internal gap is needed in (23)–(30).

## Counting the full high sum

Take $q_*=9/4$ in (30). Every normalized positive eigenvector in the high sum and below $\Lambda$ satisfies

$$
\|\rho^{9/4}\psi\|\le C L^{15/4}.
\tag{31}
$$

Choose a radial cutoff at

$$
R=C_1L^{5/3}.
\tag{32}
$$

It captures at least $7/8$ of the squared norm, after increasing $C_1$. The physical IMS identity, $V_4\ge0$, and $V_F\ge-CR$ on its support give

$$
\|\nabla(\chi_R\psi)\|^2\le C(L+R).
\tag{33}
$$

A Dirichlet kinetic projection in an ambient cube of side $4R$, with energy ceiling $C_2(L+R)$, therefore captures at least $3/4$ of the norm of each such eigenvector. Its rank in the fixed finite fermion fiber is bounded by

$$
C\left[1+R\sqrt{L+R}\right]^{72}
\le C L^{180}.
\tag{34}
$$

For an orthonormal family of physical eigenvectors, Bessel's inequality bounds the sum of these captured squared norms by the ambient projection's rank. This proves the second line of (2). The ambient kinetic projection is used only as a counting device; no nonphysical vector is inserted into a physical resolvent.

For a complete orthonormal eigenbasis of $P_{\mathrm{hi},\Lambda}^{\mathrm p}$,

$$
\|\rho^qP_{\mathrm{hi},\Lambda}^{\mathrm p}\|^2
\le\sum_j\|\rho^q\psi_j\|^2
\le C_qL^{180+2q+3}.
\tag{35}
$$

Its square root proves the last line of (2). The estimate counts the whole high-superspin sum before selecting any label. Thus it remains valid when the selected exact superspin grows with energy.

## Physical source use and scaling

For any physical source column $r$ and any selected exact sector contained in (1),

$$
\boxed{
\|\rho^qP_{\mathrm{hi},\Lambda}^{\mathrm p}r\|
\le C_qL^{q+183/2}\|r\|,
\qquad 0\le q<5/2.
}
\tag{36}
$$

In particular this controls all point projections in that source's physical pole subtraction. By duality, the operator initially written as $P_{\mathrm{hi},\Lambda}^{\mathrm p}\rho^q$ also extends boundedly with the same norm. A doubly weighted point projection has the square of this bound.

If $U_\ell f(x)=\ell^{36}f(\ell x)$ and the physical ceiling satisfies $\Lambda\le C\ell$, then for each fixed $q<5/2$,

$$
\boxed{
\|\langle x\rangle^q
U_\ell P_{\mathrm{hi},\Lambda}^{\mathrm p}U_\ell^*\|
\le C_q(1+\ell)^{183/2}.
}
\tag{37}
$$

This follows from
$\langle X/\ell\rangle^q\le C_q(1+\ell^{-q}\rho^q)$ for $\ell\ge1$.
In the convention $\ell=h^{-2/3}$, the bound is $O(h^{-61})$.

Equation (37) displays a substantial polynomial loss. It does not by itself turn a fifth-order residual into the desired stationary comparison order. Its contribution is to replace an unspecified growing weighted point-projection constant by an actual uniform polynomial budget. The continuous pole-subtracted inverse, the global sharp-energy residual, and its differentiated source estimates remain distinct inputs.

## Scope

The continuous SU(2) spectrum is confined to the physical scalar-channel ordinary support, which is contained in $\mu_2\le2$ but has unbounded first row. There is no finite angular cutoff for the unrestricted continuous subspace. Equations (4)–(7), rather than such a cutoff, remove it from the actual high-superspin source class.

For the unrestricted SU(3) current, a quantitative upper-energy bound on the continuous-child averaging time still remains open. The companion [fixed zero current average](su2-zero-current-average.md) supplies a quantitative rate on a fixed zero-energy strip, not on a growing upper-energy band. The present theorem makes that unresolved unrestricted rate unnecessary for the weighted point projection in (1).

The SU(4) unrestricted deep $3+1$ channel can contain genuine continuous SU(3) child branches, so no wholesale exclusion is inferred there. A higher-rank application must verify its own exact admission and complete charge-orbit support.

