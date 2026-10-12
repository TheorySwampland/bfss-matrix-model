# BFSS boundary radiation and local entry control

Date: 2026-10-12. Status: new actual SU(3) boundary statement and a quantitative passage through the existing high-boundary elimination. The result has not been independently reviewed. It proves a property of the actual radiation map; it does not determine the dark-to-bright matching block or exclude a BFSS eigenfunction.

## Result

Fix a finite ordinary reducing sum with third row greater than four, a sufficiently distant physical interface as in [finite core radiation matrix](finite-core-radiation-matrix.md), and an energy with at least one open admitted channel. The conormal traces of the actual adjoint exterior scattering tests are linearly independent on every nonempty relatively open interface patch. Their finite local Gram matrix is therefore strictly positive.

This is an actual BFSS consequence of its polynomial matrix potential, ellipticity in the full Cartesian configuration space, and the already constructed exact exterior solutions. It does not use a bare fast-mode coupling or a finite source jet. It gives a route for certifying a nonzero radiation entry from compact interface data, and shows that a sufficiently enlarged exact finite matching reduction retains every independent radiation row. It leaves the matrix $C_E=P_{\operatorname{Ran}T_E^*}A_E|_{\ker T_E}$ undetermined.

For the lowest admitted threshold $\tau$, the statement applies separately to every $E>\tau$ before the next threshold. Its lower constants may tend to zero as $E\downarrow\tau$. The [near-threshold entry construction](near-threshold-radiation-entry.md) supplies the complementary convergent exterior evaluation and its explicit opening-dependent error. The [residual certificate](bfss-entry-residual-certificate.md) treats the bounded-core and high-boundary errors.

## Actual conormal row

Use the inner product conjugate-linear in its first argument. Let $\Xi_a^-$ be the actual zero-Dirichlet adjoint exterior test of [distorted exterior matching](distorted-exterior-matching.md#physical-outgoing-inverse), including its eliminated complementary component. Let $h_a^+(R)$ be its stated free normalization and $k_a=\sqrt{2(E-e_a)}>0$. Put

$$
d_a=\frac12\partial_{n_{\rm ext}}\Xi_a^-\big|_\Sigma,
\qquad
q_a=-\frac{\sqrt{2k_a}}{\overline{h_a^+(R)}}\,d_a.
\tag{1}
$$

The outward normal here points from the exterior toward the bounded core. Local boundary elliptic regularity makes $d_a$, and hence $q_a$, smooth on the compact interface. No quotient by a possibly singular gauge orbit is used.

For any smooth physical interface value $b$, choose a compact collar extension $e_b$. The physical Green identity and the zero trace of $\Xi_a^-$ give

$$
\langle\Xi_a^-,(H_3-E)e_b\rangle
=\langle d_a,b\rangle_\Sigma.
\tag{2}
$$

Consequently the exact, flux-normalized boundary radiation map is

$$
\boxed{(T_{\partial,E}b)_a=\langle q_a,b\rangle_\Sigma.}
\tag{3}
$$

Equations (1)--(3) include every repeated exterior transition and the physical fast reconstruction. The result is a boundary integral over a compact set. Its value is independent of the extension $e_b$ because the adjoint test solves the homogeneous equation.

## Local independence

Let $U\subset\Sigma$ be nonempty and relatively open. For a coefficient vector $c$ in the finite open-channel space, define

$$
Q_Uc=\sum_a c_aq_a\big|_U,
\qquad
G_U=Q_U^*Q_U.
\tag{4}
$$

Then

$$
\boxed{G_U>0.}
\tag{5}
$$

Indeed, if $Q_Uc=0$, the corresponding linear combination

$$
\Xi_c=\sum_a
-\frac{\sqrt{2k_a}}{\overline{h_a^+(R)}}c_a\Xi_a^-
$$

has zero trace and zero conormal on $U$. Extend it by zero through that patch into the core. Both boundary distributions in the second-order Green formula vanish, so this extension solves $(H_3-E)\Xi_c=0$ distributionally in a full Cartesian neighborhood of the patch.

In Cartesian variables the physical SU(3) differential expression is a finite matrix operator

$$
H_3-E=-\frac12\Delta_{\mathbb R^{72}}I+V_4(X)I+V_F(X)-E,
\tag{6}
$$

where $V_4$ is polynomial of degree four and $V_F$ is a polynomial matrix of degree one. Its scalar principal symbol is elliptic. Analytic elliptic regularity therefore makes the extended homogeneous solution analytic, and its vanishing on the core side makes it zero in that neighborhood. Continuation through the connected exterior gives $\Xi_c=0$ everywhere. The analytic-regularity input is the linear elliptic-system theorem of [Morrey and Nirenberg](https://doi.org/10.1002/cpa.3160100204); the zero-extension argument above is the needed boundary step and does not assume an analytic interface.

The already constructed scattering tests are linearly independent: their fixed outgoing standing-wave components lie in independent free channels, while their added corrections are incoming. Equivalently the invertible retained dressing maps their span back to the independent free Dirichlet tests. Complementary reconstruction is injective because extraction returns the retained function. Hence $c=0$, proving (5).

This proof remains in the gauge-invariant, ordinary reducing subspace throughout. It uses analyticity of the ambient differential equation only after an actual physical solution has been formed. No analyticity of an abstract gauge quotient is asserted.

In particular, for the complete boundary $\Sigma$, $T_{\partial,E}$ is onto the finite open-amplitude space. An explicit right inverse is

$$
\mathcal B_E=T_{\partial,E}^*
(T_{\partial,E}T_{\partial,E}^*)^{-1}.
\tag{7}
$$

Its columns are smooth physical boundary values. Localized test data need not remain in one ordinary type; if such data are used to probe (3), project them onto the physical reducing sum before interpreting them as boundary conditions. The full-boundary right inverse (7) is already in that sum.

## A finite local certificate

Suppose approximate conormal rows $\widehat q_a$ on $U$ have a verified combined error

$$
\|Q_U-\widehat Q_U\|_{\mathbb C^n\to L^2(U)}\le\varepsilon.
$$

For example, the Hilbert-Schmidt bound $(\sum_a\|q_a-\widehat q_a\|_{L^2(U)}^2)^{1/2}$ is sufficient. Then

$$
\boxed{\lambda_{\min}(G_U)^{1/2}
\ge\sigma_{\min}(\widehat Q_U)-\varepsilon.}
\tag{8}
$$

For a specified physical boundary column $b_j$ with approximation $\widehat b_j$ and error $\delta_j$ in $L^2(\Sigma)$,

$$
\left|T_{\partial,E}(a,j)
-\langle\widehat q_a,\widehat b_j\rangle\right|
\le\varepsilon_a\|\widehat b_j\|_2
+(\|\widehat q_a\|_2+\varepsilon_a)\delta_j.
\tag{9}
$$

A strict excess of the approximate overlap above this error certifies an actual nonzero entry. For the final finite matrix, $b_j$ is the exact high-boundary lifted trace, not the uncorrected low boundary basis vector. Its error must include that lift. The companions provide the actual exterior and bounded-core residual estimates required to obtain these error numbers. No such numbers have been evaluated here.

The positivity theorem (5) proves that some finite collection of boundary probes can certify all radiation rows in principle. It supplies no numerical lower bound by itself. A local nonzero coefficient of $V_F$ or of a polynomial supercharge does not substitute for $q_a$ in (9); the [local source-jet obstruction](local-bfss-radiation-observability.md) explains the exact cancellation identity.

## Passing through the exact high-boundary lift

The local radiation statement can be retained by the existing finite reduction without a hidden loss of rows. Include the finite interior-pole coordinates, and use the notation

$$
\widehat{\mathcal M}=\widehat B+\widehat C,
\qquad \widehat B=B\oplus0,
\qquad B=(1-\Delta_\Sigma)^{1/2},
\qquad c_0=\|\widehat C\|_{L^2(\Sigma)\oplus\mathscr Z_E}.
\tag{10}
$$

The order-zero boundary remainder and the finite pole maps make $c_0$ finite. Let $\Pi=P_L\oplus I_{\mathscr Z_E}$, $Q=1-\Pi$, and $L>c_0$. Then $D=Q\widehat{\mathcal M}Q$ obeys

$$
\|D^{-1}\|_{QL^2\to QL^2}\le\frac1{L-c_0}.
\tag{11}
$$

Extend $T_{\partial,E}$ by zero on the pole coordinate and denote its adjoint by $Q_E$. Thus $Q_Ec=(\sum_a c_aq_a,0)$. The exact finite radiation map is $T_E=T_{\partial,E}\mathcal L_E$, so

$$
T_E^*=Pi Q_E-Pi\widehat{\mathcal M}^*Q
(D^*)^{-1}QQ_E.
\tag{12}
$$

Because $\Pi\widehat BQ=0$, the cross block in (12) has norm at most $c_0$. Write $g=\lambda_{\min}(Q_E^*Q_E)>0$ and $\epsilon_L=\|QQ_E\|$. It follows that

$$
\boxed{\sigma_{\min}(T_E^*)
\ge\sqrt g-\frac{L}{L-c_0}\epsilon_L.}
\tag{13}
$$

For every integer $m\ge0$, smoothness of the finitely many rows gives the explicit spectral-tail estimate

$$
\epsilon_L\le L^{-m}\|B^mQ_E\|.
\tag{14}
$$

Thus a sufficiently large retained boundary cutoff makes $T_E$ have full row rank. More quantitatively, a certified lower bound for $g$, a bound for $c_0$, and a compact-boundary Sobolev bound in (14) verify this at a specified finite cutoff. Interior pole augmentation changes neither the conclusion nor the proof.

This is not a channel-count existence argument. Enlarging the cutoff also enlarges the radiation-free coordinate space. It makes the projection

$$
P_N=I-T_E^*(T_ET_E^*)^{-1}T_E
\tag{15}
$$

well conditioned whenever (13) gives a useful lower bound, and permits a stable evaluation of the actual remaining block. In the isometric radiation-visible basis $T_E^*(T_ET_E^*)^{-1/2}$, that block is

$$
\boxed{C_E=(T_ET_E^*)^{-1/2}T_EA_EP_N.}
\tag{16}
$$

The entries of (16) still include the physical bounded-core Dirichlet-to-Neumann map. Neither elliptic uniqueness nor the full row rank just proved forces them to be nonzero on $\ker(P_NA_EP_N)$.

## Lowest-channel scope

One may specialize to an ordinary label such as $(5,5,5,0)$ and one conjugation sign, define $\tau$ as its actual lowest admitted internal point energy, and take $\tau<E<\tau_2$. The construction does not require guessing which internal SU(2) type realizes $\tau$. That minimizer, its eigenfunction or spectral projector, and its possible degeneracy are actual spectral inputs still to be computed.

At each such $E$, equations (1)--(16) give a concrete boundary evaluation problem with exact positivity of the full radiation-row Gram. They do not provide a lower constant uniform as $E\downarrow\tau$: the flux normalization itself contains $\sqrt{k_a}$, while $h_a^+(R)$ has its angular threshold behavior. A fixed-energy nonzero-entry certificate and a uniform opening law are different tasks. No numerical BFSS entry, positive observability bound on the Hermitian matching kernel, or new eigenvalue conclusion is claimed.
