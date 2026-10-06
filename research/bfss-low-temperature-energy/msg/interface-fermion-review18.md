# Interface fermion contraction review

Lacia independently checked the new representation-theoretic argument and every new constant in [interface fermion contraction](interface-fermion-derivation18.md). The already reviewed [ordered dressing](../work/ordered-fermion-dressing.md), including its common filter, is used as a proved dependency. The earlier [block dressing](../work/block-fermion-dressing.md) supplies the exact contracted-square identity and the stated exterior-Fock Casimir bound. Their settled audits were not repeated. The complete entry, problem, and continuation instruction were read in the preceding ordered-dressing audit.

A separate [independent representation check](interface-fermion-representation-check18.md) passes the spin-weight bound, both fundamental and dual eigenvalues, and the complete multiple-species estimate. It independently obtains the same elementary highest-component proof given below.

**Verdict: passed.** The new all-state estimate is

\[
\frac1{16}\sum_\alpha\mathcal L_\alpha^*\mathcal L_\alpha
\le622080\frac{pq}{r^2}I.
\]

It is valid on the complete slow and fast fermion space, including arbitrary correlations and finite spectator factors. The proposed coherent child comparison follows with the same previously proved domain scope. No numerical or representation-normalization correction is needed. The minuscule theorem can be removed as an external dependency: the elementary highest-component argument below proves all the tensor-product information actually needed.

## Spin weight

Use the usual trace-zero coordinates \(\mu=(\mu_1,\ldots,\mu_n)\) on the weight space of \(SU(n)\), with roots \(\epsilon_i-\epsilon_j\). In the normalization \(\operatorname{Tr}(t_at_b)=\delta_{ab}\), these roots have squared length \(2\), and

\[
\rho_i=\frac{n+1-2i}{2},
\qquad C(\lambda)=\langle\lambda,\lambda+2\rho\rangle,
\qquad C({\rm fund})=\frac{n^2-1}{n}.
\]

The adjoint real representation decomposes under a maximal torus into one real two-plane for each positive root and a fixed Cartan space. In its Clifford spin representation, the commuting generator on a root plane has the two weights \(\pm\alpha/2\). The fixed Cartan directions only add multiplicity. Thus every spin weight is a half-sum of signed positive roots. For any coordinate \(i\), exactly \(n-1\) positive roots involve that coordinate, each contributing \(\pm1/2\). Therefore every weight, and in particular every highest weight of an irreducible summand, satisfies

\[
-\frac{n-1}{2}\le\mu_i\le\frac{n-1}{2}.
\]

This applies to the actual slow Clifford representation restricted to the single Majorana species: its remaining slow degrees of freedom contribute multiplicities, not new weights for these color generators. The trivial case \(n=1\) has no color generators and is treated by the same zero bound.

## Elementary tensor argument

Let \(V_\mu\) be any irreducible summand of the spin representation, and write

\[
\nu_i=\epsilon_i-\mathbf1/n.
\]

Only the necessity of the possible tensor highest weights is required; their multiplicities and a complete tensor decomposition are unnecessary.

Choose upper-triangular matrix units \(E_{ab}\), \(a<b\), as the positive-root generators. Let \(w\) be a highest-weight vector of an irreducible summand in \(V_\mu\otimes\mathbb C^n\), with total weight \(\lambda\), and write \(w=\sum_i v_i\otimes e_i\). Choose the largest index \(i\) for which \(v_i\ne0\). The coefficient of \(e_i\) in \(E_{ab}w=0\) is

\[
E_{ab}v_i+\delta_{ai}v_b=0.
\]

If \(a=i\), then \(b>i\) and \(v_b=0\). Hence \(v_i\) is annihilated by every positive-root generator. Because \(V_\mu\) is irreducible, this nonzero vector has weight \(\mu\). Its tensor weight is consequently

\[
\lambda=\mu+\nu_i.
\]

For the dual fundamental, use the dual basis \(e_i^*\), on which \(E_{ab}e_i^*=-\delta_{ai}e_b^*\). Choose the smallest index with nonzero coefficient in a highest-weight vector. The coefficient equation becomes

\[
E_{ab}v_i-\delta_{bi}v_a=0.
\]

When \(b=i\), the coefficient \(v_a\) vanishes because \(a<i\). Thus \(v_i\) again has weight \(\mu\), and now

\[
\lambda=\mu-\nu_i.
\]

These two arguments prove the necessary portion of the minuscule rule directly. Every resulting \(\lambda\) is of course dominant because it is an actual highest weight. No converse assertion is used.

## Coupling eigenvalue

On \(V_\mu\otimes\mathbb C^n\), the invariant coupling \(\Omega=\sum_aQ_a\otimes t_a\) is half the difference of the total and separate quadratic Casimirs. On a summand of highest weight \(\mu+\nu_i\),

\[
\begin{aligned}
2\Omega
&=C(\mu+\nu_i)-C(\mu)-C({\rm fund})\\
&=2\mu_i+2\rho_i+\left(1-\frac1n\right)-\left(n-\frac1n\right)\\
&=2(\mu_i+1-i).
\end{aligned}
\]

For the dual generators \(-t_a^{\mathsf T}\), the same calculation with \(-\nu_i\) gives the eigenvalue \(-\mu_i+i-n\). Both families lie in

\[
\left[-\frac32(n-1),\frac12(n-1)\right].
\]

Since the generators are Hermitian, these are spectral bounds for self-adjoint couplings, and in particular

\[
\left\|\sum_aQ_a\otimes t_a\right\|,
\qquad
\left\|\sum_aQ_a\otimes(-t_a^{\mathsf T})\right\|
\le B_n,
\qquad B_n=\frac32(n-1).
\]

The calculation is valid separately on every spin irreducible and unchanged by multiplicities. It therefore proves the claimed bound on the entire slow factor.

## Exterior species and correlation

On the sector \(\Lambda^\ell\mathbb C^n\), the species current is the restriction of the sum of \(\ell\) fundamental currents. Consequently its coupling to the same slow \(Q_a\) is a sum of \(\ell\) operators of norm at most \(B_n\). The triangle inequality gives \(B_n\ell\), with no need for those operators to commute.

The determinant representation is trivial for \(SU(n)\), so the invariant exterior pairing gives

\[
\Lambda^\ell\mathbb C^n\simeq\Lambda^{n-\ell}(\mathbb C^n)^*.
\]

Applying the dual bound gives \(B_n(n-\ell)\). Thus the cost of one species is at most \(B_n\min(\ell,n-\ell)\); the same statement holds when the species is initially dual.

For one block of rank \(n\), with partner rank \(k\), the cross one-particle representation consists of \(16k\) such species. The species number operators commute with \(J_{0,a}\), so their joint occupation sectors reduce \(\sum_aQ_aJ_{0,a}\). On a sector with occupations \(\ell_s\),

\[
\left\|\sum_aQ_aJ_{0,a}\right\|
\le B_n\sum_{s=1}^{16k}\min(\ell_s,n-\ell_s)
\le\frac32(n-1)(16k)\frac n2
=12nk(n-1).
\]

For odd \(n\), replacing \(n/2\) by \(\lfloor n/2\rfloor\) would slightly improve the estimate, but the displayed source bound is valid. The shared slow factor and arbitrary correlations cause no problem: each norm estimate holds on the entire tensor product, and only the operator triangle inequality and a reducing-sector decomposition are used. Coherences between occupation sectors also obey the same uniform operator bound.

## Contracted current and constant

The inherited exact identity and unweakened current Casimir estimate give

\[
\begin{aligned}
T_{\alpha I}^2
&=\frac12\sum_aJ_{I,a}^2-\sum_aQ_aJ_{0,a}\\
&\le4nk(n+8k)+12nk(n-1)\\
&=nk(16n+32k-12).
\end{aligned}
\]

The factor \(8nk(n+8k)\) before the half is the earlier Casimir estimate for the two \(8k\)-species eigenspaces of \(\Gamma^I\), before its replacement by a coarser rank bound.

At fixed \(I\), the two block contributions anticommute by the already established Clifford and commuting-current argument. Adding the bound for \((n,k)=(p,q)\) and \((q,p)\) gives

\[
pq\bigl[(16p+32q-12)+(16q+32p-12)\bigr]
=(48N-24)pq.
\]

The independently checked relative-center contribution adds the allowance \(32Npq\) to the squared bound. Therefore

\[
\|T_{\alpha I}^{\rm full}\|^2
\le(80N-24)pq\le80Npq,
\]

and the nine-term spatial row inequality gives

\[
\left\|\sum_I T_{\alpha I}^{\rm full}\right\|^2
\le9\sum_I\|T_{\alpha I}^{\rm full}\|^2
\le6480Npq.
\]

No anticommutation across distinct spatial indices is assumed. Rank-one blocks remain valid: their traceless contribution vanishes, and the corresponding upper polynomial remains nonnegative.

The proved ordered filter has squared coefficient variation at most \(96/r^2\), and the supercharge correction has squared normalization \(1/N\). Thus the final constant is exactly

\[
\frac1N\frac{96}{r^2}(6480Npq)
=622080\frac{pq}{r^2}.
\]

This establishes the claimed all-state improvement, without a particle-number or excitation-energy assumption.

## Coherent consequence and scope

The existing complete-supercharge argument applies with the new bound and gives, for \(0<\theta<1\),

\[
q_{H_{{\rm ch},m}}[\mathcal U f]
\ge\theta q_{H_{{\rm ch},m}}[f]
-\frac\theta{1-\theta}\,622080\frac{pq}{r^2}\|f\|^2.
\]

Its closed-form domain statement is exactly the already proved one: any open ordered Dirichlet domain with fixed positive gap \(r\), or the specified weighted core closure if the gap approaches zero. The refinement changes the scalar rank factor, not the reference polarization, filter, residual-charge statement, or domain argument.

The binary-tree identity motivating the refinement is correct: summing \(n^2-p^2-q^2=2pq\) over internal vertices cancels all intermediate squared ranks. This arithmetic observation does not itself compose the unitary dressings or prove a multiscale heat comparison. The result remains a fermion ingredient and establishes none of the requested thermal limits on its own.

## Canonical transcription check

The root subsequently incorporated this refinement into [ordered fermion dressing](../work/ordered-fermion-dressing.md), retaining its twenty-four equation tags. Lacia checked the new representation argument and the propagated rank factors only, without reauditing the settled filter or domain proof. The highest-component argument, both Casimir eigenvalues, the sectorwise species estimate, and equation (16) are faithful to the passed derivation. Equations (9), (18), (19), (21), and (22), together with the near-zero-gap weighted remainder, consistently use \(h=pq\), bare constant \(6480\), and final constant \(622080\). No stale \(N^2-1\) rank factor or \(629856\) constant remains in the final theorem. The occupation-dependent intermediate coupling bound is understood on each reducing species-number sector; its uniform \(12nk(n-1)\) endpoint is the claimed full-space statement. The matching [canonical review](../work/ordered-fermion-dressing-review.md) now describes the final \(pq\) theorem. No source correction is required.
