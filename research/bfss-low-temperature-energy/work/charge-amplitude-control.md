# Charge amplitude control from the BFSS Gauss term

This note proves an amplitude-independent, representation-sensitive form bound for the actual interacting BFSS operator. It uses the complete supercharges and the external-representation realization of a charged multiplicity space. It does not prove a charged-to-singlet heat comparison. The [entry](../ENTRY.md), [problem](../input/problem.md), [operator audit](operator-audit.md), and [bounded-domain charged comparison](bounded-charge-singlet.md) fix the conventions and the remaining heat-trace question.

## Setting

Let the internal block have rank \(n\ge2\), put \(d=n^2-1\), and retain the ambient coefficient \(N\ge n\). In an orthonormal Hermitian basis of \(\mathfrak{su}(n)\), write \(A_I=A_I^at_a\). Let

\[
\mathcal H_n=L^2(\mathfrak{su}(n)^9)\otimes\mathcal F_n,
\qquad \mathcal F_n=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_n(\mathbb C)),
\qquad
H_m=T+V+F+\frac{Nm^2}{2}|A|^2,
\tag{1}
\]

where \(T=-\Delta/(2N)\), \(V=(N/2)\sum_{I<J}\|[A_I,A_J]\|_{\rm HS}^2\), and \(F\) is the Yukawa term in the problem. Here \(m\ge0\); no spatial cutoff or bound on \(A\) is imposed. Use the closed nonnegative form defined by the complete supercharges, with the positive mass term added by form sum.

Let \(\lambda\) be a finite-dimensional irreducible representation of \(SU(n)\). On its dual space \(V_{\lambda^*}\), use Hermitian generators \(T_a\), so

\[
[T_a,T_b]=if_{abc}T_c,
\qquad \sum_aT_a^2=C_\lambda I,
\qquad
\mathcal M_\lambda=(V_{\lambda^*}\otimes\mathcal H_n)^{SU(n)}.
\tag{2}
\]

The trace on \(\mathcal M_\lambda\), when defined, is the multiplicity trace; there is no extra factor \(\dim\lambda\). The generators act on the external factor, and \(H_m\) acts on the BFSS factor. The statement is vacuous when \(\mathcal M_\lambda=0\). For a fixed spatial direction \(I\), define the equivariant Hermitian multiplication operator

\[
D_I(A)=\sum_a A_I^aT_a,
\qquad
B_\lambda=C_\lambda+\sqrt{ndC_\lambda},
\qquad
K_\lambda=\frac{13\pi}{64N}B_\lambda.
\tag{3}
\]

The equivariance of \(D_I\) implies that every bounded smooth function of \(D_I\) preserves \(\mathcal M_\lambda\).

## Statement

**Proposition.** For every \(\eta,\delta>0\), every \(m\ge0\), and every \(I\in\{1,\ldots,9\}\), the following inequality holds on the closed form domain of \(H_m\) in \(\mathcal M_\lambda\):

\[
H_m\ge
\frac{|D_I|}{1+\eta}
-\frac{\delta}{1+\eta}
-\frac{K_\lambda}{\eta\delta^2}.
\tag{4}
\]

In particular, put

\[
c_\lambda=3\,2^{-4/3}K_\lambda^{1/3}.
\]

Then

\[
H_m\ge\frac12|D_I|-c_\lambda,
\qquad
H_m\ge\frac1{18}\sum_{I=1}^9|D_I|-c_\lambda.
\tag{5}
\]

The first inequality in (5) also holds after replacing \(A_I\) by \(\sum_I e_IA_I\) for any fixed unit vector \(e\in\mathbb R^9\). For the trivial representation, \(D_I=K_\lambda=c_\lambda=0\), and these assertions reduce to positivity.

An immediate absorption consequence is

\[
H_m-a|D_I|
\ge(1-2a)H_m-2ac_\lambda,
\qquad 0\le a\le\frac12.
\tag{6}
\]

For \(a<1/2\), the left side is a well-defined closed semibounded form by relative form boundedness. At \(a=1/2\), equation (6) is a semibounded inequality on the form domain; no separate endpoint closedness claim is required.

## Gauss term

On the invariant compactly supported smooth core, write the complete BFSS supercharges as

\[
Q_\alpha=
\frac1{\sqrt N}p_I^a\Gamma^I_{\alpha\beta}\psi_\beta^a
+\frac{\sqrt N}{2}B_{IJ}^a\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a,
\qquad
B_{IJ}^a=f^{abc}A_I^bA_J^c.
\tag{7}
\]

The [audited supersymmetry identity](operator-audit.md) applies with the internal structure constants and the displayed ambient coefficient:

\[
\{Q_\alpha,Q_\beta\}
=2\delta_{\alpha\beta}H_0
+2\Gamma^I_{\alpha\beta}A_I^aG_a,
\qquad
\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha^2=H_0.
\tag{8}
\]

The second identity holds before imposing any gauge constraint: \(\operatorname{tr}_{16}\Gamma^I=0\) removes the Gauss term from the spinor sum. On \(\mathcal M_\lambda\), total gauge invariance gives \(G_a=-T_a\).

Fix \(I\). Choose a real unit spinor \(v_+\) in the \(+1\) eigenspace of \(\Gamma^I\), and a real unit spinor \(v_-\) in its \(-1\) eigenspace. Anticommutation gives \(v_\pm^T\Gamma^Jv_\pm=0\) for \(J\ne I\). Thus, for \(Q(v)=\sum_\alpha v_\alpha Q_\alpha\),

\[
Q(v_+)^2=H_0-D_I,
\qquad
Q(v_-)^2=H_0+D_I,
\qquad
H_m\ge\pm D_I.
\tag{9}
\]

Both signs are form inequalities. Since \(H_m\) and \(D_I\) need not commute, the last two inequalities alone do not imply \(H_m\ge|D_I|\). The following localization supplies that upgrade with an explicit error.

## Smooth localization

Define real functions

\[
\theta(x)=\frac\pi4+\frac12\arctan x,
\qquad
f_+(x)=\sin\theta(x),
\qquad f_-(x)=\cos\theta(x),
\qquad \chi_\pm=f_\pm(D_I/\delta).
\tag{10}
\]

They are the positive square roots of \((1\pm x/\sqrt{1+x^2})/2\), respectively. They satisfy \(\chi_+^2+\chi_-^2=I\), preserve the invariant smooth core, and commute with all multiplication terms in \(Q_\alpha\): those terms act on the BFSS fermion factor and are scalar in the external representation.

Apply (9) with the positive sign to \(\chi_+\Psi\) and the negative sign to \(\chi_-\Psi\). Functional calculus gives

\[
\begin{aligned}
\sum_{\sigma=\pm}q_{H_m}[\chi_\sigma\Psi]
&\ge
\left\langle\Psi,
\frac{D_I^2}{\sqrt{D_I^2+\delta^2}}\Psi\right\rangle\\
&\ge\langle\Psi,|D_I|\Psi\rangle-\delta\|\Psi\|^2.
\end{aligned}
\tag{11}
\]

For the upper estimate define

\[
\mathcal E_\delta[\Psi]
=\frac1{16}\sum_{\alpha=1}^{16}\sum_{\sigma=\pm}
\|[Q_\alpha,\chi_\sigma]\Psi\|^2.
\tag{12}
\]

The decomposition \(Q_\alpha\chi_\sigma\Psi=\chi_\sigma Q_\alpha\Psi+[Q_\alpha,\chi_\sigma]\Psi\), the row identity \(\sum_\sigma\chi_\sigma^2=I\), and Cauchy's inequality imply

\[
\begin{aligned}
\sum_\sigma q_{H_m}[\chi_\sigma\Psi]
&\le(1+\eta)q_{H_0}[\Psi]
+(1+\eta^{-1})\mathcal E_\delta[\Psi]
+\frac{Nm^2}{2}\||A|\Psi\|^2\\
&\le(1+\eta)q_{H_m}[\Psi]
+(1+\eta^{-1})\mathcal E_\delta[\Psi].
\end{aligned}
\tag{13}
\]

This uses all sixteen supercharges, so it retains the complete boson–fermion cancellation. No matrix IMS identity is used: a matrix-valued partition can have a nonzero induced first-order connection even when the squares sum to the identity.

## Derivative estimate

Use the Fourier convention \(\widehat g(t)=(2\pi)^{-1}\int_{\mathbb R}g(x)e^{-itx}\,dx\). For either \(f=f_+\) or \(f=f_-\),

\[
|f'(x)|\le\frac1{2(1+x^2)},
\qquad
|f''(x)|\le\frac3{4(1+x^2)}.
\]

Consequently \(\|f'\|_2^2\le\pi/8\), \(\|f''\|_2^2\le9\pi/32\), and Fourier Cauchy–Schwarz plus Plancherel gives

\[
\|\widehat{f'}\|_1^2
\le\frac12\bigl(\|f'\|_2^2+\|f''\|_2^2\bigr)
\le\frac{13\pi}{64}.
\tag{14}
\]

The divided-difference formula for the derivative of a matrix function is

\[
\partial_{A_I^a} f(D_I/\delta)
=\frac1\delta\int_{\mathbb R}\widehat{f'}(t)
\int_0^1e^{istD_I/\delta}T_a
e^{i(1-s)tD_I/\delta}\,ds\,dt.
\tag{15}
\]

All other spatial derivatives vanish. Formula (15) follows by applying the scalar identity for divided differences in a spectral basis of \(D_I\); the \(L^1\) bound in (14) makes the integral norm-convergent. The same external unitary factors occur for every color index \(a\), which is essential for avoiding a dimension factor.

For fixed \(\alpha,I\), put

\[
c_a=\Gamma^I_{\alpha\beta}\psi_\beta^a,
\qquad \{c_a,c_b\}=\delta_{ab},
\qquad
S_\alpha=\sum_a c_aT_a,
\qquad
J_a=-\frac i2 f_{abc}c_bc_c.
\]

The operators \(J_a\) are the color generators of one adjoint Majorana species. The CAR give the exact identity

\[
S_\alpha^2=\frac12C_\lambda I-\sum_aJ_aT_a,
\qquad
\sum_aJ_a^2\le\frac{nd}{4}I,
\qquad
\|S_\alpha\|^2\le\frac12B_\lambda.
\tag{16}
\]

For completeness, the adjoint spin representation has weights obtained by taking half-sums of signed positive roots; its dominant highest weights are bounded by the Weyl vector \(\rho\). Hence its Casimir is at most \(3\|\rho\|^2=n(n^2-1)/4\), in the normalization \(\operatorname{Tr}(t_at_b)=\delta_{ab}\). Zero root weights only add multiplicity. The last bound in (16) follows from the operator row estimate \(\|\sum_aJ_aT_a\|\le\sqrt{(nd/4)C_\lambda}\), since the two representations act on separate factors. This is the same Clifford–Casimir estimate used in the [fermion dressing](block-fermion-dressing.md).

Only the kinetic term contributes to the commutator:

\[
[Q_\alpha,\chi_\sigma]
=-\frac i{\sqrt N}\sum_a c_a\partial_{A_I^a}\chi_\sigma.
\]

The unitaries in (15) commute with every \(c_a\). Equations (14)–(16), followed by the sum over the two localization functions and the averaged spinor sum, therefore give

\[
\mathcal E_\delta[\Psi]
\le\frac{13\pi B_\lambda}{64N\delta^2}\|\Psi\|^2
=\frac{K_\lambda}{\delta^2}\|\Psi\|^2.
\tag{17}
\]

## Conclusion and domain

Combining (11), (13), and (17), and dividing by \(1+\eta\), proves (4) on the invariant compact core. With \(\eta=1\), the error is \(\delta/2+K_\lambda/\delta^2\). For \(K_\lambda>0\), its minimum occurs at \(\delta^3=4K_\lambda\), with value \(3\,2^{-4/3}K_\lambda^{1/3}\). This proves the first part of (5). Averaging it over the nine directions proves the second part with the same scalar constant. Orthogonal rotation of the spatial gamma matrices proves the stated unit-vector version. Rearrangement proves (6).

For fixed \(\lambda,\delta\), (17) shows that each \(\chi_\sigma\) preserves the completed supercharge form domain; its mass contribution is preserved because \(\chi_\sigma\) commutes with \(|A|\). The estimate obtained on the core also bounds the positive multiplication form of \(|D_I|\) by the \(H_m\) form norm. Taking a core sequence, applying the inequality to its differences, and using the closedness of \(|D_I|^{1/2}\) extends (4) to the full closed form domain. This also shows that all terms in the asserted inequality are well-defined there. The proof applies on the entire configuration space and uniformly in \(m\ge0\).

## Degree penalty

Suppose a nonnegative representation label \(p_\lambda\) obeys

\[
C_\lambda\le2p_\lambda^2+(N-2)p_\lambda.
\tag{18}
\]

For example, the [cross-excitation Casimir estimate](cluster-charge-control.md#casimir-estimate) and the [degree penalty in the Gauss heat comparison](two-block-gauss-heat.md) provide such labels. If those sources supply a larger joint residual Casimir, its bound also implies (18) for each constituent internal block. This subsection uses only (18), not a charged-to-singlet trace comparison.

The optimized constant in (5) is

\[
c_\lambda=
\left(\frac{351\pi}{1024}\right)^{1/3}
\left(\frac{C_\lambda+\sqrt{ndC_\lambda}}{N}\right)^{1/3}.
\]

Using \(n\le N\), \(N\ge2\), and (18), one has
\(\sqrt{ndC_\lambda}/N\le\sqrt{2N}\,p_\lambda+N\sqrt{p_\lambda}\). Subadditivity of the cube root and the bound \((351\pi/1024)^{1/3}<3/2\) then give the conservative estimate

\[
c_\lambda\le
3N^{-1/3}p_\lambda^{2/3}
+3N^{1/6}p_\lambda^{1/3}
+2N^{1/3}p_\lambda^{1/6}.
\tag{19}
\]

For any \(s>0\), allocate \(sp_\lambda/3\) to each of the three terms. Maximizing the three remaining scalar functions of \(p_\lambda\ge0\) yields

\[
c_\lambda\le sp_\lambda+R_N(s),
\qquad
R_N(s)=\frac{36}{Ns^2}
+\frac{2\sqrt3\,N^{1/4}}{\sqrt s}
+\frac53N^{2/5}s^{-1/5}.
\tag{20}
\]

On the exact direct sum of the charged multiplicity spaces, let \(\mathcal P\) act by \(p_\lambda\) and let \(\mathcal D_I\) act by \(D_I\) in each summand. Equations (6) and (20) imply, for \(g>0\) and \(0<a\le1/2\),

\[
\begin{aligned}
H_m+g\mathcal P-a|\mathcal D_I|
&\ge(1-2a)H_m-2aR_N\!\left(\frac g{2a}\right),\\
H_m+g\mathcal P-a|\mathcal D_I|
&\ge(1-2a)H_m+\frac g2\mathcal P
-2aR_N\!\left(\frac g{4a}\right).
\end{aligned}
\tag{21}
\]

These are forms on the intersection of the \(H_m\) and \(\mathcal P\) form domains. For \(a<1/2\), the second estimate also shows that the subtraction is a relatively form-bounded perturbation of \(H_m+g\mathcal P\), with relative bound at most \(\max\{2a,1/2\}<1\); thus the resulting form is closed. At fixed \(a,g\), the displayed scalar loss is \(O(N^{2/5})\), uniformly in amplitude and mass. This absorbs a charge-aligned linear potential while retaining a positive excitation penalty. It does not change a charged sector into a singlet sector.

## Scope

The result controls an actual charge-aligned linear potential, with an error depending on the external Casimir and the ambient kinetic coefficient. For example, \(C_{\rm adj}=2n\); when \(N=n\), the displayed optimized scalar error is \(O(n^{1/3})\). No fermion vacuum projection, amplitude cutoff, scalar path positivity, or singlet trace replacement occurs.

At a commuting configuration the operators \(D_I\) restrict on each external weight to the corresponding scalar Cartan pairings. The estimate therefore controls nonzero-weight amplitude directions. External zero-weight channels can remain in the valleys, so it does not prove an amplitude-independent upper bound for a charged heat trace by the singlet heat trace. It also does not supply a charge-aligned force in any separate physical geometric comparison. In particular, it does not remove the unresolved full-amplitude step in the [bounded-domain comparison](bounded-charge-singlet.md).

## Validation

The [complete independent review](charge-amplitude-control-review.md) passed all twenty-one equations, including the supercharge localization, charged-core equivariance, one-adjoint Clifford Casimir, conservative Fourier constant, degree-penalty corollary, and form closure. A second independent full-source audit reached the same verdict. The independent derivative calculation also obtained a smaller commutator coefficient; the simpler verified \(13\pi/64\) is retained here.
