# Complete-block axial domain check

## Result

The actual complete-block axial restriction has a coefficient-one Dirichlet domain inclusion at every fixed positive regulator mass, once its exact partial-Vandermonde isometry is used. The image lies in the closed sum of the slow canonical form and the actual fixed-cap fast form whenever the proposed fast family has a common lower bound. Relaxing the true residual group leaves ordinary full internal traces, including charged states. Canonical rescaling sends the child mass to `m (n_i/N)^(-1/3)`.

This note reads the [entry](../ENTRY.md), [problem](../input/problem.md), and [complete-block extension instruction](live-axial-subfamily-root18.md). The partial spectral geometry already appears in [multi-block entropy](../work/multi-block-entropy.md#block-coordinate); the present independent check concerns the actual domain, closed form, residual representation, and exact block scaling. It does not prove the new fast vacuum defect or the matrix-valued slow heat-kernel comparison. No old source is edited. A second independent checker read all nineteen displays and the complete supporting prose; the domain inclusion, coarse closure constant, scaling, center factor, trace enlargement, and residual-charge conclusion all pass without correction.

## Actual domain

Fix a partition `N=sum_i n_i` into `k` positive block ranks. Let

\[
H=S\!\left(\prod_{i=1}^kU(n_i)\right),
\qquad
\mathfrak s=\{\text{block-diagonal traceless Hermitian matrices}\},
\qquad
\mathfrak f=\mathfrak s^\perp.
\tag{1}
\]

The dimensions are `d_s=sum_i n_i^2-1` and `d_f=N^2-sum_i n_i^2`. Take `B` in `s^9` and `Y` in `f^8`, with `Y_1=0`. The slow base `B_{r,L}` imposes ordered block spectra of `B_1`, with every consecutive block cut gap greater than `r`, and

\[
\left\|\sum_{\mu=2}^9B_\mu^2\right\|_{\rm op}<L^2.
\qquad
\mathcal C_\tau=
\left\{Y:\left\|\sum_{\mu=2}^9Y_\mu^2\right\|_{\rm op}<\tau^2\right\}.
\tag{2}
\]

Strict cap inequalities define the open Dirichlet domain. Bounds with non-strict inequalities hold on its closure. The actual product slice and physical domain are

\[
\mathcal P=\mathcal B_{r,L}\times\mathcal C_\tau,
\qquad
\Omega=\{\operatorname{Ad}_g(B+Y):g\in SU(N),\ (B,Y)\in\mathcal P\}.
\tag{3}
\]

The cluster spectral projectors of `X_1` are smooth across internal block eigenvalue coincidences because all cross-block cuts remain separated. They identify its diagonal block parts and off-block parts in a way independent of the representative color frame. Thus `Omega` is invariant and open, and its exact global parametrization is `G times_H P`. The ordered spectral intervals fix block labels even when ranks coincide. No internal ordering or removal of internal collisions is needed. The fast cap is fixed and `H` invariant.

Let `P_cross(B_1)` denote the positive product of all cross-block eigenvalue differences, equivalently the product of the positive cross Sylvester determinants. It is a polynomial in the entries of `B_1`, smooth through all internal coincidences. The exact spectral measure and harmonicity are

\[
dX=c_{N,\boldsymbol n}P_{\rm cross}(B_1)^2\,dB\,dY\,d\mu(G/H),
\qquad
\Delta_{\mathfrak s}P_{\rm cross}=0.
\tag{4}
\]

The Laplacian uses the physical Hilbert–Schmidt metric, including the orthonormal relative-center directions. These are the same partial spectral identities proved in the cited multiblock source. They concern the full actual block stabilizer, not a slow graph subgroup.

A smooth physical singlet restricts to `f(B,Y)` satisfying

\[
f(\operatorname{Ad}_hB,\operatorname{Ad}_hY)=R(h)f(B,Y),
\qquad h\in H,
\qquad
U\Psi=\sqrt{c_{N,\boldsymbol n}}P_{\rm cross}f.
\tag{5}
\]

Equation (4) makes `U` an exact isometry onto the closed residual-equivariant subspace. In particular, the group acts on the slow coordinate `B` as well as on the fast coordinate and fermions.

## Core inclusion

The axial slice is a fixed linear isometric subspace of ambient configuration space. At every fixed color frame, ambient gradient projection gives

\[
q_T[\Psi]\ge
\frac{c_{N,\boldsymbol n}}{2N}
\int_{\mathcal P}P_{\rm cross}^2
\bigl(|\nabla_Bf|^2+|\nabla_Yf|^2\bigr).
\tag{6}
\]

Harmonicity in (4) and compact-core integration by parts imply

\[
\frac{c_{N,\boldsymbol n}}{2N}
\int P_{\rm cross}^2
\bigl(|\nabla_Bf|^2+|\nabla_Yf|^2\bigr)
=\frac1{2N}\int\bigl(|\nabla_BU\Psi|^2+|\nabla_YU\Psi|^2\bigr).
\tag{7}
\]

No physical orbit derivative is declared zero. Its omitted gradient contribution is nonnegative.

Every smooth physical core state compactly supported inside `Omega` has slice support compactly inside `P`. Indeed, the ambient radius bounds all slice coordinates; the compact support remains separated from all cross-cut and cap boundaries; and its restriction to the fixed slice is smooth. Multiplication by `P_cross` preserves compact smoothness. Hence `U Psi` lies in the ordinary compact smooth Dirichlet core of the actual product slice, with (5), and zero extension belongs to the base and fast Dirichlet forms. Internal block eigenvalue coincidences introduce no boundary.

The physical singlet compact core is dense in the singlet Dirichlet form domain: Haar projection preserves smoothness and replaces a compact support by its compact group saturation inside the invariant open set. This does not require a smooth cap boundary.

## Regulated closure

Write the original potential as `V_N(X)+F(X)+N m^2|X|^2/2`, where `V_N` is nonnegative and `F` is the full Yukawa matrix. For a finite constant `c_F,N`, linearity gives `||F(X)||<=c_F,N |X|`. Completing the scalar square yields

\[
q_{H_{N,m}}[\Psi]+\frac{c_{F,N}^2}{Nm^2}\|\Psi\|^2
\ge q_T[\Psi]+\langle V_N(X)\rangle_\Psi
+\frac{Nm^2}{4}\||X|\Psi\|^2.
\tag{8}
\]

This estimate is uniform over physical core vectors and their differences, at fixed `N,m`. Its constant is used only for closure, not as a heat allowance.

Unlike the empty-graph case, the complete slow quartic `V_N(B)` need not be bounded above by `V_N(B+Y)` alone. The correct domain estimate uses the orthogonal direction-one split:

\[
\frac N2\sum_{\mu=2}^9
\|[B_1,B_\mu+Y_\mu]\|_{\rm HS}^2
=
V_{\rm slow,1}(B)+V_{\rm ax}(B_1,Y)
\le V_N(B+Y).
\tag{9}
\]

The slow and cross commutators on the left occupy orthogonal color spaces. Each transverse slow matrix has operator norm at most `L` and Hilbert–Schmidt norm at most `sqrt(N)L`. Thus the remaining 28 slow commutator squares satisfy

\[
V_{\rm slow,\perp}(B)
=\frac N2\sum_{2\le\mu<\nu\le9}\|[B_\mu,B_\nu]\|_{\rm HS}^2
\le56N^2L^4,
\qquad
V_N(B)+V_{\rm ax}(B_1,Y)
\le V_N(B+Y)+56N^2L^4.
\tag{10}
\]

This deliberately coarse scalar is only a domain estimate. The intended heat comparison must use the separately proved sharper interference allowance, with its stated dependence on `tau`.

Because `ad_B` preserves the slow and fast color spaces, the even Clifford operator splits as `F(B)=F_s(B)+F_f(B)` on the fixed graded factorization `F_N=F_s tensor F_f`. The two pieces satisfy a finite linear norm bound

\[
\|F_{\rm s}(B)\|+\|F_{\rm f}(B)\|\le c_{\boldsymbol n,N}|B|,
\qquad |B|\le|B+Y|.
\tag{11}
\]

The positive regulator therefore controls their absolute expectations. Equations (6)–(11) control the flat kinetic form, slow quartic, axial fast oscillator, base regulator, and both separate Yukawa terms by a shifted physical form norm.

For precision, let the actual slow Dirichlet form and fast fiber family be

\[
A_{\rm s}^{\rm D}
=-\frac{\Delta_B}{2N}+V_N(B)+F_{\rm s}(B)+\frac{Nm^2}{2}|B|^2,
\qquad
h_B^{\rm D}
=-\frac{\Delta_Y}{2N}+V_{\rm ax}(B_1,Y)+F_{\rm f}(B)
\quad\text{on }\mathcal C_\tau.
\tag{12}
\]

The slow form is closed and semibounded by the mass absorption argument. Suppose the separately proved fast comparison gives a common bound `h_B>=-C_fast`. The shifted slow form and the direct integral of `h_B+C_fast` are nonnegative closed forms; their intersection sum is closed. The bounds above show that images of a physical form-Cauchy core sequence are Cauchy in both shifted target form norms. The isometry identifies their common Hilbert-space limit with `U Psi`. Therefore

\[
U\mathcal Q(H_{N,m,\Omega}^{\rm sing})
\subset
\mathcal Q(A_{\rm s}^{\rm D}\otimes I)\cap
\mathcal Q\!\left(\int^{\oplus}h_B^{\rm D}\,dB\right),
\qquad m>0.
\tag{13}
\]

The kinetic zero extensions are the actual Dirichlet ones. The argument is valid on the unbounded longitudinal base and does not require `P_cross` to be bounded. It does not establish the fast common lower bound or the new potential comparison; those are separate inputs to the full heat theorem. It does establish the closure needed once those core comparisons have been proved.

## Residual charge

Under the fixed slow/fast factorization, the residual representation is the tensor product of the slow orbital-plus-fermionic action and the fast orbital-plus-fermionic action. The physical image is contained in

\[
(\mathscr H_{\rm s}\otimes\mathscr H_{\rm f})^H,
\quad\text{rather than necessarily in}\quad
\mathscr H_{\rm s}^{H}\otimes\mathscr H_{\rm f}^{H}.
\tag{14}
\]

For a decoupled invariant comparator, writing each Hilbert space as its irreducible representation times multiplicity space gives the exact pattern

\[
\operatorname{Tr}_{(\mathscr H_{\rm s}\otimes\mathscr H_{\rm f})^H}
 e^{-\beta(A_{\rm s}\otimes I+I\otimes A_{\rm f})}
=\sum_{\pi\in\widehat H}
Z_{{\rm s},\pi}^{\rm mult}(\beta)
Z_{{\rm f},\pi^*}^{\rm mult}(\beta).
\tag{15}
\]

The coupled fast family in (12) need not factor as in (15); that formula displays the representation issue without assuming it does. Nontrivial slow charges can pair with conjugate fast charges. In the partition `2+1`, for example, a central-neutral fast fundamental-times-antifundamental bosonic sector contains the `SU(2)` adjoint and can pair with an adjoint slow bosonic sector. Radial compact cutoffs can keep such sections inside the actual invariant domain. The full fermion vacuum may be chosen invariant, so this issue is already present in the bosonic orbital representation.

For an upper trace bound, relaxing (14) to the entire tensor product is allowed after the actual form comparison. This produces a full ordinary slow heat trace. Replacing that trace by a product of block-singlet traces removes nontrivial positive charged contributions; no such replacement follows from residual equivariance or central neutrality. A useful charged-sector comparison would be an additional theorem. This is the same distinction kept explicit in the previous [canonical two-block heat bound](../work/two-block-canonical-heat.md) and [cluster charge control](../work/cluster-charge-control.md).

## Canonical child scaling

First split every slow block into its internal traceless tuple and scalar center:

\[
B_{i,I}=A_{i,I}+c_{i,I}I_{n_i},
\qquad \operatorname{Tr}A_{i,I}=0,
\qquad \sum_i n_ic_{i,I}=0,
\qquad
|B|^2=\sum_i|A_i|^2+\sum_i n_i|c_i|^2.
\tag{16}
\]

The internal Hamiltonian with inherited parent coefficient is

\[
H_{i,m}^{(N)}
=\frac{P_{A_i}^2}{2N}
+\frac N2\sum_{I<J}\|[A_{i,I},A_{i,J}]\|_{\rm HS}^2
+F_i(A_i)+\frac{Nm^2}{2}|A_i|^2.
\tag{17}
\]

Put `alpha_i=n_i/N` and `s_i=alpha_i^(1/3)`. The unitary bosonic dilation `A_i=s_i Z_i`, including its Lebesgue Jacobian, acts trivially on the canonical Majoranas and gives

\[
\boxed{
H_{i,m}^{(N)}\simeq s_iH_{n_i,m/s_i}^{\rm all},
\qquad
\beta_i=\beta s_i,
\qquad
m_i=\frac m{s_i}=m\left(\frac N{n_i}\right)^{1/3}.
}
\tag{18}
\]

Here `H_{n,mu}^{all}` is the original canonical differential expression on the full center-removed internal Hilbert space, before a singlet projection. Termwise, `N^(-1)s_i^(-2)=s_i/n_i`, `N s_i^4=s_i n_i`, the Yukawa term scales by `s_i`, and `N m^2s_i^2=s_i n_i(m/s_i)^2`. The dilation intertwines every gauge representation. A Dirichlet domain must be dilated along with its coordinates. One must separate centers before applying independent block dilations, because independently dilating the complete `B_i` would alter the weighted center constraint.

In orthonormal coordinates for `sum_i n_i |dc_i|^2` with `sum_i n_i c_i=0`, the relative-center sector consists of `9(k-1)` oscillators of frequency `m` and `8(k-1)` complex zero-energy center fermions. Enlarge the coupled slow domain to the whole slow coordinate space only in the upper-trace direction. The resulting factorized ordinary bound is

\[
\boxed{
\operatorname{Tr}e^{-\beta A_{\rm s}^{\rm D}}
\le
\frac{2^{8(k-1)}}{[2\sinh(\beta m/2)]^{9(k-1)}}
\prod_{i:n_i\ge2}
\operatorname{Tr}_{\rm all}
 e^{-\beta s_iH_{n_i,m/s_i}^{\rm all}}.
}
\tag{19}
\]

Each rank-one center-removed child factor equals one. The relative-center factor already accounts for every central color and must not be counted again inside child factors. Domain enlargement precedes this product formula; the ordered spectral constraint and transverse Gram cap generally couple internal and center coordinates.

## Prior result and new interface

The exact partial-Vandermonde measure and harmonicity are already proved in [multi-block entropy](../work/multi-block-entropy.md), and the actual spectral-block trace mechanism appears in [local cluster trace](../work/cluster-local-trace.md). That local theorem uses an internal amplitude cap in every direction and a scalar replacement of the internal Yukawa term; its separation condition depends on the mass. The [canonical two-block heat theorem](../work/two-block-canonical-heat.md) already retains ordinary complete child traces on a normal tube, with the displayed one-quarter coefficient and its normal connection. The exact child dilation is also already explicit in [external-charge heat](../work/two-block-external-charge-heat.md#ambient-coefficient-by-dilation).

The intended new complete-block axial result therefore concerns a different retained comparison: an arbitrary fixed block partition, a fixed axial fast space, a bound only on the transverse slow Gram norm, and the full slow canonical reference with no kinetic coefficient loss. Its new bosonic interference allowance, cross-fermion vacuum estimate, and matrix-valued slow heat comparison must be established separately. This domain check does not remove the charged-sector interface, supply a global cover, or prove a prescribed thermal limit.
