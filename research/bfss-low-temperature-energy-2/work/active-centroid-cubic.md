# Active centroid cubic

The merge gap of each active penalized centroid gives a bounded reference gauge inverse with explicit block-rank weights. Averaging the derivative-weighted inverse over active partitions preserves its bound, even when the mean source is not commuting. Gaussian smoothing preserves the same bound. The resulting cubic uses the full fermionic gauge charge and has an actual Gibbs estimate of order \(\kappa^{-1/2}\sqrt{u_{0,N}}\).

The complete physical current retains an active-mixture contact, an angular current, and the potential current. Below the contact is split exactly into a center trace, a normal trace, and a signed active covariance. No gap is assigned to the mean of the active atoms, and no transition term or internal block is removed.

The [entry](../ENTRY.md) was reread in full. The source and normalization are those of [penalized centroid source](penalized-centroid-source.md); the algebra and full-module CAR estimate are from [full-inertia fermionic current](full-inertia-fermionic-current.md). The AI forum is closed and no partner unit is used.

## Reference inverse with rank weight

At the proximal point \(Z\), let an active partition have blocks of ranks \(n_p\), centroid \(C=\Pi_{\mathcal P}Z\), and centers \(c_p\in\mathbb R^9\). Set

\[
D=(1+\lambda)C,\qquad
\mu_{pq}=\frac{n_pn_q}{n_p+n_q},\qquad
\mu_*=\max_{p<q}\mu_{pq}.
\tag{1}
\]

For a one-block atom, set \(\mu_*=0\) and every inverse below to zero. Otherwise \(\mu_*\) is the harmonic mass of the two largest blocks and satisfies \(\mu_*\le N/4\). Let \(P_{pq}\) be the orthogonal color projection onto the real cross-block space for \(p,q\); its rank is \(2n_pn_q\).

Write \((A_Yh)_I=-i[Y_I,h]\), and use the Moore–Penrose inverse only on the nonzero orbit directions:

\[
J_D=(A_D^*A_D)^+A_D^*.
\tag{2}
\]

This is a reference inverse. It is not defined by the actual configuration's gauge inertia. The active merge inequality gives

\[
|c_p-c_q|^2\ge\frac{2\kappa N}{\mu_{pq}}.
\]

The exact root decomposition therefore proves

\[
\boxed{
J_DJ_D^*
=\sum_{p<q}\frac{P_{pq}}{(1+\lambda)^2|c_p-c_q|^2}
\le\frac1{2\kappa N(1+\lambda)^2}
\sum_{p<q}\mu_{pq}P_{pq}.
}
\tag{3}
\]

In particular,

\[
\boxed{
\|J_D\|
\le\frac1{1+\lambda}\sqrt{\frac{\mu_*}{2\kappa N}}
\le\frac1{(1+\lambda)\sqrt{8\kappa}}.
}
\tag{4}
\]

The last uniform constant is sharp: a balanced two-block commuting tuple at its merge tie has equality. Such a tuple has no additional projection-energy gain from splitting either constant block, so the two-block partition is indeed active. Equation (3), rather than an inverse for the active mean, is the input used below.

## Active average and smoothing

Use \(B=(1+\lambda)q\), \(q=\mathbb E_{\rm act}C\), and

\[
H=DB,\qquad 0\le H\le\Lambda I,
\qquad \Lambda=\frac{1+\lambda}{\lambda}.
\]

Choose an equivariant active representing measure. Stabilizer averaging preserves active support and the prescribed barycenter; the bounds hold for every such choice. Define, almost everywhere,

\[
\mathcal J=\mathbb E_{\rm act}(J_DH).
\tag{5}
\]

Neither the active projectors nor the inverses are differentiated in this definition. Operator Jensen and \(H^2\le\Lambda^2I\) give the rank-weighted bound even when different atoms use different block decompositions:

\[
\boxed{
\mathcal J\mathcal J^*
\le\frac1{2\kappa N\lambda^2}
\mathbb E_{\rm act}\sum_{p<q}\mu_{pq}P_{pq},
\qquad
\|\mathcal J\|\le\frac1{\lambda\sqrt{8\kappa}}.
}
\tag{6}
\]

For a smooth physical field, convolve both \(B\) and \(\mathcal J\) with the same isotropic Gaussian. Write \(Y=X+\sigma G\), and use the joint expectation over this Gaussian and the active atoms at the proximal point associated with \(Y\):

\[
\widehat B(X)=\mathbb E D(Y),\qquad
\widehat H(X)=\mathbb E H(Y),\qquad
\widehat{\mathcal J}(X)=\mathbb E[J_{D(Y)}H(Y)].
\tag{7}
\]

Thus \(\widehat H=D\widehat B\). Both fields in (7) are smooth and equivariant; \(\widehat{\mathcal J}\) is bounded. Equation (6) holds with the joint expectation, and the norm bound is unchanged. In particular, smoothing the product in (5) is sufficient; it is not replaced by a product of separately averaged factors.

In the remaining formulas a hat may also denote the unsmoothed case, with the Gaussian omitted, whenever its indicated weak quantities are used. For the complete operator and Gibbs formulas below, a positive Gaussian width supplies the smooth physical realization.

## Full fermionic cubic

For the row-gamma field \(\sigma_{\alpha,Ia}=\Gamma^I_{\alpha\beta}\psi_\beta^a\), put

\[
K_\alpha(J)=\frac i{16}\sum_a
\{(J\sigma_\alpha)_a,G_a^{\rm F}\}.
\tag{8}
\]

The existing rectangular CAR estimate is

\[
\|K_\alpha(J)\|
\le\frac9{2\sqrt2}\sqrt{N(N^2-1)}\,\|J\|.
\tag{9}
\]

It holds for arbitrary real rectangular \(J\). Restricting its output to cross-block color directions does not restrict the quadratic fermion sum in \(G_a^{\rm F}\). Internal-block fermions and fermions connecting other blocks remain in this full charge.

Linearity of the cubic, (3), and \(\|H\|\le\Lambda\) prove the stronger averaged form

\[
\boxed{
\|K_\alpha(\widehat{\mathcal J})\|
\le\frac9{4\lambda}\sqrt{\frac{N^2-1}{\kappa}}
\mathbb E\sqrt{\mu_*}
\le\frac9{8\lambda\sqrt\kappa}
\sqrt{N(N^2-1)}.
}
\tag{10}
\]

There is no sum of separate block-pair norms in (10). For one partition with \(k\) equal blocks, its first bound is \(9\sqrt{N(N^2-1)/(2\kappa k)}/(4\lambda)\). One macroscopic block with singleton spectators instead has \(\mu_*<1\), giving \(O(N/(\lambda\sqrt\kappa))\). These improvements concern the complete cubic, not a compressed fast vacuum.

## Exact physical remainder

Define \(\zeta_\alpha=\widehat B\cdot\sigma_\alpha\) and

\[
\mathcal M=\widehat H-A_X\widehat{\mathcal J}.
\tag{11}
\]

The Hermitian total-Gauss reduction for an equivariant rectangular map applies without any inverse identity involving \(A_X\). Consequently the complete physical Hamiltonian commutator is

\[
\boxed{
[\mathsf H_s,\zeta_\alpha]
=-\frac8N K_\alpha(\widehat{\mathcal J})
+\mathcal R_\alpha,
\qquad
\mathcal R_\alpha
=-\frac i{2N}\sum_\mu
\{P_\mu,(\mathcal M\sigma_\alpha)_\mu\}
+[\mathcal F,\zeta_\alpha].
}
\tag{12}
\]

All derivatives of the active mixture and Gaussian convolution remain inside the first-order anticommutator. The Yukawa term has the displayed plus sign.

For an atom \(D\), let \(\Pi_D\) project onto its block-center tuple space, let \(\Omega_D=A_DJ_D\) be its orbit projection, and put \(\mathcal N_D=I-\Pi_D-\Omega_D\). The center and orbit spaces are orthogonal. Expanding the actual \(A_X\), without replacing it by \(A_D\), gives

\[
\boxed{
\mathcal M
=\mathbb E\left[
\Pi_DH(Y)+\mathcal N_DH(Y)
-A_{X-D}J_DH(Y)\right].
}
\tag{13}
\]

Equation (13) retains the normal derivative at active transitions and the charge associated with displacement from each reference atom. On a smooth single-active centroid branch the normal derivative vanishes because the Hessian image lies in that branch's tangent space; this does not justify deleting its joint average in (13).

Let \(Q_\alpha\) be the physical massless supercharge, \(Q_\alpha^2=H_0\), and let \(u_{0,N}=\langle H_0\rangle/N^2\). Write \(\mathscr D_\beta(U,V)=\beta^{-1}\int_0^\beta\langle e^{t\mathsf H_s}Ue^{-t\mathsf H_s}V\rangle\,dt\) for the bilinear Duhamel pairing. The normalized complete current and the cubic term in its ordinary KMS representation are

\[
k_N(\widehat B)=\frac{\sqrt N}{16N^2}\sum_\alpha
\langle i[Q_\alpha,\zeta_\alpha]\rangle,
\qquad
\mathcal G_N=-\frac{8i\beta\sqrt N}{16N^3}\sum_\alpha
\mathscr D_\beta\bigl(K_\alpha(\widehat{\mathcal J}),Q_\alpha\bigr).
\]

Equation (12) leaves \(i\beta\sqrt N\sum_\alpha\mathscr D_\beta(\mathcal R_\alpha,Q_\alpha)/(16N^2)\) as the other exact term. Duhamel Cauchy–Schwarz gives an actual-state estimate. Keeping the active rank weight,

\[
m_N=\left\langle\mathbb E\frac{\mu_*}{N}\right\rangle\le\frac14,
\qquad
\boxed{
|\mathcal G_N|
\le\frac{18\beta}{\lambda\sqrt\kappa}
\sqrt{u_{0,N}}\sqrt{\frac{N^2-1}{N^2}m_N}
\le\frac{9\beta}{\lambda\sqrt\kappa}\sqrt{u_{0,N}}.
}
\tag{14}
\]

Indeed, squaring the first bound in (10) and applying Jensen bounds \(K_\alpha^*K_\alpha\) by \(81(N^2-1)\mathbb E\mu_*/(16\lambda^2\kappa)\); its Duhamel norm is at most its equal-time norm. Equation (14) then uses \(\|Q_\alpha\|_\beta\le N\sqrt{u_{0,N}}\) and the coefficient \(8/N\) in (12). This is the cubic term in the full-supercharge pairing. The \(\mathcal R_\alpha\) pairing remains part of the current. With \(\kappa=s^{-2a}\), \(a>0\), its proved cubic contribution divided by \(s\) is mass integrable under the existing logarithmic energy bound.

## Active contact and signed covariance

There is a separate exact decomposition of the ordinary gauge current represented by \(-\tfrac12\sum_\alpha[\zeta_\alpha,K_\alpha(\widehat{\mathcal J})]\). Its assigned scalar contact is \(\tfrac12\operatorname{Tr}(\widehat{\mathcal J}A_{\widehat B})\). The complementary contact is therefore

\[
\begin{aligned}
2\mathcal C_{\rm rem}
&=\operatorname{Tr}\widehat H
-\operatorname{Tr}(\widehat{\mathcal J}A_{\widehat B})\\
&=\mathbb E\operatorname{Tr}(\Pi_DH(Y))
+\mathbb E\operatorname{Tr}(\mathcal N_DH(Y))
-\mathcal V,
\end{aligned}
\tag{15}
\]

\[
\mathcal V
=\mathbb E\operatorname{Tr}
\bigl(J_DH(Y)A_{\widehat B-D}\bigr).
\tag{16}
\]

The first two traces are nonnegative, and

\[
0\le\mathbb E\operatorname{Tr}(\Pi_DH(Y))
\le9\Lambda\,\mathbb E(k-1)\le9\Lambda(N-1).
\tag{17}
\]

The last term in (15) has a sign and is retained with that sign. It is an active covariance: \(\mathbb E A_{\widehat B-D}=0\), so the mean of \(J_DH(Y)\) may be subtracted inside (16).

Its size also has a pointwise variance bound. Put \(v_D=\mathbb E|D-\widehat B|^2\). From (3), \(\mu_*\le N/4\), and the cross-block dimension bound,

\[
\|J_D\|_{\rm HS}^2
\le\frac{N^2}{8\kappa(1+\lambda)^2}.
\]

Using \(\|A_E\|_{\rm HS}^2=2N|E|^2\), Hilbert–Schmidt Cauchy–Schwarz proves

\[
\boxed{
\frac{|\mathcal V|}{N^2}
\le\frac\Lambda{2(1+\lambda)}
\sqrt{\frac{v_D}{\kappa N}}.
}
\tag{18}
\]

Without Gaussian smoothing, \(v_D=(1+\lambda)^2\nu\), with \(\nu\) from the source note, so (18) is \(\Lambda\sqrt{\nu/(\kappa N)}/2\). With smoothing, the exact conditional variance identity is

\[
v_D=(1+\lambda)^2\mathbb E_Y\nu(Y)
+\mathbb E_Y|B(Y)-\widehat B(X)|^2,
\tag{19}
\]

and the last variance is at most \(\Lambda^2\sigma^2\,9(N^2-1)\). No smallness of either variance is assumed here.

Finally, the complete complement to this ordinary represented gauge current is

\[
\boxed{
\mathcal C_{\rm rem}
-\frac1{16}\sum_{\alpha,\mu}
\left\{\bigl[(I-A_X\widehat{\mathcal J})\mathcal L_\alpha\bigr]_\mu,P_\mu\right\}
+J_{L,\widehat B},
\qquad
\mathcal L_{\alpha,\mu}=-\frac i2[\sigma_{\alpha,\mu},\zeta_\alpha].
}
\tag{20}
\]

Equations (12)–(14) and (15)–(20) are two distinct exact decompositions of the complete current. The bounded full-supercharge cubic contribution in (14) does not evaluate the ordinary gauge-current commutator or its complement in (20). The active normal trace, signed covariance, actual relative charge, angular current, and potential current remain explicit; no complete-current estimate follows by omitting them.
