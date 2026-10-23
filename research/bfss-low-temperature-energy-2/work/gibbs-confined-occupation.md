# Gibbs confined occupation

The confined channel has an exact Gibbs-weighted occupation identity. Its physical Green operator also gives an exact formula for the actual CAR capture probability, with one signed defect retained explicitly. The defect is \(O(u)\) in normalized trace norm at source \(a=u/n\), but its Green amplification is not bounded by that estimate. A separate imaginary-time normalization makes the weighted channel trace-nonincreasing at small source; the resulting occupation formula contains an exponential survival weight.

These statements concern the actual full nine-direction effective operator. They do not establish a finite-source capture lower bound. The [entry](../ENTRY.md) was reread in full. The channel and free return identities are from [confined charge return](confined-charge-return.md), and the degree estimate used below is from [Clifford imaginary transport](clifford-imaginary-transport.md). The deductions below await independent review.

## Confined Green operator

Work on the adjoint multiplicity space. Write \(C=C_{\rm ad}\), and retain the confined-channel notation

\[
d=n^2-1,\qquad c_f=d/n,\qquad
\kappa=8c_f+n,\qquad q=8c_f/\kappa.
\]

Let

\[
K_\alpha=\frac1{\sqrt\kappa}P_{\rm ad}Q_\alpha P_{\rm ad},
\qquad
\mathcal E(X)=\sum_{\alpha=1}^{16}K_\alpha X K_\alpha,
\qquad
A=\frac1{16}\sum_\alpha S_\alpha S_\alpha^*.
\]

Every \(K_\alpha\) is Hermitian. The exact loss operator is

\[
\boxed{I-\mathcal E(I)=qA.}
\tag{1}
\]

The proved confined irreducibility implies that the positive Green operator

\[
\mathcal G=(I-\mathcal E)^{-1}
=\sum_{k\ge0}\mathcal E^k
\]

exists at every fixed rank. It is self-adjoint for the Hilbert–Schmidt pairing. Put \(H=\mathcal G(I)\), so the physical mean return time from a density \(\sigma\) is

\[
M(\sigma)=\operatorname{Tr}(H\sigma).
\]

Equation (1) gives \(q\mathcal G(A)=I\).

## Exact Gibbs transform

For \(a\ge0\), set

\[
F=e^{aC/2},\qquad Z=\operatorname{Tr}F^2,\qquad
\rho_a=F^2/Z,\qquad p(a)=\operatorname{Tr}(\rho_a A).
\]

The positive, normalized filtered exit state is

\[
\sigma_a=\frac{FAF}{Zp(a)}.
\tag{2}
\]

Define the completely positive similarity transform

\[
\mathcal J_F(X)=FXF,\qquad
\mathcal E_a=\mathcal J_F\mathcal E\mathcal J_F^{-1}.
\]

Its Kraus operators are \(FK_\alpha F^{-1}\). Similarity preserves its spectral radius, and therefore

\[
\boxed{
\sum_{k\ge0}\mathcal E_a^k(\sigma_a)
=\frac{\rho_a}{q p(a)}.
}
\tag{3}
\]

The terms in (3) are positive. However, \(\mathcal E_a\) need not be trace-nonincreasing. In particular, the reciprocal capture \(1/[q p(a)]\) is not yet a mean return time for a physical detection process.

## Retained signed defect

The exact obstruction to that interpretation is

\[
\boxed{
R_a=\mathcal E(F^2)-F\mathcal E(I)F
=\sum_\alpha[K_\alpha F,FK_\alpha],
\qquad \operatorname{Tr}R_a=0.
}
\tag{4}
\]

Indeed,

\[
I-\mathcal E_a^*(I)=qA-F^{-1}R_aF^{-1}.
\tag{5}
\]

Neither sign of the second term is assumed. Applying the physical Green operator to

\[
(I-\mathcal E)(F^2)=qFAF-R_a
\]

gives the positive occupation identity with its signed correction:

\[
\boxed{
q\mathcal G(FAF)=F^2+\mathcal G(R_a).
}
\tag{6}
\]

Consequently, with

\[
M_a=M(\sigma_a),\qquad
\delta_a=\frac{\operatorname{Tr}(H R_a)}Z,
\]

the actual capture obeys

\[
\boxed{
q p(a)M_a=1+\delta_a,\qquad
p(a)=\frac{1+\delta_a}{qM_a},\qquad \delta_a>-1.
}
\tag{7}
\]

At zero source, \(R_0=0\), \(\sigma_0=A/m_0\), and \(M_0=m_{\rm ad}/(qm_0)\). Equation (7) then recovers \(p(0)=m_0/m_{\rm ad}\). At positive source, even a polynomial bound on \(M_a\) would still require a lower bound on \(1+\delta_a\). The free return formula does not eliminate this factor.

### First source variation

There is a further exact cancellation for the actual operator. The confined channel is covariant under the full flavor \(\operatorname{Spin}(16)\), because it sums all sixteen \(Q_\alpha\). Hence \(A\) and \(H\) are flavor invariant. The established [flavor twirl](effective-color-structure.md#flavor-centering) gives, on the adjoint sector,

\[
\mathcal T_{16}(C)=\mu_{\rm ad}I,\qquad
\mu_{\rm ad}=\frac{192}{5}nd-\frac65n.
\]

For every flavor-invariant operator \(Y\), it follows that
\(\operatorname{Tr}(YC)=\mu_{\rm ad}\operatorname{Tr}Y\). Applying this to the first derivatives of \(Z\), \(\operatorname{Tr}(Ae^{aC})\), and \(\operatorname{Tr}(HFAF)\), with cyclicity for the last expression, proves

\[
\boxed{
p'(0)=M_a'\big|_{a=0}=\delta_a'\big|_{a=0}=0.
}
\tag{7a}
\]

The last identity also follows by twirling
\(R'_0=\mathcal E(C)-\{C,\mathcal E(I)\}/2\), whose flavor twirl vanishes. Higher variations contain products of the centered \(C-\mu_{\rm ad}\) with the Green operator. Equation (7a) does not bound those finite-source terms.

There is also a bounded second variation of the capture logarithm at physical source. In this paragraph, \(C\) denotes the full Fock operator before sector restriction. Let \(\Phi(X)=(16d)^{-1}\sum_j\gamma_jX\gamma_j\) be the full Majorana channel, and define

\[
D_C=\frac1{16d}\sum_j[C,\gamma_j]^*[C,\gamma_j],
\qquad 0\le D_C\le793800n^2I.
\]

The last bound follows from the individual commutator estimate in [thermal energy frame](thermal-energy-frame.md). The exact affine identity \(\Phi(C)=(1-1/(2d))C+18nI\) gives the product rule

\[
\Phi(C^2)=\left(1-\frac1d\right)C^2+36nC+D_C.
\tag{7b}
\]

The numerator is \(Zp(a)=\operatorname{Tr}_0\Phi(e^{aC})\). Write \(v_0,v_{\rm ad}\) for the free sector variances of \(C\), and \(\langle\cdot\rangle_0\) for normalized free singlet trace. Subtracting the numerator and denominator variances in (7b) yields

\[
\boxed{
(\log p)''(0)
=\left(1-\frac1d\right)v_0-v_{\rm ad}
+\langle D_C\rangle_0-\frac{36}{25}n^2
=O(n^2).
}
\tag{7c}
\]

Here the scalar term uses \(\mu_0/(2d)-18n=6n/5\). The order estimate uses the established [adjoint variance comparison](adjoint-effective-variance.md), \(v_0=O(n^4)\) and \(v_{\rm ad}-v_0=O(n^2)\). Thus \(\partial_u^2\log p(u/n)|_{u=0}=O(1)\). This is a source derivative at zero; no uniform nonzero-source remainder follows from it.

## Trace-norm estimate

The confined commutator estimate gives

\[
\sum_\alpha[C,K_\alpha]^*[C,K_\alpha]
\le K_0^2n^2 I,
\qquad K_0=\frac{2736}{\sqrt7}.
\tag{8}
\]

For completeness, each summand has norm at most
\(684^2 n^3/\kappa\), and \(\kappa\ge7n\), which proves (8).

Put

\[
D_a=\sum_\alpha\|[K_\alpha,F]\|_{\rm HS}^2.
\]

In an eigenbasis of \(C\), the scalar inequality

\[
\left(e^{ax/2}-e^{ay/2}\right)^2
\le\frac{a^2}{8}(x-y)^2(e^{ax}+e^{ay})
\]

follows by integrating the exponential derivative and applying Cauchy–Schwarz and convexity. Hermiticity of each \(K_\alpha\) then yields

\[
\boxed{
D_a\le\frac{a^2}{4}\operatorname{Tr}
e^{aC}\sum_\alpha[C,K_\alpha]^*[C,K_\alpha]
\le\frac{a^2 K_0^2n^2}{4}Z.
}
\tag{9}
\]

Write \(D_\alpha=K_\alpha F-FK_\alpha\). Equation (4) is
\(R_a=\sum_\alpha[D_\alpha,FK_\alpha]\). Schatten Cauchy–Schwarz therefore gives

\[
\begin{aligned}
\|R_a\|_1
&\le2\sqrt{D_a}\,
\sqrt{\operatorname{Tr}F^2\mathcal E(I)}\\
&\le2\sqrt{D_aZ}.
\end{aligned}
\]

Thus an unconditional bound in the actual Gibbs weight is

\[
\boxed{\frac{\|R_a\|_1}{Z}\le K_0an=K_0u,
\qquad a=u/n.}
\tag{10}
\]

The factor in (7) involves \(H\), not the identity. Equation (10) bounds
\(|\delta_a|\) only by \(K_0u\|H\|\); a stronger estimate on the signed pairing is still needed.

For a finite horizon, put \(\mathcal G_T=\sum_{k=0}^{T-1}\mathcal E^k\). The exact version of (6) is

\[
q\mathcal G_T(FAF)=F^2-\mathcal E^T(F^2)+\mathcal G_T(R_a).
\tag{11}
\]

Since \(\mathcal E\) is trace-nonincreasing, its powers contract the trace norm of Hermitian operators. Therefore

\[
\frac{\|\mathcal G_T(R_a)\|_1}{Z}\le T K_0u.
\tag{12}
\]

This identifies the error in a truncated physical-occupation comparison without replacing it by a positive source.

## Positive Dirichlet decomposition

The same quantities have the exact positive decomposition

\[
\boxed{
\operatorname{Tr}\bigl[F(I-\mathcal E)(F)\bigr]
=qZp(a)+\frac12D_a.
}
\tag{13}
\]

To check it, expand the squared commutators and use
\(\sum_\alpha K_\alpha^2=I-qA\). The absorption term and the internal mixing term are separate and nonnegative.

If \(\lambda_n=\lambda_{\min}(I-\mathcal E)\) in Hilbert–Schmidt space, (9)–(13) imply

\[
q p(u/n)\ge\lambda_n-\frac{K_0^2u^2}{8}.
\tag{14}
\]

This does not produce a fixed-source lower bound. Testing the Rayleigh quotient with the identity gives
\(\lambda_n\le q m_0/m_{\rm ad}=\Theta(n^{-2})\), whereas the established mixing allowance in (14) is of order \(u^2\).

## Small-source physical normalization

There is a useful physical normalization of (3). Stack the surviving Kraus operators into

\[
K:v\longmapsto(K_1v,\ldots,K_{16}v),
\qquad K^*K=I-qA\le I.
\]

This is a degree-one Clifford operator with matrix coefficients. The carrier projections commute with every fermionic Casimir. The spectral-band and nested-commutator proof of [Clifford imaginary transport](clifford-imaginary-transport.md#degree-and-nested-commutator) consequently applies to this rectangular operator, using the direct-sum energy on its codomain. For \(a=u/n\) and \(0\le u<1/954\), it gives

\[
\left\|
(I_{16}\otimes F)K F^{-1}
\right\|^2\le(1-954u)^{-1}.
\]

Set \(s_u=1-954u\). Then

\[
\boxed{\widehat{\mathcal E}_a=s_u\mathcal E_a
\quad\text{is completely positive and trace-nonincreasing}.}
\tag{15}
\]

Equation (3) becomes

\[
\boxed{
\sum_{k\ge0}s_u^{-k}\widehat{\mathcal E}_a^k(\sigma_a)
=\frac{\rho_a}{q p(a)}.
}
\tag{16}
\]

Thus the reciprocal capture is an exponentially weighted survival sum for a physical substochastic process. A bound on its ordinary mean survival time does not bound the sum in (16). No uniform exponential-moment bound is asserted.

## Remaining input

The exact physical formula (7) reduces capture to a return time and a signed Green pairing. The exact transformed formula (16) reduces it to a weighted survival sum. Both retain the actual Gibbs density of the full \(C\).

The current algebraic reachability theorem supplies open words of length \(<n^2\), with no quantitative coefficient bound. Dividing such a word into shorter blocks does not reduce its total imaginary-time degree cost and does not force an intermediate visit to the CAR image. No subquadratic word coverage or subexponential Gibbs capture is established here.
