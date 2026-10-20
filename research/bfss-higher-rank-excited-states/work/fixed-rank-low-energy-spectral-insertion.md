# Fixed-rank low-energy spectral insertion

Batch 067. The accepted fixed-rank zero-energy LAP yields a globally uniform, smoothly filtered child resolvent. It therefore controls the whole low-child complementary spectral sector after tensoring with an arbitrary complete independent spectator. A second lemma gives the exact subtraction needed to use one ground-and-point projection across zero and positive child energy windows.

The inputs are [physical current regularity](fixed-rank-physical-current-regularity.md), equations (21) and (22), accepted at the end of batch 066. Their proofs are not revisited. The full SU(3) positive-band consequence is recorded separately in [complete-band continuum localization](su3-complete-band-continuum-localization.md).

## Smooth low-energy insertion

Let \(H\geq0\) be one fixed-rank physical child Hamiltonian, \(\Pi_0\) its ground projection, \(P=1-\Pi_0\), and \(W=\rho^{-1}\), where \(\rho\geq1\). Assume the accepted bound

$$
\sup_{\substack{|\operatorname{Re}\zeta|\leq\delta\\
0<|\operatorname{Im}\zeta|\leq1}}
\|WP(H-\zeta)^{-1}PW\|
\leq C_0 .
\tag{1}
$$

Choose a real \(\chi\in C_c^\infty((-\delta/2,\delta/2))\), equal to one near zero. Then

$$
\boxed{
\sup_{\zeta\notin\mathbb R}
\|WP\chi(H)(H-\zeta)^{-1}\chi(H)PW\|
<\infty .
}
\tag{2}
$$

The supremum in (2) runs over every real part, rather than only a low-energy neighborhood. No commutation of \(\chi(H)\) with the spatial weight is assumed.

Put \(g=\chi^2\) and \(a=\operatorname{Re}\zeta\). The exact scalar identity

$$
\frac{g(\lambda)}{\lambda-\zeta}
=\frac{g(a)}{\lambda-\zeta}
+\frac{g(\lambda)-g(a)}
{\lambda-a-i\operatorname{Im}\zeta}
\tag{3}
$$

has a second term bounded by \(\|g'\|_\infty\). Thus, when \(|a|\leq\delta\) and \(0<|\operatorname{Im}\zeta|\leq1\), functional calculus and (1) bound the sandwich in (2) by

$$
\|g\|_\infty C_0+\|g'\|_\infty\|W\|^2.
\tag{4}
$$

When \(|a|>\delta\), the support of \(g\) is separated from \(a\) by at least \(\delta/2\), so the sandwich is bounded by \(2\|g\|_\infty\|W\|^2/\delta\). When \(|\operatorname{Im}\zeta|>1\), the ordinary resolvent bound suffices. These three regions prove (2).

The smooth insertion matters: a sharp energy cut through a continuous spectral density can create an artificial endpoint in the real part of its Cauchy transform. The proof uses the divided difference in (3), rather than an unsupported monotonicity of complex resolvents under spectral restriction.

## Complete tensor shift

Let \(S\) be any self-adjoint operator on an independent complete tensor factor, and define \(K=H\otimes1+1\otimes S\). The operator \(S\) need not have a gap, a finite spectral decomposition or a fixed spectral type. It may include all spectator Hamiltonians and all independent free centers.

In the spectral representation of \(S\),

$$
\begin{aligned}
&
(WP\chi(H)\otimes1)(K-z)^{-1}
(\chi(H)PW\otimes1)\\
&\qquad =
\int
\left[
WP\chi(H)(H-(z-\sigma))^{-1}\chi(H)PW
\right]\,dE_S(\sigma).
\end{aligned}
\tag{5}
$$

Because the constant in (2) is uniform over every real shift, equation (5) proves

$$
\boxed{
\sup_{z\notin\mathbb R}
\|(WP\chi(H)\otimes1)(K-z)^{-1}
(\chi(H)PW\otimes1)\|
<\infty .
}
\tag{6}
$$

Every low-child ground-complement vector and the full spectator measure are retained. In particular, if a positive spectator point branch carries energy close to a fixed \(E_*>0\), while the free-center kinetic energy and the child continuous energy tend to zero, the corresponding corner is included in (6). The proof does not replace that continuum by a finite collection of ground leaves.

Estimate (1) itself excludes positive child atoms in \((0,\delta]\). Indeed, at a putative atom \(e\), positivity of the imaginary resolvent gives a contribution \(\epsilon^{-1}\|\Pi_ePWf\|^2\) to the quadratic form at \(e+i\epsilon\). Bound (1) makes it vanish for every \(f\). Since \(W\) has dense range, \(\Pi_e=0\). This deduction does not assert a spectral gap above the ground: low continuous spectrum remains in (2) and (6).

## Residual-zero limit

For \(s>1\), put \(W_s=\rho^{-s}\). The accepted stronger-weight zero limit, with the same smooth insertion, gives

$$
\begin{aligned}
&
W_sP\chi(H)(H-\zeta)^{-1}\chi(H)PW_s
\longrightarrow G_{s,\chi},\\
&
G_{s,\chi}
=\bigl(H^{-1/2}P\chi(H)W_s\bigr)^*
\bigl(H^{-1/2}P\chi(H)W_s\bigr),
\end{aligned}
\qquad
\zeta\to0,\quad\operatorname{Im}\zeta\ne0 .
\tag{7}
$$

To obtain (7), subtract the contribution of \(\chi(H)^2-1\) from the accepted uncut limit. Its spectral support is separated from zero, and its resolvent multiplier converges in ordinary operator norm. The weight order in (7) is therefore justified without moving \(W_s\) through \(\chi(H)\).

For a fixed total energy \(E_*\), let \(Q_\eta=1_{[E_*-\eta,E_*+\eta]}(S)\). Equations (5) and (7) imply

$$
\begin{aligned}
&
\bigl\|
\bigl[
(W_sP\chi(H)\otimes1)(K-E-i\epsilon)^{-1}
(\chi(H)PW_s\otimes1)
-G_{s,\chi}\otimes1
\bigr](1\otimes Q_\eta)
\bigr\|\\
&\qquad\longrightarrow0
\quad\text{as }\eta+|E-E_*|+|\epsilon|\longrightarrow0,
\qquad \epsilon\ne0 .
\end{aligned}
\tag{8}
$$

The convergence is uniform over the entire shrinking \(S\)-spectral window because the argument of the child resolvent satisfies \(|\operatorname{Re}(E-\sigma+i\epsilon)|\leq|E-E_*|+\eta\). Equation (8) is a residual-zero statement. It does not assert child-weight norm continuity at every positive residual energy or at the critical weight \(s=1\).

## Uniform point subtraction

This lemma concerns any fixed-rank child for which both required inputs are available. Its positive-energy premise is separate from the zero theorem.

In addition to (1), assume that a fixed positive interval \(I\) contains \([\delta/4,B]\), with \(B>\delta\), and that

$$
\sup_{\substack{a\in I\\0<|\epsilon|\leq1}}
\|WQ_I(H-a-i\epsilon)^{-1}Q_IW\|
\leq C_I ,
\qquad Q_I=1-P_I.
\tag{9}
$$

Here \(P_I\) is the full sum of the actual positive eigenprojections in the specified larger positive window used by that LAP. Suppose it is finite rank, as in the SU(3) endpoint input. It is orthogonal to \(\Pi_0\). Define the single projection

$$
Q=1-\Pi_0-P_I.
\tag{10}
$$

Near zero, the exact identity is

$$
Q(H-\zeta)^{-1}Q
=P(H-\zeta)^{-1}P
-P_I(H-\zeta)^{-1}P_I.
\tag{11}
$$

The absence of atoms in \((0,\delta]\), proved directly after (6), puts every spectral value of \(P_I\) at least \(\delta\) from zero. Thus for \(|\operatorname{Re}\zeta|\leq\delta/2\) the last term in (11), sandwiched by \(W\), has norm at most \(2\|W\|^2/\delta\).

In the positive interval, the exact identity is instead

$$
Q(H-\zeta)^{-1}Q
=Q_I(H-\zeta)^{-1}Q_I
-\Pi_0(H-\zeta)^{-1}\Pi_0.
\tag{12}
$$

For \(\operatorname{Re}\zeta\geq\delta/4\), the ground term in (12), with the same two weights, has norm at most \(4\|W\|^2/\delta\). These identities put the zero and positive estimates on one fixed \(Q\), with no attempt to order the norms of two complex weighted resolvents merely from \(Q\leq P,Q_I\). Boundedness of \(W\) suffices for these subtraction terms; no new commutator or spatial moment of a projection is used.

For \(\operatorname{Re}\zeta\leq-\delta/2\), nonnegativity of \(H\) gives an ordinary resolvent bound \(2/\delta\). Together with (11), (12), the overlap of their real intervals and the ordinary bound for \(|\operatorname{Im}\zeta|>1\), this proves the algebraic consequence

$$
\boxed{
\sup_{\substack{\operatorname{Re}\zeta\leq B\\
\operatorname{Im}\zeta\ne0}}
\|WQ(H-\zeta)^{-1}QW\|<\infty .
}
\tag{13}
$$

If \(S\geq0\), the shift \(a=\operatorname{Re}z-\sigma\) remains at most \(B\) whenever \(\operatorname{Re}z\leq B\). Thus the same direct-integral proof as (5) also transfers (13) to the unfiltered complete tensor sum, with the same \(Q\). High child energies and high child atoms are retained and are off shell for the bounded total-energy window. The SU(3) application, its full positive cover and its correlated localization consequence are in [complete-band continuum localization](su3-complete-band-continuum-localization.md).

For a higher-rank child with no proved input (9), only (2), (6) and (8) follow here. A cover by ordinary positive nonthreshold intervals does not supply (9) at an unresolved positive inherited threshold. The low-child theorem remains valid there, but it cannot be promoted to the full unfiltered child-only bound by omitting that spectral sector.
