# Joint branch color entropy check

The complete eighteen-equation [charge-entropy assembly](pinned-yukawa-charge-entropy18.md) and the complete [independent charge-count proof](pinned-yukawa-charge-count-check18.md) pass this review. The logarithmic charge bound is now established for the actual joint branches, so the summable signed entropy allowance below is no longer conditional on an unreviewed count. The completed [joint instrument](pinned-yukawa-joint-gram18.md), equation (6) of the [fine pinned comparison](../work/fine-pinned-rank-comparison.md), and the oscillator and color-entropy argument in [interacting rank control](../work/interacting-rank-control.md) were also read. No frozen source is changed.

Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), and \(N>n\ge2\). Write \(k=N-n\), \(d=N^2-1\), and \(d_n=n^2-1\). Denote the complete actual joint ensemble by \((p_\ell,\rho_\ell)\), where the single label \(\ell\) comprises both the Gram and Yukawa bins. The original full-singlet Gibbs state is \(\rho\), and the forgotten joint state is \(\bar\rho=\sum_\ell p_\ell\rho_\ell\). No conditional branch is assumed Gibbs and no original corner charge law is substituted for its own charge law.

## Oscillator moment and color isotropy

Use the same mass-\(N\), frequency-one bosonic oscillators as the interacting rank comparison:
\[
\begin{gathered}
b_{Ia}=\frac{\sqrt N\,x_I^a+iP_I^a/\sqrt N}{\sqrt2},
\qquad
\mathcal N_N=\sum_{I,a}b_{Ia}^*b_{Ia}
=T+\frac N2R^2-\frac{9d}{2},\\
\mathcal N_L=\sum_{I,a\in L}b_{Ia}^*b_{Ia}
\quad\text{for an orthonormal basis of a real color subspace }L.
\end{gathered}
\tag{1}
\]
The notation \(\mathcal N_L\) avoids confusion with the scalar Gram matrix; it is the operator denoted \(Q_L\) in the interacting rank comparison. Every \(\mathcal N_L\) is nonnegative and has \(9\dim L\) bosonic modes.

The joint work identity and preservation of scalar multiplication moments give
\[
\begin{aligned}
\sum_\ell p_\ell\langle T\rangle_\ell
&=\langle T\rangle_\rho+w_{GF}=O_{m,I}(N^2),\\
\sum_\ell p_\ell\langle R^2\rangle_\ell
&=\langle R^2\rangle_\rho=O_{m,I}(N),\\
\overline q:=\sum_\ell p_\ell\langle\mathcal N_N\rangle_\ell
&=\langle\mathcal N_N\rangle_\rho+w_{GF}
\le A_*N^2.
\end{aligned}
\tag{2}
\]
Here \(w_{GF}=O(\sqrt N)\), and \(A_*\) is a finite constant uniform in rank and in \(\beta\in I\). The original \(O(N^2)\) oscillator moment and the additional work are both established inputs. Equivalently the first two lines directly imply the last after dropping the negative zero-point term. Every positive-weight branch has finite kinetic and radius moments, so its individual oscillator expectation is finite before averaging.

Each branch has full-singlet support and hence is invariant under the complete \(SU(N)\) gauge action. The finite matrix
\(M_{ab}=\sum_I\operatorname{Tr}\rho_\ell b_{Ia}^*b_{Ib}\)
commutes with the complexified adjoint representation. That representation is irreducible for \(SU(N)\), \(N\ge2\). Schur's lemma therefore gives \(M_{ab}=\delta_{ab}\langle\mathcal N_N\rangle_\ell/d\). Equivalently one may apply the real invariant quadratic-form identity separately to the kinetic and radius terms. Thus, for every fixed real color subspace,
\[
\boxed{
\langle\mathcal N_L\rangle_\ell
=\frac{\dim L}{d}\langle\mathcal N_N\rangle_\ell,
\qquad
\sum_\ell p_\ell\langle\mathcal N_L\rangle_\ell
=\frac{\dim L}{d}\overline q
\le C_*\dim L,
}
\tag{3}
\]
where one may take \(C_*=4A_*/3\), since \(N^2/(N^2-1)\le4/3\). Flavor rotational invariance is not required; the sum over all nine flavors is retained. The equalities apply to the undilated physical branches, before a natural corner dilation is used for the rank comparison.

For the full boundary \(B=A^\perp\), with \(A=\mathfrak{su}(n)\), its color dimension is \(b=N^2-n^2=k(2N-k)\). Consequently
\[
\boxed{
\sum_\ell p_\ell\langle Q_B\rangle_\ell
=\frac{k(2N-k)}{N^2-1}\overline q
\le C_*k(2N-k)\le2C_*kN.
}
\tag{4}
\]
Here \(Q_B=\mathcal N_B\) is purely bosonic occupation. The charge count below uses this occupation directly; the fermionic coordinate contribution is handled by the fixed clipping threshold \(f=8k\), with no additional fermion occupation term.

## Finite CAR entropy

Let \(r=\dim L>0\), retaining all \(9r\) bosonic modes and all \(8r\) complex fermionic modes in the color restriction. Write \(g(u)=(1+u)\log(1+u)-u\log u\), with \(g(0)=0\). The thermal oscillator entropy bound, followed by subadditivity between bosons and fermions, gives for each branch
\[
S((\rho_\ell)_L)
\le9r\,g\!\left(\frac{\langle\mathcal N_L\rangle_\ell}{9r}\right)
+8r\log2.
\tag{5}
\]
This bound needs only finite mean bosonic occupation. More explicitly, comparison with the oscillator thermal state tensored with the maximally mixed full fermion state gives, for every \(t>0\),
\[
S((\rho_\ell)_L)
\le t\langle\mathcal N_L\rangle_\ell
-9r\log(1-e^{-t})+8r\log2.
\]
Optimization in \(t\) proves (5); at zero occupation take the continuous vacuum limit. The reference has finite heat trace and the actual occupation is finite, so this Gibbs entropy inequality proves finiteness before any entropy difference is used. It does not assume a boson–fermion product structure for the actual state. Rare branches can have large individual occupation and entropy; no uniform bound on each branch is asserted.

The function \(g\) is increasing and concave. Jensen's inequality and (3) therefore show
\[
\boxed{
\sum_\ell p_\ell S((\rho_\ell)_L)
\le r\Lambda_* ,
\qquad
\Lambda_*:=9g(C_*/9)+8\log2.
}
\tag{6}
\]
For a countable law, this Jensen step can first be made with finitely many labels plus a tail atom whose occupation is its conditional mean, and then passed to the limit. The left side is nonnegative and the mean occupation is finite. The same bound holds for \(S(\bar\rho_L)\) directly from its mean oscillator occupation. Thus all full and reduced branch entropies used below have finite averages.

Choose a full Cartan color subspace \(D\) containing the corner Cartan \(D_A\), and put \(D_B=D\ominus D_A\). Then
\[
\begin{gathered}
\dim A=d_n,\qquad \dim D_A=n-1,
\qquad \dim D_B=k,\qquad \dim D=N-1,\\
\sum_\ell p_\ell S_{A,\ell}\le\Lambda_*d_n,
\qquad
\sum_\ell p_\ell S_{D_A,\ell}\le\Lambda_*(n-1),
\qquad
\boxed{\sum_\ell p_\ell S_{D_B,\ell}\le\Lambda_*k.}
\end{gathered}
\tag{7}
\]
The Cartan complement has only \(k\) color directions; it is not the entire boundary \(B\), whose dimension is \(k(2N-k)\). This distinction gives the improvement in the entropy correction.

Every branch is even. For the particular split \(D=D_A\oplus D_B\), choose a fermionic tensor ordering placing those disjoint color mode sets consecutively. The reduced even CAR states are represented by the corresponding ordinary tensor marginals, so finite-dimensional fermionic subadditivity together with the bosonic tensor product gives
\[
S_{D,\ell}\le S_{D_A,\ell}+S_{D_B,\ell}.
\tag{8}
\]
Only this compatible ordering is needed for this inequality. One does not assume a simultaneous tensor ordering for every color cut. The natural corner dilation is a product bosonic unitary on the corner modes. It changes none of \(S_A,S_{D_A},S_D,S_{D_B}\), so (7)–(8) also apply to the entropies in the dilated rank identity.

## Signed rank correction

Set \(\gamma=n(n-1)/[N(N-1)]\), and let \(H_{{\rm ch},\ell}\) be the entropy of the actual corner charge law in branch \(\ell\). The exact correction in the arbitrary-physical-state identity is
\[
\begin{gathered}
e_\ell=\frac{H_{{\rm ch},\ell}}{d_n}
+a_{N,n}S_{A,\ell}
-\frac{h_\ell}{\gamma d}+\frac{S_{D,\ell}}d,
\qquad h_\ell=S_{D_A,\ell},\\
a_{N,n}=\frac1{\gamma d}-\frac1{d_n}
=\frac{k}{n\,d_n(N+1)}\ge0.
\end{gathered}
\tag{9}
\]
The full physical support supplies the embedded \(SU(n)\)-singlet carrier pairing in each branch, so \(H_{{\rm ch},\ell}\le S_{B,\ell}\). Hence this charge entropy and its average are finite already by (6), without a logarithmic charge-count theorem. This is enough to ensure every signed sum in (9) is finite before subtraction.

Using (8), then \(h_\ell\ge0\) and \(\gamma\le1\), gives the statewise upper bound with its retained favorable sign:
\[
\begin{aligned}
e_\ell
&\le\frac{H_{{\rm ch},\ell}}{d_n}
+a_{N,n}S_{A,\ell}
-\frac{1-\gamma}{\gamma d}h_\ell
+\frac{S_{D_B,\ell}}d\\
&\le\frac{H_{{\rm ch},\ell}}{d_n}
+a_{N,n}S_{A,\ell}
+\frac{S_{D_B,\ell}}d.
\end{aligned}
\tag{10}
\]
In particular the corner Cartan entropy is not charged again as a positive \(O(N)\) error. No small change of an individual marginal entropy under the spectral Yukawa channel is used.

Let \(\overline H_{\rm ch}=\sum_\ell p_\ell H_{{\rm ch},\ell}\). Averaging (10) and using (7) proves
\[
\boxed{
\overline e_{N,n}:=\sum_\ell p_\ell e_\ell
\le\frac{\overline H_{\rm ch}}{n^2-1}
+\Lambda_*\frac{k}{n(N+1)}
+\Lambda_*\frac{k}{N^2-1}.
}
\tag{11}
\]
All constants in the oscillator terms are uniform over \(N>n\ge2\), not only at fixed deletion size.

The complete charge-count argument checked below proves
\(\overline H_{\rm ch}\le C_k(1+\log N)\).
Therefore, for each fixed \(k\), \(n=N-k\), equation (11) has a nonnegative upper allowance \(O_{m,I,k}((1+\log N)/N^2)\). This allowance is summable over all sufficiently large ranks. For the adjacent case \(k=1\), the exact coefficients simplify to
\[
\boxed{
\overline e_{N,N-1}
\le\frac{\overline H_{\rm ch}}{N(N-2)}
+\frac{2\Lambda_*}{N^2-1},
\qquad N\ge3.
}
\tag{12}
\]
Thus the summable one-sided correction follows for the actual joint ensemble. The bound keeps the correct sign in the original exact rank identity. It neither assumes charge-law preservation by the Yukawa instrument nor replaces actual branch entropies by pinned-reference entropies.

The complete independent oscillator and CAR subcheck passed. Its signed-coefficient calculation agrees with (10)–(12), including the distinction between the full boundary and the Cartan complement. The exact rank coefficients were also checked with rational arithmetic through \(N=100\). No correction to the oscillator or signed entropy calculation was needed.

## Completed charge count

The complete twelve-equation charge-count proof and the complete nineteen-equation [deleted-corner shape source](../work/deleted-corner-charge-shape.md), together with its [review](../work/deleted-corner-charge-shape-review.md), were read. In particular the support and occupation argument was checked at threshold \(f=8k\), before the separate carrier construction introduces a larger threshold. Put \(p=9k\). Every actual physical corner charge has a decreasing integral zero-sum \(U(n)\) highest weight \(\lambda\), with at most \(p\) coordinates above \(f\) and at most \(p\) below \(-f\).

The continuous relative-center constraint is essential here. Its rank-\(N\) generator acts only on the two cross blocks, with charges \(+1\) and \(-1\), and trivially on the corner and deleted diagonal modes. The complete fermion exterior representation has an invariant vacuum. Thus a full physical singlet has exact boundary \(U(n)\)-center zero; its corner weight matches the conjugate boundary weight without a determinant shift. Merely recentering a general boundary \(U(n)\) weight would not preserve the shape bound.

At cross-boson occupation \(m\), each bosonic constituent has a highest weight \(\eta\) with at most \(p\) positive and negative coordinates and \(\|\eta\|_1\le m\). Each fermionic constituent has coordinates between \(-f\) and \(f\). The tensor box inequality from the shape source gives \(|\lambda_i-\eta_i|\le f\) for every resulting constituent. Hence
\[
\begin{gathered}
L_f(\lambda):=\sum_i(|\lambda_i|-f)_+
\le\|\eta\|_1\le m,\\
\operatorname{Tr}\sigma\widehat L_f
\le\operatorname{Tr}\sigma Q_{AB}
\le\operatorname{Tr}\sigma Q_B,
\qquad
\widehat L_f=\sum_\lambda L_f(\lambda)P_\lambda^A.
\end{gathered}
\tag{13}
\]
This is the source's clipped inequality for every threshold at least \(f\), used exactly at its endpoint \(f\). It does not set the added carrier rank equal to \(k\); the different carrier condition \(q\ge\lceil9k/4\rceil\) is irrelevant to (13). Representation projections and boundary number operators commute on the retained \(U(n)\)-invariant space. Total bosonic occupation cutoffs also preserve full physical support and justify the unbounded form limit. The boundary number operators themselves need not preserve the smaller full-singlet space. Conjugate charge matching preserves \(L_f\), so (13) applies to the corner charge observable in every new branch.

The combinatorial count also passes. Record the multiplicities of the \(2f+1\) possible middle entries, and the ordered positive and negative excess lists, each padded to length \(p\). This determines \(\lambda\) uniquely. There are at most \((n+1)^{2f+1}\) middle lists, and dropping the ordering, length, and zero-sum constraints on the two excess lists only enlarges their geometric sum. Thus, for the complete allowed shape set \(\mathscr S_{n,p,f}\),
\[
1\le Z_{\rm sh}(t)
:=\sum_{\lambda\in\mathscr S_{n,p,f}}e^{-tL_f(\lambda)}
\le(n+1)^{2f+1}(1-e^{-t})^{-2p},
\qquad t>0.
\tag{14}
\]
The lower bound uses the zero shape. When \(p>n\), the padding is longer but remains injective. The entropy assembly instead records the clipped middle sequence, together with position-indexed excess arrays; that encoding is also injective when the first and last \(p\) index ranges overlap. In an actual coordinate only one excess sign is nonzero. Neither encoding counts carrier dimensions or representation multiplicities.

For a charge law \(s\) with finite mean \(L_f\), compare it with \(r_\lambda=Z_{\rm sh}(t)^{-1}e^{-tL_f(\lambda)}\). Its cross entropy is finite. Grouping the complement of a finite charge set into one atom decreases the reference cross entropy because each tail mass is at most the combined tail mass. Finite relative-entropy nonnegativity and refinement of these finite partitions therefore establish, without first assuming \(H(s)<\infty\),
\[
H(s)\le\log Z_{\rm sh}(t)+t\mathbb E_s L_f.
\tag{15}
\]
Apply this to each branch's own charge law and average using (4) and (13). At \(t=1/N\), \((1-e^{-1/N})^{-1}\le N+1\), so
\[
\boxed{
\begin{aligned}
\overline H_{\rm ch}
&\le(16k+1)\log(n+1)+18k\log(N+1)
+\frac1N\sum_\ell p_\ell\langle Q_B\rangle_\ell\\
&\le(34k+1)\log(N+1)+2C_*k.
\end{aligned}
}
\tag{16}
\]
Tonelli applies to the nonnegative branch moments and entropies. The same proof bounds the forgotten charge law, since its clipped-degree mean is the average of the branch means. Neither law is identified with the original Gibbs charge law. The count proof's additional bound on the absolute change of charge-label entropy also passes: both nonnegative entropies have the same support-count term, so their difference is bounded by that term plus the larger of the two occupation terms, rather than by an assumed sign of the change.

Substituting (16) into (11) proves the complete entropy upper bound. For adjacent rank it is explicitly
\[
\boxed{
\overline e_{N,N-1}
\le\frac{35\log(N+1)+2C_*}{N(N-2)}
+\frac{2\Lambda_*}{N^2-1},
\qquad N\ge3.
}
\tag{17}
\]
This is a bound on the signed correction with a summable nonnegative allowance. No absolute bound on the complete correction is used or asserted.

## Complete assembly audit

All eighteen equations of the entropy assembly and their unnumbered arguments pass. Its \(q_*\) is a valid alternative uniform occupation constant to \(C_*\): the proposed expression follows from \(N^2/d\le4/3\), \(\sqrt N\le d\), and the exact kinetic work. The coefficients \(34k+1\), \(35\), and both adjacent Cartan terms agree with (16)–(17). The oscillator and CAR proof above checks its (7)–(17), including finiteness before subtraction and the distinction between a signed upper bound and an absolute bound.

For its final rank consequence (18), the actual-branch form, entropy, sector-logarithm, and direct-pressure sections of the separate [rank interface](pinned-yukawa-rank-interface-check18.md) were also read. They establish absolute summability using the new branch sector energies themselves: a common lower bound \(H_{n,m,\lambda}\ge-C_n\) gives summable \(|E_{\ell\lambda}|\), while the branch Gibbs trial lower bound and ambient heat upper bound give summable \(|\log Z_\lambda|\). Finite corner and boundary entropy sums then give the original sector and joint relative-entropy terms. This proof uses no preservation of the old charge distribution. Thus averaging the exact arbitrary-state identity is legitimate for these new branches.

Rearranging that identity adds exactly \(\sum p_\ell D(\sigma_\ell\Vert\rho)/d\) to the averaged retained expression and correction. The already verified joint original-state bound is \((\beta w_{GF}+H(p))/d\). Combining it with the one-sided entropy allowance has the direction in source (18), and both allowances are summable at fixed deletion. This checks the complete final displayed equation without estimating or deleting any charged heat, carrier, interaction, overlap, or modular term inside \(\mathcal K\). No relative-entropy triangle inequality is used.

The review has therefore discharged its former charge-count condition. No mathematical correction to either the eighteen-equation entropy assembly or the twelve-equation charge-count proof is required. No frozen file, canonical record, or commit was changed.
