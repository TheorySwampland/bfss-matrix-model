# Deleted-charge entropy check

The complete nineteen-equation [deleted-corner charge shape](../work/deleted-corner-charge-shape.md), the retained entropy correction in equation (6) of [fine pinned rank comparison](../work/fine-pinned-rank-comparison.md), and the completed [joint instrument](pinned-yukawa-joint-gram18.md) with its [independent check](pinned-yukawa-joint-gram-check18.md) were read. The proposed charge-support count and its countable entropy consequence pass. The complete eighteen-equation [charge-entropy assembly](pinned-yukawa-charge-entropy18.md) was subsequently read and passes the source audit below. These statements apply to the new actual joint branches directly; preservation of the original charge law is unnecessary.

Fix \(N>n\ge2\), \(k=N-n\), and put \(p=9k\), \(f=8k\), \(d=N^2-1\), \(d_n=n^2-1\). The conclusion is uniform in \(N\) for fixed deleted rank \(k\), mass, and compact positive inverse-temperature interval. This file is the sole owned output of the check; no completed source is changed.

## Physical support

Let \(\mathscr S_{n,p,f}\) be the set of decreasing integral vectors \(\lambda\in\mathbb Z^n\) satisfying

\[
\sum_i\lambda_i=0,\qquad
\#\{i:\lambda_i>f\}\le p,\qquad
\#\{i:\lambda_i<-f\}\le p,
\qquad
L_f(\lambda)=\sum_i(|\lambda_i|-f)_+.
\tag{1}
\]

Every corner charge of a state supported on the full rank-\(N\) singlet space belongs to this set. This is the shape source's boundary representation argument together with its continuous relative-center constraint. The latter fixes an actual integral zero-sum \(U(n)\) highest weight. No determinant shift is made after restricting to \(SU(n)\). Mere invariance of an ambient density matrix under gauge conjugation would not supply this support condition.

Equation (11) of the shape source is valid already at threshold \(s=f=8k\). In each boundary representation and cross-boson occupation sector it gives \(L_f(\lambda)\le Q_{AB}\). The corner pairs with the conjugate boundary charge, and \(L_f\) is invariant under conjugation. Hence every full physical state \(\sigma\) satisfies the positive-form inequality

\[
\operatorname{Tr}\sigma\,\widehat L_f
\le\operatorname{Tr}\sigma\,Q_{AB}
\le\operatorname{Tr}\sigma\,Q_B,\qquad
\widehat L_f=\sum_\lambda L_f(\lambda)P_\lambda^A.
\tag{2}
\]

This uses the underlying support proof at \(s=f\), not a substitution \(q=k\) into a carrier construction requiring \(q\ge\lceil9k/4\rceil\). The occupation and representation projectors commute in the boundary decomposition. Finite occupation cutoffs followed by monotone convergence justify (2), including when the moments are initially allowed to be infinite. In particular a finite \(Q_B\) moment proves a finite charge-excess moment.

Every actual joint branch is supported on the full singlet space because both scalar Gram Kraus operators and spectral functions of \(F\) preserve it. Therefore (1)–(2) apply anew in every branch even if its corner charge probabilities differ from those of the input.

## Weighted count

For a shape \(\lambda\), record its middle multiplicities
\(m_r=\#\{i:\lambda_i=r\}\), \(-f\le r\le f\).
Each belongs to \(\{0,\ldots,n\}\). Record also its positive excesses \(\lambda_i-f>0\) in decreasing order and its negative excesses \(-\lambda_i-f>0\) in decreasing order. Pad each list with zeros to length \(p\), obtaining \(u,v\in\mathbb N_0^p\).

These data reconstruct \(\lambda\) uniquely: place \(f+u_i\) for the positive entries of \(u\), then each middle value with its multiplicity, then the negative values \(-f-v_i\) in reverse order. They also satisfy

\[
L_f(\lambda)=\sum_{i=1}^p u_i+\sum_{i=1}^p v_i.
\tag{3}
\]

The encoding is valid when \(p\ge n\); only the zero padding becomes longer. For an upper count one may discard the ordering of the two arrays, their total-length constraint, and the zero-sum constraint. Thus, for every \(t>0\),

\[
\boxed{\displaystyle
1\le Z_{\rm sh}(t)
:=\sum_{\lambda\in\mathscr S_{n,p,f}}e^{-tL_f(\lambda)}
\le(n+1)^{2f+1}(1-e^{-t})^{-2p}<\infty.
}
\tag{4}
\]

The lower bound uses the zero shape. There is no uncounted determinant freedom or additional continuous label in (4). This is a combinatorial partition sum for charge shapes, not a heat trace or a carrier-dimension-weighted sum.

## Countable entropy

Let \(q_\lambda\) be any probability law supported on \(\mathscr S_{n,p,f}\) with finite mean excess \(M=\sum q_\lambda L_f(\lambda)\). Define the strictly positive comparison probability \(r_\lambda=e^{-tL_f(\lambda)}/Z_{\rm sh}(t)\). Its cross entropy against \(q\) is finite:

\[
-\sum_\lambda q_\lambda\log r_\lambda
=\log Z_{\rm sh}(t)+tM.
\tag{5}
\]

No finite entropy of \(q\) has been assumed. Enumerate the shapes and form a finite partition consisting of the first \(a\) individual shapes and one tail atom. The finite Gibbs inequality bounds the entropy of this grouped law by its grouped cross entropy against \(r\). For a tail shape, \(r_\lambda\le r_{\rm tail}\), so the grouped cross entropy is no larger than (5). These finite partitions increase by refinement, and their entropies increase to the full countable entropy. Consequently

\[
\boxed{\displaystyle
H(q)\le\log Z_{\rm sh}(t)+tM<\infty.
}
\tag{6}
\]

This proves finiteness before any expression of the form “cross entropy minus relative entropy” is used.

Let \(\ell\) denote the complete joint instrument label, with actual law \(p_\ell\), actual physical branches \(\sigma_\ell\), and their own charge laws \(q_{\ell\lambda}\). If
\(\overline Q_B=\sum_\ell p_\ell\operatorname{Tr}\sigma_\ell Q_B<\infty\),
then every occupied branch has finite excess moment. Applying (6) branchwise and using nonnegativity and (2) gives

\[
\boxed{\displaystyle
\sum_\ell p_\ell H(q_{\ell\cdot})
\le(2f+1)\log(n+1)-2p\log(1-e^{-t})
+t\,\overline Q_B.
}
\tag{7}
\]

The same bound holds for the forgotten charge law
\(\bar q_\lambda=\sum_\ell p_\ell q_{\ell\lambda}\),
because its excess moment is the average of the branch moments. Neither application identifies \(\bar q\) with the original input law.

For \(t=1/N\), the inequality \(e^t\ge1+t\) implies
\((1-e^{-1/N})^{-1}\le N+1\). Therefore

\[
\boxed{\displaystyle
\sum_\ell p_\ell H(q_{\ell\cdot}),\ H(\bar q)
\le(16k+1)\log(n+1)+18k\log(N+1)
+\frac{\overline Q_B}{N}.
}
\tag{8}
\]

In particular \(\overline Q_B=O_{m,I}(kN)\) gives \(O_{m,I,k}(1+\log N)\) for both entropies, with no original-law preservation assumption.

## Actual boundary moment

For completeness, the needed boundary moment also follows directly for the completed joint ensemble. Let \(Q_{\rm tot}\) be the total bosonic occupation in the mass-\(N\), frequency-one oscillator convention. Then

\[
Q_{\rm tot}=T+\frac N2R^2-\frac{9d}{2},
\qquad
d_B=\dim B=d-d_n=N^2-n^2=k(2N-k).
\tag{9}
\]

For any full physical state with finite oscillator moment, adjoint color isotropy gives
\(\langle Q_B\rangle=(d_B/d)\langle Q_{\rm tot}\rangle\).
Indeed the color-index covariance of \(\sum_Ia_{I,a}^\dagger a_{I,b}\) is invariant under the irreducible adjoint action, hence is a scalar multiple of \(\delta_{ab}\). The same argument applies to every branch or just to the forgotten state.

The joint instrument preserves \(R^2\) and increases \(T\) by exactly its established work \(w_{GF}=O_{m,I}(\sqrt N)\). Consequently its actual ensemble satisfies the exact occupation identity

\[
\overline Q_B
=\frac{d_B}{d}
\left(\langle Q_{\rm tot}\rangle_\rho+w_{GF}\right).
\tag{10}
\]

The original oscillator moment is \(O_{m,I}(d)\). Since \(d_B\le2kN\) and \(d_B/d=O(k/N)\), equation (10) proves
\(\overline Q_B=O_{m,I}(kN)\).
This transports an oscillator expectation through the exact work identity and color symmetry; it does not transport a charge law through a noncommuting instrument.

## Entropy correction

Let \(q^0\) be the original input charge law, \(M_0=\langle Q_B\rangle_\rho\), and \(M_1=\overline Q_B\). Both obey the same support count. Equations (6)–(8) prove, without assigning a sign to the change,

\[
\left|\sum_\ell p_\ell H(q_{\ell\cdot})-H(q^0)\right|
\le(16k+1)\log(n+1)+18k\log(N+1)
+\frac{\max\{M_0,M_1\}}{N}.
\tag{11}
\]

The charge-entropy term in equation (6) of the fine pinned comparison is divided by \(d_n=n^2-1\). Thus the new instrument's contribution to the change of that term obeys

\[
\boxed{\displaystyle
\frac{\left|\sum_\ell p_\ell H(q_{\ell\cdot})-H(q^0)\right|}{n^2-1}
=O_{m,I,k}\!\left(\frac{1+\log N}{N^2}\right),
\qquad n=N-k,\quad k\ {\rm fixed}.
}
\tag{12}
\]

This numerical allowance is summable over the ranks. The finitely many ranks with \(N<2k\) cause no problem; eventually \(n\ge N/2\). The case \(k=0\) is separate and trivial: a full-rank singlet has only the trivial full-corner charge.

Equation (12) replaces the unavailable sign or preservation statement only for the Shannon charge-label contribution. It does not bound carrier dimensions, charge-linear heat terms, or a complete rank-comparison defect. The clipped occupation \(L_f\) in (1) is distinct from the carrier entropy denoted \(L_A\) in the fine comparison.

## Review state

An independent checker proved the same injective count, checked padding when \(p>n\), verified the continuous-center support and the sectorwise excess bound, and supplied the finite-partition entropy proof before assuming any entropy finite. The explicit \(t=1/N\) inequality and averaging over a countable actual label law also pass. The application to the completed joint instrument uses its already verified full physical support, exact kinetic work, and preserved scalar radius. No preservation of the old corner charge law is used.

The checker then read all twelve equations above and independently passed the exact oscillator identity, isotropic boundary moment, and entropy-difference estimate. The maximum in (11) is correct: two nonnegative quantities bounded by \(B_0,B_1\) differ in absolute value by at most \(\max(B_0,B_1)\). No factor of two is required.

## Complete source audit

The assembled source proves a stronger one-sided statement than (12): the complete signed entropy correction has a summable upper bound. Its support and count use the same proof as above. Its alternative encoding records multiplicities of the fully clipped sequence, including clipped endpoints, together with coordinate-indexed excess arrays. The two arrays and clipped sequence still determine the original weight. Overlap of the first and last \(p\) coordinate ranges is harmless because the two excess signs cannot occur at the same coordinate in an actual weight. Discarding that compatibility only enlarges the upper counting set.

| Source equation | Verdict | Independent check |
| --- | --- | --- |
| (1) | PASS | The exact integral zero-sum representative and branch charge law have the required physical support. |
| (2) | PASS | Source threshold \(s=f\) is available before the later carrier construction; the commuting-sector form inequality remains valid on physical states. |
| (3) | PASS | The counting sum is over precisely the enlarged allowed support and includes the zero shape. |
| (4) | PASS | The clipped sequence plus two padded arrays is injective even when their coordinate ranges overlap or \(p\ge n\). |
| (5) | PASS | Finite coarse partitions and a grouped tail prove entropy finiteness before applying a countable entropy identity. |
| (6) | PASS | The choice \(t=1/N\), the bound \((1-e^{-1/N})^{-1}\le N+1\), and the branch occupation moment give the displayed inequality. |
| (7) | PASS | The frequency-one bosonic number is \(T+NR^2/2-9d/2\). |
| (8) | PASS | The proposed \(q_*=(4/3)(C_T+C_R/2)+C_w\) bounds the original moments plus \(C_w\sqrt N\), uniformly for \(N\ge2\). |
| (9) | PASS | Full physical support gives adjoint color isotropy; linearity and nonnegative occupation moments justify the countable average. |
| (10) | PASS | The boundary has \(b=k(N+n)\le2kN\); substituting \(p=9k,f=8k\) gives \(34k+1\). |
| (11) | PASS | The entropy constant counts nine bosonic and eight complex fermionic modes per real color direction. |
| (12) | PASS | The oscillator entropy bound followed by concavity of \(g\) uses only averaged occupation, so no rare-branch uniform bound is needed. |
| (13) | PASS | The rank coefficient is \(k/[n d_n(N+1)]\ge0\), and \(0<\gamma\le1\). |
| (14) | PASS | This is exactly the retained entropy correction in the arbitrary-state rank identity. |
| (15) | PASS | Subadditivity on \(D_A\oplus D_B\) leaves coefficient \((1-\gamma^{-1})/d\le0\) on the large corner-Cartan entropy. |
| (16) | PASS | Averaged corner entropy gives \(\Lambda k/[n(N+1)]\), and the \(k\)-dimensional deleted Cartan gives \(\Lambda k/d\). |
| (17) | PASS | At \(k=1\), \(d_n=N(N-2)\) and both Cartan contributions equal \(\Lambda/(N^2-1)\). |
| (18) | PASS, conditional as stated | Once the separately retained charged terms are finite, averaging the exact arbitrary-state identity gives the displayed positive relative-entropy term and the stated one-sided upper allowance. |

The oscillator and CAR steps require no product-state assumption. A color marginal with \(l\) directions has \(9l\) bosonic modes and a fermionic Hilbert space of dimension \(2^{8l}\). A finite oscillator mean gives its entropy bound by the oscillator Gibbs variational inequality together with the fermion dimension bound. Averaging and Jensen's inequality prove source (12), including finiteness. For the separate subadditivity step in source (15), arrange the disjoint CAR blocks \(D_A,D_B\) contiguously. The actual state is even, so the physical restrictions coincide with the corresponding tensor marginals for that ordering. Ordinary subadditivity then applies to their joint marginal. No fixed tensor ordering for all unrelated color cuts is required.

The decisive sign in source (15) is verified directly:
\(-S_{D_A}/(\gamma d)+S_D/d\le(1-\gamma^{-1})S_{D_A}/d+S_{D_B}/d\le S_{D_B}/d\).
The average bound on \(S_A\) is \(\Lambda d_n\), so multiplying by \(a_{N,n}\) gives precisely its source (16). For fixed deletion and eventually \(n\ge N/2\), all three resulting terms are \(O_{m,I,k}((1+\log N)/N^2)\). The source correctly calls this an upper bound on a signed correction, not an absolute bound of that order.

Finally, the arbitrary-state identity has sign
\(\mathcal K[\sigma]+e[\sigma]=\Pi_N-\Pi_n-D(\sigma\Vert\rho)/d\).
Solving for the pressure difference adds the averaged divergence. The completed global instrument bound is \(\sum p_\ell D(\sigma_\ell\Vert\rho)\le\beta w_{GF}+H(p)\), giving exactly source (18). All entropy terms in that averaging are already absolutely integrable by source (6) and (12). Finiteness of the other charged terms is explicitly left to the separate interface argument, as required; this check does not replace it. The upper allowance is summable for fixed \(k\), while the complete retained \(\mathcal K\) remains unevaluated.

No correction to any of the eighteen source equations or their stated scope is required. The separate checker also completed a full read of all eighteen source equations and independently passed the oscillator entropy step, CAR subadditivity, signed correction, adjacent constants, and conditional rank algebra.
