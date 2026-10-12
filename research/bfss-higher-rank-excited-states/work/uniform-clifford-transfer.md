# Uniform Clifford transfer

Date: 2026-10-12. Status: new abstract operator derivation, not independently reviewed. The exact finite Clifford average removes the representation-label constant from unweighted and spectator-weighted superspin transfer. On a complete eigenstate charge orbit it also gives a squared-defect estimate and exact orthogonal splitting of the target norm and energy form.

## Result

Let the positive source and target spaces carry sixteen normalized self-adjoint charges $c_\alpha$ and $s_\alpha$, with anticommutator $2\delta_{\alpha\beta}$. If a bounded extraction $L$ exactly intertwines ordinary rotations and color conjugation, the finite average

$$
\mathcal A(L)=2^{-16}\sum_{I\subset\{1,\ldots,16\}}s_I Lc_I^*
\tag{1}
$$

exactly intertwines all normalized charges, ordinary rotations, superspin, and color conjugation. Products are taken in increasing index order; $c_\varnothing=s_\varnothing=1$. Every monomial is unitary, including when its adjoint differs from itself by a sign.

Write $H\psi=E\psi$, $E>0$, $F_\alpha=S_\alpha L-LQ_\alpha$, and assume the extracted finite charge orbit lies in the common target charge domain. For an operator $X$ on that orbit define

$$
\|X\|_\psi^2=2^{-16}\sum_J\|Xc_J\psi\|^2,
\qquad
\mathfrak f_\psi^2=\sum_{\alpha=1}^{16}\|F_\alpha\|_\psi^2.
\tag{2}
$$

Then $B=L-\mathcal A(L)$ satisfies

$$
\boxed{
\|B\|_\psi^2\le E^{-1}\mathfrak f_\psi^2,
\qquad
\|K^{1/2}B\|_\psi^2\le\mathfrak f_\psi^2.
}
\tag{3}
$$

If $\psi$ has any exact superspin/color label $(\lambda,\chi)$, then all charge partners have the same label, and

$$
\boxed{
2^{-16}\sum_J
\|(1-P^{W_s}_{\lambda,\chi})Lc_J\psi\|^2
\le E^{-1}\mathfrak f_\psi^2.
}
\tag{4}
$$

The constants in (3) and (4) are independent of $\lambda$, $\chi$, and the dimension or Gram matrix of the charge orbit. No whole-band charge-defect estimate is required for these eigenstate statements. A global bounded covariant $L$ is still needed to establish exact symmetry covariance of its average; the finite charge orbit itself need not be invariant under ordinary rotations.

## Positive target space

The abstract construction is on the positive target space. If a target kernel is present, first replace $L$ by $\mathbf1_{(0,\infty)}(K)L$ and separately estimate zero leakage as in [normalized charge transfer](normalized-charge-transfer.md).

For the actual $2+1$ target,

$$
K=h_2-\frac12\Delta_y,\qquad y\in\mathbb R^9,
$$

the kernel is zero. Indeed a zero-form vector has zero free-center gradient, and no nonzero $L^2$ vector on $\mathbb R^9$ can be constant in $y$. Thus the bounded normalized charges satisfy the Clifford relations on the entire target space, even though its spectral infimum can be zero.

## Exact average

On bounded operators from the positive source space to the target define

$$
T_\alpha X=s_\alpha Xc_\alpha.
$$

Each $T_\alpha$ is an isometric involution. For distinct indices the two Clifford anticommutation signs cancel, so $T_\alpha T_\beta=T_\beta T_\alpha$. Consequently

$$
\mathcal A=\prod_{\alpha=1}^{16}\frac{1+T_\alpha}{2}
\tag{5}
$$

is a projection onto the simultaneous fixed space. Expanding the product gives precisely (1), since the source factors occur in reverse order and hence form $c_I^*$. In particular,

$$
s_\alpha\mathcal A(L)=\mathcal A(L)c_\alpha,
\qquad
\|\mathcal A(L)\|\le\|L\|.
\tag{6}
$$

No choice of phases for self-adjoint Clifford monomials is necessary.

Let $U$ and $U_s$ be ordinary rotations, acting covariantly on the two charge systems by the same orthogonal sixteen-dimensional matrix. The monomials in the abstract complex algebra $\mathrm{Cl}_{16}\cong M_{256}(\mathbb C)$ are an orthonormal basis for its normalized trace inner product. A simultaneous orthogonal change of generators induces a trace-preserving algebra automorphism, so its matrix in this basis is unitary. The sum in (1) is unchanged by this simultaneous basis change. Therefore

$$
U_s(g)\mathcal A(L)U(g)^{-1}
=\mathcal A\bigl(U_s(g)LU(g)^{-1}\bigr).
\tag{7}
$$

When $L$ intertwines ordinary rotations, so does $\mathcal A(L)$. Equation (6) gives exact intertwining of every Clifford polynomial, including the Clifford rotation implementations $V_c(g)$ and $V_s(g)$. For $W=V_c^{-1}U$ and $W_s=V_s^{-1}U_s$, this proves

$$
W_s(g)\mathcal A(L)=\mathcal A(L)W(g).
\tag{8}
$$

The physical color involutions commute with every charge. Thus exact color intertwining by $L$ is preserved term by term in (1). A fixed fast-line sign is included in the target color convention, as in the existing channel construction.

Every ordinary isotypic projector is also intertwined exactly by $\mathcal A(L)$. The averaging operation does not enlarge the ordinary support of its input, although its individual summands can do so.

## Uniform operator bound

Let $P$ be a reducing source projection commuting with the normalized charges and ordinary rotations; a positive source-energy band is an example. Put

$$
Y_\alpha=s_\alpha L-Lc_\alpha,
\qquad
\delta_\alpha=\|Y_\alpha P\|.
$$

Telescoping a word and using unitarity gives

$$
\|(s_I L-Lc_I)P\|\le\sum_{\alpha\in I}\delta_\alpha.
$$

Each index occurs in half the subsets. Equation (1) therefore yields

$$
\boxed{
\|(\mathcal A(L)-L)P\|
\le\frac12\sum_\alpha\delta_\alpha.
}
\tag{9}
$$

Since $\mathcal A(L)$ exactly intertwines superspin, for every label and every orthogonal sum of labels,

$$
\|(P^{W_s}_\lambda L-LP^W_\lambda)P\|
\le\sum_\alpha\delta_\alpha.
\tag{10}
$$

For an input already in the exact source label, the leakage bound has half the right side of (10). These statements also hold for joint color labels. Their constants contain no character dimension or highest weight.

For example, the first-order estimate in [normalized charge transfer](normalized-charge-transfer.md) gives $\delta_\alpha\le2f/\sqrt a$ on $P=\mathbf1_{[a,b]}(H)$, so (9) is at most $16f/\sqrt a$ and (10) is at most $32f/\sqrt a$. This replaces the fixed-label Haar-character estimate in that note whenever the same bounded covariant extraction is available.

## Eigenstate graph bound

Let

$$
\mathcal V_\psi=\operatorname{span}\{c_J\psi:J\subset\{1,\ldots,16\}\},
\qquad m=\sqrt E,
\qquad D=K^{1/2}.
$$

The source orbit is invariant under every $c_\alpha$, remains at energy $E$, and satisfies $Q_\alpha=mc_\alpha$. Assume $L\mathcal V_\psi\subset D(D)$. The operator $F_\alpha$ on this finite-dimensional space is then well defined. The exact Sylvester identity is

$$
(D+m)Y_\alpha=F_\alpha-s_\alpha F_\alpha c_\alpha
\quad\text{on }\mathcal V_\psi.
\tag{11}
$$

Both sides have their indicated domains: $s_\alpha$ preserves $D(D)$ and commutes with $D$. Thus

$$
Y_\alpha=(D+m)^{-1}(F_\alpha-s_\alpha F_\alpha c_\alpha),
$$

and multiplication by $D$ uses the bounded contraction $D(D+m)^{-1}$. No derivative of a defect vector is taken. Right multiplication by $c_\alpha$ permutes the source orbit vectors up to phases, while left multiplication by $s_\alpha$ is unitary. Consequently

$$
\|Y_\alpha\|_\psi\le\frac2m\|F_\alpha\|_\psi,
\qquad
\|DY_\alpha\|_\psi\le2\|F_\alpha\|_\psi.
\tag{12}
$$

The energy-form estimate in (12) is asserted here at one exact source energy. An operator-valued Sylvester equation on a nonscalar source band does not acquire this estimate merely by treating its two spectral variables as a scalar multiplier.

## Orbit orthogonality

The seminorm (2) comes from the sesquilinear form

$$
\langle X,Z\rangle_\psi
=2^{-16}\sum_J\langle Xc_J\psi,Zc_J\psi\rangle.
$$

After quotienting by maps vanishing on $\mathcal V_\psi$, this is a Hilbert norm. The involutions $T_\alpha$ are commuting self-adjoint unitaries for it: left multiplication is unitary and right multiplication permutes the monomial orbit up to phases. Hence (5) is an orthogonal projection for this norm.

The same statement holds with the target inner product $\langle Df,Dh\rangle$ whenever the maps take the orbit into $D(D)$, since all $s_\alpha$ commute with $D$. Therefore

$$
\begin{aligned}
\|L\|_\psi^2
&=\|\mathcal A(L)\|_\psi^2+\|B\|_\psi^2,\\
\|DL\|_\psi^2
&=\|D\mathcal A(L)\|_\psi^2+\|DB\|_\psi^2.
\end{aligned}
\tag{13}
$$

There are no mixed norm or energy terms after this complete charge-orbit average. The vectors $c_J\psi$ need not be linearly independent or orthogonal. In particular, (13) makes no division by a possibly small orbit Gram eigenvalue.

For commuting orthogonal involutions, each simultaneous eigenspace other than their joint $+1$ space has at least one negative eigenvalue. It follows that

$$
\|(1-\mathcal A)X\|_\psi^2
\le\frac14\sum_\alpha\|(T_\alpha-1)X\|_\psi^2.
\tag{14}
$$

For $X=L$, $(T_\alpha-1)L=Y_\alpha c_\alpha$. Combine (12) and (14) to obtain the first estimate in (3). Apply the same argument to $DL$, using $D\mathcal A(L)=\mathcal A(DL)$ on the orbit, for the second estimate. Exact symmetry intertwining gives (4), because

$$
(1-P^{W_s}_{\lambda,\chi})Lc_J\psi
=(1-P^{W_s}_{\lambda,\chi})Bc_J\psi
$$

and the target orthogonal projector is a contraction.

## Spectator weight and Bessel bound

The whole construction applies to a direct sum of extraction targets, with the target charges and symmetries acting componentwise. For dyadic maps $L_R$, arbitrary nonnegative scalar weights $w_R$ commute with all these operations. Therefore (3) and (4) give, whenever the right side is finite,

$$
\begin{aligned}
\sum_Rw_R^2\|B_R\|_\psi^2
&\le E^{-1}\sum_{R,\alpha}w_R^2\|F_{\alpha,R}\|_\psi^2,\\
\sum_Rw_R^2\|DB_R\|_\psi^2
&\le\sum_{R,\alpha}w_R^2\|F_{\alpha,R}\|_\psi^2.
\end{aligned}
\tag{15}
$$

The same first bound holds for the exact-label leakage. In particular $w_R=R$ supplies a high-label-uniform strengthening of the spectator-weight estimate in [weighted normalized-charge transfer](weighted-normalized-charge-transfer.md).

If the original extraction family satisfies a Bessel estimate

$$
\sum_R\|L_Ru\|^2\le C_L\|u\|^2,
$$

then Jensen's inequality and source monomial unitarity give

$$
\sum_R\|\mathcal A(L_R)u\|^2
\le2^{-16}\sum_I\sum_R\|L_Rc_I^*u\|^2
\le C_L\|u\|^2.
\tag{16}
$$

Thus the averaged extraction retains the same Bessel bound. For the orbit trace, (13) additionally gives the exact retained-mass identity, with mass lost equal to $\sum_R\|B_R\|_\psi^2$. This is a trace identity over all charge partners, not an assertion of orthogonality for each individual partner.

The spectator label remains different from physical position after the nonlocal averaging or projection. The finite-word estimates in the existing weighted note still give an actual-position bound for $B_R$ itself, with constants depending only on the sixteen-charge system and the fixed energy: apply that note's weighted mismatch estimate to each word in (1). Its fixed-label argument also continues to give actual-position control of the projected error. This note does not infer a label-uniform actual-position norm for $P^{W_s}_\lambda$ from its unweighted contractivity, and no such inference is needed for (3)–(16).

## Threshold use

The simplest consequence of (13) is

$$
\|DL\|_\psi^2\ge\tau\|L\|_\psi^2
-\frac{\tau}{E}\mathfrak f_\psi^2
\tag{17}
$$

if $K\ge\tau$ on the exact target label and $\psi$ is in that source label. This follows by applying the threshold to $\mathcal A(L)$ and retaining the nonnegative form of $B$.

A sharper application can use the difference between the desired threshold and a lower threshold on the original ordinary support. State the extra input explicitly. Suppose a target form decomposes as $q_K=q_{\mathrm{int}}+q_{\mathrm{rel}}$, $P=P^{W_s}_{\lambda,\chi}$ reduces $q_{\mathrm{int}}$, and all extracted vectors and their $P$-components lie in a reducing ordinary-support space $\mathcal M$. Assume

$$
q_{\mathrm{int}}\ge\tau\quad\text{on }P\mathcal M,
\qquad
q_{\mathrm{int}}\ge\tau-\Delta\quad\text{on }(1-P)\mathcal M,
\qquad \Delta\ge0.
$$

If the original local vectors $Lc_J\psi$ satisfy $q_{\mathrm{rel}}[Lc_J\psi]\ge b\|Lc_J\psi\|^2$, then directly on those original vectors,

$$
\boxed{
2^{-16}\sum_Jq_K[Lc_J\psi]
\ge(\tau+b)\|L\|_\psi^2
-\frac{\Delta}{E}\mathfrak f_\psi^2.
}
\tag{18}
$$

Indeed the internal form loses only $\Delta\|(1-P)f\|^2$, controlled by (4); the local relative-form estimate is applied before nonlocal projection. Thus neither localization of $\mathcal A(L)\psi$ nor a position bound for $P\psi$ is required. The ordinary support is preserved by $P$, since a superspin isotypic projector commutes with ordinary rotations. The actual threshold comparison, relative angular barrier, and geometric charge-defect bounds are separate inputs to (18).

## Scope

This result replaces label-dependent character integration by an exact finite-algebra projection. Its principal quantitative gain is the $E^{-1}$ charge-orbit squared-defect bound, which can be multiplied by a threshold width $\Delta$ rather than a full threshold when the hypotheses of (18) hold.

The average is generally nonlocal and does not intertwine the two Hamiltonians exactly. It need not preserve annular support, and its orthogonal energy identity requires averaging over the complete charge orbit. This note supplies no new geometric defect estimate, no standalone global threshold comparison, and no positive BFSS eigenvalue or absence theorem.
