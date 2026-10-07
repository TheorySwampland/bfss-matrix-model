# Localization review

Lacia independently reviewed the oscillator localization remainder and form-domain passage in [rank-pressure19.md](rank-pressure19.md), against the complete derivation in [planar-variational-route.md](../work/planar-variational-route.md). Lacia first read the full [entry](../ENTRY.md) and full [prescribed problem](../input/problem.md). This review does not use `AGENTS2.md`, change the canonical research note, or assess the separate Gram amplification hypothesis.

**Verdict.** No mathematical flaw was found in the estimate \(\|\mathcal R\|\le C_m/N\), its uniformity for \(K\ge2\), \(N\ge2\), or the localization identity used in the spectral-isometry energy bound. The form-domain justification can be stated explicitly without assuming that the finite Hermite span is a form core.

## Occupation estimate

Write \(d=N^2-1\), \(D=9d\), \(Q=P^2/(2N)+Nr^2/2-D/2\), and \(W=KN^2\). The kinetic and scalar mass terms have occupation bandwidth at most two, the Yukawa term has bandwidth at most one, and the quartic term has bandwidth at most four. Thus \(\Pi_nH\Pi_\ell=0\) whenever \(|n-\ell|>4\), including after singlet restriction.

For the Lipschitz cutoffs in the reviewed note, the exact block identity is

\[
\Pi_n\mathcal R\Pi_\ell
=-\frac12\bigl[(f_n-f_\ell)^2+(g_n-g_\ell)^2\bigr]\Pi_nH\Pi_\ell.
\]

The multiplier is bounded by \(C/W^2\) on the nine possible occupation diagonals. A nonzero block has both indices in \([W-4,2W+4]\): below \(W\) both cutoff values are constant, above \(2W\) both are constant, and the bandwidth bounds the distance from the transition interval.

The established compression estimate is

\[
\|P_LHP_L\|
\le C_m\left[L+N^2+\frac{(L+N^2)^2}{N}\right].
\]

Its quartic part follows from \(0\le V\le Nr^4\) and the radial estimate

\[
\|r^2P_L\|
\le\frac2N\sqrt{(L+D/2)^2+D/2}.
\]

The latter follows by expanding \(\|(T+Nr^2/2)\psi\|^2\) and using

\[
2\operatorname{Re}\langle T\psi,(Nr^2/2)\psi\rangle
=\frac12\int r^2|\nabla\psi|^2-\frac D2\|\psi\|^2.
\]

The compressed Yukawa norm is bounded by \(C\sqrt{d(L+D)}\), and the remaining terms by \(C_m(L+D)\). These establish the displayed compression estimate with the stated rank dependence.

Each individual occupation diagonal is an orthogonal direct sum of blocks, so its norm is bounded by its largest block norm. Summing the nine diagonals gives

\[
\begin{aligned}
\|\mathcal R\|
&\le\frac{C}{W^2}\|P_{2W+4}HP_{2W+4}\|\\
&\le\frac{C_m}{W^2}\left[W+N^2+\frac{(W+N^2)^2}{N}\right]
\le\frac{C_m'}N,
\qquad K\ge2,\ N\ge2.
\end{aligned}
\]

The constants are independent of \(K,N\); dependence on the fixed positive mass and fixed cutoff function is allowed. The same estimate holds on the exact singlet space because the cutoff and Hamiltonian commute with gauge action.

## Domain identity

Every finite invariant Hermite combination belongs to \(D(H_N)\): multiplying by smooth invariant radial compact cutoffs gives graph convergence for the polynomial differential expression, since the vector and every derivative have Gaussian decay. Such a vector also belongs to \(D(r^2)\), and hence to \(D(H_{N,m})\) by the defining Friedrichs form sum and its representation theorem.

Set \(H=H_{N,m}\) and \(h=g-1\). Both \(f\) and \(h\) are bounded self-adjoint finite-rank operators with range in \(D(H)\). Therefore \(Hf\) and \(Hh\) are bounded finite-rank operators on the Hilbert space. The operators \(fH\) and \(hH\), initially defined on \(D(H)\), extend boundedly as \((Hf)^*\) and \((Hh)^*\).

In particular, \(f\) and \(g=1+h\) preserve both \(D(H)\) and the form domain \(\mathcal Q(H)\). On \(D(H)\), algebra gives

\[
fHf+gHg-H=fHf+Hh+hH+hHh.
\]

The right-hand side is a bounded self-adjoint finite-rank operator. Denote it by \(\mathcal R\). The occupation blocks may be calculated on the dense finite Hermite span, where the polynomial expression acts directly, and therefore identify this bounded operator with the remainder estimated above.

For every \(v\in\mathcal Q(H)\), the corresponding exact quadratic-form identity is

\[
q_H[fv]+q_H[gv]=q_H[v]+\langle v,\mathcal Rv\rangle.
\]

This follows directly by expanding \(g=1+h\) in the form, using \(hv\in D(H)\) to express the cross term through \(Hh\). It does not require a separate assertion that the finite Hermite span is a form core.

## Spectral consequence

The source space \(\operatorname{Ran}F_u\) lies in \(D(H)\), since its spectral support is bounded, and is finite dimensional by compact resolvent. The oscillator form bound implies \(F_uf^2F_u\ge(1-a_m(u)/K)F_u\). Thus its inverse square root is well defined on the source whenever \(K>a_m(u)\).

The preceding form identity and positivity of \(H\) on singlets give \(q_H[fv]\le q_H[v]+\langle v,\mathcal Rv\rangle\). Substituting \(v=B^{-1/2}\xi\), \(\xi\in\operatorname{Ran}F_u\), yields exactly the energy bound (7) in [rank-pressure19.md](rank-pressure19.md). All image vectors are finite invariant Hermite combinations. No commutation between \(F_u\) and \(Q\) is needed.

This review validates the localization and domain steps only. It supplies no rank-changing synthesis map and does not resolve pressure convergence, energy convergence, mass removal, or the requested low-temperature coefficient.
