# Fixed-rank Cartesian review

The complete written proof in [fixed-rank Cartesian infrared bound](fixed-rank-cartesian-infrared.md) passes this independent audit after correction of three missing addition signs in its displayed form estimates. No substantive gap remains in the reviewed lower-bound construction. The scope is every fixed rank followed by mass removal; no estimate uniform in rank is established.

## Geometry

Let \(r=N-1\), \(p=N(N-1)/2\), and \(k=9r\). The ordered first Cartan component makes \(SU(N)/T\times\mathcal C\) an embedded parametrization of the selected regular commuting manifold. Its dimension is \(9r+2p\). Each positive root contributes two real gauge-orbit directions of squared length \(\omega_\alpha^2\), giving exactly

\[
J_0(D)=c_N\prod_{\alpha>0}\omega_\alpha^2.
\]

The ambient root space has eighteen real coordinates. Orthogonality to its two orbit directions is exactly \(\Delta_\alpha\cdot Y_\alpha=0\), leaving sixteen real normal coordinates. There is no Cartan normal direction.

Choose the compact slow set inside a larger relatively compact open regular set. The compact tubular-neighborhood argument applies to the corresponding compact orbit family. Since the commuting manifold is conical, scaling by \(R\) scales normal injectivity radius by \(R\), shape operator norm by \(R^{-1}\), and its first base derivative by \(R^{-2}\). Thus a common injective tube can be used for every box in a finite family.

The Weingarten identity gives exactly

\[
d\Phi(v,\eta)=(I-S_Y)v\oplus D^\perp Y.
\]

Consequently the Jacobian is \(J_0\det(I-S_Y)\), with no missing normal-connection determinant. In the normal covariant coframe the metric is block diagonal; in local product frames the connection cross coefficient has size \(O(|Y|/R)\). At \(|Y|<R^{-1/4}\), either description gives inverse-metric error \(O(R^{-5/4})\). It is essential to include the normal-frame derivative when differentiating the trial amplitude; the draft does so.

The logarithmic derivative bounds \(|\nabla_Y\log J|+|\nabla_{\rm base}\log J|\le C/R\) follow from the linearity of \(S_Y\) in \(Y\), the scaled shape bounds, and \(\nabla\log J_0=2\sum\nabla\omega_\alpha/\omega_\alpha\). Uniformity is only on the chosen fixed compact regular set.

## Fermion and gauge factor

The rootwise quadratic scalar potential is

\[
\frac N2\omega_\alpha^2|Y_\alpha|^2.
\]

Together with \(-\Delta_Y/(2N)\), its sixteen real oscillators have frequency \(\omega_\alpha\) and ground energy \(8\omega_\alpha\). The charged fermion ground fills the eight negative eigenmodes of \(\Gamma\cdot\Delta_\alpha\), with energy \(-8\omega_\alpha\). All normal oscillator constants therefore agree with the problem's normalization.

For a torus element with parameter \(h\), the generator in a positive-root sector is \(\alpha(h)(N_\alpha-8)\). The fast ground has \(N_\alpha=8\), so it is torus-neutral root by root. The \(16r\) Cartan Majoranas are torus-neutral and provide the complete \(256^r\)-dimensional Clifford factor.

The positive first root component permits a smooth global spin choice over the chamber. One explicit one-particle rotation is

\[
S_\alpha(D)=\frac{1+(\Gamma\cdot u_\alpha)\Gamma^1}
{\sqrt{2(1+u_{\alpha,1})}},
\qquad u_\alpha=\Delta_\alpha/\omega_\alpha.
\]

Its derivative is \(O(R^{-1})\) on the scaled compact set. It preserves root occupation number. Hence the Gaussian times the fermionic ground map is invariant under the associated torus coordinate change, and applying \(U_F(g)\) defines a global gauge-equivariant section for every Cartan component. Pairing the sixteen real adjoint species into eight complex adjoint copies also verifies that the center acts trivially; no lift sign removes states.

Multiplication by \(J^{-1/2}\), with the orbit measure normalized to probability, gives an exact isometry. Thus neither the orbit volume nor its factors \(\omega_\alpha^2\) contribute a spectral multiplicity loss. The Weyl quotient is accounted for once, by using the ordered chamber.

## Error and domain

The tube cutoff radius \(R^{-1/4}\) exceeds the Gaussian width \(R^{-1/2}\), and the tail is bounded by a polynomial times \(e^{-c\sqrt R}\). The relevant error estimates are

\[
\begin{array}{c|c}
\text{source}&\text{form error on a normalized envelope}\\\hline
\text{inverse metric times fast kinetic}&O(R^{-5/4})O(R)=O(R^{-1/4})\\
\text{fast Jacobian cross term}&O(R^{-1})O(R^{1/2})=O(R^{-1/2})\\
\text{slow amplitude derivative after Cauchy}&O(R^{-3/2})\\
\text{cubic potential}&O(R)\,O(R^{-3/2})=O(R^{-1/2})\\
\text{linear Yukawa remainder}&O(R^{-1/2})\\
\text{quartic potential}&O(R^{-2})\\
\text{fast regulator}&O(m^2/R).
\end{array}
\]

The normal-frame generator acts as \(Y_i\partial_{Y_j}\). Its norm on the Gaussian remains bounded because the fixed compact set bounds all frequency ratios. A normalized orbit tangent has group parameter \(O(R^{-1})\), so its boson and fermion amplitude derivatives are \(O(R^{-1})\). This bound is an operator bound on the entire Cartan component space. It is therefore sufficient for arbitrary vector-valued envelopes and their linear combinations, as required by min–max.

The choice of Cauchy parameter \(R^{-1/2}\) leaves slow kinetic coefficient \(1+O(R^{-1/2})\). All potential remainders are controlled in absolute value; no unproved parity cancellation is needed.

Compact slow envelopes and the smooth normal cutoff define smooth compactly supported physical singlets inside the common injective tube. Dirichlet envelopes follow by form approximation. Disjoint slow boxes give disjoint physical supports by uniqueness of the normal footpoint, so their direct sum is valid for the variational counting argument.

## Spectral coefficient

At \(R=m^{-1}\), the slow rescaling \(s=mD\) produces semiclassical symbol

\[
\frac{|p|^2}{2N}+\frac N2|s|^2.
\]

The error in the compressed form tends to zero uniformly on each fixed compact family, and the slow kinetic coefficient tends to one. The elementary Dirichlet cube lattice count, followed by refinement and compact exhaustion, therefore yields the phase integral in the draft.

The simultaneous Weyl action is orthogonal on position and momentum. Its \(N!\) chambers partition the position space away from first-component coincidence hyperplanes of measure zero, giving the factor \(1/N!\). The canonical transformation \(Q=\sqrt N\,s\), \(P=p/\sqrt N\) has determinant one. Hence the full phase integral divided by \((2\pi)^k\) is \(u^k/k!\). Including all \(256^r\) components gives

\[
\liminf_{m\downarrow0}m^k\mathscr N_{N,m}(u)
\ge\frac{256^r}{N!k!}u^k.
\]

Stieltjes integration and Fatou then give \(\liminf m^kZ_{N,m}(\beta)\ge256^r/(N!\beta^k)\). The order of operations is important: take the mass limit for each finite compact family before exhausting toward a chamber boundary. The proof follows that order and makes no uniform estimate near coincident roots.

## External SU(2) representation check

The proposed auxiliary ball estimate also passes. Let \(\mathcal R\) be any fixed finite-dimensional unitary \(SU(2)\) representation and \(\mathcal R_+\) its center-even part. Restrict the original BFSS differential expression tensored with \(I_{\mathcal R}\) to combined invariants and the Dirichlet ball \(|X|<L\). Then the existing global SU(2) argument yields

\[
\operatorname{Tr}e^{-\beta H^{\mathcal R,D}_{m,L}}
\le\dim(\mathcal R_+)\,C_\beta(1+L)^9,
\qquad m\ge0,
\]

with \(C_\beta\) independent of \(L,m,\mathcal R\). The ball operator is its Dirichlet Friedrichs realization; no nonnegativity identity for an externally charged sector is required.

The center-odd summand has no combined invariant. In the cone, color generators become \(T_F+T_{\mathcal R}\). Their vertical kinetic square is nonnegative; their retained connection is unitary. The fast fiber trace is multiplied only by \(\dim\mathcal R_+\). Fixing the IMS scale, the ball condition implies \(r<L\), and enlargement to the full fast fiber over the slow annulus gives scalar free heat trace at most \(\operatorname{vol}(B_9(L))(\pi\beta)^{-9/2}\). The Weyl restriction may be dropped for this coarse estimate. The compact and noncone pieces have the same representation-independent scalar quartic bound, multiplied by the external dimension.

For each fixed representation, the finite-Hermite connection proof and its form-core passage apply unchanged. Their intermediate connection norms can depend on the representation, while the final unitary-transport bound does not. Adding the positive scalar regulator only improves the upper heat estimate by form order.
