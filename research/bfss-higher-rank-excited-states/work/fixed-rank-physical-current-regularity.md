# Fixed-rank physical current regularity

Date: 2026-10-20. Batch: 066. Status: assembly of the actual primitive-image estimates into a relative Hölder bound for the physical low-energy current, at each fixed rank. Together with the existing mixed generator and compact zero Green estimates, this gives the ground-reduced critical-weight zero-uniform resolvent bound and the stronger-weight norm limit at zero. The deduction uses the actual finite rank tree, complete spectator factors, true internal scales, and all intermediate ground projections. The unit [ENTRY](../ENTRY.md) was read in full. The new result awaits independent review.

The first-current and domain inputs are [homogeneous first current](fixed-rank-homogeneous-first-current.md) and [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md). The unfiltered finite recursion and original compact primitive approximation are in [primitive current tree](fixed-rank-primitive-current-tree.md). The new geometric inputs are [known-image extraction](fixed-rank-known-image-extraction.md), [coordinate connection](fixed-rank-coordinate-connection.md), and [refinement phase current](fixed-rank-refinement-phase-current.md). The ground and spectral insertions use [ground-path transport](fixed-rank-ground-path-transport.md), [ground coordinate transport](fixed-rank-ground-coordinate-transport.md), and [node insertion primitive](fixed-rank-node-insertion-primitive.md).

## Physical form to approximate

Fix a rank \(n\), suppress its index, and put

$$
H=Q^2,\qquad P=1-\Pi_0(H),\qquad
\Sigma=H^{1/2},\qquad
C=P\mathcal A_{\rm raw}P,\qquad
A=\overline{F(H)CF(H)}.
\tag{1}
$$

All statements below concern the actual reducing space \(P\mathcal H_{\rm phys}\). The unfiltered charge remainder and the physical first current are

$$
\mathfrak r=i[Q,C]-Q=QRQ,\qquad
R=R^*\in\mathcal B,
\qquad
B=i[H,A]
=F(H)(2H+Q\mathfrak r+\mathfrak r Q)F(H).
\tag{2}
$$

The last identity is the established bounded first current. In the first identity, \(QRQ\) is an energy form before the spectral filters. Inverse energy powers throughout this note mean their proved homogeneous extensions.

Choose \(g\in C_c^\infty(\mathbb R)\) supported where \(F=1\), and write

$$
\mathfrak r_g=g(H)\mathfrak r g(H),\qquad
\|T\|_{\rm rel}=\|\Sigma^{-1}T\Sigma^{-1}\|.
\tag{3}
$$

We prove that some constants \(\alpha,M>0\) and actual bounded approximants \(V_L\) satisfy

$$
\boxed{
\|\mathfrak r_g-V_L\|_{\rm rel}\le CL^{-\alpha},
\qquad
\|\Sigma^{-1}[A,V_L]\Sigma^{-1}\|
\le C(1+L)^M.
}
\tag{4}
$$

No constant is asserted uniform in \(n\). The parameter \(L\) truncates the active node of a primitive kernel; it does not truncate the full physical radius of a persistent child current.

## Filtered finite tree

At a node \(j\) on one extraction path, let

$$
K_j=H_{m_j}+H_{{\rm sp},j},\qquad
\Sigma_j=K_j^{1/2},\qquad
D_j=A_{m_j}^0+D_{{\rm sp},j},\qquad
P_j=(1-\Pi_{m_j})\otimes1.
\tag{5}
$$

The spectator space includes all untouched complete children and every ancestor free center. Let \(J_j\) be the actual cut embedding from node \(j\) to node \(j-1\). The edge and its homogeneous identification are

$$
I_j=P_{j-1}J_jP_j,\qquad
\|\Sigma_{j-1}^{-1}I_j\Sigma_j\|\le C_j.
\tag{6}
$$

Retain a smooth total-energy filter \(g_j(K_j)\) at every intermediate node, with finite increasing plateaus along the descending path. This is an actual construction, not an inference from the terminal filter.

To obtain it, start from the exact charge-current recursion. At an edge, insert the separated model filter in the entire child remainder. Stop the first high-energy error at that node, retain its whole unfiltered child remainder, and continue the recursion only in the low-energy branch. The stopped error is precisely

$$
g(h+\lambda)pL^*
\bigl(\mathfrak b-f(k+\lambda)\mathfrak b f(k+\lambda)\bigr)
Lpg(h+\lambda),
\tag{7}
$$

with the complete accumulated spectator energy \(\lambda\). The node-insertion proof compactifies (7) in that node's own physical variables, before its outside filters. Its construction first cuts only the new center, which commutes with \(\mathfrak b\), and then uses the extraction cone and finite charge propagation to cut both physical endpoints. The exact compact ground-annihilating cutoff gives a primitive family \(\kappa_{L,\lambda}\) satisfying

$$
\kappa_{L,\lambda}=p\kappa_{L,\lambda}p,\qquad
\sup_\lambda\|\text{error}-g\kappa_{L,\lambda}g\|_{\rm rel}
\le CL^{-\epsilon},
\tag{8}
$$

with fixed-order compact kernel bounds, including four spectator-energy derivatives, polynomial in \(L\). The inverse energy in (8) is not differentiated in \(\lambda\).

Every original primitive has its corresponding compact ground-annihilating approximation from the primitive-current tree. Apply these approximations to the finitely many original and stopped-insertion primitives. The homogeneous identifications (6) transfer their tails to the parent. Taking the minimum of the finitely many positive exponents gives the first estimate in (4). If one compactification has a polynomial constant in an earlier cutoff, choose its cutoff as a sufficiently large fixed power of that earlier one. Finitely many such choices preserve both a positive tail exponent and polynomial local kernel bounds.

Thus \(V_L\) is a finite sum of actual ancestor lifts of compact active kernels. A stopped insertion can produce a family \(\kappa_{L,H_{\rm sp}}\), rather than a tensor \(\kappa_L\otimes1\). This dependence is retained.

## Product current and known image

At the final node of a path, let

$$
C_{j,L}
=g_j(K_j)\kappa_{j,L,H_{{\rm sp},j}}g_j(K_j),
\qquad
W_{j,L}=C_{j,L}\Sigma_j^{-1}.
\tag{9}
$$

The [exact primitive product estimate](fixed-rank-primitive-product-orbit.md) applies to the original kernels. The parameter-dependent extension in the node-insertion proof applies to the new families. In the latter case the term
\([D_{\rm sp},\kappa_{L,H_{\rm sp}}]\)
is computed by operator-valued Fourier-Duhamel calculus and the complete spectator first current; it is not set to zero. Both results give

$$
\|W_{j,L}\|+\|K_j^aW_{j,L}\|\le C_a(1+L)^M,
\qquad
\|\Sigma_j^{-1}[D_j,C_{j,L}]\Sigma_j^{-1}\|
\le C(1+L)^M
\tag{10}
$$

for every fixed finite graph order used in the local calculation. The commutator in (10) has the bounded form realization obtained on the compatible weighted core. Equivalently it can be sandwiched by the product generator's larger plateau filter.

When the image is passed upward, keep its actual order:

$$
W_{j-1,L}
=g_{j-1}(K_{j-1})P_{j-1}J_jP_jW_{j,L}.
\tag{11}
$$

The left filter in (11) gives every required upper-energy graph bound at that node. It remains valid after \(P_{j-1}\), because the projection commutes with \(K_{j-1}\). No support is assigned to the projected vector. A later support restriction comes from the actual cut embedding or the explicit scalar localizer at which the estimate is made.

## Actual edge comparison

Consider one geometric leaf of one edge comparison, with outer radius \(R\) and true internal radius \(\ell_0\le\ell\le CR\). Let \(a_{R,\ell}(u)\) be the original homogeneous row control of the arbitrary input, and let \(b_{R,\ell}(W_Lv)\) be the enlarged local graph control of the known image. The actual constructions supply

$$
\sum_{R,\ell}a_{R,\ell}(u)^2\le C\|\Sigma u\|^2,\qquad
\sum_{R,\ell}b_{R,\ell}(W_Lv)^2
\le C(1+L)^{2M}\|v\|^2.
\tag{12}
$$

The common scalar partitions are assembled before estimating their signed current. Slow weights stay outside normalized isometries. If the leaf resolves an untouched terminal child, its exact leading extraction \(J_\ell^*\) is factored first.

For the resulting matched normalized embeddings put
\(U=J'^*J\) and \(D=(1-J'J'^*)J\).
The exact retained identity is

$$
U^*dU-d=U^*[d,U]-D^*D\,d.
\tag{13}
$$

Each term needed in (13), and every complementary term excluded from this same-domain identity, has now been estimated on the actual kernels:

* The complete connection includes both coordinate-pullback endpoints, the half-density, the gauge frame, and the displaced inner amplitude. The residual scalar phase obeys \(|D\sigma|\le C\kappa_{\rm terminal}/R^3\), including degenerate commuting strata. Its derivative along the true leaf field has the same \(R^{-3/2}b_{R,\ell}\) bound. Pairing the complete connection with the arbitrary row costs at most \(CR^{-1/2}a_{R,\ell}b_{R,\ell}\).
* The geometric mismatch contains the genuine deep-scale term \(R^{-1}\ell^{-1/2}\), in addition to the outer \(R^{-3/2}\) mass and \(R^{-2}\) derivative terms. The anisotropic known-image derivative estimate gives
  \[
  F(R,\ell)
  =R^{-1}\ell^{1/2}+R^{-3/2}\ell
   +R^{-2}\ell^2+R^{-3/2}\ell^{3/2}.
  \]
  Since \((\ell^{-1/2}+R^{-1/2})F(R,\ell)\le CR^{-1/2}\), the quadratic term in (13) has the same summable pairing.
* The untouched-terminal complement is kept in the exact physical two-term difference. Its reverse cross differentiates only the original nested extraction of the arbitrary input. The other cross contains the actual composed-row dilation image. This includes the term quadratic in the extra complement without differentiating that complement. The child ground-complement endpoint uses its true \(\ell^{-1/2}\) estimate. The physical child ground endpoint uses \(\|\Pi\beta_\ell\|\le C\ell^{-2}\) and the actual ancestor free-center Hardy bound. Its coefficient is \(R\ell^{-2}F(R,\ell)\le C\). It need not decay as \(R\) tends to infinity.
* Scalar coefficients crossing a projected generator or its finite-rank ground correction use the actual \(r(y)^{-1}\) leakage and outer Hardy. The non-scalar coordinate and frame terms use the actual finite ground-kernel comparison from ground coordinate transport. The required factors are the ground vectors and their raw-generator images, whose first ordinary derivatives are controlled there. Spectator derivatives stay on the known image. No separate homogeneous estimate is assigned to a bare \(\Pi\) summand.

Every listed coefficient is bounded on \(\ell_0\le\ell\le CR\). Fixed compact onset terms are controlled by local Hardy, the finite local kernel order, and the known upper-energy graph bounds. The cut fast tails retain their arbitrarily decaying oscillator estimates after the finite derivatives used here. Equation (12) therefore sums the actual weak edge comparison:

$$
\boxed{
\left|
\left\langle u,
(D_{j-1}J_j-J_jD_j)W_{j,L}v
\right\rangle
\right|
\le C(1+L)^M\|\Sigma_{j-1}u\|\,\|v\|.
}
\tag{14}
$$

Equation (14) is used with the original edge supports and filters. It is a bounded extension of the difference on the compatible core. It does not assert that the two unbounded summands separately define bounded operators on arbitrary model vectors.

## Projection and filter order

The intermediate projections do not create a new unbounded commutator:

$$
[D_j,P_j]=[K_j,P_j]=0,\qquad
D_{j-1}I_j-I_jD_j
=P_{j-1}(D_{j-1}J_j-J_jD_j)P_j.
\tag{15}
$$

Thus (14) applies to the grouped edge. In particular a nonlocal ground projection is neither treated as a scalar cutoff nor used to infer cone support.

For an explicit total-energy filter, the actual unfiltered charge first current gives the one-inverse estimate

$$
\Sigma_j^{-1}[D_j,g_j(K_j)]\in\mathcal B,
\qquad
[D_j,g_j(K_j)]\Sigma_j^{-1}\in\mathcal B.
\tag{16}
$$

The proof is the charge-resolvent calculation in the node-insertion note: multiplying on one side by \(\Sigma_j^{-1}\) cancels the adjacent charge in both \(Q_j\) and \(Q_jR_jQ_j\). These terms act on the ordinary bounded known images (10)--(11). Neither an unfiltered product group nor a same-filter orbit theorem is required.

Telescope the finite path, keeping each \(P_j\) grouped and each \(g_j\) in place. Its geometric terms are (14), its filter terms are (16), and its terminal current term is (10). Use (6) on each earlier homogeneous edge. The exact current commutator identity and its adjoint then prove a polynomial relative bound for every lifted summand of \(V_L\).

At the physical endpoint, the current's outer \(g(H)\) lies in the plateau \(F=1\), so

$$
[A,V_L]=F(H)[C,V_L]F(H).
\tag{17}
$$

This is the legitimate plateau identity. Summing the finite tree proves the second estimate in (4). The common fixed upper physical energy support also turns the relative commutator form into an ordinary bounded form. The established weighted core supplies its \(C^1(A)\) realization.

## Relative Hölder conclusion

The first current makes \(e^{itA}\) locally bounded on the homogeneous energy space and its dual. Integrating the commutator bound for \(V_L\), then using both estimates in (4), gives

$$
\begin{aligned}
\|e^{itA}\mathfrak r_ge^{-itA}-\mathfrak r_g\|_{\rm rel}
&\le C\bigl(L^{-\alpha}+|t|(1+L)^M\bigr)\\
&\le C|t|^{\alpha/(M+\alpha)},\qquad |t|\le1.
\end{aligned}
\tag{18}
$$

This is a positive relative Hölder exponent at each fixed rank, hence a relative Dini modulus. No exterior tail for a persistent complete child term or for the ground block in (14) was used.

The exact [charge regularity reduction](fixed-rank-charge-regularity-reduction.md) now applies. For \(\chi\) supported sufficiently close to zero, set \(g=\chi F=\chi\). It writes the localized Hamiltonian current as the principal \(2Hg^2\) plus two products of \(\mathfrak r_g\) with a bounded charge multiplier. Those charge multipliers have homogeneous Lipschitz orbits from the first current. Consequently

$$
N=\chi(H)B\chi(H),\qquad
\int_0^1
\|e^{itA}Ne^{-itA}-N\|_{\rm rel}\,\frac{dt}{t}<\infty.
\tag{19}
$$

The same first-current formula gives \(N\ge cH\chi^2\) after shrinking its fixed energy support: the relative error in (2) on \(H\le\delta\) is bounded by \(2\sqrt\delta\,\|R\|\).

## Zero-energy resolvent

The mixed generator estimate is already proved:

$$
H^{-1/2}AP\rho^{-1}\in\mathcal B.
\tag{20}
$$

Ground-shift Hardy and [all-rank zero Green](all-rank-zero-green.md) give \(H^{-1/2}P\rho^{-1}\in\mathcal B\) and compactness of \(H^{-1/2}P\rho^{-s}\) for \(s>1\). The domain condition on \(P\rho^{-1}\) is part of the existing filtered generator construction.

All hypotheses of the proved [relative zero criterion](relative-mourre-zero-criterion.md) are therefore satisfied. For some fixed \(\delta>0\),

$$
\boxed{
\sup_{\substack{|\operatorname{Re}z|\le\delta\\
0<|\operatorname{Im}z|\le1}}
\|\rho^{-1}P(H-z)^{-1}P\rho^{-1}\|<\infty .
}
\tag{21}
$$

For every \(s>1\), the ground-reduced stronger-weight resolvent has the norm limit

$$
\boxed{
\lim_{\substack{z\to0\\\operatorname{Im}z\ne0}}
\rho^{-s}P(H-z)^{-1}P\rho^{-s}
=
(H^{-1/2}P\rho^{-s})^*
(H^{-1/2}P\rho^{-s}).
}
\tag{22}
$$

The limit is independent of approach angle and half-plane. At the critical weight \(s=1\), (21) is the conclusion; this argument does not assert norm convergence there.

The result removes the physical relative-regularity obstruction left open in the batch-065 image-transport note. It is a fixed-rank low-energy theorem on the actual ground complement, retaining every complete child and spectator. It does not determine whether higher-rank positive normalizable excited states exist, does not establish a limiting absorption estimate at a positive inherited threshold, and gives no constant uniform in rank or high energy.
