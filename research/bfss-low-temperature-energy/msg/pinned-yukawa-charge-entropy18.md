# Joint-branch charge entropy

The complete [deleted-corner charge shape](../work/deleted-corner-charge-shape.md), its [independent proof review](../work/deleted-corner-charge-shape-review.md), the [joint instrument](pinned-yukawa-joint-gram18.md), and the relevant oscillator and exact rank identities were read. This note proves a logarithmic charge-entropy bound for the new actual joint branches and a summable upper bound for their full entropy correction. It uses their physical representation support and occupation moments, without preserving or replacing the old corner charge law. The complete eighteen-equation note passed the independent [charge-count review](pinned-yukawa-charge-count-check18.md) and [color-entropy review](pinned-yukawa-charge-entropy-check18.md).

Fix a deletion \(k\ge1\), write \(n=N-k\ge2\), \(d=N^2-1\), \(d_n=n^2-1\), and assume \(n\ge N/2\) when claiming bounds uniform in the ranks. For each fixed \(k\), this condition excludes only finitely many ranks. The original state is the physical Gibbs state \(\rho\) at fixed \(m>0\), \(\beta\in I\Subset(0,\infty)\). Let \(p_\ell,\sigma_\ell\) be the complete actual joint Gram–Yukawa branch ensemble, with its two labels combined into \(\ell\), and let \(\bar\rho=\sum_\ell p_\ell\sigma_\ell\). All earlier completed sources remain unchanged.

## Charge support and clipped degree

Put \(p=9k\), \(f=8k\). The completed shape proof applies to every full physical singlet vector, and hence to each new branch. Every corner charge is represented by a unique decreasing integral zero-sum highest weight \(\lambda\), with at most \(p\) entries greater than \(f\) and at most \(p\) less than \(-f\). Let \(\mathscr L_{n,p,f}\) be the set of all such weights and define
\[
\mathcal L_f(\lambda)=\sum_{i=1}^n(|\lambda_i|-f)_+,
\qquad
s_{\ell\lambda}=\operatorname{Tr}(\sigma_\ell P_\lambda^A).
\tag{1}
\]
The continuous relative-center condition of the physical singlet is essential: it gives the exact zero-sum integral \(U(n)\) coordinates, with no determinant shift. The new instrument preserves full physical support, which is enough to apply this restriction separately to every \(s_{\ell\lambda}\). No commutation of its Kraus operators with \(P_\lambda^A\) is used.

The same proof supplies the needed occupation bound already at clipping threshold \(f\):
\[
\widehat{\mathcal L}_f:=\sum_\lambda\mathcal L_f(\lambda)P_\lambda^A,
\qquad
\langle\widehat{\mathcal L}_f\rangle_\sigma
\le\langle Q_{AB}\rangle_\sigma
\le\langle Q_B\rangle_\sigma
\quad\text{for every finite-moment physical state }\sigma.
\tag{2}
\]
Indeed source equation (11) holds for every threshold \(s\ge f\), including \(s=f\), in each boundary cross-boson occupation sector. Conjugate corner/boundary charge matching preserves the clipped sum. The boundary representation projectors and occupation counts commute on the retained \(U(n)\)-invariant space; total occupation cutoffs preserve the full physical space and justify the form limit. The larger clipping threshold used later in the source to construct a geometric carrier is not needed for (2). Although \(Q_B\) need not preserve the full singlet subspace, its nonnegative form expectation there is well defined.

## Counted charge partition sum

For \(t>0\), define
\[
Z_{n,p,f}(t)=\sum_{\lambda\in\mathscr L_{n,p,f}}
 e^{-t\mathcal L_f(\lambda)}.
\tag{3}
\]
Clip each coordinate to \([-f,f]\):
\(\mu_i=\max\{-f,\min\{f,\lambda_i\}\}\).
The decreasing sequence \(\mu\) is specified by the multiplicities of its \(2f+1\) possible integer values. There are at most \((n+1)^{2f+1}\) such multiplicity lists.

The positive excesses of \(\lambda\) occur among its first \(p\) entries, and its negative excesses among its last \(p\). Encode their sizes in two length-\(p\) nonnegative integer arrays, padding with zeros and also padding past the available \(n\) entries if \(p>n\). Together with \(\mu\), these arrays determine \(\lambda\) uniquely, and their total sum is \(\mathcal L_f(\lambda)\). This remains injective if the two coordinate ranges overlap: in an actual weight an entry cannot have both positive and negative excess.

Dropping ordering, length, zero-sum, and compatibility constraints enlarges this encoding set. Summing the two arrays geometrically proves
\[
\boxed{
Z_{n,p,f}(t)
\le(n+1)^{2f+1}
\left(\sum_{a\ge0}e^{-ta}\right)^{2p}
=(n+1)^{2f+1}(1-e^{-t})^{-2p}.
}
\tag{4}
\]
Thus the exceptional entries have unrestricted size but only finitely many independent integer coordinates for fixed \(k\). This is a count of charge labels, not of carrier dimensions or multiplicities of a charge representation.

For any probability law \(s\) on this support with finite clipped-degree mean, comparison with the normalized weights from (3) yields
\[
H(s)\le t\sum_\lambda s_\lambda\mathcal L_f(\lambda)
+\log Z_{n,p,f}(t).
\tag{5}
\]
This also proves that \(H(s)\) is finite; it is not assumed in advance. To justify the countable step, group the complement of any finite charge set into one atom and apply finite relative-entropy nonnegativity. Its cross entropy is at most the full cross entropy \(t\mathbb E_s\mathcal L_f+\log Z\), because the reference mass of the grouped tail is at least the mass of each of its atoms. Refining these finite partitions gives (5).

At \(t=1/N\), the elementary inequality \(e^{1/N}\ge1+1/N\) gives \((1-e^{-1/N})^{-1}\le N+1\). Applying (2), (4), and (5) to each new branch yields
\[
\boxed{
H(s_{\ell\cdot})
\le(2f+1)\log(n+1)+2p\log(N+1)
+\frac{\langle Q_B\rangle_{\sigma_\ell}}N.
}
\tag{6}
\]
The right side is finite at every occupied branch. It refers to that branch's own charge probabilities.

## Actual occupation and color entropy

Use the common mass-\(N\), frequency-one oscillator convention of [interacting rank control](../work/interacting-rank-control.md). Its nonnegative total bosonic number is
\[
Q_{\rm tot}=T+\frac N2R^2-\frac{9d}{2}I.
\tag{7}
\]
The joint instrument has exact work \(w_{GF}=O_{m,I}(\sqrt N)\), changes only the mean kinetic energy, and preserves the scalar radius. The established original bounds \(\langle T\rangle_\rho\le C_TN^2\), \(\langle R^2\rangle_\rho\le C_RN\), therefore imply a constant \(q_*\), independent of rank and deletion, such that
\[
\langle Q_{\rm tot}\rangle_{\bar\rho}
\le q_*d.
\tag{8}
\]
For example, if \(w_{GF}\le C_w\sqrt N\), one may take
\(q_*=(4/3)(C_T+C_R/2)+C_w\), using \(N^2\le(4/3)d\), \(\sqrt N\le d\) for \(N\ge2\), and discarding the negative vacuum constant in (7).

For any fixed real color subspace \(L\) of dimension \(l\), include all nine bosonic species in its oscillator number \(Q_L\). The adjoint color representation is irreducible. The color covariance of every physical branch, and of \(\bar\rho\), is proportional to the identity at each species, both for coordinates and for momenta. Consequently
\[
\sum_\ell p_\ell\langle Q_L\rangle_{\sigma_\ell}
=\langle Q_L\rangle_{\bar\rho}
=\frac l d\langle Q_{\rm tot}\rangle_{\bar\rho}
\le q_*l.
\tag{9}
\]
This is global color isotropy, not preservation of a corner charge law. The finite first moments justify these identities directly, or by the quadratic-form twirling argument.

The deleted color space \(B=\mathfrak{su}(n)^\perp\) has dimension \(b=N^2-n^2=k(N+n)\le2kN\). Thus
\[
\sum_\ell p_\ell\langle Q_B\rangle_{\sigma_\ell}
\le q_*b\le2q_*kN,
\qquad
\boxed{
\sum_\ell p_\ell H(s_{\ell\cdot})
\le(34k+1)\log(N+1)+2q_*k.
}
\tag{10}
\]
The second inequality is (6), using \(n+1\le N+1\), \(2f+1=16k+1\), and \(2p=18k\). It is uniform for all allowed \(n\), not only the large-rank tail of a fixed deletion.

Let
\[
g(v)=(v+1)\log(v+1)-v\log v,
\qquad
\Lambda=9g(q_*/9)+8\log2.
\tag{11}
\]
A color subspace of dimension \(l\) contains \(9l\) bosonic and \(8l\) complex fermionic modes. The oscillator entropy bound and the fermion dimension bound give, for each finite-occupation marginal,
\(S(\sigma_L)\le9l\,g(\langle Q_L\rangle_\sigma/(9l))+8l\log2\).
Averaging this inequality and using concavity of \(g\) with (9) proves
\[
\boxed{
\sum_\ell p_\ell S((\sigma_\ell)_L)\le\Lambda l.
}
\tag{12}
\]
It simultaneously proves finiteness of all required marginal entropies and their averages. No uniform occupation or entropy bound on an individual rare branch is asserted. The natural corner dilation is a unitary on the corner modes and leaves its entropy unchanged, so the same bound applies to the entropy appearing in the dilated corner identity.

## Upper entropy correction

Use the exact notation of [fine pinned rank comparison](../work/fine-pinned-rank-comparison.md), equation (6). Let \(A\) be the full corner, \(D\) the rank-\(N\) Cartan color subspace, \(D_A\) its corner Cartan part, and \(D_B=D\ominus D_A\). Their dimensions are \(d_n\), \(N-1\), \(n-1\), and \(k\), respectively. Put
\[
\gamma=\frac{n(n-1)}{N(N-1)}\le1,
\qquad
 a_{N,n}=\frac1{\gamma d}-\frac1{d_n}
=\frac{k}{n\,d_n(N+1)}\ge0.
\tag{13}
\]
For an even physical branch \(\sigma\), its full retained entropy correction is
\[
e_{N,n}[\sigma]
=\frac{H_{\rm ch}[\sigma]}{d_n}
+a_{N,n}S(\sigma_A)
-\frac{S(\sigma_{D_A})}{\gamma d}
+\frac{S(\sigma_D)}d.
\tag{14}
\]
Evenness permits a compatible tensor realization for the orthogonal CAR subspaces \(D_A,D_B\). Subadditivity gives
\(S(\sigma_D)\le S(\sigma_{D_A})+S(\sigma_{D_B})\).
Since \(\gamma\le1\) and \(S(\sigma_{D_A})\ge0\), its contribution then has a nonpositive coefficient. Therefore the exact one-sided bound is
\[
\boxed{
e_{N,n}[\sigma]
\le\frac{H_{\rm ch}[\sigma]}{d_n}
+a_{N,n}S(\sigma_A)
+\frac{S(\sigma_{D_B})}d.
}
\tag{15}
\]
The large Cartan entropy was combined with its existing negative term before taking a bound. No small reduced-entropy change under the new channel is required.

Average (15) under the fixed actual joint law, using (10) and (12) for \(L=A,D_B\). This gives
\[
\boxed{
\sum_\ell p_\ell e_{N,n}[\sigma_\ell]
\le\frac{(34k+1)\log(N+1)+2q_*k}{d_n}
+\frac{\Lambda k}{n(N+1)}
+\frac{\Lambda k}{d}.
}
\tag{16}
\]
For \(n\ge N/2\), \(n\ge2\), the right side is \(O_{m,I,k}((1+\log N)/N^2)\). It is summable over \(N\) for every fixed \(k\). This is an upper bound on the signed correction; an equally small absolute bound has not been proved.

For an adjacent deletion, \(k=1\), \(n=N-1\), the explicit bound simplifies to
\[
\boxed{
\sum_\ell p_\ell e_{N,N-1}[\sigma_\ell]
\le\frac{35\log(N+1)+2q_*}{N(N-2)}
+\frac{2\Lambda}{N^2-1},
\qquad N\ge3.
}
\tag{17}
\]
Both terms form convergent positive rank series. The charge law on the left is the newly measured law in each branch; it was neither identified with nor compared perturbatively to the old Gibbs charge law.

## Exact rank consequence

For these same branches the completed arbitrary-state identity is
\(\mathcal K[\sigma]+e_{N,n}[\sigma]
=\Pi_N-\Pi_n-D(\sigma\Vert\rho)/d\).
The separate [rank interface](pinned-yukawa-rank-interface-check18.md) establishes finiteness of the retained charged terms for the new branches. Whenever that full identity is used with those terms explicitly retained, averaging and applying (16) and the joint instrument's original-state budget gives
\[
\Pi_N-\Pi_n
=\sum_\ell p_\ell\mathcal K[\sigma_\ell]
+\sum_\ell p_\ell e_{N,n}[\sigma_\ell]
+\frac{\sum_\ell p_\ell D(\sigma_\ell\Vert\rho)}d
\le\sum_\ell p_\ell\mathcal K[\sigma_\ell]
+\mathcal E_{N,k}
+\frac{\beta w_{GF}+H(p)}d,
\tag{18}
\]
where \(\mathcal E_{N,k}\) is the explicit right side of (16). For adjacent or fixed bounded deletion the displayed upper allowance is summable. This only bounds the entropy and original-state conditioning cost. The actual charged heat, carrier, interaction, overlap, and modular terms inside \(\mathcal K\) remain present. No relative-entropy triangle inequality or full thermal-limit conclusion is asserted.

## Final check

The author and both independent reviewers completed full reads of all eighteen equations and their supporting arguments. The support count, countable entropy finiteness, actual occupation averages, CAR subadditivity, signed upper correction, and adjacent-rank constants all passed. The rank-interface review separately verifies the new sector heat-logarithm finiteness required in (18). No mathematical correction or extension of scope was needed.
