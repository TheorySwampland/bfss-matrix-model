# Spectator general polarization geometry

Date: 2026-10-20. Batch: 061. Status: the actual compact isotropic saturation and intrinsic eighteen-pair hyperbolic bundle for every stratum of the accepted full polarization neighborhood; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [full perpendicular trichotomy](spectator-full-polarization-neighborhood.md), [zero-charge classification](spectator-confined-family-classification.md), and the actual ambient canonical normalization. No accepted coefficient calculation, certificate, or diagnostic is rerun.

## Result

Fix a common occupied energy \(\mathcal E>0\), an oriented shear plane \(P=\operatorname{span}(E,F)\), and a radial asymmetry \(e_s\) in the accepted neighborhood

$$
E,F\text{ trace-orthonormal},\qquad
d=\|E-E_0\|_{\rm F}+\|F-E_{2c}\|_{\rm F}\le10^{-7},
\qquad 0\le e_s\le10^{-7}.
\tag{1}
$$

The energy, polarization, and eccentricity are fixed theorem parameters. Each actual compact base below contains all occupied radial and angular phases, their precession, and simultaneous physical rotations.

Put

$$
j(P)=-2\operatorname{vee}[E,F],\qquad \chi=|j(P)|,
\qquad
\ell_a=\chi\ell_s,\qquad
\lambda_a=\rho\chi\lambda_s.
\tag{2}
$$

The last two identities impose exact charge cancellation, with the actual negative spin-one canonical momentum. Let

$$
H_P^+=\{h\in\mathrm{SO}(3):hPh^{\mathsf T}=P,\
\det(h|_P)=+1\}
\tag{3}
$$

be the oriented physical normalizer. For \(\chi>0\), this group is \(C_1\), \(C_2\), or \(C_3\); generic planes have \(C_1\). Every charged stratum has an embedded compact isotropic base

$$
\begin{aligned}
M_{P,e_s}
&=(\mathrm{SO}(3)\times\mathbb T_s^2\times\mathbb T_a^2)/H_P^+,
&&e_s>0,\quad \dim M_{P,e_s}=7,\\
M_{P,0}
&=(\mathrm{SO}(3)\times S_s^1\times\mathbb T_a^2)/H_P^+,
&&\dim M_{P,0}=6.
\end{aligned}
\tag{4}
$$

At the uncharged endpoint \(\chi=0\), the shear plane is Cartan and the spin-one line axis is free. Writing \(N_+\cong A_4\) for the oriented Cartan normalizer, the all-axis bases are

$$
\begin{aligned}
M_{C,e_s}
&=(\mathrm{SO}(3)\times\mathbb T_s^2\times S_a^1\times S^2)/
(N_+\times\mathbb Z_2),
&&e_s>0,\quad \dim M_{C,e_s}=8,\\
M_{C,0}
&=(\mathrm{SO}(3)\times S_s^1\times S_a^1\times S^2)/
(N_+\times\mathbb Z_2),
&&\dim M_{C,0}=7.
\end{aligned}
\tag{5}
$$

Every quotient here is a manifold, with free deck action on its displayed cover. The scalar base flow is isometric for a smooth metric. Frequency resonance does not change these statements.

On each base \(M\), the full perpendicular phase bundle has an intrinsic smooth symplectic decomposition

$$
\mathcal B^{60}=\mathcal E^s_{18}\oplus\mathcal E^0_{24}
\oplus\mathcal E^u_{18},
\qquad
\mathcal E_{\rm hyp}^{36}=\mathcal E^s_{18}\oplus\mathcal E^u_{18}.
\tag{6}
$$

The selected hyperbolic bundle is an invariant symplectic summand of the entire ninety-dimensional scalar variational equation. It survives the linearized physical moment constraint and requires no reflection or choice of a global matrix frame.

Consequently, for \(m=\dim M\), a full isotropic normal model retains

$$
T^*M\oplus\mathcal E_{\rm hyp}^{36}\oplus N_{\rm rest}^{\,54-2m}.
\tag{7}
$$

The complementary normal ranks are \(40,42,38,40\), respectively, in the four rows of (4)–(5). Nothing in (7) removes the spin-three block, the perpendicular middle block, or an occupied normal direction.

## Fixed central torus

Use the accepted variables

$$
w=\sqrt{\frac2{3\mu}}\,a,\qquad
k=\frac{12\mu^2}{25},\qquad
p_s=\dot s,\qquad p_w=-\dot w.
$$

The positive factor energies are

$$
H_s=\frac12|\dot s|^2+\frac\kappa4|s|^4=\mathcal E,
\qquad
H_a=\frac12|\dot w|^2+\frac k4|w|^4=\mathcal E.
\tag{8}
$$

The scalar Hamiltonian restricts to \(H_s-H_a=0\). In the oriented shear plane, let \(\ell_s>0\) be the velocity angular momentum determined by \(e_s\):

$$
\lambda_s^2=
\frac{3\sqrt3(1-e_s^2)}{(3+e_s^2)^{3/2}},\qquad
\ell_s=\lambda_s(4\mathcal E/3)^{3/4}\kappa^{-1/4}.
\tag{9}
$$

For \(e_s>0\), \(0<\lambda_s<1\), so the fixed planar shear energy and angular-momentum level is a regular compact two-torus \(\mathbb T_s^2\). At \(e_s=0\), it is the circular orbit \(S_s^1\).

If \(\chi>0\), set \(n=j/\chi\) and take the spin-one plane \(n^\perp\) with

$$
w\times\dot w=\ell_a n,\qquad \ell_a=\chi\ell_s>0.
\tag{10}
$$

The small-neighborhood estimate gives \(0<\lambda_a\le2d<1\). Its fixed energy and angular-momentum level is therefore a regular two-torus \(\mathbb T_a^2\). Its canonical angular momentum is \(-\ell_a\), in agreement with \(p_w=-\dot w\).

Both tori include full radial and angular phases. To see explicitly that precession is a compact angle, let \(r(t),p_r(t)\) traverse the regular radial level with period \(T_r\). Define

$$
\bar\omega_\theta=\frac1{T_r}\int_0^{T_r}\frac{\ell}{r(t)^2}\,dt.
\tag{11}
$$

The difference \(\ell/r(t)^2-\bar\omega_\theta\) has a smooth periodic primitive. Subtracting this primitive from the physical polar angle gives a second angle advancing at the constant rate \(\bar\omega_\theta\). Along with the uniformly advancing radial angle, it gives a flat torus translation. Physical rotations in the plane act by constant shifts of the angular coordinate and leave the radial angle unchanged.

No rational-independence requirement is used: the base in (4) contains all phase points even if an individual orbit closes or lies in a smaller subtorus.

## Normalizer stratum

The normalizer has no continuous part anywhere in (1). This follows from a quantitative infinitesimal observation, rather than an assumption about generic polarization. Let \(\Pi_P\) and \(\Pi_C\) be the trace-orthogonal projectors onto \(P\) and the reference Cartan plane. Then

$$
\|\Pi_P-\Pi_C\|\le2d.
\tag{12}
$$

For \(\xi\in\mathbb R^3\), write \(\widehat\xi v=\xi\times v\). At the Cartan plane,

$$
\left\|([\widehat\xi,E_0],[\widehat\xi,E_{2c}])\right\|_{\rm F}
=2|\xi|,
\qquad
[\widehat\xi,E_0],\ [\widehat\xi,E_{2c}]\in P_C^\perp.
\tag{13}
$$

Indeed each pair of diagonal entries has combined squared difference two, and each off-diagonal commutator entry occurs twice. The perturbed stack differs by at most \(2d|\xi|\). Combining this with (12) gives

$$
\left\|(I-\Pi_P)([\widehat\xi,E],[\widehat\xi,F])\right\|_{\rm F}
\ge(2-6d)|\xi|>0\qquad(\xi\ne0).
\tag{14}
$$

Thus an infinitesimal physical rotation cannot preserve \(P\). Since (3) is a closed subgroup of a compact Lie group, it is finite.

For \(\chi>0\), orientation preservation in \(P\) leaves its oriented area form and hence \(j(P)\) unchanged. Equivariance of the commutator gives \(hj=j\) for every \(h\in H_P^+\). Therefore \(H_P^+\) is a finite cyclic subgroup of rotations about \(n\).

Its order cannot exceed three in (1). For a rotation of order \(q\ge4\), the real symmetric trace-free representation decomposes, about its axis, into the weight-zero line and the real weight-one and weight-two planes. Except for the scalar \(-I\) action on the weight-two plane when \(q=4\), these are distinct real rotation representations. An invariant oriented two-plane is therefore a pure weight-one or pure weight-two plane. Direct commutators in those two planes give \(\chi=1\) or \(\chi=2\), respectively. Both contradict \(\chi\le2\sqrt2d<1\). This proves \(H_P^+=C_1,C_2,\) or \(C_3\).

For \(C_2\), the half-turn eigenspaces on symmetric trace-free matrices have dimensions three and two. An invariant oriented two-plane lies in one eigenspace. The two-dimensional odd eigenspace is the weight-one plane and has \(\chi=1\), so it is excluded. The allowed plane lies in the even eigenspace, and its matrices share the rotation axis as an eigenvector. This is precisely the common-reflection situation. The generic \(C_1\) case imposes no such restriction.

There are explicit reflection-breaking examples with trivial normalizer arbitrarily close to Cartan. For sufficiently small \(t>0\), take

$$
E=E_0,\qquad
F=\frac{E_{2c}+tO_{13}+t^2O_{23}}{\sqrt{1+t^2+t^4}}.
\tag{15}
$$

The pair is trace-orthonormal and has nonzero \(j\). The only possible common eigenvectors with \(E_0\) would be the \(z\) axis or vectors in the \(xy\) plane. The two nonzero couplings to \(z\), together with the distinct diagonal \(xy\) entries of \(F\), exclude both possibilities. Hence there is no \(C_2\) normalizer.

A \(C_3\) normalizer would act on \(P\) through a rotation by \(2\pi/3\), so the invariant cubic \(\operatorname{tr}(E\cos\theta+F\sin\theta)^3\) could have no first angular harmonic. Put \(a=1/\sqrt6\) and \(u=t^2+t^4\). For (15),

$$
\operatorname{tr}E^3=-a,\qquad
\operatorname{tr}(EF^2)=a\frac{1-u/2}{1+u}.
$$

The cosine first-harmonic coefficient is therefore

$$
\frac34\bigl[\operatorname{tr}E^3+\operatorname{tr}(EF^2)\bigr]
=-\frac{9au}{8(1+u)}\ne0.
\tag{16}
$$

Thus (15) has \(H_P^+=C_1\). The nontrivial normalizer conditions define proper lower-dimensional symmetry strata. Their discrete identifications must still be retained when one works on those strata.

## Charged saturation

Choose a body frame in which the oriented shear plane and \(n\) are fixed. If \(z_s,z_a\) denote the full body-frame central states, define

$$
\iota(R,z_s,z_a)=R\cdot(z_s,z_a),
\qquad R\in\mathrm{SO}(3),
\tag{17}
$$

with all \(b,c,p_b,p_c\) equal to zero. The \(H_P^+\) action is

$$
(R,z_s,z_a)\longmapsto
(Rh,h^{-1}\cdot z_s,h^{-1}\cdot z_a).
\tag{18}
$$

It rotates the shear and spin-one angular phases by their respective induced body-frame angles. Their radial phases are unchanged. The action is free because right multiplication on \(\mathrm{SO}(3)\) is free.

The ordered shear position-momentum pair spans \(P\) at every phase because \(\ell_s>0\). Equality of two parameterized physical states therefore forces their relative rotation to preserve \(P\). It must preserve its orientation because the angular momentum is fixed positive, and hence belongs to \(H_P^+\). The remaining equality is exactly (18).

For an infinitesimal kernel of (17), the rotation variation would have to preserve \(P\). Equation (14) makes it zero. The independent torus or circle embeddings then make the phase variations zero. Thus the quotient maps in (4) are injective immersions. Their compactness makes them embeddings.

The charge cancellation holds on the entire cover, not just on one trajectory:

$$
J_s=\ell_s Rj,\qquad
J_a=-w\times\dot w=-\ell_a Rn,\qquad
J_s+J_a=0.
\tag{19}
$$

The fixed planar central tori are Lagrangian within their planar four-dimensional phase spaces; a circular orbit is isotropic. Their product is therefore isotropic. For any physical rotation generator \(X_\xi\) and any tangent vector \(v\) to the saturation,

$$
\omega(X_\xi,v)=d\langle J_s+J_a,\xi\rangle(v)=0.
\tag{20}
$$

This includes rotation–torus and rotation–rotation pairings. Hence (4) is isotropic with the actual canonical signs.

Take a bi-invariant metric on \(\mathrm{SO}(3)\) and flat metrics in the central angle coordinates. Deck transformations (18) are right translations and constant angle shifts, so the metric descends. The scalar flow fixes \(R\) and translates the angles. It is consequently isometric on the actual quotient.

## Cartan endpoint

When \(\chi=0\), the accepted classification makes \(P\) a Cartan plane after physical rotation. Charge cancellation requires a radial spin-one orbit and leaves its physical axis unrestricted. Let \(Z(\psi),\Pi(\psi)\) be its actual scalar position and canonical momentum, with

$$
(Z,\Pi)\ne(0,0),\qquad
(Z,\Pi)(\psi+\pi)=-(Z,\Pi)(\psi).
\tag{21}
$$

Use an absolute physical axis \(e\in S^2\), so

$$
w=Z(\psi)e,\qquad p_w=\Pi(\psi)e.
\tag{22}
$$

The Cartan normalizer \(N_+\) acts on the shear variables by

$$
(R,z_s)\longmapsto(Rh,h^{-1}\cdot z_s),\qquad h\in N_+,
\tag{23}
$$

and leaves the absolute axis in (22) alone. Its order is twelve: the diagonal sign subgroup has order four and the orientation-preserving Weyl quotient has order three. This is \(A_4\). The separate radial identification is

$$
(\psi,e)\longmapsto(\psi+\pi,-e).
\tag{24}
$$

Both deck actions are free. The spanning shear pair again gives precisely (23), and the nonzero radial pair gives precisely (24). Equation (14) and the independence of radial phase and axis variations prove immersion. This proves the embeddings (5), including eccentric Cartan shear.

The spin-axis contribution to the canonical one-form vanishes:

$$
p_w\cdot d(Ze)=\Pi\,dZ+\Pi Z\,e\cdot de=\Pi\,dZ.
\tag{25}
$$

The radial closed orbit is isotropic, the planar fixed shear level is isotropic, and the physical charges vanish separately. The same rotation argument as (20) proves isotropy. In fact the eccentric all-axis manifold has dimension eight and is Lagrangian in the full sixteen-dimensional occupied \(sa\) phase space.

A product of the group, flat phase, and round axis metrics descends through (23)–(24). Its flow is isometric. Finite point stabilizers of the physical action at special axis alignments do not turn this base into an orbifold: the deck actions on the displayed full parameter cover remain free.

These endpoint bases are different strata. When \(\chi\downarrow0\), the spin-one torus degenerates and its previously forced plane normal loses meaning; the independent radial axis becomes available. When \(e_s\downarrow0\), the shear radial cycle collapses. A fictitious collapsed angle must not be retained as a base coordinate.

## Intrinsic hyperbolic normal bundle

Let \(\Phi_t^b(m)\) denote the exact perpendicular variational cocycle in physical time. At each fixed energy define

$$
\Omega=\sqrt\kappa\,r_0,\qquad
\sigma=\frac1{200},\qquad
r_0=\left(\frac{4\mathcal E}{3\kappa}\right)^{1/4}.
$$

In each spatial copy, the accepted full-block inequality gives a shifted \(3+7\) dichotomy for \(e^{-\sigma\Omega t}\Phi_t^b\). Its slow space has the intrinsic description

$$
F_m=\left\{v:
\sup_{t\ge0}e^{-\sigma\Omega t}\|\Phi_t^b(m)v\|<\infty
\right\}.
\tag{26}
$$

The three-dimensional backward shifted bounded space is

$$
U_m=\left\{v:
\sup_{t\ge0}e^{\sigma\Omega t}\|\Phi_{-t}^b(m)v\|<\infty
\right\}.
\tag{27}
$$

These characterizations are unchanged by bounded smooth coordinate changes. Define, with the actual perpendicular symplectic form,

$$
E_m^u=U_m,\qquad
E_m^s=F_m^\omega,\qquad
E_m^0=F_m\cap U_m^\omega.
\tag{28}
$$

The accepted theorem proves dimensions \(3,3,4\), a symplectic \(E^s\oplus E^u\), and the rates

$$
a_+=\frac{1201}{240000},\qquad
a_0=\frac{1199}{240000}
\tag{29}
$$

in normalized time, with contraction on \(E^s\), backward contraction on \(E^u\), and a two-sided slow envelope on \(E^0\). Physical rates multiply these by \(\Omega\).

The isometric base metric proved above supplies smoothness on the full saturated manifold, including its rotation variables. A sufficiently long fixed-time graph transform contracts by the strict shifted spectral gap. Its derivatives of every order contract in the highest derivative because the base flow is an isometry. Differentiating the fixed-point equation inductively therefore gives smooth \(F,U\) and the smooth spaces (28). This does not require any inequality involving the spin-three Lyapunov exponents.

Physical rotations and every deck transformation commute with the scalar flow and act through bounded symplectic coordinate changes. Equations (26)–(28) therefore make the bundles equivariant and force them to descend to the quotient. They do not depend on a chosen nearby frame \(E,F\), or on a scalar decomposition of the three fast modes.

The six spatial copies give (6). The physical \(\mathrm{SO}(6)\) action mixes identical copies and preserves the decomposition. The complete accepted Hessian is block diagonal between the perpendicular variables and the occupied and spin-three variables at \(b=c=0\). Thus \(\mathcal E_{\rm hyp}\) is an invariant summand of the entire variational equation, not just a subspace selected inside a noninvariant compression.

The tangent space of \(M\) lies entirely in the occupied variables. All perpendicular vectors are symplectically orthogonal to it, and the linearized moment map vanishes on them. Hence the selected rank-thirty-six bundle injects into \((TM)^\omega/TM\). The count in (7) follows from the ambient phase dimension ninety. More explicitly,

$$
\operatorname{rank}N_{\rm rest}
=24\ \text{(perpendicular middle)}
+14\ \text{(spin three)}
+(16-2m)\ \text{(occupied normal)}.
\tag{30}
$$

The selected unstable bundle can be given a smooth invariantly defined expanding metric without a global frame. Choose \(T>0\) such that backward evolution contracts every selected unstable vector by a factor at most one half, and put

$$
g_m^u(v,v)=\int_0^T\|\Phi_{-t}^b(m)v\|^2\,dt.
\tag{31}
$$

Its lifted derivative is

$$
\mathcal L g^u(v,v)
=\|v\|^2-\|\Phi_{-T}^b(m)v\|^2
\ge\frac34\|v\|^2.
\tag{32}
$$

The symplectic pairing identifies \(\mathcal E^s\) with \((\mathcal E^u)^*\). In local metric-orthonormal unstable frames and their dual stable frames, the selected equation is

$$
\dot X=B(m)X,\qquad
\dot\Xi=-B(m)^{\mathsf T}\Xi,\qquad
\operatorname{Sym}B(m)\ge\lambda_0I_{18}
\tag{33}
$$

for a fixed \(\lambda_0>0\). Frame transitions are orthogonal and simultaneous on \(X,\Xi\); they need not be locally constant. This is the metric bundle input for a radial logarithmic observable. No reflection parity or flat selected connection is asserted.

## Fixed parameter and scope

Allowing polarization to vary inside a single isotropic base would require an additional argument and is generally false for the naive union. For example, variation of \(\chi\) at fixed \(\ell_s\) changes \(\ell_a=\chi\ell_s\). If \(\beta_a\) is the spin angular coordinate, the pulled-back canonical one-form has angular term \(-\ell_a\,d\beta_a\). A polarization variation \(v\) with \(d\chi(v)\ne0\) therefore pairs with the independent angular tangent through

$$
d\alpha(v,\partial_{\beta_a})
=-d\ell_a(v)=-\ell_s\,d\chi(v)\ne0.
\tag{34}
$$

The theorem fixes these parameters and proves the actual compact geometry for each resulting base. It does not identify the union of their quantum tubes with a single isotropic model or supply a uniform estimate after an arbitrary integration over polarization.

Constants may be chosen uniformly on compact parameter families with uniform embedded geometry in one regular stratum. No uniform tubular radius is asserted through \(\chi=0\), \(e_s=0\), or a change of finite normalizer. In particular, a generic embedded cover may approach a multiply identified symmetric limit and develop a small tubular reach even though its dynamical hyperbolicity bound remains uniform.

The actual canonical conjugation and half-return identifications act on the occupied states by their inherited angle shifts and on the perpendicular fibers by orthogonal canonical maps. The uniqueness definitions (26)–(28), followed by the metric construction (31), respect those maps and the actual Clifford/source actions. Thus the selected scalar radial observables can be defined on the inherited sector; the bundle does not require trivialization or a separate action quantization condition.

This closes the geometric input for a full-fiber local quantum estimate on the general polarization family. Such an estimate still has a genuine exterior collar and does not, by itself, settle the unrestricted normal approximate spectrum.
