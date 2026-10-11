# Eigenfunction moment

Date: 2026-10-12. Status: exact conditional moment equivalence and exterior-gap decay; no unrestricted positive-energy decay theorem is established.

## Result

Write the physical BFSS Hamiltonian as $H=T+V_4+V_F$, with $T=-\Delta/2$, $V_4\geq0$ scalar, and $V_F$ a Hermitian matrix linear in $X$. Let $\rho=(1+|X|^2)^{1/2}$. For an $L^2$ eigenfunction $H\psi=E\psi$, the following conditions are equivalent:

* $\int\rho|\psi|^2<\infty$.
* The kinetic expectation $\langle T\rangle$ is finite.
* The quartic expectation $\langle V_4\rangle$ is finite.
* The absolute Yukawa expectation $\langle |V_F|\rangle$ is finite.
* $\psi$ belongs to the form domain of the bosonic operator $H_B=T+V_4$.

Thus the separate-expectation hypothesis in [global-matching-identity.md](global-matching-identity.md) is exactly a finite first spatial moment on eigenfunctions. It is weaker than the second moment $|X|\psi\in L^2$ used there for the position-fermion compression.

An exterior form gap in a reducing sector supplies exponential decay and hence these moments. It does not address unrestricted embedded positive energies or eigenvalues at a sector threshold. Neither the eigenvalue equation alone nor an available abstract Mourre theorem currently fills that gap.

## First-moment implication

Since the fermion space is finite dimensional, there is a rank-dependent constant $C_N$ such that $\|V_F(X)\|\leq C_N\rho$. Local elliptic regularity makes an eigenfunction smooth. For a real, compactly supported smooth scalar multiplier $f$, integration by parts gives

\[
\frac12\|\nabla(f\psi)\|^2+\int V_4f^2|\psi|^2
=E\|f\psi\|^2-\int f^2\psi^\dagger V_F\psi
+\frac12\int|\nabla f|^2|\psi|^2.
\tag{1}
\]

Use gauge-invariant radial cutoffs $\chi_R$, equal to one on $|X|\leq R$ and zero on $|X|\geq2R$, with $|\nabla\chi_R|\leq C/R$. If $\int\rho|\psi|^2$ is finite, the right side of (1) for $f=\chi_R$ is uniformly bounded. Fatou's lemma gives finite kinetic and quartic expectations, and the Yukawa bound gives its absolute expectation.

More generally, if $m\geq0$ and $\int\rho^m|\psi|^2<\infty$, set $f=\rho^{(m-1)/2}\chi_R$. The derivative term is bounded by $C_m\int\rho^{m-3}|\psi|^2$, uniformly in $R$. Equation (1), Fatou's lemma, and the derivative of $\rho^{(m-1)/2}$ give

\[
\int\rho^{m-1}\bigl(|\nabla\psi|^2+V_4|\psi|^2+
\psi^\dagger|V_F|\psi\bigr)<\infty.
\tag{2}
\]

In particular, $m=0$ gives an unconditional inverse-radius weighted energy estimate. It loses one power of radius and therefore does not itself produce a first moment. Further weighted identities are recorded separately in [weighted-moment-regularity.md](weighted-moment-regularity.md), and transverse localization is treated in [transverse-eigenfunction-localization.md](transverse-eigenfunction-localization.md).

## Bosonic converse

The normalization in the supplied [charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex) is $|X_I|^2=\operatorname{Tr}_N X_I^2$ and

\[
H_B=\frac12\sum_{J=1}^9p_J^2+
\frac14\sum_{I\ne J}|[X_I,X_J]|^2
=\sum_{I\ne J}\left(\frac{p_J^2}{16}+
\frac{|\operatorname{ad}(X_I)X_J|^2}{4}\right).
\]

For fixed $X_I$, the summand is a harmonic oscillator in $X_J$, possibly with zero frequencies. The elementary oscillator inequality, applied to each nonzero singular value of $\operatorname{ad}(X_I)$, gives

\[
\frac{p_J^2}{16}+\frac{|\operatorname{ad}(X_I)X_J|^2}{4}
\ \geq\ \frac18\operatorname{Tr}_{\mathfrak k}|\operatorname{ad}(X_I)|.
\]

There are eight choices of $J\ne I$. Moreover,
$\operatorname{Tr}_{\mathfrak k}(\operatorname{ad}(X)^*\operatorname{ad}(X))=2N|X|^2$ for traceless Hermitian $N$-by-$N$ matrices. Summing the oscillator inequalities yields the form inequality

\[
\boxed{H_B\geq\sum_{I=1}^9\operatorname{Tr}_{\mathfrak k}|\operatorname{ad}(X_I)|
\geq\sqrt{2N}\sum_{I=1}^9|X_I|
\geq\sqrt{2N}\,|X|.}
\tag{3}
\]

Consequently, finite bosonic form energy implies a finite first spatial moment. This bound is a form inequality, not a pointwise lower bound on $V_4$ along commuting matrices.

To obtain the equivalence with either separate bosonic expectation, use a fixed real unit-spinor charge $Q=K+B$. The supplied charge identities give $Q^2=H$ on the physical space, $K^2=T$, and $B^2=V_4$. Every eigenfunction belongs to $D(Q)$. If $K\psi\in L^2$, then $B\psi=Q\psi-K\psi\in L^2$ distributionally; if $B\psi\in L^2$, the reverse implication follows in the same way. The free Dirac operator $K$ and the polynomial multiplier $B$ have their usual maximal domains, so both implications are domain statements. Finite $T$ or finite $V_4$ therefore implies finite $H_B$.

Finally, if only $\langle|V_F|\rangle<\infty$ is assumed, (1) with $f=\chi_R$ again bounds both nonnegative bosonic terms, and (3) gives the first moment. These observations prove all stated equivalences. The same equivalence holds for vectors in the physical charge domain, using the charge cutoff identity instead of the eigenfunction identity.

## Exterior-gap decay

Let $\mathcal K$ be a reducing subspace containing $\psi$, preserved by the radial multipliers used below. Suppose that some $R_0$ and $\delta>0$ satisfy

\[
q_H[u]\geq(E+\delta)\|u\|^2
\tag{4}
\]

for every compactly supported physical form vector $u\in\mathcal K$ supported in $|X|>R_0$. Then

\[
e^{a\rho}\psi\in L^2\qquad\text{for every }0<a<\sqrt{2\delta}.
\tag{5}
\]

For completeness, choose radial $\eta$ vanishing on $|X|\leq R_0$ and equal to one beyond a larger radius, and let $F_L=a\min(\rho,L)$. Use smooth approximations to this Lipschitz weight if desired. Apply (1), or equivalently the charge-form IMS identity, with $f=\eta e^{F_L}\chi_R$. Equation (4) gives

\[
\delta\|f\psi\|^2\leq\frac12\int|\nabla f|^2|\psi|^2.
\]

For fixed $L$, $e^{F_L}$ is bounded, so the outer-cutoff contribution vanishes as $R\to\infty$. For every $\varepsilon>0$, the remaining derivative terms satisfy

\[
\delta\|\eta e^{F_L}\psi\|^2
\leq\frac{(1+\varepsilon)a^2}{2}\|\eta e^{F_L}\psi\|^2+C_{\varepsilon,a,\eta}\|\psi\|^2.
\]

The last constant is independent of $L$, since $\nabla\eta$ has compact support. Choose $\varepsilon$ so that $(1+\varepsilon)a^2/2<\delta$, absorb, and let $L\to\infty$. This proves (5) without prior separate kinetic or potential integrability. All polynomial spatial moments then follow, and (2) supplies all polynomially weighted separate energies.

The relevant input is the genuine exterior gap (4) for the actual sector Hamiltonian. Compact-resolvent sectors have arbitrarily large exterior gaps once the usual local compactness and IMS localization are used, and any strictly subthreshold sector eigenvalue has a positive gap. A hypothetical genuinely subthreshold SU(3) state would therefore meet the moment hypotheses. The argument supplies no such gap at the threshold itself. In the rank-$N\geq5$ sectors already shown to have essential spectrum $[0,\infty)$, it gives no decay conclusion at $E>0$.

## Abstract-theorem boundary

Vasy's many-body decay theorem assumes a scattering operator with suitable smooth, decaying coefficients on a blown-up radial compactification and product-type subsystem families. For a nonthreshold eigenvalue $\lambda$, its exponential weight is limited by the next threshold. BFSS has quartic and linear coefficients growing at radial infinity and transverse oscillator frequencies growing with cluster separation. Establishing a compatible parabolic or adiabatic reduction with the required estimates is an additional theorem; ordinary many-body scattering notation does not supply it. The cited result explicitly excludes threshold energies. See [Vasy, *Exponential decay of eigenfunctions in many-body type scattering with second order perturbations*, Theorem 1.1](https://arxiv.org/pdf/math/0204316).

Faupin–Møller–Skibsted's abstract regularity theorem starts with an eigenvector in $D(\mathcal N^{1/2})$, in addition to its commutator and Mourre hypotheses; further assumptions yield stronger $\mathcal N$ and conjugate-operator regularity. Taking $\mathcal N=H_B+1$ would therefore assume the missing bosonic form domain at the outset. Regularity in a conjugate operator also does not by itself equal a spatial moment. No verified BFSS package of these hypotheses is supplied here. See [Faupin–Møller–Skibsted, *Regularity of Bound States*, Theorems 2.5, 2.7, and 2.10](https://arxiv.org/pdf/1006.5871).

The unresolved eigenfunction-specific task is to prove the first moment, or an equivalent finite separate form expectation, for every possible positive BFSS eigenvalue including all cluster thresholds. The estimates above isolate that task but do not solve it.
