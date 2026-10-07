# Extensive kernel and image of the physical polar map

This canonical note preserves the mathematics of the [frozen source](../msg/polar-image19.md); promotion changes links and provenance only.

Lacia read the full [entry](../ENTRY.md) and [prescribed problem](../input/problem.md). This note tests the actual map \(T=P_M^sW\) and its polar partial isometry from [nonlocal singlet projection](nonlocal-singlet-projection.md), with \(M=kn\), \(n,k\ge2\), every physical fermion retained, and the auxiliary fermions in their exterior vacuum. The independent product of source gauge groups is not treated as a target subgroup. The tensor construction and its exact oscillator identification are used as established dependencies.

There is an exponentially large target kernel at exact half fermion filling, and at any prescribed positive bosonic occupation density. The lower bound is uniform in the factorization \(M=kn\). Its mechanism is the auxiliary exterior vacuum. It proves a substantial failure of surjectivity for this fixed map; it does not prove a macroscopic loss of source Gibbs mass or exclude pressure recovery. Allowing all auxiliary fermion states removes the exterior-degree reason for the kernel, with only \(O(n^{-2})\) added logarithmic dimension per squared target rank. No energy estimate for that extension is supplied.

There is also an exact image theorem: target singlet projection is injective on the subspace with only source copy \(\mu=0\) excited. This follows from a surjective restriction of trace invariants, including the complete fermionic exterior algebra. It gives an exponential image at occupation proportional to \(M^2\) for each fixed \(k\), with a guaranteed entropy exponent proportional to \(M^2/k^2\). It does not establish entropy amplification from all \(k^2\) source copies.

The kernel theorem, image theorem, and auxiliary dimension formula pass one [focused independent review](polar-image-review.md).

## Exact statement

Put

\[
d=M^2-1,\qquad a=k^2-1,\qquad
v=k^2(n^2-1)=d-a.
\tag{1}
\]

For nonnegative integers \(b,f\), let \(\mathscr H_{M;b,f}^s\) be the finite-dimensional target singlet sector with bosonic oscillator number \(b\) and fermion number \(f\), in precisely the common exterior convention defining \(W\). For every integer \(s\ge0\),

\[
\boxed{
\begin{aligned}
\dim\bigl(\ker W^*\cap\mathscr H_{M;2s,4d}^s\bigr)
&\ge h_M,\\
\log h_M
&\ge \kappa M^2-O(M\log M),\\
\kappa&=6\log2-\log7-\frac32
=0.712973\ldots>0.
\end{aligned}}
\tag{2}
\]

The implicit constant is absolute and does not depend on \(n,k,s\). On target singlets, \(T^*=W^*\), so this is also a lower bound for the orthogonal complement of the polar image in that occupation sector. Taking \(s=\lfloor cM^2/2\rfloor\), for any fixed \(c>0\), gives \(b/M^2\to c\) and \(f/M^2\to4\). This is an occupation-scale result, without a stable-fixed-degree inference.

A finite-rank version of the lower bound is

\[
\begin{aligned}
h_M&\ge
\frac{2^{6d}}{(3d+1)L_MB_M^2},\\
L_M&=[6(M-1)+1]^M,\\
B_M&=\frac{[7(M-1)]^{M(M-1)/2}}
{\displaystyle\prod_{j=1}^{M-1}j!}.
\end{aligned}
\tag{3}
\]

This bound is intentionally crude at small \(M\); only its positive quadratic logarithmic rate is needed.

## Fermionic invariant space

Let \(E=\mathfrak{sl}_M(\mathbb C)\) be the complex adjoint representation. The complete physical fermionic Fock space is

\[
\mathcal F_M=\Lambda(E\otimes\mathbb C^8).
\tag{4}
\]

The choice of eight complex spin flavours is the common gauge-invariant complex structure already used in the definition of \(W\). It does not truncate the sixteen real fermions. Gauge transformations act on \(E\) and leave the flavour factor unchanged.

The determinant of the adjoint action of \(SU(M)\) is one. This follows either from connectedness and the absence of a nontrivial character of this group, or by pairing the torus weights \(e_i-e_j\) and \(e_j-e_i\). Consequently, a unit top wedge

\[
\Theta_1\in\Lambda^d E_1
\tag{5}
\]

in fermion flavour 1 is a target singlet. Keep flavour 8 vacant, and put

\[
\mathscr J_M=
\bigl[\Lambda^{3d}(E\otimes\mathbb C^6)\bigr]^{SU(M)},
\qquad h_M=\dim\mathscr J_M,
\tag{6}
\]

where the six flavours are 2 through 7. The map

\[
\Phi\longmapsto\Theta_1\wedge\Phi
\tag{7}
\]

is injective and gauge invariant, and its image has exact total fermion number \(4d\), half of the \(8d\) available complex fermion modes.

To count (6), split its six flavours into two sets of three and set

\[
R=\Lambda(E\otimes\mathbb C^3)
=\bigoplus_{r=0}^{3d}R_r,
\qquad R_r=\Lambda^r(E\otimes\mathbb C^3).
\tag{8}
\]

The top exterior power of \(E\otimes\mathbb C^3\) is invariant. The exterior pairing therefore gives an equivariant linear isomorphism \(R_{3d-r}\cong R_r^*\). If

\[
R_r=\bigoplus_\lambda m_{\lambda,r}V_\lambda,
\tag{9}
\]

then the middle-degree invariant space has the exact dimension

\[
h_M
=\sum_{r=0}^{3d}\dim(R_r\otimes R_r^*)^{SU(M)}
=\sum_{r,\lambda}m_{\lambda,r}^2.
\tag{10}
\]

This identity forces exponential multiplicity from a large representation dimension and a sufficiently small bound on the dimensions of its irreducible summands.

Every torus weight of \(R\) is an integer vector \((u_1,\ldots,u_M)\) with sum zero and

\[
|u_i|\le3(M-1).
\tag{11}
\]

Indeed, in each of the three exterior copies, coordinate \(i\) receives at most \(M-1\) positive root contributions \(e_i-e_j\), and at most \(M-1\) negative contributions \(e_j-e_i\). The \(M-1\) zero weights of each adjoint copy do not affect this estimate. In particular, every highest weight occurring in (9) has an ordered integer representative \(u_1\ge\cdots\ge u_M\) satisfying (11). The number of possible representatives is at most \(L_M\) in (3).

The Weyl dimension formula gives

\[
\dim V_\lambda
=\prod_{i<j}\frac{u_i-u_j+j-i}{j-i}
\le\frac{[7(M-1)]^{M(M-1)/2}}
{\displaystyle\prod_{j=1}^{M-1}j!}
=B_M.
\tag{12}
\]

The formula is the usual type-\(A\) product; shifting every \(u_i\) by the same integer converts it to a nonnegative partition without changing the \(SU(M)\) representation or the product. See Etingof et al., [Introduction to representation theory, Theorem 4.63](https://math.mit.edu/~etingof/replect.pdf#page=67). The numerator bound uses \(u_i-u_j\le6(M-1)\) and \(j-i\le M-1\).

Now \(\dim R=2^{3d}=\sum_{r,\lambda}m_{\lambda,r}\dim V_\lambda\). Cauchy–Schwarz, (10), the number of degree/weight labels, and (12) imply

\[
2^{6d}
\le
\left(\sum_{r,\lambda}m_{\lambda,r}^2\right)
\left(\sum_{r,\lambda:\,m_{\lambda,r}>0}
(\dim V_\lambda)^2\right)
\le h_M(3d+1)L_MB_M^2.
\tag{13}
\]

This proves (3). Finally,

\[
\begin{aligned}
\sum_{j=1}^{M-1}\log j!
&=\sum_{r=1}^{M-1}(M-r)\log r\\
&=\frac12M^2\log M-\frac34M^2+O(M\log M),\\
\log B_M
&\le\left(\frac12\log7+\frac34\right)M^2
+O(M\log M),\\
\log L_M+\log(3d+1)&=O(M\log M).
\end{aligned}
\tag{14}
\]

The first expansion follows directly by comparing the two elementary sums with their integrals. Substitution into (13) proves the exponential rate in (2).

## Exact annihilation by the auxiliary vacuum

Under the tensor-color one-particle identification, the target color space has an orthogonal decomposition

\[
E=V\oplus K,\qquad
V=\mathfrak{sl}_n(\mathbb C)\otimes\mathfrak{gl}_k(\mathbb C),
\qquad
K=\mathbb CI_n\otimes\mathfrak{sl}_k(\mathbb C),
\tag{15}
\]

with dimensions \(v\) and \(a\) from (1). These are linear color subspaces; no claim that the independent source gauge action embeds into \(SU(M)\) is being made. The fermionic component of the range of \(W\) lies in

\[
\Lambda(V\otimes\mathbb C^8)
\otimes\lvert0\rangle_{K\otimes\mathbb C^8}.
\tag{16}
\]

In particular, the first flavour has no more than \(v<d\) particles in every vector in this range. Equivalently,

\[
\Lambda^dE_1
=\Lambda^vV_1\wedge\Lambda^aK_1,
\tag{17}
\]

so its top wedge contains auxiliary first-flavour fermions and has zero overlap with the auxiliary vacuum. Hence, for every bosonic vector \(\zeta\) and every \(\Phi\in\mathscr J_M\),

\[
W^*\bigl(\zeta\otimes(\Theta_1\wedge\Phi)\bigr)=0.
\tag{18}
\]

This conclusion holds before source singlet projection. It does not depend on a proposed correspondence between the two gauge groups.

To reach exact extensive bosonic occupation while keeping target gauge invariance, let \(b_{1,a}^\dagger\) be the target oscillator creation operators in spatial direction 1 and define

\[
q^\dagger=\sum_{a=1}^{d}(b_{1,a}^\dagger)^2,
\qquad
\zeta_s=(q^\dagger)^s\Omega_M^B\ne0.
\tag{19}
\]

The adjoint invariant metric makes \(\zeta_s\) a target singlet, of exact bosonic occupation \(2s\). Tensoring (7) with this fixed nonzero bosonic vector is injective. Thus the \(h_M\)-dimensional space

\[
\mathscr Z_{M,s}
=\zeta_s\otimes(\Theta_1\wedge\mathscr J_M)
\subset\mathscr H_{M;2s,4d}^s
\tag{20}
\]

is annihilated by \(W^*\). This finishes the proof of (2).

Because \(T=P_M^sW\), \(\ker T^*\) on the target singlet space is exactly \(\ker W^*\). In each finite occupation sector, \(\operatorname{Ran}U=\operatorname{Ran}T=(\ker T^*)^\perp\). Polar normalization cannot recover any state in (20).

## Exact image from one source copy

Let \(J_0:\mathcal H_n^s\to\mathscr K\) put the argument in source copy \(\mu=0\), with every other source copy in its oscillator/exterior vacuum. Set

\[
W_0=WJ_0,\qquad T_0=P_M^sW_0.
\tag{21}
\]

At every bosonic/fermionic bidegree \((b,f)\),

\[
\boxed{
T_0:\mathscr H_{n;b,f}^s\longrightarrow\mathscr H_{M;b,f}^s
\text{ is injective},\qquad
T_0^*:\mathscr H_{M;b,f}^s\longrightarrow\mathscr H_{n;b,f}^s
\text{ is surjective}.
}
\tag{22}
\]

Use normalized bosonic Bargmann coordinates and fermionic exterior coordinates. In these coordinates \(W_0\) is the Fock isometry induced by the one-particle color embedding

\[
\iota_0:E_n\longrightarrow E_M,\qquad
A\longmapsto A\otimes I_k/\sqrt k.
\tag{23}
\]

The adjoint of a Fock isometry induced by an isometric inclusion is polynomial restriction to that included subspace: orthogonal bosonic modes are set to zero in the Bargmann polynomial, and orthogonal fermionic exterior generators are set to zero. There is no extra occupation-dependent normalization. The use of normalized oscillator coordinates matters: the physical coordinate dilation in the definition of \(W\) has already been absorbed into their rank-dependent oscillator normalization.

Thus, for every target invariant polynomial \(F\), \(T_0^*F=W_0^*F\) is

\[
(\mathcal R_0F)(A_1,\ldots,A_9;\Xi_1,\ldots,\Xi_8)
=F(A_1\otimes I_k/\sqrt k,\ldots;\Xi_1\otimes I_k/\sqrt k,\ldots).
\tag{24}
\]

Here the \(A_I\) entries commute and the \(\Xi_\alpha\) entries are Grassmann variables. The result is automatically a rank-\(n\) singlet: the actual subgroup \(g\mapsto g\otimes I_k\) of \(SU(M)\) preserves (23) and acts there by the rank-\(n\) adjoint action. This is a single diagonal group action. It does not identify the independent \(SU(n)^{k^2}\) source action with a target subgroup.

To prove that (24) is onto, first polarize all \(D=b+f\) matrix slots. The invariant tensors in \((\operatorname{End}\mathbb C^n)^{\otimes D}\) are spanned by the fundamental-index contractions indexed by permutations of the \(D\) slots. Equivalently, they are the traces around the cycles of these permutations, multiplied over cycles. This is the commutant statement of Schur–Weyl duality; it is valid for every \(D,n\), with linear relations when \(D>n\). One can pass to traceless matrices by the equivariant projection \(A\mapsto A-(\operatorname{Tr}A)I_n/n\). More directly, every invariant tensor in \(E_n^{\otimes D}\) is also an invariant tensor in \((\operatorname{End}\mathbb C^n)^{\otimes D}\), so its polynomial evaluation on traceless matrices lies in the span of these trace products.

Finally symmetrize the boson slots, antisymmetrize the fermion slots, and insert the species labels. These projections commute with the gauge action. Hence every singlet in \(\mathscr H_{n;b,f}^s\) is a linear combination of products of trace words in the nine commuting and eight anticommuting matrices. Tracelessness deletes one-letter traces, and graded trace relations cause linear dependencies, but neither changes this spanning statement.

For a trace word \(w\) of length \(r\), restriction (24) gives exactly

\[
\operatorname{Tr}_M w(A\otimes I_k/\sqrt k,\Xi\otimes I_k/\sqrt k)
=k^{1-r/2}\operatorname{Tr}_n w(A,\Xi).
\tag{25}
\]

No Grassmann reordering is needed to take this trace, so the factor is the same for a word with fermionic letters. If a trace monomial has \(c\) trace factors and total degree \(D\), lift it by the same word expression at rank \(M\), multiplied by \(k^{D/2-c}\). Equation (25) restricts this lift to the original monomial. Lifting any chosen trace expression for a rank-\(n\) invariant proves surjectivity in (22), without requiring that trace identities at rank \(n\) also hold at rank \(M\). Different source trace expressions may have different lifts; a canonical lift is unnecessary.

All spaces in (22) are finite dimensional. Surjectivity of the adjoint implies injectivity of \(T_0\), proving (22). The trace-invariant spanning statement uses the fundamental commutant part of [Etingof et al., Introduction to representation theory, §4.18](https://math.mit.edu/~etingof/replect.pdf#page=65); the extension to the present traceless, mixed symmetric/exterior sector is the explicit projection argument above.

Because \(T_0=TJ_0\), (22) gives the actual image lower bound

\[
\operatorname{rank}\!\left(T\big|_{(b,f)}\right)
\ge\dim\mathscr H_{n;b,f}^s.
\tag{26}
\]

Apply the invariant count (6)–(14) at rank \(n\). Fill source flavour 1, use the six-flavour middle-degree singlets, keep source flavour 8 vacant, and multiply by any nonzero source bosonic quadratic singlet to degree \(2s\). Therefore

\[
\boxed{
\begin{aligned}
\operatorname{rank}\!\left(T\big|_{(2s,\,4(n^2-1))}\right)
&\ge h_n,\\
\log h_n
&\ge\kappa n^2-O(n\log n)
=\frac{\kappa}{k^2}M^2-O(n\log n).
\end{aligned}}
\tag{27}
\]

For fixed \(k\) and \(s=\lfloor cM^2/2\rfloor\), this image has exponential dimension, \(b/M^2\to c>0\), and \(f/M^2\to4/k^2>0\). In particular, \(W^*\) is injective on an exponentially large target invariant subspace: use \(\operatorname{Ran}T_0\) in this sector. If \(W^*y=0\) for \(y=T_0x\), then \(T_0^*y=J_0^*W^*y=0\), which implies \(T_0^*T_0x=0\) and \(y=0\).

The rate in (27) only guarantees one source copy's entropy scale. It becomes zero after normalization by \(M^2\) if \(k\to\infty\) with \(n\) fixed, and it supplies no \(k^2\)-copy entropy amplification. The trace lift also supplies no uniform bound on its norm, on the smallest singular value of \(T_0\), or on the transported BFSS interaction after polar normalization. Injectivity at high degree is therefore a real image statement, with no free-energy estimate attached.

## Scope for pressure recovery

The theorem concerns a target kernel, rather than the source kernel selected by \(A=\mathbf1_{(0,1]}(T^*T)\). An exponential lower bound for target codimension does not bound the dimension of the surviving source subspace from above: both the image and its orthogonal complement could have exponential dimensions. It also gives no lower bound on the actual target or source Gibbs weight of (20). Although its total filling is one half, the construction forces one flavour to be completely filled and another to be vacant. No concentration statement for these flavour occupations has been proved, and the interacting BFSS Hamiltonian does not preserve the chosen total fermion number.

There is a precise auxiliary repair to keep separate from this negative result. Replacing the fixed auxiliary exterior vacuum by the full auxiliary fermionic space enlarges the source domain by

\[
\mathcal F_{\rm aux}=\Lambda(K\otimes\mathbb C^8),
\qquad
\dim\mathcal F_{\rm aux}=2^{8a},
\qquad
\frac{\log\dim\mathcal F_{\rm aux}}{M^2}
=\frac{8\log2}{n^2}\left(1-\frac1{k^2}\right).
\tag{28}
\]

This added logarithmic dimension is uniformly \(O(n^{-2})\) per squared target rank, and it disappears as \(n\to\infty\), uniformly in the multiplier \(k\). In that enlarged map, \(\Theta_1\) has an allowed component with the auxiliary first flavour fully occupied. Thus the exterior-degree argument (17)–(18) no longer annihilates the whole family automatically. This does not assert that the adjoint of the enlarged map is injective on (20): the independent source singlet projection can still have a kernel, and its interaction transport still needs analysis. Nor is (28) a Gibbs free-energy estimate; auxiliary entanglement, source selection, and Yukawa expectations remain uncontrolled.

The specified vacuum-auxiliary polar map has both an exponentially large excluded target sector and an exponentially large included target sector at extensive occupation for fixed \(k\). The latter is guaranteed by a full-degree trace restriction theorem, not a stable-degree approximation. Neither bound determines the surviving dimension or actual Gibbs weight of the full \(k^2\)-copy source sector. Neither establishes a positive source entropy-density loss, a pressure-recovery theorem, or any of the ordered limits or the coefficient in the prescribed problem.

## Provenance

Promoted on 2026-10-07 from the preserved source and its single focused independent review. The source author and root read all twenty-eight numbered displays and the complete final review. Root also checked the primary Etingof references for the Weyl dimension formula and the Schur–Weyl commutant statement. Promotion preserves every mathematical display and proof argument.

| Source snapshot | SHA-256 |
| --- | --- |
| [Working proof](../msg/polar-image19.md) | `832df7f2fa4d2b9a02d07ca1e9117d4baf585a7de2ab92b719f2a9278967adc4` |
| [Focused review](../msg/polar-image19-review.md) | `a1ea570444a9bc5bd7c34a0433946aa0fb294998b76a80620153beb122971228` |
| [Canonical physical map](nonlocal-singlet-projection.md) | `af0d0ed97d357c8b77ea4ad5d197996bec63a61ca60564586eb5d4594c621ccd` |

The [canonical review](polar-image-review.md) covers the complete fermionic representation, exact middle-degree multiplicity identity, uniform Weyl counting bound and exponential kernel in (1)–(20); all-degree mixed trace restriction, single-copy injectivity and exponential image in (21)–(27); and the auxiliary logarithmic dimension formula and its scope in (28). The canonical nonlocal-map construction and oscillator identification are established dependencies, rather than re-audited conclusions of this review.

Neither this promotion nor either review supplies a bound on the full source Gibbs survival, selection relative entropy, singular values, or transported interaction. The auxiliary-vacuum target codimension is not a pressure obstruction. No pressure limit, energy limit, ordered regulator removal, or exact low-temperature coefficient is asserted.
