# Interface fermion contraction

This new root calculation seeks to sharpen only the color contraction in [ordered fermion dressing](../work/ordered-fermion-dressing.md), replacing its \(N^2-1\) cost by the interface size \(pq\). The already reviewed acute rotation and common Fourier filter are unchanged and need not be audited again. The sharper rank factor matters for arbitrary split trees, because the sum of \(pq\) over a binary tree telescopes to half the difference between the root rank squared and the sum of leaf rank squares.

## Single species coupling

Let \(Q_a\) be the color generator on one adjoint Majorana spin representation of \(SU(n)\), normalized by \(\operatorname{Tr}_{\mathbb C^n}(t_at_b)=\delta_{ab}\). Every weight of that spin representation is a half-sum of signed positive roots. Thus each component of every weight, and in particular every dominant highest weight \(\mu\), lies in \([-(n-1)/2,(n-1)/2]\).

The fundamental minuscule tensor rule says that each irreducible summand of \(V_\mu\otimes\mathbb C^n\) has highest weight \(\mu+\epsilon_i-\mathbf1/n\), when this weight is dominant. The Casimir formula \(C(\lambda)=\langle\lambda,\lambda+2\rho\rangle\), with \(\rho_i=(n+1-2i)/2\), makes the eigenvalue of \(\sum_aQ_a\otimes t_a\) equal to

\[
\frac{C(\mu+\epsilon_i-\mathbf1/n)-C(\mu)-C({\rm fund})}{2}
=\mu_i+1-i.
\]

For the dual fundamental, the corresponding eigenvalue is \(-\mu_i+i-n\). Therefore on the entire spin representation, including its multiplicities,

\[
\left\|\sum_aQ_a\otimes t_a\right\|,
\quad
\left\|\sum_aQ_a\otimes(-t_a^{\mathsf T})\right\|
\le\frac32(n-1).
\]

This is the only new representation-theoretic input; its normalization and use for all spin summands need an independent check. A self-contained short justification of the minuscule rule would be preferable to a new external dependency.

On \(\Lambda^\ell\mathbb C^n\), the current is the sum of \(\ell\) fundamental currents. The triangle inequality gives the preceding norm times \(\ell\). The \(SU(n)\) identity \(\Lambda^\ell\mathbb C^n\simeq\Lambda^{n-\ell}(\mathbb C^n)^*\) gives the dual bound times \(n-\ell\). Thus one species costs at most \(\tfrac32(n-1)\min(\ell,n-\ell)\). For \(16k\) species and arbitrary correlations,

\[
\left\|\sum_aQ_aJ_{0,a}\right\|
\le\frac32(n-1)(16k)\frac n2
=12nk(n-1).
\]

There is no assumption on particle number or fast excitation. The bound follows sector by sector in each species occupation, which commutes with these currents.

## Contracted current

At one spatial index, the established exact identity is

\[
T_{\alpha I}^2=\tfrac12\sum_aJ_{I,a}^2-\sum_aQ_aJ_{0,a}.
\]

The existing Fock Casimir proof, before weakening its polynomial, gives

\[
\sum_aJ_{I,a}^2\le8nk(n+8k)I.
\]

Combining this with the single-species coupling yields

\[
T_{\alpha I}^2\le nk(16n+32k-12)I.
\]

The left and right block contributions anticommute at fixed \(I\), since their slow Clifford coefficients anticommute and their fast currents commute. For \(n=p,k=q\) and the reverse block, their squares therefore sum to at most \(pq(48N-24)I\). The already checked relative-center term adds exactly the allowance \(32Npq\). Hence

\[
\|T_{\alpha I}^{\rm full}\|^2\le(80N-24)pq\le80Npq,
\qquad
\left\|\sum_IT_{\alpha I}^{\rm full}\right\|^2\le6480Npq.
\]

The unchanged ordered common-filter variation squared is \(96/r^2\). Its supercharge normalization is \(1/N\), so the proposed all-state improvement is

\[
\frac1{16}\sum_\alpha\mathcal L_\alpha^*\mathcal L_\alpha
\le622080\frac{pq}{r^2}I.
\]

The coherent child comparison would then retain \(\theta H_{{\rm ch},m}\) at cost \(\theta\,622080pq/[(1-\theta)r^2]\). The original \(d\)-bound remains a valid completed result regardless of this refinement's review outcome. Do not edit that source while reviewing this calculation. Record detailed findings in `msg/interface-fermion-review18.md`; root owns any eventual promotion.
