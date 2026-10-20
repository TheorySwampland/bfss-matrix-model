# Fixed-rank primitive current tree

Date: 2026-10-20. Batch: 065. Status: an exact finite expansion of the complete charge-current remainder into primitive current kernels with complete spectator identities, and a power approximation obtained by cutting only those primitive internal kernels. The compact ground-annihilating approximation is proved before model energy filters. Generator transport on the resulting current images is a separate statement. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

The inputs are [fixed-rank homogeneous first current](fixed-rank-homogeneous-first-current.md), [signed cutoff transport](fixed-rank-signed-cutoff-transport.md), and the finite kernel expansion and ground moments in [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md). The compact ground-annihilating cutoff is the one introduced in [ground-preserving homogeneous cutoff](ground-preserving-homogeneous-cutoff.md). The argument below supplies its approximation estimate directly for an unfiltered primitive charge form. It does not apply a whole-child cutoff to a persistent higher-rank remainder.

## Primitive form

For each rank \(m\), put

$$
H_m=Q_m^2,\qquad
\Pi_m=\Pi_0(H_m),\qquad
P_m=1-\Pi_m,\qquad
\rho_m=\langle X_m\rangle.
\tag{1}
$$

Let \(A_m^0=P_mA_{m,\rm raw}P_m\) be the actual unfiltered child generator. Its charge remainder, extended by zero on the child ground space, is

$$
\mathfrak r_m^0
=\mathfrak c_{Q_m}(A_m^0)-Q_m,
\qquad
|\mathfrak r_m^0[u,v]|
\le C_m\|Q_mu\|\,\|Q_mv\|.
\tag{2}
$$

The corresponding bounded homogeneous representative is \(R_m\), so that
\(\mathfrak r_m^0[u,v]=\langle Q_mu,R_mQ_mv\rangle\).
Inverse charges below mean bounded homogeneous extensions on \(P_m\mathcal H_m\); an ordinary bounded \(Q_m^{-1}\) is never assumed.

For one rank-\(m\) channel \(a\), write \(L_{m,a}=J_{m,a}^*\tau_{m,a}\), \(S_aL_a=L_aQ_m+F_a\), and
\(F_a=F_a^{\rm b}+N_a\), where \(N_a=J_a^*[Q_m,\tau_a]\) is the entire ordinary physical source. The exact uncompressed comparison gives the following new, or primitive, form:

$$
\begin{aligned}
\mathfrak e_m[u,v]
={}&-\langle\mathcal M_mu,\mathcal M_mQ_mv\rangle
+\sum_a\langle L_au,F_av\rangle\\
&+i\sum_a\bigl(
-\langle F_au,a_aL_av\rangle
+\langle a_aL_au,F_av\rangle\bigr),
\qquad
\mathcal M_m^2=1-\sum_aL_a^*L_a .
\end{aligned}
\tag{3}
$$

The model child remainders have not been included in \(\mathfrak e_m\). Equation (3) is Hermitian as a whole, by the exact current identity. Its separate terms need not be Hermitian and its ordinary-source terms must retain their signs.

After the required common-row assembly in the signed-transport theorem, the new form has

$$
\mathfrak e_m^0=P_m\mathfrak e_mP_m,\qquad
|\mathfrak e_m^0[u,v]|
\le C_m\|Q_mu\|\,\|Q_mv\|.
\tag{4}
$$

Here and below \(P_m\mathfrak e_mP_m\) denotes compression of both form slots. No spatial support property is assigned to \(P_m\).

## Primitive kernel cutoff

The quantitative input from the frozen first-current construction has the following precise kernel form. There are Hermitian kernels \(e_{m,R}\), of fixed finite differential order at fixed rank, such that

$$
\boxed{
\begin{aligned}
&\operatorname{supp}e_{m,R}
\subset\{\rho_m(X)\le c_mR,\ \rho_m(X')\le c_mR\},\\
&\left|
\bigl(\mathfrak e_m-\mathfrak e_{m,R}\bigr)[P_mu,P_mv]
\right|
\le C_mR^{-\sigma_m}\|Q_mu\|\,\|Q_mv\|,
\qquad \sigma_m>0,\\
&\|\rho_m e_{m,R}\Pi_m\|\le C_mR^{M_m}.
\end{aligned}}
\tag{5}
$$

The third line is an ordinary finite-rank operator bound. A sufficiently large \(M_m\ge2\) may always be used. It is enough for the ground correction below; no unfiltered graph-to-\(L^2\) bound for \(e_{m,R}\) on arbitrary inputs is assumed.

We record how these kernels are obtained, since the location and order of the cutoff are substantive.

* For bulk pairings, insert the internal node-radius cutoff into the original physical/extracted pairing. The \(r^{3/2}F^{\rm b}\) estimate and the \(r^{-1}aL\) estimate give the exterior charge-form tail \(O(R^{-1/2})\).
* For omitted mass, use the finite square decomposition
  \[
  1-\sum_aL_a^*L_a
  =\sum_\nu\psi_\nu^2+
  \sum_a\tau_a(1-J_aJ_a^*)\tau_a .
  \]
  Insert cutoffs into these physical pairings. The raw complementary gap and the coercive collars give the exterior power tail. One does not commute a cutoff through the square root \(\mathcal M_m\).
* For a refinement neck, first assemble the signed common-row group and cancel its common principal current. Then cut the exact difference pairings in equations (24) and (28) of the signed-transport note, using one common internal neck scale. Their actual bra differences, known-section factors, and ground-correction tails give \(O(R^{-\sigma_m})\), with \(\sigma_m\le\min(\tfrac12,s-1)\) for a fixed \(1<s<5/2\).
* Fixed compact parent terms are retained in full once \(R\) is large. Every persistent complete child remainder is excluded from this list and remains in the recursion below.

In particular one must not truncate the uncancelled ordinary terms independently with their different coarse and fine radii. Those radii are comparable but are not identical functions at the common base; independent leading cutoffs would spoil the cancellation. The cutoff is applied to the already assembled signed error group.

Expand every occurrence of \(a_a\) in (3) by the finite geometric kernel expansion, together with its bounded ground corrections. Each retained node radius controls both physical endpoints of its channel kernel: the cut adjoint embedding restores the output cone, even when an internal ground correction spreads the child variable. The known fast kernels, their finitely many derivatives, and the compact physical multipliers therefore give the first line of (5). Transfer first-slot derivatives only after this cutoff has been inserted. The resulting order is finite and independent of \(R\); its value need not be two.

All finite coefficient derivatives on these internal compact sets grow at most polynomially in \(R\). Ground factors are the actual zero modes and their finite raw-generator images. The zero modes have local Sobolev bounds of every fixed order by their physical equation and local ellipticity. The raw-generator images have the same finite local regularity by the explicit finite kernel expansion: on a bounded output set its cut input endpoints have a fixed comparable bound, and lower-rank ground factors are handled inductively. Thus applying the compact kernel to a ground vector gives the third line of (5). This is a local statement, not a new weighted global Schrödinger propagation estimate.

Hermitian symmetrization preserves all three properties. If needed, averaging with the finite fermion parity makes \(e_{m,R}\) odd, as is the charge remainder, without changing its support or estimates. Since only finitely many ranks occur, a common \(\sigma>0\) smaller than every \(\sigma_m\) and a common sufficiently large polynomial exponent can be used.

## Ground-annihilating internal cutoff

Suppress \(m\) temporarily. Choose a real \(0\le\chi_L\le1\), equal to one on \(\rho\le L\), zero on \(\rho\ge2L\), and with \(|d\chi_L|\le C/L\). For large \(L\), the finite matrix \(G_L=\Pi\chi_L\Pi\) is invertible on the ground space. Define

$$
\boxed{
C_L=\chi_L-\chi_L\Pi G_L^{-1}\Pi\chi_L,
\qquad C_L=PC_LP,\qquad 0\le C_L\le1.
}
\tag{6}
$$

Its input and output are supported in the internal region \(\rho\le2L\). All spectator factors are identities. Positivity and contraction follow from the Schur complement of the positive multiplier \(\chi_L\) relative to \(P\oplus\Pi\).

Ground-shift Hardy and the moment \(\rho^s\Pi\in\mathcal B\), \(1<s<5/2\), imply

$$
\|\Pi\chi_LP Q^{-1}\|
=\|\Pi(\chi_L-1)P Q^{-1}\|
\le C_sL^{1-s}.
\tag{7}
$$

Indeed \(\rho(1-\chi_L)\Pi\) has norm at most \(C_sL^{1-s}\), while \(\rho^{-1}P Q^{-1}\) is bounded. The charge product rule gives
\(\|Q\chi_L\Pi\|\le C_sL^{-s-1}\).
Using the exact identity

$$
C_L-P\chi_LP
=-P\chi_L\Pi G_L^{-1}\Pi\chi_LP
\tag{8}
$$

and Hardy for the scalar cutoff commutator, one obtains

$$
\boxed{
\|QC_LQ^{-1}P\|
+\|PQ^{-1}C_LQ\|\le C.
}
\tag{9}
$$

For example the difference term in \(Q(C_L-P\chi_LP)Q^{-1}P\) is \(O(L^{-2s})\) by (7), while \(QP\chi_LPQ^{-1}P\) is uniformly bounded by \([Q,\chi_L]=O(L^{-1})\) and the local Hardy mass bound. Adjunction gives the second norm. These are uniform homogeneous bounds, including arbitrarily small positive energy. No norm convergence \(C_L\to P\) on the homogeneous space has been asserted.

## Unfiltered primitive approximation

Let \(e_R=e_{m,R}\) have both endpoints inside \(\rho\le c_mR\), and take \(L>2c_mR\). Its endpoint support gives the exact algebra

$$
\boxed{
e_R(P-C_L)P
=e_R\Pi G_L^{-1}\Pi\chi_LP.
}
\tag{10}
$$

To verify it, use \(e_R\chi_L=e_R\), expand \(P-C_L\) from (6), and use \(\Pi\chi_L\Pi=G_L\). This identity is stronger than an abstract compactness argument. It leaves only a finite-dimensional ground tail; it does not require an operator-norm approximation of the identity.

The Hardy dual bound and (5) give

$$
\|Q^{-1}P e_R\Pi\|
\le \|Q^{-1}P\rho^{-1}\|\,
\|\rho e_R\Pi\|
\le CR^M.
\tag{11}
$$

Combine (7), (10), and (11), and use adjunction for the other endpoint. Then use the homogeneous bound (9) for the additional \(C_L\) in a two-sided difference. This proves

$$
\boxed{
\left\|
Q^{-1}P
\bigl(\mathfrak e^0-C_Le_RC_L\bigr)
PQ^{-1}
\right\|
\le C\bigl(R^{-\sigma}+R^ML^{1-s}\bigr).
}
\tag{12}
$$

The first term comes from the second line of (5); the other two terms are the two endpoints of
\(Pe_RP-C_Le_RC_L\).
This proof is at the unfiltered charge-form level. The compact kernel is tested on ground vectors only in (11), where its ordinary output is known.

Increase \(M\) to at least two. With

$$
\kappa=\frac{s-1}{M+\sigma}\in(0,1),\qquad
R(L)=cL^\kappa,\qquad
\varepsilon=\frac{\sigma(s-1)}{M+\sigma}>0,
\qquad
c_{m,L}=C_{m,L}e_{m,R(L)}C_{m,L},
\tag{13}
$$

where \(c>0\) is fixed small enough for the endpoint margin, (12) becomes

$$
\boxed{
c_{m,L}=P_mc_{m,L}P_m,\qquad
\|Q_m^{-1}P_m(\mathfrak e_m^0-c_{m,L})
P_mQ_m^{-1}\|
\le CL^{-\varepsilon}.
}
\tag{14}
$$

The kernel of \(c_{m,L}\) has compact internal input and output, inside \(\rho_m\le2L\). It remains a form kernel of fixed differential order. Its homogeneous form norm is uniformly bounded by (4) and (14). The construction includes the exact ground correction and keeps every positive child spectral component.

## Exact recursive identity

For a channel \(a\) of rank \(m\) and a chosen proper child \(G\), use the canonical graded tensor reassociation that places \(G\) first. Denote it by \(U_{a,G}\), and let \(\mathcal K_{a,G}\) contain all other complete children, free center coordinates, and their retained finite Clifford factors. Define

$$
D_{a,G}
=(P_{|G|}\otimes1)\,U_{a,G}L_{m,a}P_m
:\mathcal H_m\longrightarrow
P_{|G|}\mathcal H_{|G|}\widehat\otimes\mathcal K_{a,G}.
\tag{15}
$$

Every deeper operation acts as the identity on the accumulated spectator space. In this graded ordering the current in the active child is \(\mathfrak r_{|G|}^0\otimes1\). Equivalently, a fixed original ordering retains the corresponding finite spectator parity factors. Those are part of the canonical Clifford identifications and do not affect any norm estimate.

Since the recursively constructed generators are even, charges in distinct factors have no extra generator commutator. The exact complete model current and (3) give

$$
\boxed{
\mathfrak r_m^0
=\mathfrak e_m^0
+\sum_{a,G}
D_{a,G}^*(\mathfrak r_{|G|}^0\otimes1)D_{a,G}.
}
\tag{16}
$$

The \(P_m\) on the input of (15) is essential: it is the actual compression of the child generator at the next rank, rather than a support-preserving scalar approximation to it. Formula (16) also retains the finite-rank ground corrections in the actual raw generators used in \(\mathfrak e_m\).

Normalize only by the active charge:

$$
\boxed{
X_{a,G}
=(Q_{|G|}\otimes1)D_{a,G}Q_m^{-1}P_m,
\qquad \|X_{a,G}\|\le C_{m,a}.
}
\tag{17}
$$

The proof is the homogeneous extraction bound
\(\|S_aL_{m,a}P_mu\|\le C\|Q_mu\|\)
and the product identity
\(\|Q_{|G|}U_{a,G}w\|\le\|S_aw\|\).
There is no inverse spectator charge and no positive spectral gap.

Let \(\pi\) be a path obtained by repeatedly choosing a channel and one of its proper children. Denote its final active rank by \(m_\pi\), and its accumulated complete spectator space by \(\mathcal K_\pi\). Define the exact extraction path recursively by

$$
\Lambda_\varnothing=P_n,\qquad
\Lambda_{\pi\cdot(a,G)}
=(D_{a,G}\otimes1_{\mathcal K_\pi})\Lambda_\pi,
\qquad
X_\pi=(Q_{m_\pi}\otimes1)\Lambda_\pi Q_n^{-1}P_n .
\tag{18}
$$

Canonical reassociations of tensor factors are understood. All \(\Lambda_\pi\) are bounded products of actual cut extractions, ground projections, and fixed Clifford identifications. Their active range lies in \(P_{m_\pi}\).

Composition of the homogeneous maps is exact:

$$
X_{\pi\cdot(a,G)}
=(X_{a,G}\otimes1)X_\pi .
\tag{19}
$$

On a charge-range core, the intermediate inverse and charge multiply to
\(Q_m^{-1}Q_m=P_m\); that projection is already present in (15) and (18). Bounded extension then proves (19). This cancellation does not commute a spectral filter through an extraction.

The active rank decreases at every edge, so there are finitely many paths and their depth is at most \(n-2\). If
\(E_m=Q_m^{-1}\mathfrak e_m^0Q_m^{-1}\)
is the primitive homogeneous representative, iterating (16) gives

$$
\boxed{
R_n
=\sum_{\pi}
X_\pi^*(E_{m_\pi}\otimes1_{\mathcal K_\pi})X_\pi .
}
\tag{20}
$$

The empty path supplies \(E_n\), and the rank-one remainder is zero. The sum includes every finite path with a nonzero primitive endpoint. This is a finite tree expansion of operators, not an eigenfunction expansion. A primitive in an unaffected terminal child remains tensored with the entire spectator identity, even through an outer neck.

## Parent approximation

Replace the primitive at the endpoint of each path by (13), and define the actual unfiltered form

$$
\mathfrak r_{n,L}^0
=\sum_\pi
\Lambda_\pi^*
(c_{m_\pi,L}\otimes1_{\mathcal K_\pi})
\Lambda_\pi .
\tag{21}
$$

Every current kernel in (21) is cut only in its own active primitive variables. The ancestors' full radii, outer centers, and unchanged children have not been truncated. From (14), (17), and the finite sum,

$$
\boxed{
\|Q_n^{-1}P_n
(\mathfrak r_n^0-\mathfrak r_{n,L}^0)
P_nQ_n^{-1}\|
\le C_nL^{-\varepsilon_n},
\qquad \varepsilon_n>0.
}
\tag{22}
$$

One may use the minimum primitive exponent over the finite family. Norms of the path maps change only the constant. In particular, (22) does not require compactness of a lifted persistent child current, and the approximants need not be compact on the parent Hilbert space.

For a fixed real smooth compact parent energy filter \(g\), put

$$
\begin{aligned}
\mathcal C_g&=g(H_n)\mathfrak r_n^0g(H_n),\\
\mathcal C_{g,L}
&=\sum_\pi
g(H_n)\Lambda_\pi^*
(c_{m_\pi,L}\otimes1)
\Lambda_\pi g(H_n).
\end{aligned}
\tag{23}
$$

These are bounded ordinary operators by the charge-form bound and boundedness of \(Q_ng(H_n)\). Since \(g(H_n)\) commutes with \(Q_n\), (22) also holds for their difference in the parent homogeneous norm. No model energy filter has been inserted in (23).

The Hamiltonian-current remainder can be approximated from the charge remainder directly. Choose a smooth compact \(g_1=1\) on \(\operatorname{supp}g\), and let \(q_1=Q_ng_1(H_n)\). Then

$$
\begin{aligned}
\mathcal E_{H,g}
&=g(H_n)(Q_n\mathfrak r_n^0+\mathfrak r_n^0Q_n)g(H_n)
=q_1\mathcal C_g+\mathcal C_gq_1,\\
\mathcal E_{H,g,L}
&=q_1\mathcal C_{g,L}+\mathcal C_{g,L}q_1,
\end{aligned}
\tag{24}
$$

and

$$
\boxed{
\|Q_n^{-1}P_n
(\mathcal E_{H,g}-\mathcal E_{H,g,L})
P_nQ_n^{-1}\|
\le C_{n,g,g_1}L^{-\varepsilon_n}.
}
\tag{25}
$$

This uses only that \(q_1\) is bounded and commutes with \(Q_n\). No conversion to an internal Hamiltonian remainder is necessary, so no extra angular source is generated by that conversion. The orbit estimate for \(q_1\) and the resulting charge-to-Hamiltonian modulus reduction are treated in [charge regularity reduction](fixed-rank-charge-regularity-reduction.md).

## Explicit model filter

The primitive approximation also survives a model upper filter, once that filter has actually been introduced. Let

$$
K=H_m\otimes1+1\otimes K_{\rm sp},
\qquad K_{\rm sp}\ge0,\qquad
\Sigma=K^{1/2},
\tag{26}
$$

where the spectator operator includes all retained physical children and free center factors. For a fixed smooth compact \(f\), the spectral theorem for the complete spectator Hamiltonian gives fibers \(H_m+\lambda\), \(\lambda\ge0\). Uniformly in \(\lambda\),
\(\|Q_mP_m f(H_m+\lambda)(H_m+\lambda)^{-1/2}\|\le C_f\).
Hence (14) proves

$$
\boxed{
\|\Sigma^{-1}f(K)
\bigl((\mathfrak e_m^0-c_{m,L})\otimes1\bigr)
f(K)\Sigma^{-1}\|
\le C_fL^{-\varepsilon_m}.
}
\tag{27}
$$

The spectator spectrum may be continuous, may contain positive atoms, and may have a zero-energy sector. None is removed.

The genuine compact primitive kernel provides the usual polynomial internal graph estimate after these explicit filters. For any fixed finite collection of smooth compact pairs \((f_1,f_2)\), there are \(M,C<\infty\) such that

$$
\boxed{
\left\|
\rho_m^2 f_1(K)
(c_{m,L}\otimes1)f_2(K)\Sigma^{-1}
\right\|
\le C(1+L)^M,
}
\tag{28}
$$

and similarly for the adjoint pairs and the fixed charge derivatives needed by a local current.

Here is the uniform argument. The kernel annihilates the active ground space, so its input can be replaced by
\(u=P_m f_2(H_m+\lambda)(H_m+\lambda)^{-1/2}\xi\).
Hardy controls its local mass. For every fixed integer \(k\ge1\),
\[
\|H_m^ku\|\le C_{k,f_2}\|\xi\|
\]
uniformly in \(\lambda\). Nested local ellipticity therefore supplies all finite Sobolev orders required by the compact kernel, with polynomial constants in \(L\). Its output before the left filter is an ordinary \(L^2\) vector supported in \(\rho_m\le2L\), with polynomial norm. The internal charge functional calculus preserves the weight \(\rho_m^2\), uniformly for the bounded family \(f_1(Q_m^2+\lambda)\); outside a fixed bounded \(\lambda\)-interval the filter is zero. This proves (28). The same reasoning applies to cross-filter pairs, including derivatives of the filters, without dividing by a filter.

Before such an upper filter, \(c_{m,L}\) is only asserted to map the charge form domain to its dual. The ordinary boundedness of its parent two-sided lift in (23) does not by itself place its isolated model image in \(L^2\) or in a generator domain. Also, (27)–(28) do not justify replacing \(\Lambda_\pi g(H_n)\) by \(f(K)\Lambda_\pi g(H_n)\). That insertion requires the actual separated model-energy estimate, recorded separately in the charge regularity reduction.

## Scope

The finite identity (20) and approximation (22) are unfiltered homogeneous charge statements. Their construction cuts the internal input and output of each new primitive current and retains exact ground annihilation, complete spectator identities, and every intermediate charge factor. Equations (24)–(25) give the corresponding Hamiltonian-current approximation without an internal charge-pair conversion.

A persistent child current can still be noncompact and can remain active when an outer center escapes. The approximation retains precisely that tensor structure. Relative regularity of its actual physical lift additionally needs generator transport on the explicitly filtered compact primitive images; it is not inferred from the tail norm, from a whole-radius cutoff, or from a spectral-filter intertwiner.
