# Deleted-corner charge shape

Deleting \(k\) colors from a physical rank-\(N\) singlet imposes a deterministic shape restriction on every surviving corner charge. With \(n=N-k\), its integral decreasing zero-sum highest weight obeys
\[
\lambda_{9k+1}\le8k,\qquad -\lambda_{n-9k}\le8k
\quad\text{when }9k<n.
\tag{1}
\]
This statement includes every tensor-product constituent, not only the Cartan component. Consequently the actual BFSS cross bosons and fermions at added rank \(q\ge\lceil9k/4\rceil\) contain a conjugate carrier for every such charge. Its bosonic degree satisfies a stronger estimate than the available charge-length bound: on the original physical singlet space, it is bounded by the deleted cross-boson occupation, hence by \(Q_B\).

The [entry](../ENTRY.md) and [problem](../input/problem.md) were read in full. The original interacting Gibbs state and deletion are those of [interacting-rank-control.md](interacting-rank-control.md), and the occupation moments are those of [screening-control.md](screening-control.md). The carrier is the construction in [radial-screen-control.md](radial-screen-control.md), now using exact deleted-boundary representation support in place of a Casimir cutoff. All nineteen equations and the carrier conditions passed the [independent review](deleted-corner-charge-shape-review.md). This note proves representation support and occupation bounds. It supplies no estimate for a moving normal frame, its Gram derivative, or the energy of a complete physical recovery.

## Boundary representation

Let \(F=\mathbb C^n\). Embed \(U(n)\) into \(U(N)\) as \(g\mapsto\operatorname{diag}(g,1_k)\), acting by conjugation on the color space. The complexification of the orthogonal complement of the corner \(\mathfrak{su}(n)\) is
\[
B_{\mathbb C}\cong
(F\otimes\mathbb C^k)\oplus(F^*\otimes\mathbb C^k)
\oplus\mathbb C^{k^2}.
\tag{2}
\]
The last summand comprises the lower traceless block and relative diagonal direction and is trivial under this \(U(n)\). There are nine bosonic and eight complex fermionic species. Choosing any common oscillator frequency, equivariant oscillator quantization therefore gives, up to trivial factors,
\[
\begin{aligned}
\mathcal H_{B,\mathrm{bos}}
&\cong
\operatorname{Sym}(F\otimes\mathbb C^p)
\otimes\operatorname{Sym}(F^*\otimes\mathbb C^p),&
p&=9k,\\
\mathcal H_{B,\mathrm{fer}}
&\cong
\Lambda(F\otimes\mathbb C^f)
\otimes\Lambda(F^*\otimes\mathbb C^f),&
f&=8k.
\end{aligned}
\tag{3}
\]
Here \(\operatorname{Sym}\) denotes the Hilbert completion of the sum of all symmetric powers; all representation arguments below take place first in a finite occupation sector. The omitted factors are the Fock spaces of \(9k^2\) trivial bosonic and \(8k^2\) trivial fermionic modes.

Let \(Q_{AB}\) count the fundamental and antifundamental bosonic creation modes in (3). With the mass-\(N\), frequency-one oscillator convention of the earlier deletion estimate,
\[
0\le Q_{AB}\le Q_B,\qquad
[Q_{AB},U(n)]=[Q_B,U(n)]=0.
\tag{4}
\]
The representation assertion does not depend on that choice of oscillator scale; this particular scale identifies the number operator with the previously controlled \(Q_B\).

## Tensor lemma

Write \(V_\xi\) for the irreducible rational \(U(n)\) representation of decreasing integral highest weight \(\xi\). The following elementary containment fact will be useful: if \(\alpha,\beta,\gamma\) are polynomial highest weights and \(V_\gamma\subset V_\alpha\otimes V_\beta\), then \(\gamma_i\ge\alpha_i\) for every \(i\). Indeed \(V_\beta\) embeds in \(F^{\otimes|\beta|}\), and repeated one-box Pieri multiplication adds boxes to the diagram of \(\alpha\).

For completeness, the one-box rule follows directly from the Weyl character formula. If \(\delta=(n-1,n-2,\ldots,0)\) and \(A_\zeta=\det(x_i^{\zeta_j})\), then
\[
\left(\sum_i x_i\right)A_{\alpha+\delta}
=\sum_j A_{\alpha+\delta+e_j}.
\tag{5}
\]
An inadmissible added box makes two exponent columns equal and contributes zero; every remaining term is the character numerator of the corresponding added-box diagram. Division by \(A_\delta\) gives the rule. Rational highest weights follow by a determinant twist. The more general rational Pieri rule is stated in [Howe–Lee–Wang, Proposition 3.3.2](https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-howe-lee-wang.pdf); no stable-range assumption is needed here.

**Lemma.** Suppose every coordinate of a rational highest weight \(\sigma\) lies in \([-f,f]\). If \(V_\lambda\) occurs in \(V_\eta\otimes V_\sigma\), then
\[
\eta_i-f\le\lambda_i\le\eta_i+f
\qquad(1\le i\le n).
\tag{6}
\]

Choose an integer \(c\) large enough that \(\eta+c1\) is polynomial. The two factors with highest weights \(\eta+c1\) and \(\sigma+f1\) are polynomial, and their tensor product contains \(\lambda+(c+f)1\). Diagram containment gives \(\lambda_i\ge\eta_i-f\). Tensor reciprocity gives \(V_\eta\subset V_\lambda\otimes V_\sigma^*\). Since \(\sigma_i^*=-\sigma_{n+1-i}\) also lies in \([-f,f]\), the same argument gives \(\eta_i\ge\lambda_i-f\). This proves (6) for every constituent, including arbitrary multiplicity and contractions.

## Bosonic support

At cross-boson occupation \(m\), Cauchy decomposition puts every bosonic constituent \(V_\eta\) inside some
\[
V_\alpha\otimes V_\beta^*,\qquad
\ell(\alpha),\ell(\beta)\le p,\qquad
|\alpha|+|\beta|=m,
\tag{7}
\]
where \(\alpha,\beta\) are polynomial partitions. The row bound is also obtained by applying the horizontal-strip Pieri rule successively to the \(p\) fundamental bosonic flavors, and separately to their duals.

Every constituent in (7) satisfies
\[
\eta_i\le\alpha_i,\qquad
-\eta_{n+1-i}\le\beta_i,\qquad
\|\eta\|_1\le m.
\tag{8}
\]
For the first inequality, tensor reciprocity gives \(V_\alpha\subset V_\eta\otimes V_\beta\); twisting \(\eta\) to a polynomial weight and applying diagram containment gives \(\alpha_i\ge\eta_i\). Apply the same argument to the dual tensor product for the second inequality. For the last, \(V_\eta\) embeds in \(F^{\otimes|\alpha|}\otimes(F^*)^{\otimes|\beta|}\). Its highest weight is a weight of this tensor product, hence a sum of \(m\) vectors from \(\{\pm e_i\}\), whose \(\ell^1\) norm is at most \(m\).

In particular, when \(p<n\), the number of strictly positive coordinates of \(\eta\), and the number of strictly negative coordinates, are each at most \(p\). There is no restriction on the sizes of those exceptional coordinates.

## Fermionic support

Every torus weight of the fermionic space in (3) has coordinates in \([-f,f]\). A coordinate counts occupied modes of that color among \(f\) fundamental flavors minus occupied modes among \(f\) antifundamental flavors; each individual fermion mode has occupation zero or one. The highest weight \(\sigma\) of any fermionic constituent is itself such a weight. Apply (6) to each bosonic constituent in (7) and each fermionic constituent. Every boundary highest weight \(\lambda\) occurring at cross-boson occupation \(m\) therefore satisfies
\[
\lambda_{p+1}\le f,\qquad
\lambda_{n-p}\ge-f
\quad(p<n).
\tag{9}
\]
No preferred tensor-product component has been selected in this deduction.

For every \(s\ge f\), define the clipped excess
\[
\mathcal L_s(\lambda)=\sum_{i=1}^n(|\lambda_i|-s)_+.
\tag{10}
\]
The coordinate bounds (6) imply \(|\lambda_i|\le|\eta_i|+f\), so the same argument also proves the sectorwise bound
\[
\mathcal L_s(\lambda)\le\|\eta\|_1\le m
\qquad(s\ge f).
\tag{11}
\]
Both (9) and (11) are invariant under conjugation of the representation.

## Relative center

Equations (9)–(11) have so far referred to actual integral \(U(n)\) highest weights. One cannot silently subtract their average and then retain the same bounds.

For example, let \(n\ge p+2\) and \(h>f\) be integral. The allowed one-flavor bosonic representation \(\operatorname{Sym}^{nh}F\) has \(U(n)\) highest weight \((nh,0,\ldots,0)\). Its zero-sum \(SU(n)\) representative is \(((n-1)h,-h,\ldots,-h)\). This is integral and in the root lattice, but violates the negative-tail bound in (9). Thus center-neutrality for the discrete center of \(SU(n)\) alone does not establish (1).

The actual physical singlet has the stronger continuous relative-center constraint. The traceless Hermitian generator
\[
T_{\mathrm{rel}}
=\operatorname{diag}\left(\frac{k}{N}1_n,-\frac{n}{N}1_k\right)
\tag{12}
\]
acts trivially by conjugation on the corner and on all deleted diagonal modes, and with charges \(+1,-1\) on the two cross blocks. Its action on the boundary is exactly the action of the central phase \(e^{it}1_n\) in (2)–(3). The complex-fermion realization is the ordinary exterior representation of eight adjoint copies; its vacuum is gauge invariant, with no additional scalar charge. Every rank-\(N\) singlet is annihilated by the second-quantized generator (12). Therefore its boundary factor is supported in the exact \(U(n)\)-center-zero sector:
\[
\sum_i\lambda_i=0.
\tag{13}
\]
Equivalently, the full adjoint gauge action extends from \(SU(N)\) to \(U(N)\) with trivial central action, and \(\operatorname{diag}(e^{it}1_n,1_k)\) differs from \(\exp(itT_{\mathrm{rel}})\) by a scalar matrix.

The corner adjoint space also has trivial \(U(n)\) center. Its charges pair with conjugate boundary charges in the singlet. Thus the highest weight of every actual corner charge is precisely the conjugate of a weight satisfying (9) and (13), with no determinant shift. Substituting \(p=9k\), \(f=8k\) proves (1). When \(9k\ge n\), the equivalent bound of at most \(9k\) exceptional positive and negative coordinates is automatic; the out-of-range indices in (1) are not used.

## Conjugate carrier

Fix an integer
\[
q\ge\left\lceil\frac{9k}{4}\right\rceil,\qquad s=8q,
\tag{14}
\]
and let \(\lambda\) be any actual corner charge. Define
\[
\mu_i=\operatorname{sgn}(\lambda_i)(|\lambda_i|-8q)_+,\qquad
\nu_i=\operatorname{sgn}(\lambda_i)\min\{|\lambda_i|,8q\}.
\tag{15}
\]
Both are decreasing integral highest weights and \(\lambda=\mu+\nu\). Since \(q\ge k\), equation (1) implies that each of the positive and negative partitions of \(\mu\) has at most \(9k\le4q\) rows. This row statement is automatic when \(9k\ge n\). Each of the positive and negative partitions of \(\nu\) has width at most \(8q\).

There are \(4q\) fundamental bosonic flavors in cross spatial species \(1,\ldots,4\) and \(4q\) antifundamental flavors in species \(5,\ldots,8\). Cauchy decomposition realizes the two partitions of \(\mu\) in those flavors. Their Cartan component has highest weight \(\mu\); species \(9\) remains in its vacuum. The \(8q\) fundamental and \(8q\) antifundamental complex-fermion flavors realize the two width-\(8q\) partitions of \(\nu\) by exterior Cauchy decomposition. The Cartan component of these bosonic and fermionic factors has highest weight \(\lambda\). Replacing \(\lambda\) by its conjugate gives the desired conjugate carrier.

The degree counts are exactly
\[
L_q(\lambda)=\sum_i(|\lambda_i|-8q)_+,\qquad
f_q(\lambda)=\sum_i\min\{|\lambda_i|,8q\},\qquad
L_q(\lambda)+f_q(\lambda)=\|\lambda\|_1.
\tag{16}
\]
The total fundamental and antifundamental creation degrees are equal by (13), so the carrier has zero relative \(U(1)\) charge. It uses the existing BFSS cross species. The bosonic positive and negative flavor supports are disjoint, and their mixed Cartan component is annihilated by all color contractions, as required by the harmonic construction in [radial-screen-control.md](radial-screen-control.md).

This is a representation statement. The extra condition \(9q\le n\), when required for the geometric screen estimates, remains a separate condition. The added-color \(SU(q)\) and full \(SU(n+q)\) Gauss constraints, normal support, entropy preservation, and moving-carrier energy require their own construction.

## Degree moment

Let \(P_\lambda^A\) be the corner charge projector and set \(\widehat L_q=\sum_\lambda L_q(\lambda)P_\lambda^A\). On the subspace invariant under the embedded \(U(n)\), corner and boundary charges are conjugate, and (11) with \(s=8q\) holds in each joint boundary occupation and representation sector. All these spectral projectors commute with \(Q_{AB}\) and \(Q_B\). Consequently, for every physical rank-\(N\) singlet vector in the respective form domains,
\[
\langle\widehat L_q\rangle\le\langle Q_{AB}\rangle\le\langle Q_B\rangle,\qquad
\langle\widehat L_q^2\rangle\le\langle Q_{AB}^2\rangle\le\langle Q_B^2\rangle.
\tag{17}
\]
Squaring is legitimate because this is a common sectorwise scalar inequality between commuting nonnegative operators, not an application of operator monotonicity to noncommuting squares. The boundary number operators need not preserve the full \(SU(N)\) singlet space for their quadratic forms to be evaluated there. Finite total-occupation cutoffs, which do preserve that space, followed by monotone convergence justify the unbounded-operator statements.

For the actual interacting singlet Gibbs state, with \(m>0\), \(\beta\) in a fixed compact \(I\Subset(0,\infty)\), and \(1\le k\le N/2\), the previously proved occupation estimates now give
\[
\sum_\lambda p_\lambda L_q(\lambda)=O_{m,I}(kN),\qquad
\sum_\lambda p_\lambda L_q(\lambda)^2=O_{m,I}(k^2N^2).
\tag{18}
\]
These bounds use the original charge distribution without a Casimir truncation. The case \(k=0\) has only the trivial charge and requires no screen.

They also pass directly to the normalized radial IMS state. Let \(0\le\chi\le1\) be an invariant radial cutoff depending on the total squared Hilbert–Schmidt radius, let \(p_\chi=\operatorname{Tr}(\rho_N\chi^2)>0\), and put \(\widehat\rho_N^\chi=\chi\rho_N\chi/p_\chi\), as in [radial-core-reduction.md](radial-core-reduction.md). Since the total squared radius splits as \(R_A^2+R_B^2\), the radial multiplier commutes even with the corner-only \(U(n)\) action, with the boundary factor held fixed. It therefore commutes with every corner charge projector and with \(\widehat L_q\). Functional calculus and positivity give
\[
\operatorname{Tr}\bigl(\widehat\rho_N^\chi\widehat L_q^j\bigr)
=p_\chi^{-1}\operatorname{Tr}\bigl(\rho_N\chi^2\widehat L_q^j\bigr)
\le p_\chi^{-1}\operatorname{Tr}\bigl(\rho_N\widehat L_q^j\bigr),
\qquad j=1,2.
\tag{19}
\]
Thus (18) retains its order whenever \(p_\chi\) is bounded below, in particular for the IMS core cutoff whose probability tends to one. This argument uses commutation with the charge observable; it does not assume that \(\chi\) commutes with \(Q_B\). It concerns the actual localized Gibbs state \(\widehat\rho_N^\chi\), not an independent charge-moment estimate for the Dirichlet Gibbs state.

## Scope

The rank requirement for the representation carrier has improved from a Casimir-dependent choice to \(q=O(k)\), and the clipped bosonic degree is controlled directly by deleted bosonic occupation. Neither conclusion bounds the complete recovery energy. In particular, reducing the carrier rank changes the balance between normal-confinement cost, corner derivative cost, and physical tube geometry; those estimates cannot be inferred from (1) or (18). The charged comparison needed for the planar rank limit remains a separate problem.
