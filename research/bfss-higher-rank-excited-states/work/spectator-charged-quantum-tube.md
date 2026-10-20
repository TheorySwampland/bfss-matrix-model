# Spectator charged quantum tube

Date: 2026-10-20. Batch: 060. Status: a full-operator logarithmic quantum estimate for the actual charged reflection-preserving family, including its separate circular stratum; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [charged eccentric dichotomy](spectator-charged-cartan-neighborhood.md), [complete transverse tensor](spectator-confined-quantum-route.md#complete-transverse-coefficient), and [Cartan quantum tube](spectator-cartan-quantum-tube.md). No old coefficient calculation, cone certificate, or diagnostic is rerun.

## Result

Fix a common occupied energy \(\mathcal E>0\), a polarization angle and shear radial asymmetry satisfying

$$
0<\varepsilon\le1/2048,\qquad
0\le e_s\le1/2048.
\tag{1}
$$

The exact angular momenta are those of the accepted charged family:

$$
\begin{aligned}
\lambda_s^2&=\frac{3\sqrt3(1-e_s^2)}{(3+e_s^2)^{3/2}},\\
\ell_s&=\lambda_s(4\mathcal E/3)^{3/4}\kappa^{-1/4},
&
\ell_a&=2\sin\varepsilon\,\ell_s,\\
\lambda_a&=2\rho\sin\varepsilon\,\lambda_s,
&
\rho&=\left(\frac{12\mu^2}{25\kappa}\right)^{1/4}.
\end{aligned}
\tag{2}
$$

Let \(M_{\varepsilon,e_s}\) contain every occupied phase and its simultaneous physical rotation. It is a compact embedded isotropic manifold. Its dimension is seven for \(e_s>0\), and six for the separate circular stratum \(e_s=0\).

Keep the full operator

$$
P_{h,\zeta}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4+hF-\zeta h^{4/3}
\tag{3}
$$

on the inherited minimal domain, with all 45 configuration variables and the complete finite Clifford fiber. For each fixed parameter choice (1), there are fixed \(\epsilon_0>0\), \(K_0>1\), and \(B>1\) such that, for

$$
h^{1/2-\nu}\le r\le\epsilon_0h^{1/4},
\qquad 0<\nu<1/4,\qquad
L_r=\log(K_0^2r^2/h),
\tag{4}
$$

bounded invariant phase-space cutoffs \(\chi_r,\Gamma_r\) satisfy

$$
\operatorname{supp}\Gamma_r
\subset
\{r/B<\operatorname{dist}(\,\cdot\,,M_{\varepsilon,e_s})<Br\},
\tag{5}
$$

and

$$
\boxed{
\begin{aligned}
\frac{ch}{L_r}\|\chi_ru\|^2
\le{}&C\|P_{h,\zeta}u\|\,\|u\|
+Ch\|\Gamma_ru\|^2\\
&+C\left(\frac{h^2}{r}+\frac{h^3}{r^3}
+h^2+\frac{h^{3/2}}{L_r}\right)\|u\|^2
+O_\nu(h^N)\|u\|^2
\end{aligned}}
\tag{6}
$$

for every actual minimal-domain vector. The cutoff \(\chi_r\) selects an inner full phase-space tube. The exponent \(N\) is arbitrary.

At \(r=\epsilon_0h^{1/4}\), normalized vectors with positive inner mass and collar norm \(o(L_r^{-1/2})\) therefore have residual at least \(ch/\log(1/h)\). Target-residual vectors with \(\|P_{h,\zeta}u_h\|=o(h^{4/3})\) and positive inner mass must instead have collar squared norm at least \(c/L_r\).

The full-fiber Husimi measure of every normalized target-residual sequence also obeys

$$
\limsup_{h\to0}
\mu_h\{\operatorname{dist}(\,\cdot\,,M_{\varepsilon,e_s})
\le h^{1/2-\nu}\}
\le C_1\nu^\eta,
\tag{7}
$$

for some fixed \(C_1,\eta>0\). Consequently its mass in any tube of width \(h^{1/2-o(1)}\) tends to zero.

All constants concern a fixed parameter choice, or a compact parameter family with the same regular stratum and uniform tubular geometry. Uniform constants through \(e_s\downarrow0\) or \(\varepsilon\downarrow0\) are not asserted. The endpoint geometry is addressed below.

## Actual compact phase space

Use \(w=\sqrt{2/(3\mu)}\,a\) and \(k=12\mu^2/25\). The actual canonical momentum is \(p_w=-\dot w\). In the fixed body frame set

$$
E=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},\qquad
F_\varepsilon
=\cos\varepsilon\frac{\operatorname{diag}(1,1,-2)}{\sqrt6}
+\sin\varepsilon\,O_{12}.
\tag{8}
$$

The shear occupies the oriented plane \(P_\varepsilon=\operatorname{span}(E,F_\varepsilon)\). The spin-one variable occupies the physical \(xy\) plane.

For \(e_s>0\), the fixed shear level
\(H_s=\mathcal E,\ L_s=\ell_s\) is a regular compact central-quartic torus \(\mathbb T_s^2\). The spin-one level
\(H_a=\mathcal E,\ L_w=-\ell_a\) is a regular compact torus \(\mathbb T_a^2\). The sign of \(L_w\) follows from \(p_w=-\dot w\). Equation (2) gives \(0<\lambda_s<1\) and \(0<\lambda_a<1\), so neither planar level is a circular critical level.

These are full invariant tori, including every radial and angular phase. Angular precession does not require adding an unbounded phase variable. Explicitly, for a central orbit with positive velocity angular momentum \(\ell\), the radius and its signed radial momentum traverse a smooth periodic curve. If its period is \(T_r\), let \(\beta_r\) be the uniformly advancing radial angle and put

$$
\omega_\phi=\frac1{T_r}\int_0^{T_r}\frac{\ell}{R(t)^2}\,dt.
\tag{9}
$$

Subtracting a periodic primitive of \(\ell/R(t)^2-\omega_\phi\) from the physical polar angle gives an angular coordinate advancing at constant speed \(\omega_\phi\). Thus the flow is a rigid translation on the two angle variables. The negative canonical spin-one momentum changes its symplectic sign, not this description of the actual trajectory.

Let \(z_s\in\mathbb T_s^2\), \(z_a\in\mathbb T_a^2\), and rotate both occupied factors by \(R\in\mathrm{SO}(3)\). The oriented physical normalizer of \(P_\varepsilon\) is exactly

$$
H_\varepsilon^+=\{I,R_z(\pi)\}.
\tag{10}
$$

Indeed its nonzero charge vector
\(j(E,F_\varepsilon)=2\sin\varepsilon\,e_z\)
forces an orientation-preserving normalizer to fix \(e_z\). Under \(R_z(\phi)\), preserving both the nonzero \(E_0\) and \(O_{12}\) components of \(F_\varepsilon\) leaves only \(\phi=0,\pi\). Orientation-reversing plane normalizers reverse \(\ell_s\), so they do not identify points of the fixed positive-angular-momentum torus.

The nontrivial element of (10) acts trivially on the entire shear torus and sends \((w,p_w)\) to \((-w,-p_w)\). Consequently the actual saturated family is

$$
\boxed{\quad
M_{\varepsilon,e_s}
=\bigl(\mathrm{SO}(3)\times\mathbb T_s^2\times\mathbb T_a^2\bigr)/
\mathbb Z_2,\qquad e_s>0,
\quad}
\tag{11}
$$

with free deck action

$$
(R,z_s,z_a)\longmapsto(RR_z(\pi),z_s,-z_a).
\tag{12}
$$

In the torus angles, this is a spin angular-angle shift by \(\pi\). The point stabilizer of the complete occupied state under physical rotations is trivial: the nonidentity shear stabilizer negates the nonzero spin-one pair.

The joint shear pair \((S,P_S)\) spans \(P_\varepsilon\) at every phase because \(\ell_s>0\), including radial turning points. Equality of two parameterized states therefore gives precisely the deck transformation (12). A differential kernel would require an infinitesimal physical rotation preserving \(P_\varepsilon\); its normalizer has zero Lie algebra. The rotation variation and then the two torus variations must vanish. Thus (11) is an injective immersion after the quotient, and compactness gives an embedding.

The product of a bi-invariant metric on \(\mathrm{SO}(3)\) and flat angle metrics descends through (12). The base flow fixes \(R\) and translates four angles, so it is an isometry. No rational independence of its frequencies is needed.

## Exact charge and isotropy

The occupied factors have separate nonzero physical charges

$$
J_s=2\sin\varepsilon\,\ell_s\,n,\qquad
J_a=-\ell_a n,\qquad n=Re_z.
\tag{13}
$$

Equation (2) makes their sum identically zero on the entire product of tori, for all four phases.

Each fixed planar central torus is Lagrangian in its four-dimensional planar phase space. The pulled-back canonical one-form on their product is therefore closed, with the negative sign retained on the spin-one factor. Its component in a physical rotation direction is the pairing with \(J_s+J_a\), which vanishes identically. Equivalently,

$$
\omega(X_\xi,v)=d\langle J_s+J_a,\xi\rangle(v)=0
\tag{14}
$$

for every tangent vector to the saturation. This includes rotation–torus and rotation–rotation pairings. Hence the seven-dimensional manifold (11) is isotropic.

At \(e_s=0\), the shear level becomes its circular orbit \(S_s^1\). The correct compact base is

$$
\boxed{\quad
M_{\varepsilon,0}
=\bigl(\mathrm{SO}(3)\times S_s^1\times\mathbb T_a^2\bigr)/
\mathbb Z_2,\qquad
\dim M_{\varepsilon,0}=6.
\quad}
\tag{15}
$$

The same quotient, embedding, charge-cancellation, and isotropy arguments apply. Its flow is a rigid translation in three angles. The two additional normal phase directions produced by this dimension drop remain in the quantum problem; a collapsed radial angle is not retained as a fictitious base variable.

## Intrinsic selected bundle

For \(\varepsilon>0\), the common invariant line of \(E,F_\varepsilon\) is uniquely \(\mathbb Re_z\). On the actual family its oriented direction is recovered intrinsically by

$$
n=\frac{J_s}{|J_s|},
\qquad |J_s|=2\sin\varepsilon\,\ell_s>0.
\tag{16}
$$

There is no need to choose instantaneous eigenvectors of \(S\). Put \(R_n=I-2nn^{\mathsf T}\). In each perpendicular spatial copy define the odd matrix subspace by the smooth projector

$$
\Pi_-(B)=\tfrac12(B-R_nBR_n).
\tag{17}
$$

Its range consists of \(nv^{\mathsf T}+vn^{\mathsf T}\), \(v\perp n\), and has dimension two. The full selected configuration bundle is
\(\mathbb R^6\otimes\operatorname{Ran}\Pi_-\), of rank twelve. Position and momentum give a symplectic bundle \(E_{\rm hyp}\) of rank twenty-four.

The complete accepted perpendicular tensor preserves (17) along every occupied trajectory; the spin-one contribution depends only on \(|a|^2\). The charged-family certificate gives its \(12+12\) exponential dichotomy, with no condition on the complementary cocycle. The base has \(b=p_b=0\), so these variations survive the linearized physical moment constraint and inject into the symplectic normal bundle.

Writing \(d=\dim M_{\varepsilon,e_s}\), the full shared model is

$$
T^*M_{\varepsilon,e_s}
\oplus E_{\rm hyp}^{24}
\oplus N_{\rm rest}^{\,66-2d}.
\tag{18}
$$

For \(e_s>0\), the normal ranks are \(76=24+52\). For \(e_s=0\), they are \(78=24+54\). The complement contains all fourteen spin-three phase variables, all thirty-six complementary perpendicular phase variables, and the remaining two or four occupied-factor normal variables. Together with the base cotangent variables, (18) retains all ninety phase coordinates.

## Metric bundle and quantum connection

The base flow is isometric on each fixed compact manifold above. The uniform selected dichotomy therefore gives smooth unstable and stable bundles \(V=E^u\), \(E^s\), of rank twelve. This follows by differentiating the contracting graph transform: the highest phase derivative is multiplied by the same fiber contraction, while the base derivative has norm one. Iteration gives every fixed derivative. No comparison with the unclassified complementary exponents is required.

Choose one fixed backward time \(T\) with contraction factor at most one half on \(V\), and put

$$
g_m(v,v)=\int_0^T\|\Phi_m(-t)v\|^2\,dt.
\tag{19}
$$

The metric is smooth, positive, and equivariant. Its derivative along the lifted flow is
\(\|v\|^2-\|\Phi_m(-T)v\|^2\ge3\|v\|^2/4\).
The symplectic pairing identifies \(E^s\) with \(V^*\). In metric-orthonormal unstable frames and dual stable frames, the covariant selected generator has

$$
\dot X=B(m)X,\qquad
\dot\Xi=-B(m)^{\mathsf T}\Xi,\qquad
\operatorname{Sym}B(m)\ge\lambda_0I.
\tag{20}
$$

The coupled two-dimensional unstable block need not have a preferred scalar splitting. No flat frame or global eigenvector is assumed.

Choose a metric connection on \(V\), its dual on \(V^*\), and a split symplectic connection on the remaining normal bundle. A local model one-form for the selected part is

$$
\alpha=I_a\,dm^a+\Xi\cdot(dX+a_a(m)X\,dm^a)+\alpha_{\rm rest},
\qquad a_a(m)^{\mathsf T}=-a_a(m).
\tag{21}
$$

Thus local canonical base momentum differs from \(I_a\) by the quadratic angular generator
\(\ell_{a_a}=\Xi\cdot a_aX\) and a complementary connection term. A fixed relative Moser map identifies this model with an ambient neighborhood.

Quantize on fiber half-densities of the real vector bundle \(V\). The intrinsic selected operators are

$$
Q_X=|X|_g^2,\qquad
Q_\Xi=-h^2\Delta_{V,g}.
\tag{22}
$$

Metric parallel transport preserves both. In a local orthonormal frame, the connection generator is

$$
\ell_a^w=-ih(aX)\cdot\partial_X,\qquad a^{\mathsf T}=-a,
\qquad
[\ell_a^w,Q_X]=[\ell_a^w,Q_\Xi]=0.
\tag{23}
$$

Consequently the covariant base momenta and every symmetrically ordered complementary quadratic operator commute exactly with radial functions of (22). Curvature produces the same skew angular generators, so it introduces no logarithmic commutator error. Replacing covariant momenta by canonical ones changes the selected matrix by a skew connection term and leaves its positive symmetric part unchanged. Changes in the other quadratic Taylor terms start at transverse degree three.

Orthogonal frame changes act by fiber coordinate pullback and preserve (22). Actual complementary metaplectic signs, source unitaries, and action/Maslov holonomy are retained in the microlocal section space; they commute with the scalar radial observable. Neither a trivial bundle nor an action-quantized global eigenfunction is required to define this observable.

This exact statement concerns the principal bundle transitions. Fixed microlocal transfer amplitudes may differ by \(I+hB_1+O(h^2)\). Their conjugation changes the observable by \(h[B_1,A_{h,r}]+O(h^2)=O(h^{3/2}/L_r)+O(h^2)\), by the heat estimate below on the fixed compact phase support. This is within the remainder in (6).

## Actual jet and coupling

In this shared model the fixed full quantum transfer is

$$
\begin{aligned}
\widetilde P_{h,\zeta}
={}&Q_{{\rm rest},h}
+\operatorname{Op}_h^w(\Xi\cdot B(m)X)
+\operatorname{Op}_h^w(R_3)\\
&+hF_0(m)+h\operatorname{Op}_h^w(F_1)
+h^2E_h-\zeta h^{4/3},
\end{aligned}
\tag{24}
$$

with

$$
R_3=O(|z|^3),\qquad
\partial_{X,\Xi}R_3=O(|z|^2),\qquad
F_1=O(|z|),\qquad
\|E_h\|\le C.
\tag{25}
$$

The variable \(z\) includes all longitudinal actions and all normal variables. The full invariant symplectic selected/complementary variational splitting excludes quadratic cross terms. The rest operator includes the covariant tangential transport, all complementary quadratic dynamics, and the connection terms discussed above.

In (24), \(B\) has the covariant convention (20), and the tangential transport in \(Q_{{\rm rest},h}\) uses the same connection. If that transport is written with canonical base momenta instead, its selected matrix is \(B-a(v)\), where \(v\) is the base velocity. Its symmetric part and its radial commutator are unchanged.

The scalar cubic remainder is not discarded using reflection or total \(b\)-parity. For an actual point with shear polar angle zero, write

$$
S=\operatorname{diag}(q/2,-q/2,0),\qquad q>0.
\tag{26}
$$

This point occurs on every shear torus above, including the circle. In one spatial copy take an occupied shear variation \(tO_{13}\), a selected perpendicular component \(xO_{13}\), and a complementary component \(yS\). A direct contraction of the accepted \(s^2b^2\) tensor gives

$$
\boxed{\quad
[txy]\mathcal V_{s^2b^2}
=\frac{7\kappa-4}{4}\,q^2>0.
\quad}
\tag{27}
$$

Indeed the \((3\kappa-4)\operatorname{tr}(S^2B^2)\) term contributes
\((3\kappa-4)q^2/4\), while
\(\kappa(\operatorname{tr}SB)^2\) contributes \(\kappa q^2\); the other trace term has zero first variation. The selected and complementary \(b\)'s make this compatible with total \(b\)-parity. The occupied variation and selected \(b\) are both reflection-odd, so reflection also permits it.

Equation (27) is an actual coupling, not a numerical stability diagnostic. No homological inversion involving the unclassified complementary block is imposed. The generic derivative bound in (25) is used on the full all-normal tube of radius \(r\).

## Radial commutator

Define the bounded global operator

$$
A_{h,r}
=\frac1{L_r}\left[
\log\frac{Q_X+h}{Q_X+K_0^2r^2}
-\log\frac{Q_\Xi+h}{Q_\Xi+K_0^2r^2}
\right],
\qquad \|A_{h,r}\|\le1.
\tag{28}
$$

Let \(S_B=\operatorname{Sym}B\). In any local orthonormal frame its exact quadratic commutator is

$$
\frac{i}{h}[\operatorname{Op}_h^w(\Xi\cdot BX),A_{h,r}]
=\frac2{L_r}\left[
X^{\mathsf T}S_BX\,g_r(Q_X)
+\Xi^{\mathsf T}S_B\Xi\,g_r(Q_\Xi)
\right],
\tag{29}
$$

where \(g_r(t)=(t+h)^{-1}-(t+K_0^2r^2)^{-1}\). The skew part vanishes exactly. The one-coordinate uncertainty bound implies

$$
\frac{Q_X}{Q_X+h}+\frac{Q_\Xi}{Q_\Xi+h}\ge c_0I.
\tag{30}
$$

The other eleven selected pairs and the entire complementary and Clifford factors are tensor identities in this inequality. Nested tube cutoffs control the upper-regularizer terms by \(C/K_0^2\). Equations (20), (29), and (30), with \(K_0\) sufficiently large, give \(ch/L_r\) on the inner tube.

The rank-twelve exact heat estimate is

$$
\|[D,A_{h,r}]\|
\le\frac{C}{\sqrt h\,L_r}
\sum_{j=1}^{12}\bigl(\|[D,X_j]\|+\|[D,\Xi_j]\|\bigr).
\tag{31}
$$

It follows from heat Duhamel and
\(\|X_je^{-tQ_X}\|\le(2et)^{-1/2}\), together with its momentum analogue. Before a selected cutoff is inserted, subtract the \(E_{\rm hyp}\)-independent value of the remainder; that value commutes with (28). Exact linear-coordinate Weyl commutation and (25) then give

$$
\|i[R_{3,r}^w,A_{h,r}]\|
\le C\frac{\sqrt h\,r^2}{L_r}.
\tag{32}
$$

At \(r\le\epsilon_0h^{1/4}\), this is absorbed for sufficiently small \(\epsilon_0\). The full Clifford/subprincipal variation contributes \(O(h^{3/2}/L_r)\); the fixed transfer remainder contributes \(O(h^2)\). Connection and curvature terms have already been kept in the commuting operator rather than estimated as uncontrolled critical-scale errors.

## Genuine collar and minimal domain

Define the radius-\(r\) cutoff in the original polynomial variables by distance to the actual embedded manifold (11) or (15). Tangency of the full scalar Hamilton vector field gives \(H_p\chi_r=O(1)\). Every normal direction has the same width, so the occupied forcing of a complementary variable creates no anisotropic cutoff ratio.

The exact original polynomial Weyl commutator has a principal \(O(h)\) term supported on the derivative collar, a linear-Clifford term \(O(h^2/r)\), and a scalar cubic Moyal term \(O(h^3/r^3)\). Enlarge that derivative support to \(\Gamma_r\) as in (5).

With the fixed shared transfer \(U\), take

$$
C_{h,r}=\chi_rU^*A_{h,r}U\chi_r.
\tag{33}
$$

The original cutoff is not subjected to a shrinking-scale Egorov expansion. Separated-support FIO calculus suffices to locate \(U\chi_ru\) in a slightly enlarged shared tube. Because \(r/\sqrt h\) grows by a fixed power, the logarithm is local on a smaller scale, and both factors of each boundary pairing lie in the same enlarged collar. The principal boundary cost is therefore \(Ch\|\Gamma_ru\|^2\), with the smaller terms displayed in (6).

Orthogonal bundle transitions commute with (28), and base partitions commute with it as well. Their symmetric partition identity leaves only \(O(h^2)\), without a first-order chart collar. Physical rotations, spatial mixing, canonical conjugation, and half-return preserve the actual family and its selected reflection bundle. The scalar radial observable respects their full inherited actions. Compact averaging, if used, has the same geometric tube and collar throughout.

For each fixed \(h\), proper compact phase localization makes \(C_{h,r}\) and its complete commutator bounded. The core identity

$$
|\langle u,i[P_{h,\zeta},C_{h,r}]u\rangle|
\le2\|P_{h,\zeta}u\|\,\|C_{h,r}u\|
\tag{34}
$$

passes to the actual minimal domain by graph closure, or by the minimal–maximal adjoint pairing. This does not require a candidate momentum norm or a graph-small discarded tail. No self-adjoint extension at normal infinity is introduced. Equations (29)–(34) prove (6).

Weyl/anti-Wick comparison costs \(Ch/r^2\). The genuine collar recurrence is therefore the one proved for the [Cartan tube](spectator-cartan-quantum-tube.md#positive-mass-transfer), with \(M(r)=\mu_h\{\operatorname{dist}(\,\cdot\,,M_{\varepsilon,e_s})\le r\}\) and error
\(\|P_{h,\zeta}u_h\|/h+h^{2\nu}\).
Iterating from \(h^{1/2-\nu}\) to a fixed small multiple of \(h^{1/4}\) proves (7) and the stated \(h^{1/2-o(1)}\) consequence.

## Degenerate parameter limit

The circle \(e_s=0\) is included through its own six-dimensional base (15). A seven-dimensional tubular estimate is not passed through the collapsing shear radial cycle. All additional normal directions in that stratum have been retained explicitly in (18).

The radial spin-one limit \(\varepsilon\downarrow0\) has a different issue. In a fixed physical plane, the level
\(\{H_a=\mathcal E,L_w=0\}\) is itself a regular compact torus: \(dH_a,dL_w\) remain independent even when \(w=0\) or \(p_w=0\). It can be represented by the radial oscillator phase and line angle with the simultaneous half-period/antipodal identification. Polar radius and polar angle are the singular coordinates, not that planar torus.

What fails to continue as a single embedded family is the saturated quotient and its chosen reflection axis. At \(\varepsilon=0\), the shear plane is Cartan, its normalizer enlarges, and (16) no longer chooses one of its common eigenaxes. A radial spin line along a Cartan coordinate axis can belong to two candidate perpendicular planes, producing additional identifications on lower-dimensional strata. Thus the rank-twenty-four reflection selection need not have a unique continuation through this limit. The earlier full all-axis Cartan-circle theorem treats its circular endpoint with the larger intrinsic rank-thirty-six bundle; it is not obtained by claiming uniform constants in (6).

The new result concerns the actual charged reflection-preserving family at every fixed positive polarization in (1). It neither treats reflection-breaking perturbations nor excludes broader transverse quantum support or unrestricted normal approximate points.
