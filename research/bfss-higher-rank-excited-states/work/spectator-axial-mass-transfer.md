# Spectator axial mass transfer

Date: 2026-10-20. Batch: 056. Status: a wider axial logarithmic commutator and an arbitrary-candidate phase-space mass alternative; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [axial dichotomy](spectator-axial-uniform-hyperbolicity.md), [compact axial saturation and quadratic tube](spectator-axial-quantum-tube.md), and the existing [logarithmic commutator](recurrent-torus-quantum-gap.md) and [annular mass argument](recurrent-torus-annular-mass.md). The [spectator threshold](recurrent-torus-spectator-threshold.md) supplies the distinction between an all-normal tube and a factor-only estimate with a retained spectator moment. No previous coefficient calculation or Floquet test is repeated.

## Result

Fix a nonzero amplitude \(A>0\) and its compact axial saturation \(M_A\). Retain the exact full expression

$$
P_{h,\varepsilon}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4+hF-\varepsilon h^{4/3},
\tag{1}
$$

on the inherited minimal domain. All 45 configuration variables, all their momenta, and the complete finite Clifford fiber remain present.

There are fixed constants \(B>1\), \(\epsilon>0\), and \(C>0\) with the following property. Fix \(0<\nu<1/4\), and choose

$$
h^{1/2-\nu}\le r\le\epsilon h^{1/4},\qquad
L_r=\log(K_0^2r^2/h),
\tag{2}
$$

where \(K_0\) is one sufficiently large fixed constant. Let \(\chi_r\) select an inner phase-space tube of radius comparable to \(r\), and let \(\Gamma_r\) select an enlarged derivative collar contained in

$$
r/B<\operatorname{dist}(\,\cdot\,,M_A)<Br.
\tag{3}
$$

These are bounded scalar phase-space cutoffs, defined precisely below. Every normalized \(u\in D(P_{h,\varepsilon,\min,\chi})\) satisfies

$$
\boxed{
\begin{aligned}
\|\chi_ru\|^2\le{}&
CL_r\|\Gamma_ru\|^2\\
&+CL_r\left[
\frac{\|P_{h,\varepsilon}u\|}{h}
+\frac h r+\frac{h^2}{r^3}+h
\right]+O_\nu(h^N).
\end{aligned}}
\tag{4}
$$

Here \(N\) can be prescribed arbitrarily. Constants in the displayed main terms can be chosen independently of \(\nu\); the small-\(h\) threshold and separated-support remainder constants may depend on it. The real scalar energy center has no effect on these constants.

No concentration or tail hypothesis is imposed on \(u\). In particular, if \(\|P_{h,\varepsilon}u_h\|=o(h^{4/3})\) and the inner mass stays positive, then

$$
\|\Gamma_ru_h\|^2\ge \frac{c}{L_r}
\tag{5}
$$

for small \(h\). This is a mass cost in a bounded phase-space collar, with no derivative norm of the candidate.

The positive full-fiber Husimi measure \(\mu_h\) of any such normalized candidate also obeys, for constants \(C_1,\kappa>0\),

$$
\boxed{\quad
\limsup_{h\to0}
\mu_h\{\operatorname{dist}(\,\cdot\,,M_A)\le h^{1/2-\nu}\}
\le C_1\nu^\kappa,\qquad 0<\nu<1/4.
\quad}
\tag{6}
$$

Consequently

$$
\boxed{\quad
\mu_h\{\operatorname{dist}(\,\cdot\,,M_A)\le r_h\}
\longrightarrow0
\quad\text{whenever }r_h\le h^{1/2-o(1)}.
\quad}
\tag{7}
$$

This includes the usual \(O(\sqrt h)\) width and every \(\sqrt h\,\log(1/h)^a\) width with fixed \(a\). The conclusion applies to arbitrary minimal-domain approximate candidates at the target residual, rather than only to states with negligible axial-tube tails.

The argument also gives a local residual floor \(ch/\log(1/h)\) on the all-normal tube \(\epsilon h^{1/4}\) when the corresponding collar is negligible. This widens the preceding axial tube, whose proved radii were \(h^\beta\) with \(1/3<\beta<1/2\). It is not a fixed-radius resolvent estimate, and it does not exclude concentration approaching \(M_A\) more slowly than the scales controlled here.

## Reusable hypothesis

The mass-transfer argument below applies to a compact invariant isotropic submanifold whenever its full variational equation has a smooth symplectic rank-two direct summand with a smooth expanding/contracting line splitting and a uniformly positive rate in dual metric frames. It additionally requires the shared split symplectic-tube construction of (14)–(16), a finite-order quantum transfer with the displayed bounded error, and the original tangential polynomial cutoff bound used in (24)–(25). Smoothness of the pair can be supplied separately; isometry of the base is used below only to obtain it for the axial family. These are sufficient hypotheses for the local and collar statements, without a classification of the complementary variational flow. The following sections establish these inputs for \(M_A\).

## Smooth expanding metric

The previous note constructed

$$
M_A\cong(S^2\times\mathbb T^2)/\mathbb Z_2
\tag{8}
$$

and an actual invariant symplectic rank-two pair \(E\) in its normal bundle. Its dynamics have a uniform exponential dichotomy. The base flow fixes the axis and translates the two oscillator phases at constant velocities. It is therefore an isometry of a smooth compact product metric descending to (8).

In this situation the invariant real lines \(E^u,E^s\) are smooth. Here is the regularity point needed for the new observable. Choose a sufficiently long fixed time so the projective graph transform in a uniform expanding or contracting cone is strictly contracting in its line variable. Invariance gives the continuous fixed section. Differentiate the graph-transform equation along the base. The highest derivative of the unknown section is multiplied by the same fiber contraction and by derivatives of the base isometry of norm one; all other terms involve already controlled lower derivatives. A geometric-series solution first gives the first derivative and then, inductively, every prescribed derivative. The smooth finite-time coefficients and compact base bound each inhomogeneous term. Thus the construction gives \(C^\infty\) lines. This uses no comparison with the unclassified spectator exponents: it takes place inside the already invariant two-dimensional cocycle. No frequency arithmetic or small-divisor inversion is required.

This is the isometric-base case of the smooth section theorem stated in Wilkinson, [*The cohomological equation for partially hyperbolic diffeomorphisms*, Theorem 10.2](https://www.math.uchicago.edu/~wilkinso/papers/livsic.pdf): its base conorm equals one, so the fiber contraction satisfies every finite differentiability inequality.

Let \(\Phi_m(t)\) denote that cocycle in physical time. Choose a fixed \(T>0\) so that

$$
\|\Phi_m(-T)z\|\le\tfrac12\|z\|,
\qquad z\in E_m^u.
\tag{9}
$$

Define a smooth metric on the expanding line by

$$
G_m^u(z,z)=\int_0^T\|\Phi_m(-t)z\|^2\,dt.
\tag{10}
$$

It is uniformly equivalent to the ambient norm. Its derivative along the lifted flow is exactly

$$
\mathcal L G^u(z,z)
=\|z\|^2-\|\Phi_m(-T)z\|^2
\ge\tfrac34\|z\|^2.
\tag{11}
$$

Choose a local \(G^u\)-unit frame \(e_u\), and the unique frame \(e_s\in E^s\) with \(\omega(e_u,e_s)=1\). In their scalar coordinates the full pair cocycle has the form

$$
\dot X=\lambda(m)X,\qquad
\dot\Xi=-\lambda(m)\Xi,\qquad
\lambda(m)\ge\lambda_0>0.
\tag{12}
$$

Indeed, \(2\lambda\) is the logarithmic derivative of (10); the stable rate is its negative because the cocycle and the moving frame are symplectic. The function \(\lambda\) is smooth and may depend on both phases. A constant Floquet rate is neither claimed nor needed.

On an overlap the frames transform as

$$
(e_u',e_s')=(\eta e_u,\eta e_s),
\qquad \eta\in\{+1,-1\},
\tag{13}
$$

with \(\eta\) locally constant. Thus the pair bundle has a flat metric symplectic connection in these frames, even if either line is nonorientable. All compact and finite inherited symmetries commute with the forward flow, preserve its expanding and contracting lines, and preserve (10). They act on the chosen pair by the same simultaneous sign. They do not interchange expansion and contraction.

## Shared canonical model

Use one split isotropic-tube model about \(M_A\), rather than independently chosen Darboux charts whose overlaps could mix the pair beyond linear order. Split the symplectic normal bundle as

$$
N=E\oplus E^\omega.
\tag{14}
$$

Give \(E\) the flat connection of (13), and give \(E^\omega\) any invariant symplectic connection. The model form is locally the sum of \(dX\wedge d\Xi\) and a base/spectator form. The latter can be put in Darboux form using only base and spectator variables. The selected pair then has exact simultaneous-sign transitions. A relative Moser tube with this prescribed differential gives a fixed ambient canonical map.

The direct-summand hypothesis is essential here. The symplectic complement of \(E\) in the full ambient tangent space is invariant and contains \(TM_A\). Longitudinal action variations and the other normal directions can be chosen in this complement. Accordingly there are no untreated quadratic \(IX\), \(I\Xi\), or spectator-pair cross terms.

The fixed microlocally unitary transfer through order \(h\), already used in [the recurrent-torus construction](recurrent-torus-quantum-gap.md#finite-order-quantum-normal-form), gives

$$
\begin{aligned}
\widetilde P_{h,\varepsilon}={}&
T_{M,h}
+\frac{\lambda(m)}2(X\Xi+\Xi X)
+Q_{\mathrm{rest},h}\\
&+\operatorname{Op}_h^w(r_3)
+hF_0(m)+h\operatorname{Op}_h^w(F_1)
+h^2E_h-\varepsilon h^{4/3}.
\end{aligned}
\tag{15}
$$

Here \(\Xi=hD_X\), and the complete remainder satisfies, on a fixed neighborhood,

$$
r_3(m,w)=O(|w|^3),\qquad
F_1(m,w)=O(|w|),\qquad
\|E_h\|\le C.
\tag{16}
$$

The variable \(w\) contains all longitudinal actions and all normal coordinates and momenta. The full matrix \(F_0+F_1\) includes the original Clifford term and the transfer's subprincipal contribution. The unclassified spectator quadratic form remains in \(Q_{\mathrm{rest},h}\).

The tangential operator, the spectator quadratic operator, and \(F_0(m)\) commute with the pair logarithm below. In the shared model the pair transition is only parity; the spectator metaplectic transitions act in a different factor. Base and spectator connection terms therefore commute as well. Since \(\lambda(m)\) is multiplication in the base coordinate, it commutes with \(X,\Xi\) and their functional calculi.

The pair-even observable also commutes with parity, central metaplectic signs, and scalar action/Maslov holonomy. These holonomies are kept in the model section space; no Bohr–Sommerfeld condition or global eigenfunction is imposed. The transfer uses fixed neighborhoods and fixed transformations, with a bounded order-\(h^2\) error. No propagation time grows with \(h^{-1}\).

## Radius-adapted logarithm

For the radius in (2), put \(s_r=K_0r\) and define

$$
A_{h,r}
=\frac1{L_r}\left[
\log\frac{X^2+h}{X^2+s_r^2}
-\log\frac{\Xi^2+h}{\Xi^2+s_r^2}
\right],
\qquad \|A_{h,r}\|\le1.
\tag{17}
$$

Each logarithm has spectrum in \([-L_r,0]\); their difference has norm at most \(L_r\). Formula (13) makes (17) globally well-defined on the selected pair bundle and scalar on the complete finite coefficient fiber.

The variable positive rate in (15) does not alter the exact commutator calculation:

$$
\begin{aligned}
\frac{i}{h}\left[
\frac{\lambda(m)}2(X\Xi+\Xi X),A_{h,r}\right]
=\frac{2\lambda(m)}{L_r}\left[
\frac{X^2}{X^2+h}
+\frac{\Xi^2}{\Xi^2+h}\right.\\
\left.-\frac{X^2}{X^2+s_r^2}
-\frac{\Xi^2}{\Xi^2+s_r^2}
\right].
\end{aligned}
\tag{18}
$$

The one-pair uncertainty bound used in the earlier logarithmic proof is

$$
\frac{X^2}{X^2+h}+\frac{\Xi^2}{\Xi^2+h}
\ge c_0I,\qquad
c_0=\frac{1-1/\sqrt{2\pi}}5>0.
\tag{19}
$$

For completeness, after scaling by \(\sqrt h\), take the position and momentum projections onto \([-1/2,1/2]\). Their product has norm at most \(1/\sqrt{2\pi}\), by its Fourier kernel. The sum of the two projections is at most \(1+1/\sqrt{2\pi}\), while each rational function is at least one fifth of the complementary projection. This proves (19) and remains valid after tensoring every spectator and finite-fiber factor.

For a profile in a phase tube of radius \(Cr\), the last two terms in (18) have total expectation at most \(C'/K_0^2\), up to separated-support errors. Choose \(K_0\) sufficiently large, using the bounds on \(\lambda\), so these terms are absorbed into (19).

Use the exact heat-functional-calculus commutator estimate from [the earlier proof](recurrent-torus-quantum-gap.md#exact-remainder-control), now in one pair and with upper regularizer \(s_r\):

$$
\|[B,A_{h,r}]\|
\le \frac{C}{\sqrt h\,L_r}
\bigl(\|[B,X]\|+\|[B,\Xi]\|\bigr).
\tag{20}
$$

This follows by writing each logarithm as the difference of two heat integrals and applying Duhamel's formula. It avoids a formal Moyal expansion at the critical \(\sqrt h\) scale.

Cut the remainders in (16) off in an enlarged radius-\(r\) tube. Their exact linear-coordinate Weyl commutators and differentiated Taylor bounds give

$$
\begin{aligned}
\|i[\operatorname{Op}_h(r_{3,r}),A_{h,r}]\|
&\le \frac{C\sqrt h\,r^2}{L_r},\\
\|i[h\operatorname{Op}_h(F_{1,r}),A_{h,r}]\|
&\le \frac{Ch^{3/2}}{L_r},\\
\|i[h^2E_h,A_{h,r}]\|&\le Ch^2.
\end{aligned}
\tag{21}
$$

These are full-matrix estimates. At \(r=\epsilon h^{1/4}\), the scalar term is at most \(C\epsilon^2h/L_r\). Choose \(\epsilon\) small and then \(h\) small. Equations (18)–(21) yield

$$
\langle v,i[\widetilde P_{h,\varepsilon},A_{h,r}]v\rangle
\ge\frac{ch}{L_r}\|v\|^2
\tag{22}
$$

on the inner radius-\(r\) tube, with negligible separated-support errors. This proves the claimed local logarithmic gap when the tails in the resulting collar estimate are negligible.

The all-normal \(h^{1/4}\) radius comes from the actual cubic remainder in (16). Unlike the special invariant-factor construction in the spectator-threshold note, no axial finite normal form eliminating higher unbalanced terms has been established here. The unknown spectator evolution is not presumed polynomially bounded, so that stronger argument is not imported.

## Collar identity on the actual domain

Choose a real invariant phase-space symbol \(\chi_r\), equal to one for distance at most \(r\), supported for distance less than \(2r\), with derivatives bounded by \(C_\alpha r^{-|\alpha|}\). Quantize it in the original polynomial variables. Let \(\Gamma_r\) equal one near an enlarged full derivative support of \(\chi_r\), with support in (3). Fixed symmetric outer configuration cutoffs supply proper support. Enlargements of the tube used in (22) are included when choosing \(\epsilon\).

Push the bounded logarithm back from the shared tube, and localize it symmetrically:

$$
C_{h,r}=\chi_rA_{h,r}\chi_r,\qquad \|C_{h,r}\|\le C.
\tag{23}
$$

The notation includes the fixed transfer and proper cutoffs. Its exact commutator identity is

$$
\begin{aligned}
i[P_{h,\varepsilon},C_{h,r}]
={}&\chi_ri[P_{h,\varepsilon},A_{h,r}]\chi_r\\
&+i[P_{h,\varepsilon},\chi_r]A_{h,r}\chi_r
+\chi_rA_{h,r}i[P_{h,\varepsilon},\chi_r].
\end{aligned}
\tag{24}
$$

The original operator, rather than an uncontrolled conjugation of a shrinking cutoff, supplies the boundary estimate. Tangency of the scalar Hamilton vector field to \(M_A\) gives \(H_k\chi_r=O(1)\). Its exact polynomial Weyl formula has a principal term of norm \(O(h)\), the scalar cubic Moyal term of norm \(O(h^3/r^3)\), and the full linear-Clifford term of norm \(O(h^2/r)\). The fixed finite-order transfer adds an \(O(h^2)\) allowance.

The logarithm is microlocally local at the smaller scale \(\sqrt h\). In the fixed-power interval (2), enlarged separated collars therefore localize both factors in each boundary pairing in (24) to \(\Gamma_ru\), with \(O_\nu(h^N)\) errors for arbitrary prescribed \(N\). This is the same bounded-observable localization proved in [the quadratic collar argument](recurrent-torus-annular-mass.md#quadratic-collar-cost); its requirements are exactly the fixed canonical model, pair parity, tangency, and polynomial original operator verified above. Thus

$$
\begin{aligned}
\frac{ch}{L_r}\|\chi_ru\|^2
\le{}&C\|P_{h,\varepsilon}u\|\,\|u\|
+Ch\|\Gamma_ru\|^2\\
&+C\left(\frac{h^2}r+\frac{h^3}{r^3}+h^2\right)\|u\|^2
+O_\nu(h^N)\|u\|^2.
\end{aligned}
\tag{25}
$$

Normalization proves (4). In particular, using the quadratic boundary pairing costs the squared collar norm. Applying a residual estimate to \(\chi_ru\) and then squaring would lose an extra logarithm.

For fixed \(h\) these observables, their relevant commutators, and all cutoff errors are bounded. Symmetric proper cutoffs can make the observable map into the compact smooth inherited core. The exact form identity consequently passes by graph closure to the actual minimal domain. Alternatively, the minimal–maximal adjoint pairing gives the same result. No self-adjoint extension at normal infinity and no weighted graph-tail approximation are assumed. The candidate's momentum is only tested by bounded phase-space cutoffs; an unbounded differential boundary stress never enters (25).

## Positive mass and annular transfer

Use ordinary Gaussian coherent states in the original rescaled configuration variables and sum their squared coefficients over the complete finite fiber. Their Husimi measure is positive and has total mass one. Put

$$
M(r)=\mu_h\{\operatorname{dist}(\,\cdot\,,M_A)\le r\}.
\tag{26}
$$

For each of the fixed rescaled cutoff profiles, Weyl/anti-Wick comparison gives an error bounded by \(Ch/r^2\), both for the expectation of a cutoff and for its squared operator norm. This is the Gaussian-smoothing estimate used in [positive mass bookkeeping](recurrent-torus-annular-mass.md#positive-mass-bookkeeping). After increasing the fixed collar factor \(B\), (4) gives

$$
\begin{aligned}
M(r)\le{}&CL_r[M(Br)-M(r/B)]\\
&+CL_r\left[
\frac{\|P_{h,\varepsilon}u\|}{h}
+\frac h{r^2}+\frac h r+\frac{h^2}{r^3}+h
\right]+O_\nu(h^N).
\end{aligned}
\tag{27}
$$

This equation is an alternative involving the observed residual and positive physical phase-space mass. No Weyl cutoff is treated as a spectral projection.

Take

$$
r_j=B^jh^{1/2-\nu},\qquad
\ell_j=1+\log(K_0^2r_j^2/h),
\tag{28}
$$

and stop at the largest \(J\) for which \(r_J\le\epsilon_1h^{1/4}\), with \(\epsilon_1\) small enough to retain every enlarged collar. The increments of \(\ell_j\) are the fixed number \(s=2\log B\), and

$$
\ell_0=2\nu\log(1/h)+O(1),\qquad
\ell_J=\tfrac12\log(1/h)+O(1).
\tag{29}
$$

All displayed errors in (27), uniformly over these annuli, are bounded after division by \(L_r\) by a constant times

$$
e_h=\frac{\|P_{h,\varepsilon}u_h\|}{h}+h^{2\nu}.
\tag{30}
$$

Writing \(M_j=M(r_j)\), positivity and (27) give

$$
M_{j+1}-M_{j-1}\ge\frac{cM_j}{\ell_j}-Ce_h.
\tag{31}
$$

For clarity, the elementary iteration can be retained explicitly. Reduce \(c\) so \(c<2s\), and choose a sufficiently large fixed \(a\). Then

$$
N_j=M_j+ae_h\ell_j
\tag{32}
$$

is nondecreasing and satisfies

$$
N_{j+1}\ge\left(1+\frac c{\ell_j}\right)N_{j-1}.
\tag{33}
$$

Iterate on either parity and compare the logarithm of the product with the harmonic sum. For a fixed \(\kappa>0\), decreased if necessary, this yields

$$
\boxed{\quad
M_0\le
C\left(\frac{\ell_0}{\ell_J}\right)^\kappa
\left[M_J+Ce_h\ell_J\right].
\quad}
\tag{34}
$$

This is also a finite-\(h\), residual-dependent mass estimate. Under the target residual,

$$
e_h\ell_J
=o(h^{1/3}\log(1/h))
+O_\nu(h^{2\nu}\log(1/h))\longrightarrow0.
\tag{35}
$$

Since \(M_J\le1\), equations (29) and (34) prove (6).

Finally, if \(r_h\le h^{1/2-o(1)}\), it lies inside \(h^{1/2-\nu}\) for every fixed \(\nu>0\) once \(h\) is sufficiently small. Apply (6), then let \(\nu\downarrow0\), to obtain (7). This order of limits uses only fixed-power microlocal calculus. It does not assume a uniform all-order expansion at a merely polylogarithmic distance from \(\sqrt h\), and it gives no explicit logarithmic decay rate for (7).

## Scope

The previous axial result required full microlocal concentration and used a quadratic observable. The present result supplies a bounded logarithmic observable on the actual nonconstant hyperbolic cocycle, widens the all-normal tube to \(\epsilon h^{1/4}\), and removes every tail hypothesis from (4), (6), and (7).

The restriction to a shrinking all-normal tube is still substantive. In particular, no bound is uniform as \(A\to0\), no full spectator trichotomy has been proved, and the finite-order argument does not produce a fixed-radius \(h/\log h\) resolvent estimate. Broader concentration, other classical families, and the global real approximate-point question for the inherited minimal normal operator remain open. Nothing here establishes a BFSS positive eigenvalue or settles the all-rank assertion.
