# Positive-child curvature as an actual squeeze current

The entire rank-two positive-child curvature has a strict all-form remainder after retaining one bounded charge current. This is the part that can saturate the charge scale in an arbitrary low-mean-energy vector. Its pullback through the actual rank-three first-cut map has a small physical current; the only remaining charge-scale term is a paired commutator with the original first-cut connection.

The companion [actual paired squeeze theorem](first-cut-child-squeeze-commutator.md) proves the remaining commutator estimate identified below; [the physical consequence](rank-three-curvature-threshold.md) then gives full rank-three curvature compression and a rank-four positive point gap. The construction does not place a forced child in a spectral interval. It is compatible with [the actual positive-child saturation packets](positive-child-form-saturation.md). This is a batch-80 derivation, pending independent review.

## Exact reduced current

Fix a sufficiently large original rank-two floor. Let $C=C_{2,R}$ be the bounded self-adjoint correction to physical dilation in [the actual squeeze observable](physical-squeeze-current.md#actual-gated-physical-squeeze-observable). Write

$$
P_0=\mathbf1_{\{0\}}(H_2),\qquad
P_+=I-P_0,\qquad C_+=P_+CP_+.
\tag{1}
$$

Both $C$ and $C_+$ are even in fermion parity. The weak charge current of a bounded self-adjoint operator $B$ is understood by its two form pairings with $Q_\alpha$; no charge-domain invariance under $B$ is presumed.

Since rank two has no retained interacting child, the [complete physical current identity](normal-curvature-threshold-error.md) gives, for every $z\in D(q_2)\cap\operatorname{Ran}P_+$,

$$
\boxed{
M_{2,\alpha}[z,z]
=\frac13\mathfrak c_{C,\alpha}[z,z]+\mathcal R_\alpha[z],
\qquad
|\mathcal R_\alpha[z]|
\le C_R\left(q_2[z]+q_2[z]^{3/4}\|z\|^{1/2}\right).
}
\tag{2}
$$

The remainder is exactly the retained compact curvature core minus one-third of the complete current error. The core is bounded by $C_Rq_2[z]$ using reduced Hardy. The complete error bound is the all-form statement (2) of the cited theorem, with its original gates, removed band, normal block and scalar patch. Thus (2) is valid on arbitrary reduced form vectors and uses no spectral-window premise.

Because the charge commutes with $P_+$, (2) is equivalently the form identity on the whole child form domain

$$
\boxed{
P_+M_{2,\alpha}P_+
=\frac13\mathfrak c_{C_+,\alpha}+\mathcal R_\alpha[P_+\,\cdot\,].
}
\tag{3}
$$

The actual saturation packets can therefore retain a charge-scale current in the first term of (3). Their existence is consistent with the strict remainder.

## The bounded observable has a mean-energy modulus

The squeeze observable itself has a stronger diagonal bound than a general bounded operator. The proof in [the squeeze-compression theorem](low-energy-squeeze-compression.md#exact-normal-leg) uses only its exact retained/normal pairing, the physical form energy and reduced Hardy; spectral localization is needed there only for the subsequent charge commutator. Repeating its radius split for an arbitrary reduced vector gives, for $S$ above the fixed floor,

$$
|\langle z,Cz\rangle|
\le C_R\left(
S^2q_2[z]+S^{-1/2}q_2[z]^{1/2}\|z\|
+S^{-1}\|z\|^2\right).
\tag{4}
$$

Every term in (4) is the original all-form normal budget. Specifically, the inner term follows from $\|\mathbf1_{r\le CS}z\|^2\le C S^2q_2[z]$. The outer retained coefficient has norm at most $\|z\|$, while the matching normal coefficient has squared norm at most $CS^{-1}(q_2[z]+S^{-1}\|z\|^2)$. Their exact pairing proves the other two terms.

When $0<q_2[z]\le\|z\|^2$, choose $S$ proportional to $(\|z\|^2/q_2[z])^{1/3}$, increased to the fixed admissible floor if necessary. Boundedness handles the latter case. The zero-energy reduced vector is zero. Therefore

$$
\boxed{
|\langle z,Cz\rangle|
\le C_R q_2[z]^{1/3}\|z\|^{4/3},
\qquad z\perp\ker H_2,\quad q_2[z]\le\|z\|^2.
}
\tag{5}
$$

For a whole canonical child/center row of mean energy $d\le1$ and norm at most one, tensor amplification and Hölder summation yield

$$
|\langle\eta,C_{+,\oplus}\eta\rangle|\le C_Rd^{1/3},
\qquad
|\mathcal R_{\oplus,\alpha}[P_+\eta]|
\le C_R(d+d^{3/4}).
\tag{6}
$$

The row has one interacting rank-two child per cut. The spectator center Hamiltonian is nonnegative. Spectator grading commutes with the child projections, and splitting its two parity sectors preserves each estimate. No product-state or label-count estimate occurs.

## Pullback through the original first-cut map

Use exactly the polar-contracted original map $F$ of [the ground-current theorem](first-cut-ground-current.md), its canonical charges $T_\alpha$, and its original self-adjoint connection $K_\alpha^r$. On the physical positive interval $P_E=\mathbf1_{(0,E]}(H_3)$, the established complete equation and allocation are

$$
(T_\alpha-K_\alpha^r)F-FQ_{3,\alpha}=e_\alpha,
\qquad
\|e_\alpha P_E\|\le CE^{3/4},
\qquad
\mathfrak q[Fu]\le CE\|u\|^2.
\tag{7}
$$

The root floor is fixed throughout the $E\downarrow0$ limit. Every intrinsic, geometric-discard, diagonal, decoration and fixed root transition term is already in $e_\alpha$.

The even operator $C_{+,\oplus}$ commutes with the free-center charge. Thus the canonical child current in (3) equals $i[T_\alpha,C_{+,\oplus}]$ as a weak form. Define the bounded physical observable

$$
\mathcal C_+=F^*C_{+,\oplus}F.
\tag{8}
$$

Equations (6)--(7), followed by polarization of its Hermitian form, prove

$$
\|P_E\mathcal C_+P_E\|\le CE^{1/3},
\qquad
\|P_E\mathfrak c_{\mathcal C_+,\alpha}P_E\|
\le CE^{5/6}.
\tag{9}
$$

The latter is the commutator of two bounded compressed operators, since the actual physical charge preserves $P_E$ and has norm at most $\sqrt E$ there. This step does not apply a child spectral projection to $Fu$.

The exact two-leg charge calculation in (7) gives

$$
\begin{aligned}
F^*i[T_\alpha,C_{+,\oplus}]F
={}&\mathfrak c_{\mathcal C_+,\alpha}
+F^*i[K_\alpha^r,C_{+,\oplus}]F\\
&+i(e_\alpha^*C_{+,\oplus}F
-F^*C_{+,\oplus}e_\alpha).
\end{aligned}
\tag{10}
$$

It is an identity of weak forms and needs no differentiated residual. The last line has compressed norm $O(E^{3/4})$ by (7) and boundedness of the original squeeze. Combining (3), (6), (9) and (10) yields the actual reduction

$$
\boxed{
P_EF^*P_+M_{s,\alpha}P_+FP_E
=\frac13P_EF^*i[K_\alpha^r,C_{+,\oplus}]FP_E
+O_{\mathcal B}(E^{3/4}).
}
\tag{11}
$$

The already proved ground-current theorem treats the complementary entire ground cross block. Equation (11) therefore identifies the remaining retained child term as one paired connection commutator, rather than as an uncontrolled child curvature expectation.

## Removing the finite ground repair from the commutator

The difference $C_+-C=-P_0C-CP_0+P_0CP_0$ is finite rank in the child factor. Its range lies in

$$
\operatorname{Ran}P_0+\operatorname{Ran}(CP_0).
\tag{12}
$$

This finite physical column meets the weighted ordinary graph assumptions of [finite-column transport](first-cut-finite-column-transport.md). To see this without assuming a norm bound on $\nabla P_0$, use the actual kernel of $C$: its fast input and output both retain the original fixed gate, so their physical radii differ by a bounded amount. It preserves every fixed position weight. A slow derivative passes to the input or differentiates the normalized Gaussian, squeeze section, density and fixed scalar factors. A fast derivative of the output Gaussian or its degree-two squeeze costs at most $C\langle r\rangle^{1/2}$; the other coefficient derivatives have no larger growth on the fixed rank-two exterior. The compact root collar has bounded graph constants. Consequently, for a zero vector $\Omega$,

$$
\|\langle x\rangle^2C\Omega\|
+\|\langle x\rangle\nabla(C\Omega)\|
\le C_R\left(
\|\langle x\rangle^2\Omega\|
+\|\langle x\rangle\nabla\Omega\|
+\|\langle x\rangle^{3/2}\Omega\|
\right)<\infty.
\tag{13}
$$

The ordinary ground graph and position bounds follow from the accepted shell graph hierarchy and whole-kernel moments. Their constants are uniform on the finite-dimensional kernel. Even parity is preserved.

Finite-column transport therefore gives

$$
|\langle\eta,i[K_\alpha^r,C_{+,\oplus}-C_\oplus]\eta\rangle|
\le C_R\mathfrak q[\eta].
\tag{14}
$$

The retained root-core coupling, if included in the full connection, has its separate compact-radius bound from that theorem. On the actual parent interval it is $O(E^{3/4})$ and is already included in (7). Inserting (14) into (11) gives

$$
\boxed{
P_EF^*M_{s,\alpha}FP_E
=\frac13P_EF^*i[K_\alpha^r,C_\oplus]FP_E
+O_{\mathcal B}(E^{3/4}).
}
\tag{15}
$$

Here the ground cross term was removed using its actual batch-79 current theorem. This equation retains the original connection and all actual coefficient correlations.

## Remaining physical estimate

Together with the complete parent current error and parent squeeze compression, (15) reduces a strict rank-three continuous curvature theorem to

$$
\|P_EF^*i[K_\alpha^r,C_\oplus]FP_E\|
=o(\sqrt E).
\tag{16}
$$

A bare bound $\|K_\alpha^r\|\lesssim r^{-1}$ and boundedness of $C_\oplus$ do not prove (16). Nor does the finite-column theorem apply to the infinite-rank squeeze itself. The needed estimate must exploit the actual compatible coefficient, the squeeze's retained/normal fast legs, and the genuine different-cut kernels. Splitting a physical pairing into hierarchy regions does not itself justify differentiating a new coefficient cutoff in (7).

The exact entry was reread in full for batch 80. The original unit, operator and all Spin(9) and fermion-parity sectors remain in scope. No other unit, forum, AGENTS2.md, external premise or unchanged certificate was used. The current remainder, mean-energy observable modulus and actual transfer (15) are the new derivations. Equation (16) is the separate estimate supplied by the companion paired squeeze theorem. Its complete physical consequence is recorded in the linked rank-three threshold note. No rank-uniform massive-window exclusion is inferred.
