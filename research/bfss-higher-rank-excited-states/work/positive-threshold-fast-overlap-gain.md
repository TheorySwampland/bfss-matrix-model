# Positive threshold fast overlap gain

Date: 2026-10-22. Batch: 073. Status: the actual fast correction has two powers of decay as a physical form-dual source. A fixed physical low-energy filter therefore gives two powers for the normalized positive-opening column, including its full opening momentum graph factor. The original-column comparison transfers the result to the unchanged whole-band penalty source and its exact ground-Schur residual. The gain comes from the genuine fast complement and does not use a complement of a finite positive eigenspace. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Actual fast extraction

Let \(H=H_3=Q^2\), \(\rho=\langle X_3\rangle\), and \(r=\langle x\rangle\) be the proper-channel center radius. Write

$$
\mathcal D_t=\{u:\rho^tu\in D(Q)\},\qquad
\mathcal Y_t=(\mathcal D_{-t})^*.
\tag{1}
$$

Use the full retained-child fast section \(J\) and the single exterior fast inverse of [opening threshold fast dressing](opening-threshold-fast-dressing.md). In the actual padded proper tube \(\Omega\), put

$$
P_{\mathrm f}=JJ^*,\qquad Q_{\mathrm f}=1-P_{\mathrm f}.
\tag{2}
$$

The projection \(P_{\mathrm f}\) retains the complete physical SU(2) Hilbert space. Restriction to the finite positive point band is made only on the later source input.

Choose the original smooth output cutoff \(\kappa\), including its smooth inner recut. Its support is inside the actual tube, its fast factor is one on both variables of the complete kernel of \(P_{\mathrm f}\), and its slow factors are fiber scalars. Consequently

$$
[\kappa,P_{\mathrm f}]=0,
\qquad
[r^t,P_{\mathrm f}]=0.
\tag{3}
$$

The output vanishes before the artificial transverse and inner boundaries. On this support, \(\rho\asymp r\).

The arbitrary-vector graph calculation in [homogeneous extraction](su3-homogeneous-extraction.md), equations (7)–(10), gives the inhomogeneous bound

$$
\|Q_{\mathrm f}\kappa u\|_{D(Q)}
+\|r^{1/2}Q_{\mathrm f}\kappa u\|
\le C\|u\|_{D(Q)}.
\tag{4}
$$

Here no eigen-equation or spectral localization of \(u\) is assumed. To recall the actual placement, write \(f=J^*\kappa u\) and \(g=Q_{\mathrm f}\kappa u\). The retained charge-block estimates control reconstruction \(Jf\) by the complete slow charge graph, and the original extraction controls that graph by \(\|u\|_{D(Q)}\). Thus \(g\) has a bounded physical charge graph. The full-fast coercivity \(q_H[g]\ge c\|r^{1/2}g\|^2\) then gives the second term in (4). Compatible annular summation keeps the original cutoff currents. The proof first uses the minimal tube form, and the supported realization extends it to ambient physical tests.

Apply this calculation with the scalar slow weight \(r^t\) on the tube. The weight commutes with the full fast projection. Multiplication by \(r^t\kappa\), relative to the ambient weight \(\rho^t\), is bounded on the physical charge graph: its weight ratio and its first scalar-charge derivative are bounded on the actual support. It follows that, for every fixed admitted \(t\),

$$
\boxed{
\|r^{t+1/2}Q_{\mathrm f}\kappa u\|
\le C_t\|u\|_{\mathcal D_t}.
}
\tag{5}
$$

No physical \(\rho\) weight has been commuted through the nonlocal fast projection.

## Reflected form gain

Let \(L_a^2(\Omega)\) use the tube weight \(r^a\). Reflection of (5) gives the extra half power in the needed source placement:

$$
\boxed{
\kappa Q_{\mathrm f}:L_a^2(\Omega)
\longrightarrow\mathcal Y_{a+1/2}.
}
\tag{6}
$$

Indeed, for an arbitrary physical form test \(u\),

$$
\begin{aligned}
|\langle u,\kappa Q_{\mathrm f}v\rangle|
&=|\langle Q_{\mathrm f}\kappa u,v\rangle|\\
&\le\|r^{-a}Q_{\mathrm f}\kappa u\|\,\|r^av\|\\
&\le C_a\|u\|_{\mathcal D_{-a-1/2}}\,\|r^av\|.
\end{aligned}
\tag{7}
$$

This is a form-dual improvement, and does not assert a half-power Hilbert bound for \(\kappa Q_{\mathrm f}\) acting alone. For a fixed smooth compact physical energy factor \(\chi\), the usual weighted spectral calculus gives as a consequence

$$
\chi(H)\kappa Q_{\mathrm f}:
L_a^2(\Omega)\longrightarrow\mathcal D_{a+1/2}.
\tag{8}
$$

If an additional original physical scalar multiplier \(\mu\) is present after the cutoff, its bounded scalar derivative makes it bounded on every fixed physical form scale and the reflected dual scale. Therefore \(\mu\kappa Q_{\mathrm f}\) also has (6), whether or not \([\mu,P_{\mathrm f}]=0\). This statement keeps the entire operator: the retained piece \(P_{\mathrm f}\mu Q_{\mathrm f}\) is not set to zero. In the dual calculation one applies (5) to \(\mu u\).

## Original fast correction

For the same normalized complete positive opening space, retain the notation of [low-energy penalty overlap](positive-threshold-low-energy-penalty-overlap.md):

$$
k=E_{\mathscr E}+T_x,\qquad
\Lambda=(k+1)^{1/2},\qquad
J_*=I+V_*,
\tag{9}
$$

where \(E_{\mathscr E}\) is the finite positive child energy matrix. The actual fast correction, at the fixed real dressing parameter \(z_*\), is

$$
V_*=-\kappa R_{\mathrm f}(z_*)b_{\mathscr E}.
\tag{10}
$$

The inverse and its source are formed in the full fast complement. In particular \(Q_{\mathrm f}R_{\mathrm f}=R_{\mathrm f}\). The finite child normalization and any source-side smooth recut act after that source construction; they do not change this range statement. The original fixed inner collar remains present.

The established single-inverse estimate, including its separated-annulus tails, is

$$
R_{\mathrm f}(z_*)b_{\mathscr E}:
H_a^1(\mathscr E\otimes\mathbb R^9)
\longrightarrow L_{a+3/2}^2(\Omega).
\tag{11}
$$

Combining (6) and (11) proves

$$
\boxed{
V_*:H_a^1\longrightarrow\mathcal Y_{a+2}.
}
\tag{12}
$$

All weights are in a fixed finite admitted range. The correction still has its original \(3/2\) Hilbert gain; (12) is its stronger bound against arbitrary physical form tests. Fixed inner-collar companions have bounded weights, and the actual inverse tails are already in (11). They require no smallness assertion.

## Low-energy opening column

Keep the exact asymmetric identity and its original source:

$$
(H-z_*)(I+V_*)=I(k-z_*)+E_*,
\qquad E_*:H_a^1\longrightarrow\mathcal Y_{a+5/2}.
\tag{13}
$$

Let \(\vartheta\) be a fixed real compact smooth function with support strictly below the least positive energy in \(E_{\mathscr E}\). Put \(R(z)=(H-z)^{-1}\) and \(R_k(z)=(k-z)^{-1}\). The exact almost-analytic identity from the 069 note is

$$
\vartheta(H)I
=\mathfrak A_\vartheta\!\left[
R(z)\bigl((z-z_*)V_*-E_*\bigr)R_k(z)
\right].
\tag{14}
$$

The omitted terms vanish by \(\vartheta(k)=0\). Their vanishing is exact and uses the positive opening gap.

On the fixed almost-analytic support, massive free calculus gives

$$
R_k(z)\Lambda:L_a^2\longrightarrow H_a^1
\tag{15}
$$

uniformly. This includes the complete nine-dimensional opening momentum: \((k+1)R_k(z)\) is bounded, so no cutoff on \(T_x\) is introduced.

The physical off-real weighted resolvent maps \(\mathcal Y_{a+2}\) to \(\mathcal D_{a+2}\), with only a finite polynomial loss in \(|\operatorname{Im}z|^{-1}\). Equations (12)–(15), and an almost-analytic order larger than this loss, therefore give

$$
\boxed{
\vartheta(H)I\Lambda:
L_a^2\longrightarrow\mathcal D_{a+2}.
}
\tag{16}
$$

In particular the exact output weight two is available at unweighted source input. The previous \(3/2\) loss in the term containing \(V_*\) has been removed by (6); the original \(E_*\) already has the stronger \(5/2\) form gain. The filter and the physical reference have remained fixed throughout.

## Unchanged whole-band source

The actual reference uses the original physical cut rows \(C_3\), rather than only the normalized intrinsic \(I\). The companion [original opening cut overlap](su3-original-opening-cut-overlap.md), equations (8)–(12), proves the literal column decomposition for each original row:

$$
C_{3,a}=\sqrt\gamma\,(I_{\mathscr E}w_a+\Delta_a),
\qquad \|w_a\|<\infty,
\qquad \Delta_a:L^2\longrightarrow\mathcal H_2.
\tag{17}
$$

Here \(\mathcal H_2\) is the full physical Hilbert space with two radius weights. This is a discrepancy in the actual column, not a changed reference. The proof keeps the original physical partition denominator, potential and fast gates, the fixed inner collar, and the complete positive-band normalization. Its two powers follow from quadratic contact of the invariant scalar partition with the scalar pair stratum, with the remaining kernel tails controlled by the positive-band and Gaussian moments.

Apply the fixed filter in the displayed order in (17). The first term can be written

$$
\vartheta(H)I_{\mathscr E}w_a
=(\vartheta(H)I_{\mathscr E}\Lambda)(\Lambda^{-1}w_a),
\tag{18}
$$

whose second factor is bounded on the unweighted source. The second term in (17) enters \(\mathcal D_2\) by the actual smooth spatial functional calculus. No derivative estimate for \(\Delta_a\), and no commutation of \(w_a\) with \(\Lambda\), is required. In particular, (18) retains all opening momenta but does not assert a right \(\Lambda\) estimate for the original physical discrepancy.

The original finite probe \(B_3\) has every prescribed fixed physical moment. Summation over the finite original rows, including this probe, proves

$$
\boxed{
\vartheta(H)C_3:\mathscr C_3\longrightarrow\mathcal D_2.
}
\tag{19}
$$

Let \(\Pi_0\) be the original \(H\) ground projection. Its established moments include two powers, strictly below the available upper endpoint \(5/2\); its weighted charge graph follows from \(Q\Pi_0=0\). The exact ground subtraction therefore preserves (19). For the complete residual source in [penalty zero resolvent](su3-penalty-zero-resolvent.md), equations (7)–(8), one obtains

$$
\boxed{
D=(1-\Pi_0)C_3(1-\Pi_{\mathcal R}),
\qquad
\vartheta(H)D:\mathscr C_3\longrightarrow\mathcal D_2.
}
\tag{20}
$$

Only boundedness of the actual source projection \(\Pi_{\mathcal R}\) is used, after the physical weighted estimate. Its complete cross-source matrix remains present and is not commuted through a source weight.

The gain in (19)–(20) removes the strict \(s<3/2\) source limitation used in the earlier zero-Schur bookkeeping. It is a bound for a fixed smooth low filter. No uniform positive-weight constant for a shrinking filter, positive-axis derivative bound at zero, or inverse for the complete propagated SU(4) principal system is inferred here.
