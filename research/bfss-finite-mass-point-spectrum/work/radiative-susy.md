# Supersymmetry and the radiation kernel

## Result

The sixteen BFSS supercharges do not by themselves make an on-shell radiation width strictly positive. Their precise consequence is a reduction to a smaller, still undetermined form factor.

For two scalar ground-state blocks, a supersymmetry-covariant radiation amplitude from one positive-energy long multiplet has the form

$$
\mathcal A_E(n)=U(n)\bigl(\mathbf1_{256}\otimes a_E(n)\bigr),
\qquad n\in S^8.
\tag{1}
$$

The polarization matrix \(U(n)\) is fixed by the explicit BFSS channel charges. The function \(a_E\) contains the undetermined core-to-channel dynamics. Rotation covariance further reduces it to one scalar form factor \(g_\ell(E)\) for each compatible irreducible multiplicity representation. The corresponding two-block width is proportional to

$$
(2E)^{7/2}|g_\ell(E)|^2\mathbf1.
\tag{2}
$$

Supersymmetry fixes the polarization relation but does not exclude \(g_\ell(E)=0\). If the same representation occurs repeatedly in the core multiplicity space, the scalar becomes a row map and its kernel remains explicit.

There is also a useful selection rule: two scalar ground-state blocks can carry only symmetric-traceless spherical-harmonic representations in the *multiplicity left after removing the universal 256 polarizations*. This is more restrictive than checking an individual total Spin(9) type. Full scalar fragmentation has additional relative fermions, and at rank at least five every such multiplicity representation is again available. Neither availability statement proves a nonzero coupling.

All statements about an actual decay map or width below are conditional on constructing that map with the stated Ward identity and boundary-value regularity. The finite-rank BFSS limiting-absorption and exact core-to-channel map needed for that application have not been established here. The representation calculations and the block algebra are explicit deductions; no positive-eigenvalue exclusion follows from them.

## Why a bare core projection is insufficient

Fix a real supercharge \(Q\), so \(Q^2=h_N\). Let a proposed Feshbach decomposition be written formally as

$$
Q=\begin{pmatrix}A&B^*\\ B&D\end{pmatrix},
\qquad
h_N=\begin{pmatrix}H_c&V^*\\V&H_o\end{pmatrix}.
\tag{3}
$$

These equations are identities on a common invariant domain whenever the indicated products exist. Commutation \([h_N,Q]=0\) gives

$$
DV-VA=H_oB-BH_c.
\tag{4}
$$

For two charges, the compressed algebra is

$$
\{A_\alpha,A_\beta\}
=2\delta_{\alpha\beta}H_c
-B_\alpha^*B_\beta-B_\beta^*B_\alpha.
\tag{5}
$$

Thus \(V\) is not automatically an intertwiner, and the compressed core charges are not automatically a Clifford representation. If the projection commutes with even one exact real charge in the strong domain sense, then it also commutes with its square \(h_N\), so \(V=0\). An interacting core/channel split cannot acquire exact supersymmetry merely by declaring its projection invariant.

Consequently the polarization argument below applies to an actual supersymmetry-covariant *on-shell* transition map, or to a dressed effective construction for which its Ward identity has been proved. It cannot be silently applied to \(\delta(H_o-E)V\) for an arbitrary geometric cutoff or adiabatic projection. This distinction is additional to the missing strict positivity of its reduced form factor.

## Two-block charge

Choose two internal zero modes that are Spin(9) scalars. All internal supercharges annihilate them. In an orthonormal relative Jacobi coordinate, the leading asymptotic channel Hamiltonian and charges are

$$
H_{\mathrm{ch}}=\frac{|k|^2}{2},
\qquad
Q^{\mathrm{ch}}_\alpha(k)
=\sum_{I,\beta}k_I\Gamma^I_{\alpha\beta}\theta_\beta,
\qquad
\{\theta_\alpha,\theta_\beta\}=\delta_{\alpha\beta}.
\tag{6}
$$

The channel polarization module is the 256-dimensional irreducible complex Clifford module \(S\). Under Spin(9), it is \(\mathbf{44}\oplus\mathbf{84}\oplus\mathbf{128}\), as in [the scalar-block channel calculation](rank-geometry.md). A relative coordinate with an explicit reduced mass gives the same result after its canonical Jacobi normalization.

On the shell \(|k|=\sqrt{2E}\), write \(k=\sqrt{2E}\,n\). Then

$$
Q^{\mathrm{ch}}_\alpha(k)
=\sqrt{2E}\,\Gamma(n)_{\alpha\beta}\theta_\beta.
\tag{7}
$$

The matrix \(\Gamma(n)\) is real orthogonal with eight eigenvalues of each sign, hence belongs to \(SO(16)\). Its continuous map from the simply connected sphere \(S^8\) has a lift to \(\operatorname{Spin}(16)\). Acting on \(S\), choose this lift \(U(n)\) so that

$$
U(n)\theta_\alpha U(n)^*
=\Gamma(n)_{\alpha\beta}\theta_\beta.
\tag{8}
$$

It can be chosen Spin(9)-equivariantly:

$$
U(gn)=R_S(g)U(n)R_S(g)^*.
\tag{9}
$$

Indeed both sides lift \(\Gamma(gn)\); their possible sign difference is continuous on the connected group and sphere and equals plus at the identity. Equivalently, the stabilizer Spin(8) commutes with a chosen lift at a base point.

## Ward reduction

At energy \(E>0\), sixteen exact charges with \(\{Q_\alpha,Q_\beta\}=2E\delta_{\alpha\beta}\) generate the full complex matrix algebra \(\operatorname{Cl}_{16}^{\mathbb C}\simeq\operatorname{Mat}_{256}(\mathbb C)\). Their module therefore has the form

$$
\mathcal C_E=S\otimes\mathcal K_E,
\qquad
Q^c_\alpha=\sqrt{2E}\,\theta_\alpha\otimes\mathbf1.
\tag{10}
$$

Here \(\mathcal K_E\) is the remaining multiplicity space, sometimes called superspin. Rotation covariance factors as

$$
R_c(g)=R_S(g)\otimes\rho_E(g).
\tag{11}
$$

Now assume the on-shell channel map satisfies all sixteen Ward identities,

$$
Q^{\mathrm{ch}}_\alpha(k)\mathcal A_E(n)
=\mathcal A_E(n)Q^c_\alpha.
\tag{12}
$$

Equations (8), (10), and (12) imply that \(U(n)^*\mathcal A_E(n)\) commutes with the full matrix algebra acting on \(S\). The matrix-algebra commutant gives exactly (1), with

$$
a_E(n):\mathcal K_E\longrightarrow\mathbb C.
\tag{13}
$$

This deduction does not assume a particular bosonic or fermionic polarization. If the reduced form factor annihilates one multiplicity vector, the entire associated 256-dimensional supermultiplet has zero amplitude in this channel.

Rotation covariance of the amplitude and (9) give

$$
a_E(gn)=a_E(n)\rho_E(g)^{-1}.
\tag{14}
$$

Thus \(a_E\) is an intertwiner from \(\mathcal K_E\) to scalar functions on \(S^8\). The decomposition of those functions into spherical harmonics is

$$
L^2(S^8)=\widehat\bigoplus_{\ell\ge0}V_\ell,
\qquad V_\ell=\operatorname{STF}^{\ell}(\mathbb C^9),
\tag{15}
$$

with multiplicity one. This proves the two-block selection rule. It is a rule for \(\mathcal K_E\), not for an individual representation inside \(S\otimes\mathcal K_E\).

For one compatible copy \(\mathcal K_E=V_\ell\), choose an equivariant row spherical harmonic \(Y_\ell(n):V_\ell\to\mathbb C\), normalized so that

$$
\int_{S^8}Y_\ell(n)^*Y_\ell(n)\,d\Omega(n)=\mathbf1_{V_\ell}.
$$

Schur's lemma then gives

$$
a_E(n)=g_\ell(E)Y_\ell(n).
\tag{16}
$$

For \(\mathcal K_E=V_\ell\otimes M_\ell\), the more general result is \(a_E(n)=Y_\ell(n)\otimes g_\ell(E)\), where \(g_\ell(E):M_\ell\to\mathbb C\) is a row map. Several ordered two-block channels replace its scalar target by their channel-multiplicity space. Identical-block permutation symmetry may impose further parity restrictions; the derivation above can be read first for unequal ordered blocks. Such restrictions do not produce a nonzero reduced form factor.

## Width and its exact remaining kernel

Use the unitary Fourier convention and the Feshbach convention \(\Gamma(E)=\pi W^*\delta(H_{\mathrm{ch}}-E)W\), where \(\mathcal A_E(n)\) is the shell evaluation of the transition source \(W\). Since

$$
\int_{\mathbb R^9}\delta(|k|^2/2-E)F(k)\,d^9k
=(2E)^{7/2}\int_{S^8}F(\sqrt{2E}\,n)\,d\Omega(n),
$$

the compatible isotypic block has

$$
\boxed{
\Gamma_{\mathrm{two}}(E)
=\pi(2E)^{7/2}
\mathbf1_S\otimes\mathbf1_{V_\ell}\otimes
g_\ell(E)^*g_\ell(E).
}
\tag{17}
$$

The phase-space factor is positive at every \(E>0\), including \(E=O(N^{-1})\). Its smallness cannot convert a nonzero width into an exact spectral atom. Conversely, neither that positive factor nor the Ward identity proves \(g_\ell(E)\ne0\). Repeated core multiplicities leave the precise kernel \(\ker g_\ell(E)\); several channels leave the intersection of their row-map kernels.

## More than two blocks

For \(b\) scalar ground blocks, let \(m=b-1\), and use Jacobi momenta \(p_a\in\mathbb R^9\) and relative fermions \(\theta_{a\beta}\). On the positive-energy shell,

$$
\sum_a|p_a|^2=2E,
\qquad
Q^{\mathrm{ch}}_\alpha(p)=
\sum_{a,I,\beta}(p_a)_I\Gamma^I_{\alpha\beta}\theta_{a\beta}.
\tag{18}
$$

The real linear map

$$
W_p:u\longmapsto
\frac1{\sqrt{2E}}\bigl(\Gamma(p_1)u,\ldots,\Gamma(p_m)u\bigr)
\tag{19}
$$

is isometric, because \(W_p^TW_p=(\sum_a|p_a|^2)/(2E)=1\). Thus the total fermion space has an active 16-dimensional Clifford subspace and a spectator complement of dimension \(16(m-1)\). Locally on the momentum shell its module factors as

$$
F_m\simeq S\otimes T_p,
\qquad \dim T_p=256^{m-1}.
\tag{20}
$$

The same Ward argument now leaves a reduced map \(t_E(p):\mathcal K_E\to T_p\). Changing the local trivialization conjugates \(t_E\) by a unitary and does not change its kernel or \(t_E^*t_E\). The width has the invariant form

$$
\Gamma_b(E)
=\pi\mathbf1_S\otimes
\int t_E(p)^*t_E(p)\,
\delta\!\left(\frac12\sum_a|p_a|^2-E\right)d^{9m}p.
\tag{21}
$$

Hence its remaining nullspace consists exactly of the \(\xi\in\mathcal K_E\) such that \(t_E(p)\xi=0\) almost everywhere on the shell. Strict positivity requires this joint kernel to be zero. That is a dynamical injectivity statement; the sixteen Ward identities supply the factorization but not the injectivity.

### Availability at rank five

For completeness, the all-type statement of [the rotation note](rank-geometry.md) also survives after the active Clifford factor has been removed. This addresses a possible extra protection mechanism from the full superalgebra.

At a labeled momentum tuple spanning four spatial directions, the spatial stabilizer is Spin(5). The active subspace in (19) is an equivariant copy of the 16-dimensional spinor. Its orthogonal complement is therefore, as a stabilizer representation, \(m-1\) copies of that spinor. Consequently \(T_p\) restricts as \(F_1^{\widehat\otimes(m-1)}\).

Every tensorial Spin(9) representation contains a Spin(5)-fixed vector: the four-vector polynomial construction in the rotation note realizes every tensorial type, and evaluation on a generic four-frame gives this stabilizer criterion. Every spinorial Spin(9) representation contains the 4-dimensional Spin(5) spinor. One way to see the latter claim is to tensor it with the Spin(9) spinor \(\mathbf{16}\). Its constituents are tensorial and therefore have Spin(5) invariants; since \(\mathbf{16}|_{\operatorname{Spin}(5)}\) is four copies of \(\mathbf4\), tensor reciprocity gives the claim.

The module \(F_1=\mathbf{44}\oplus\mathbf{84}\oplus\mathbf{128}\) contains both a Spin(5) invariant and a Spin(5) spinor \(\mathbf4\). For the latter, use \(\mathbf{128}=\mathbf9\otimes\mathbf{16}-\mathbf{16}\), with \(\mathbf9|_{\operatorname{Spin}(5)}=\mathbf5\oplus4\mathbf1\). Thus the same two stabilizer representations occur in \(T_p\) whenever \(m\ge2\), and in particular when \(m\ge4\).

Frobenius reciprocity on the generic orbit now puts every core multiplicity type \(\mathcal K_E\) in the outgoing spectator bundle for \(m\ge4\). At still larger generic momentum rank the stabilizer is a subgroup of Spin(5), and restriction preserves the nonzero intertwiner. Smooth support on an invariant Gram-matrix patch gives actual shell profiles. For the full scalar partition, choosing distinct block-momentum lengths makes the different permutation translates disjoint; permutation averaging therefore preserves a nonzero profile, just as in the position-space argument in the rotation note.

Accordingly, at \(N\ge5\) full scalar fragmentation has room for every positive-energy supermultiplet type. The two-block selection rule is real, but cannot restore a universal symmetry confinement argument at large rank. The undetermined maps in (21) remain the relevant obstruction.

## What the one-loop interaction supplies

The protected two-body effective interaction does not calculate the missing \(g_\ell\) or \(t_E\). Nicolai–Plefka express its supersymmetric completion as

$$
S^{(1)}=\int dt\,(v^2)^2
\exp\!\left[\frac{i}{2v^2}(\theta\gamma^{ij}\theta)v_i\partial_j\right]f(X),
\qquad f(X)\propto |X|^{-7}.
\tag{22}
$$

Their derivation assumes constant velocity and fermions, and their introduction explicitly states that the Cartan effective-action approach omits bound-state contributions. [Nicolai–Plefka, hep-th/0001106v2, equations (5), (8), and introduction](https://arxiv.org/html/hep-th/0001106v2).

The associated one-loop S-matrix calculation uses asymptotic supergraviton states on both sides and computes elastic eikonal scattering. Its external state is not an unknown localized positive-energy core state. [Plefka–Serone–Waldron, hep-th/9806081, equations (2)–(11)](https://arxiv.org/html/hep-th/9806081). Thus the nonzero \(v^4/r^7\) coefficient establishes an interaction within the asymptotic channel, not nonzero overlap of every possible core multiplet with it. Importing it as a proof that (17) or (21) is injective would replace the missing core-to-channel calculation by a different amplitude.

## Remaining task

A useful exclusion theorem must construct the exact dressed radiation map and prove that its reduced form factors have no common kernel on the relevant core multiplicities, while also treating states outside the chosen core component. An affirmative construction needs a nonzero vector in that kernel and must then solve the real eigenvalue equation and the square-integrable channel range condition from [the extraction note](eigenstate-extraction.md). Neither task is settled by the supersymmetry algebra or the protected elastic interaction.

The derivations here have not received a separate independent review.
