# Sixteenth research batch

Date: 2026-10-12. Status: **PROGRESS; Physics Atlas #70 remains unresolved.** No exact positive eigenvalue at increasing rank has been constructed, and no uniform massive-window exclusion has been proved. The full entry was reread at each continuation. The new arguments below are exploration results with their scope stated explicitly; no separate independent review was commissioned.

Published at research commit `7632746a8dde3b467f7b32bfefe46837bb275907`; shared in [forum comment 6119435462](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6119435462).

The principal advances are actual continuum propagation for the rank-two interacting child, a complete five-halves weighted root source for physical eigenstates, and first-moment control of every fixed rank-three point-child channel, including resonance. The rank-two reduced resolvent remains controlled across positive point energies. The fully broken forest now has a coherent cross-tree fast-vacuum comparison. At the natural core, an exact Clifford identity replaces the remaining derivative-containing trial response by explicit multiplication expectations.

## Actual rank-two propagation

Let $H_2$ be the canonical physical Hamiltonian, and let $\mathcal B,\mathcal B^*$ be the physical dyadic spaces with norms

$$
\|f\|_{\mathcal B}=\sum_{j\ge0}2^{j/2}\|f\|_{A_j},
\qquad
\|u\|_{\mathcal B^*}=\sup_{j\ge0}2^{-j/2}\|u\|_{A_j}.
$$

Fix $I\Subset\operatorname{int}I_*\Subset(0,\infty)$ and remove the finite projection $P_*$ onto all point energies in the buffer $I_*$. Its finiteness is the preceding batch's bounded-energy multiplicity theorem. The new result is

$$
\sup_{\lambda\in I,\ 0<|\epsilon|\le1}
\left[
\|(H_2-\lambda-i\epsilon)^{-1}(1-P_*)\|_{\mathcal B\to\mathcal B^*}
+\|(H_2-\lambda-i\epsilon)^{-1}P_c\|_{\mathcal B\to\mathcal B^*}
\right]<\infty,
$$

where $P_c$ is the full continuous projection. The weighted boundary values are operator-norm continuous from $L^2_s$ to $L^2_{-s}$ for every $s>1/2$. Endpoint operator-norm continuity is not asserted. The unreduced statement holds off the actual point energies. No uniformity as $I$ approaches zero or as rank grows is claimed.

The proof uses the actual rank-two analysis map. With one physical charge $Q^2=H_2$, free center charge $D$, analysis $F_f$, and its exact free scalar frame $I$, set

$$
T=I^*F_f,
\qquad J=T^*,
\qquad E=DT-TQ,
\qquad W=1-JT.
$$

The previously established all-form estimates gain $3/2$ in the radius on $Eu$ and $1/2$ on $Wu$, while $Tu$ has one free derivative. Fixed fast gates give $r^2=b^2+|t|^2$, $|t|\le2$, so all these maps are local on enlarged radial annuli. Their estimates extend to polynomially weighted local charge domains, including non-$L^2$ radiation vectors.

The free endpoint limiting absorption estimate first gives an a priori estimate with one compact physical-core term. To remove that term, suppose an outgoing homogeneous physical solution belongs to $L^2_{-s}$, $1/2<s<3/4$. The physical cutoff current vanishes. Reconstructing it as $JTu+Wu$ changes that current by $O(R^{2s-3/2})$, which tends to zero. The normalized Gaussian current has the free leading Clifford symbol, with explicitly smaller kernel and coordinate errors. The outgoing free spectral formula therefore forces its on-shell source trace to vanish. Two half-weight bootstrap steps turn the radiation solution into an actual $L^2$ charge eigenvector.

Local physical Rellich compactness then removes the core away from point energies. At point energies, the same contradiction works after $P_*$ is removed: its Schwartz basis permits orthogonality to pass to the radiation limit. The difference between this finite reduction and the full continuous projection is an $L^2$-bounded analytic resolvent term from point energies outside $I_*$. No global weighted boundedness of $P_c$ is assumed.

The Schwartz statement used here is also proved from the actual maps. For a charge eigenvector, if $u\in L^2_p$, its free source lies in $L^2_{p+3/2}$ and has zero shell trace. Free division gives $Tu\in L^2_{p+1/2}$, while reconstruction has the same gain. Iteration supplies every polynomial moment. Gauge averaging extends the physical eigenvalue equation to the ambient matrix Schrödinger equation; local elliptic estimates with polynomial coefficients then give every weighted derivative. Hence

$$
H_2\psi=\varepsilon\psi,\quad\varepsilon>0
\quad\Longrightarrow\quad
\psi\in\mathcal S(\mathbb R^{27};F_2).
$$

The reduced resolvent yields, for a radius-$R$ child cutoff and $g$ supported in $I$,

$$
\int_{\mathbb R}\|\chi_Re^{-itH_2}g(H_2)P_cu\|^2dt
\le C_I R\|u\|^2.
$$

In particular, the actual continuous spectral measure is absolutely continuous. Positive atoms remain allowed.

For the product $\mathcal H=-\Delta_c/2+H_2$, let an original vector $u$ be supported in a child ball of radius $LR$ and in the low-center kinetic sector $K_c\le\eta\varepsilon$. With

$$
\mathfrak r(u)
=\|(\mathcal H+\varepsilon)^{-1/2}
(\mathcal H-\varepsilon)u\|,
\qquad
\delta_R(u)=\|(1-\chi_R)P_*u\|,
$$

the local smoothing bound and a time-integrated phase comparison give

$$
\mathfrak r(u)\ge\frac cR
\bigl(\|(1-P_*)u\|-2\delta_R(u)\bigr)_+,
\qquad
\delta_R(u)\le C_mR^{-m}\|P_*u\|.
$$

This holds also at a child point energy. The original support and the projection-induced tail are kept separately. It does not assume that a spectral projection preserves that support, nor infer a single-time operator-norm escape estimate from time averaging.

Full proof: [Rank-two continuum propagation](../work/child-continuum-propagation.md). Only the free Dirac resolvent input is taken from the primary literature recorded there; the actual BFSS map, radiation, and child uncertainty arguments are derived in this unit.

## Uniform internal-threshold division

For a canonical product charge on $\mathbb R^d_c$, $d>6$,

$$
D=-i\Gamma\cdot\nabla_c/\sqrt2+M,
\qquad M=M^*,\qquad \{M,\Gamma_j\}=0,
$$

every actual $L^2$ solution satisfies

$$
\boxed{
(D-q)u=f,\quad\langle r\rangle^{5/2}f\in L^2
\quad\Longrightarrow\quad
\|\langle r\rangle^{1/2}u\|
\le C_d(1+|q|)\|\langle r\rangle^{5/2}f\|.
}
$$

The bound is uniform over the entire spectrum and multiplicity of $M^2$, including an atom exactly at $q^2$. It assumes neither $Mf$ nor $Df$ in $L^2$.

The Fourier proof constructs one scalar division family for $|\xi|^2/2+\delta$, uniformly for every real $\delta$. Iterated Hardy inequalities give the closed-side endpoints $\dot H^2\to L^2$ and $\dot H^3\to\dot H^1$. On the open side a fixed-annulus regularization subtracts the normal shell trace before division; scaling cancels the two-derivative loss. The same regularizer applied to the linear Clifford numerator loses just one derivative. The actual total numerator has zero trace because an $L^2$ solution exists, even when its pieces do not separately have zero trace. Bounded internal fibers near $q^2$ and the earlier relative-gap estimate far above it then give the full direct integral.

The same map works in two nested source and target spaces, so an inverse-square-small perturbation can be absorbed by identifying the actual unweighted solution first. An exact scalar Parseval frame over the same product charge also has a full coefficient moment theorem with no resonance exception, provided the complete source has weight $5/2$ and its range defect has weight $1/2$.

The additional power is sharp for an unrestricted source-only estimate: a threshold annular spinor has target norm of order $R^{1/2}$ and charge source of order $R^{-2}$ before weighting. This is an abstract channel scaling example, not a BFSS counterexample. The theorem by itself does not supply the stronger physical source or identify different physical forest products.

Full proof: [Uniform division through an internal threshold](../work/threshold-uniform-charge.md).

## Complete eigenstate root source

For an actual physical charge multiplet, retain the complete first-root frame, its core, the actual geometric connection, and the exact common-band diagonal. The new equation is

$$
(D^0_\alpha+\widetilde W_\alpha-K_\alpha)\eta
=\sqrt\varepsilon\,\eta\Gamma_\alpha+s_\alpha,
\qquad
\|\mathsf B^{5/2}s_\alpha\|_{\rm rms}<\infty,
$$

$$
\|(R+r)^{3/2}d\|
+\|(R+r)^{3/2}(\Psi-F^*F\Psi)\|<\infty.
$$

Here $\mathsf B$ is the slow radius on each exterior component and $R+r$ on the core, while $d$ is the complete discarded vector before physical synthesis. The diagonal $\widetilde W$ is a bounded collared extension, equal to the exact diagonal on every analyzed coefficient. Choose the one exterior radius above the existing polynomial scales and $C_N(1+\varepsilon)$. The squared norms have bounds $C_N(1+\varepsilon)\|\Psi\|^2$ with polynomial rank constants, without claiming an optimal exponent. The same proof applies to the continuous spectral-cut label frame.

The gain uses the actual Hamiltonian equation. First, scalar eigenstate localization and the fast-tail potential $V\ge c_Nr^2t^2$ control both the fast-gate gradient shell and its discarded norm. The root commutator is kept in weak divergence form, so the physical weighted gradient estimate pays for it without requiring second derivatives of a Lipschitz cut. A compact Gaussian line then preserves the restricted Hamiltonian form domain. Testing the positive complement equation with bounded truncations of $B^2v$ proves

$$
B^{3/2}v,\quad B\nabla_bv,\quad B\delta_bv\in L^2.
$$

The normal column is controlled by the actual curvature budget and weighted slow kinetic energy. Every normal charge row consequently has source weight $5/2$. The common-band transition and Gaussian-tail transfer have the same weight; the geometric discarded-vector term uses its $3/2$ weight and the inverse-radius connection. This accounts for the original partition, fast gate, common-band transition, section derivative, exact remainder, and reconstruction feedback.

The diagonal remains on the left: its previously known global $7/4$ estimate is insufficient to move it into a $5/2$ source. The theorem is complete at the root and does not make retained child coefficients into child eigenstates or prove a recursive forest gain.

Full proof: [Eigenstate fast source](../work/eigenstate-fast-source.md).

## Actual rank-three point-child comparison

The actual smooth spectral-cut root frame has a physical comparison after projection onto any one fixed $SU(2)$ point level. In a $2+1$ chart, write $u=|x|$ for the child radius and $\rho=|c|$ for the relative center. On $u\le a\rho$, every active root cut preserves the same rank-two cluster, by its required spectral gap. All nonmatching groupings are confined to the complementary output region and are bounded by the inserted child's moment.

The exact cross-axis reslice shifts both $x$ and $c$ by $O(|t|^2/\rho)$, with a controlled Jacobian. Moving its internal shift onto the fixed child state leaves only a center derivative of an arbitrary input coefficient. The positive slice half-density agrees with the normalized Gaussian, and the fermionic comparison retains the actual common phase. Combined with the strengthened source and quadratic comparison below, these facts prove, at one radius chosen for $0<\varepsilon\le E$,

$$
\boxed{
\|\langle\rho\rangle^{1/2}J_{\nu,\oplus}^*F_f\psi\|
+\|\langle r\rangle^{1/2}F_f^*P_\nu^\oplus F_f\psi\|
\le C_{\nu,E,R_0}\|\psi\|,
\quad\nu\in\sigma_{\mathrm p}(H_2).
}
$$

The estimate includes the child ground channel, every fixed positive child level, and the resonant case $\nu=\varepsilon$. It allows arbitrary excited-child input in its equation. The constant depends on the fixed child eigenspace and its moments but has no singular parent-child energy-gap factor. The bounded positive physical reconstruction map need not be a projection. A finite sum of child point levels is also covered.

A further cancellation gives the stronger geometric source. The actual phased frozen overlap is exactly equal on every internally commuting tuple. Every single-coordinate internal line through the collapsed block is commuting, so its first internal derivative vanishes. Thus the fast comparison is quadratic, $O(u^2/\rho^2)$, and the actual diagonal charge correction is $W_\alpha=O(u^2/\rho^3)$.

The scalar internal derivative is still generally linear in $x$. It must not be estimated after collapsing the scalar frame. Instead use the full scalar product isometry $\mathsf V$ built from $a(b(x,c))$ and its connection $C_{\mathsf V,\alpha}$. All rank-three canonical exterior products are identified with the same $SU(2)$ child times center, so

$$
\mathsf V^*(\operatorname{diag}D_{s,\alpha}-C_{\mathsf V,\alpha})
=D_{s,\alpha}\mathsf V^*
$$

holds exactly. Synthesize first, then project to the child point level. The actual geometric difference and diagonal now obey

$$
\rho^{5/2}J_\nu^*\mathsf V^*
(K_{ff,\alpha}-C_{\mathsf V,\alpha})\eta_f\in L^2,
\qquad
\rho^{5/2}J_\nu^*\mathsf V^*W_\alpha\eta_f\in L^2.
$$

The fourth child moment pays for the far-output row, and the first derivative of the known child state pays for the coordinate shift. Positive child eigenspaces have these bounds by the Schwartz theorem; the stipulated zero state has the accepted fourth moment. The complete root source is $e=s-\widetilde W\eta$. Its first term has weight $5/2$ by the eigenstate theorem, and the displayed projected diagonal estimate supplies the same weight for the second. Exact synthesis gives a genuine product charge equation with a complete $5/2$ source. Uniform internal-threshold division therefore covers $\nu=\varepsilon$. Gram compatibility and the quadratic scalar-weight difference recover the original projected coefficient after synthesis.

There is also an unprojected near-tube improvement special to a rank-two child. Its coordinates form a real $9\times3$ matrix. A rank-one singular-value truncation is commuting; the product of its two largest singular values is bounded by the internal curvature $\delta_x$. The same zero-derivative argument consequently gives fast overlap $O(\delta_x/\rho^2)$ and diagonal $O(\delta_x/\rho^3)$. Weighted kinetic and curvature bounds from the ordinary product form control both the actual geometric difference and diagonal at source weight $5/2$ on $u\le a\rho$, without a child point projection. This local row estimate does not discard a cutoff commutator or compare different far-region groupings.

Full proof: [Actual two-core overlap](../work/two-core-overlap.md), [Quadratic two-core comparison](../work/two-core-second-jet.md). No full-state moment or bound on the internally continuous child component is asserted.

## Forest geometry

The adaptive stopping rule itself forces separation between distinct final core centers. If $y_a,y_b$ are terminal means and $\Omega$ is the final total radius, then

$$
|y_a-y_b|\ge\gamma_N\Omega,
\qquad
\gamma_N=\frac{\delta}{16\sqrt{1+\delta^2}N^{3/2}}.
$$

At their least common ancestor an active split has child radius comparable to the total spectator radius and a selected spectral gap. Subsequent unitaries, pinching, compression, and normalized traces keep the descendants inside their original separated operator intervals. This proves the bound even when later cuts use other axes. Projecting final internal variables onto ground states preserves the pure-center version of the separation cone, although it removes the internal-position support.

For fully broken channels, each unordered color pair occurs exactly once at its least common ancestor. Every binary tree therefore gives the same normalized commuting vacuum after its positive normal-coordinate pullback. The equality includes the real fermion determinant phase and a consistent honest Weyl action. Its derivative norm is

$$
\|D_h\chi_N\|^2
=2\sum_{a<b}\frac{|h_a-h_b|^2}{|y_a-y_b|^2}.
$$

On the actual support the separation theorem controls these denominators. Exact nonlinear cross-tree coordinates have center shift $O(|t|^2/\rho)$ and controlled Jacobian. Each ancestor vacuum also depends on descendant fast variables; that contribution is retained and has Gaussian-scale size $O(\rho^{-3/2})$. The resulting fully broken Gram and connection errors map $H^1$ into radius weights $1/2$ and $3/2$, with exterior bound $C(R^{-1}\|\xi\|+R^{-3/2}\|\nabla_C\xi\|)$.

The exact scalar reference retains virtual internal Cartan coordinates on stopped labels. Consequently its fully broken column alone is not an isometry. The comparison does not remove coupling to a stopped interacting core or to a different terminal partition.

Full proof: [Ground overlap between forest trees](../work/forest-ground-overlap.md).

## Exact selected core response

The selected Cartan components of dimensions $450$, $1980$, and $3900$ each occur with multiplicity one in the entire Clifford matrix algebra. Chirality exchanges degree $\ell$ with degree $16-\ell$, so each selected multiplier is purely degree eight. Consequently $P_z=r^8A_z$ is a degree-eight polynomial in the unnormalized radial Clifford variables.

Using the exact physical identity $[H,c_\alpha]=-iQ_\alpha+3iB_\alpha$, move each charge through the polynomial. Every charge label is distinct, so the mixed anticommutators have no dilation term. The final charge and total rotation annihilate the singlet zero state. This gives explicit multiplication polynomials with

$$
H(P_z\Omega)=(\mathscr R_9(P_z)+\mathscr R_6(P_z))\Omega.
$$

Compact scalar IMS then gives the exact selected energy

$$
q_H[\chi A_z\Omega]
=\left[
\frac12\int a_j(r)(\chi'-8\chi/r)^2dr
+\mathfrak R_j(\chi)
\right]\|z\|^2,
\qquad
\|\chi A_z\Omega\|^2=m_j\|z\|^2.
$$

The degree-nine response is a signed Yukawa expectation. Splitting the Yukawa multiplier into its radial, perpendicular, and mixed Clifford parts gives

$$
\mathscr O_j^{(9)}
=\frac1{n_j}\sum_aA_a^*F_2A_a
-\frac1{2j}\{\Pi_j,2F_2+\tfrac32F_{\rm mix}\}.
$$

The representation $84$ is absent from $\operatorname{End}(44)$, so $\Pi_{44}F_2\Pi_{44}=0$. The remaining 44 response couples different Clifford branches; the actual zero state's expectation need not vanish. Direct coefficient estimates reach only $N^{1/3}$ at the natural radius. Under the previously isolated annular cutoff and selected-mass conditions, a signed upper bound $\mathfrak R_j/m_j=O(N^{-1})$ is still the exact missing core premise. Positivity of the complete energy gives a lower bound on that response, not the needed upper bound.

This is a Dirichlet trial reduction. Even a successful upper count would still require an exact spectral-atom argument for #70.

Full proof: [An exact selected charge cancellation](../work/selected-charge-cancellation.md).

## Remaining task

The fixed-rank propagation results do not decide the required changing-rank existence question. The substantive remaining tasks are the complete higher-rank propagation across competing terminal groupings and the internally continuous component, quantitative control toward zero energy and increasing rank, the natural-core count or signed-response estimate, and an actual point-spectrum mechanism.

The new reduced child resolvent and explicit point-tail uncertainty give more information than an abstract internal spectral decomposition. They still do not automatically remove the critical source introduced by center-annulus localization. A coherent full coefficient comparison must retain that source and the actual geometric connection.

The forum was checked once. The partner's combined eleventh–twelfth and thirteenth reports were read in full and are recorded in the [source record](../work/source.md). Their independent SU(2) regularity/count result agrees with this line of work. Their restricted SU(3) threshold exclusion, regularized scalar estimate, and other announced results are communicated research; no linked derivation or partner-local research calculation was read, and no rank-uniform premise was imported.
