# Stationary contact Cauchy freedom

Date: 2026-10-14. Batch 039. Status: an exact local Cauchy and boundary-flux statement for the full BFSS differential operator. The stationary equation leaves the compatible incoming polarization free on a local section. An auxiliary impedance Poisson problem makes this statement exact for smooth boundary data. Neither construction identifies the exact dark kernel of the earlier finite-ray evolution with a stationary BFSS outgoing kernel. The remaining restriction on an eigenfunction is global conormal compatibility. The new deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. The preparation to be tested is the graph in [exact dark preparation](exact-dark-preparation.md), including its endpoint identification and every decorated fast and Cartan coefficient. The stationary comparison is with [core transmission](stationary-core-transmission.md), [high-energy observation](stationary-high-energy-observation.md), and the actual Hermitian lift in [matched collar transmission](matched-collar-transmission.md). No additional precision of the preceding contact passage is asserted.

## Local statement

Work first in the unscaled physical variables, so that the actual operator is

$$
H_3=-\frac12\Delta_X+V_4(X)I+V_F(X)
\quad\text{on}\quad
\mathbb R^{72}\otimes\mathscr F_3.
\tag{1}
$$

Here $\mathscr F_3$ is the complete finite fermion Clifford module. Both potentials are polynomial and $V_F(X)$ is Hermitian. In particular, no finite fast-occupation projection is made in the statements below. An exact dilation only changes the positive kinetic and flux factors; it does not change the freedom of the data.

Let $\Sigma$ be a real analytic hypersurface with nonzero normal in the full matrix configuration space. Fix $E>0$. On a sufficiently small analytic patch, every pair of analytic Clifford-valued Cauchy data

$$
f=u|_\Sigma,
\qquad
g=p_\nu u|_\Sigma,
\qquad p_\nu=-i\partial_\nu,
\tag{2}
$$

has a unique local analytic solution of $(H_3-E)u=0$. Compatibility with Gauss invariance, a prescribed ordinary angular type, Weyl reconstruction and a fixed conjugation sign is retained when the hypersurface and the data have those compatibilities. There is no additional pointwise Clifford-polarization equation imposed by stationarity.

This is an analytic local statement. Arbitrary smooth Dirichlet and Neumann data do not in general define a solvable elliptic Cauchy problem. Also, a local analytic solution is not a global square-integrable eigenfunction.

## Cauchy recurrence

Use analytic signed normal coordinates $(s,y)$ near $\Sigma=\{s=0\}$. In the constant ambient Clifford frame,

$$
H_3-E
=-\frac12\partial_s^2
-\frac12 a(s,y)\partial_s
+H_\Sigma(s)-E,
\tag{3}
$$

where $a$ is analytic and $H_\Sigma(s)$ is an analytic tangential differential operator of order two with matrix potential. Consequently

$$
\partial_s^2u
=-a(s,y)\partial_su+2\bigl(H_\Sigma(s)-E\bigr)u,
\qquad
u(0)=f,\quad \partial_su(0)=ig.
\tag{4}
$$

Differentiating (4) determines every subsequent normal derivative from $f$ and $g$. It never supplies an equation involving only these two initial data. The analytic noncharacteristic Cauchy theorem, equivalently the convergent analytic majorant for this recurrence, supplies the asserted local solution and uniqueness. The existence neighborhood and estimates may depend on $E$, the analytic data and any scaling parameter. No uniform passage estimate follows from this argument.

For physical symmetry, choose an invariant hypersurface and compatible analytic data. Acting on the solution by a gauge transformation gives a solution with the transformed Cauchy pair. If the pair is gauge equivariant, uniqueness makes the solution gauge equivariant on the common neighborhood. The same argument applies to a family of data intertwining a prescribed angular representation, to Weyl-related patches, and to conjugation. Thus the argument preserves the actual full Clifford action; it does not replace Gauss invariance by a frozen bosonic constraint.

There is a geometric qualification at the contact itself. At a collinear stratum an invariant scalar defining function need not have a nonzero derivative in the bending direction. One must not declare the singular quotient coordinate to be an analytic transverse coordinate there. The incoming section is taken away from the focus, where an invariant normal-size level has nonzero differential, or the argument is made on a genuine regular quotient patch. Continuation, when considered, uses the nonsingular full matrix operator (1). None of the local conclusions requires a uniformly regular quotient chart at the focus.

## Flux relation

For a stationary solution the physical current is

$$
j=\operatorname{Im}\langle u,\nabla_Xu\rangle_{\mathscr F_3},
\qquad
\nabla_X\cdot j=0.
\tag{5}
$$

The Hermitian matrix potential contributes no imaginary part. The normal flux density on $\Sigma$ is $\operatorname{Re}\langle f,g\rangle$. For any positive scalar reference momentum $q$, introduce boundary coordinates

$$
a_{\rm in}=\frac12\bigl(q^{1/2}f-q^{-1/2}g\bigr),
\qquad
a_{\rm out}=\frac12\bigl(q^{1/2}f+q^{-1/2}g\bigr).
\tag{6}
$$

Then the exact algebraic identity is

$$
\operatorname{Re}\langle f,g\rangle
=\|a_{\rm out}\|^2-\|a_{\rm in}\|^2.
\tag{7}
$$

Thus even a zero-flux condition does not select an incoming polarization. For any analytic amplitude $a$ one may take

$$
a_{\rm in}=a_{\rm out}=a,
\qquad f=2q^{-1/2}a,
\qquad g=0.
\tag{8}
$$

The Cauchy solution supplied by (4) then has exactly zero flux through that section. A nonzero incoming amplitude alone, with the other boundary coordinate zero, is also allowed locally; its flux must leave through the other parts of a surrounding boundary. No scalar flux identity excludes a prescribed corrected incoming polarization.

The coordinates (6) are exact flux coordinates, not automatically exact one-way mode projectors. On an open, nonglancing characteristic patch the positive normal-root symbol determines the reference momentum and the corresponding microlocal Poisson normalization. That on-shell construction fixes the longitudinal dependence. It leaves the compatible transverse coefficient free. In particular, an arbitrary longitudinal packet envelope at fixed time is not an arbitrary stationary solution at one energy.

## Exact boundary realization

There is an exact smooth-data version which avoids the ill-posed smooth Cauchy problem. Choose a bounded smooth domain $\Omega$ in the full matrix space and put $\Gamma=\partial\Omega$. Keep the actual operator (1), and take a constant $q>0$. Define $\Gamma_{\rm in}$ and $\Gamma_{\rm out}$ by (6), using the outward normal on the whole boundary. For prescribed incoming data $a$, solve

$$
\begin{aligned}
(H_3-E)u&=0 &&\text{in }\Omega,\\
p_\nu u-q\gamma u&=-2q^{1/2}a &&\text{on }\Gamma.
\end{aligned}
\tag{9}
$$

This is a complex Robin problem. Its form on $H^1(\Omega;\mathscr F_3)$ differs from a coercive shifted Neumann form by compact terms, so it is Fredholm of index zero. For a homogeneous solution, Green's identity and the boundary condition give

$$
0=\int_\Gamma\operatorname{Re}\langle\gamma u,p_\nu u\rangle
=q\|\gamma u\|_{L^2(\Gamma)}^2.
\tag{10}
$$

Hence both the trace and its normal derivative vanish. Extending by zero across a boundary patch gives a local weak solution of the same elliptic equation; analytic elliptic regularity and uniqueness, or boundary unique continuation, imply $u=0$. Fredholm solvability therefore gives an exact Poisson operator

$$
\mathcal K(E)a=u,
\qquad \Gamma_{\rm in}\mathcal K(E)=I.
\tag{11}
$$

Smooth data give smooth solutions. The construction extends from smooth data to $L^2$ incoming boundary data by the Robin form problem and trace estimates. No uniform high-energy or semiclassical bound on $\mathcal K(E)$ is claimed.

Set

$$
\mathcal S(E)=\Gamma_{\rm out}\mathcal K(E).
\tag{12}
$$

Integrating (7) over $\Gamma$ proves $\|\mathcal S(E)a\|=\|a\|$. The opposite-sign Robin problem prescribes an arbitrary outgoing datum and has the same uniqueness proof. It supplies surjectivity, and therefore

$$
\boxed{\mathcal S(E)^*\mathcal S(E)
=\mathcal S(E)\mathcal S(E)^*=I.}
\tag{13}
$$

If desired, $\Omega$, $q$ and the boundary data can be chosen invariant under the compact physical symmetries. Uniqueness then restricts (11)--(13) to the prescribed equivariant sector. Alternatively the same construction applies on a regular quotient chart with its complete Clifford bundle and its actual covariant conormal derivative. It is not an exterior radiation construction: the domain and impedance are auxiliary, and reflected or unobserved outputs are allowed.

Away from the auxiliary Dirichlet spectrum the exact Cauchy relation is particularly explicit. Let $\mathcal P_D(E)$ be the Dirichlet Poisson map and $\Lambda(E)=\partial_\nu\mathcal P_D(E)$ its self-adjoint Dirichlet-to-Neumann map. Put $T(E)=q^{-1/2}\Lambda(E)q^{-1/2}$. Then

$$
\begin{aligned}
\mathcal K(E)&=2\mathcal P_D(E)q^{-1/2}(I+iT(E))^{-1},\\
\mathcal S(E)&=(I-iT(E))(I+iT(E))^{-1}.
\end{aligned}
\tag{14}
$$

These follow by substituting $p_\nu=-i\Lambda(E)$ into (6). The Robin construction itself remains valid at Dirichlet eigenvalues. Formula (14) is a boundary relation for the actual differential operator, not the finite contact ODE.

## Source convention

The finite-ray preparation uses the original incoming map

$$
G_{-,h}=U(-\rho)T_h(-\rho)D_\Lambda(-\rho,0)
\tag{15}
$$

and, for a physical packet, the additional stipulated normal-form, reconstruction and symmetry maps. These factors must be restored before prescribing the physical incoming boundary amplitude. Keeping them defines an admissible datum for (11); the local stationary equation places no new algebraic condition on its coefficient.

Changing a source frame changes both Cauchy traces. For an invertible matrix frame $u=G(s,y)v$, the exact relation is

$$
\binom{f_u}{g_u}
=\begin{pmatrix}
G_0&0\\
-i(\partial_\nu G)_0&G_0
\end{pmatrix}
\binom{f_v}{g_v}.
\tag{16}
$$

This map is invertible. The derivative term is the normal connection contribution and cannot be omitted. The same formula applies to an invertible tangential operator family with its actual normal derivative. A momentum-dependent one-way identification must first use its induced on-shell trace map; it is not justified by freezing the bare occupation projection.

Writing the physical flux form as

$$
\mathfrak J=\frac12
\begin{pmatrix}0&I\\I&0\end{pmatrix},
\tag{17}
$$

the source-coordinate form is the pullback of $\mathfrak J$ by the complete Cauchy identification. This also covers the density convention. A filtered reconstruction is used only on its specified source range, with its actual Gram inverse there; it is not declared invertible on the whole physical Cauchy space. Thus the freedom statement retains the original endpoint gauge and all its virtual components.

Energy filtering has a separate, precise interpretation. If $u$ is an actual global eigenvector of the same self-adjoint $H_3$ and $\phi=1$ near $E$, then

$$
\phi(H_3)u=\phi(E)u=u.
\tag{18}
$$

The analogous equality holds in a spectral representation when the generalized eigenfield and functional calculus are defined there. It does not hold by declaration for an arbitrary local Cauchy solution or for (11) with nonzero boundary data. In particular, a Dirichlet tube filter cannot be deleted from the original preparation by applying (18) to a field outside that tube realization. Such filters remain part of the prescribed endpoint map. A scalar energy plateau supplies no separate Clifford-polarization restriction at its on-shell energy.

## Kernel distinction

For the exact auxiliary stationary scattering map (12) and any outgoing orthogonal projection $P$, unitarity gives

$$
\boxed{\ker(P\mathcal S(E))
=\mathcal S(E)^*\operatorname{Ran}(1-P).}
\tag{19}
$$

Every vector in this kernel conserves flux; its flux leaves through the unobserved boundary coordinates. This does not imply that the kernel meets a prescribed pure incoming occupation in the desired way.

Indeed, let $\iota_k$ insert that incoming source space, retain the complete endpoint identifications, and denote the resulting stationary selected observation by $F_E$. An exact graph of the previous form follows only if the relevant stationary bright block has an actual bounded inverse. For example, if $F_EB$ is invertible, then

$$
\eta_E=-B(F_EB)^{-1}F_EJ,
\qquad F_E(J+\eta_E)=0.
\tag{20}
$$

If $J^*B=0$ and $J^*J=I$, the positive factor $(I+\eta_E^*\eta_E)^{-1/2}$ makes this inclusion exactly isometric in the chosen incoming flux norm. The transverse boundary function space and the entire Clifford fiber are retained in this assertion.

The finite-ray inverse in [exact dark preparation](exact-dark-preparation.md) is not the inverse in (20). It proves neither its existence nor an estimate for it. Thus the earlier corrected dark datum is locally admissible as stationary input, but its exact finite-ODE outgoing zero is not promoted here to an exact stationary-PDE outgoing zero.

## Global restriction

The actual matching construction already identifies the additional vector equation that flux omits. In the notation of [matched collar transmission](matched-collar-transmission.md), let

$$
N_E=\ker F=\ker T,
\qquad S=S^*.
\tag{21}
$$

For $n\in N_E$ the reconstructed field is square-integrable, the dissipative and Hermitian high lifts coincide, and

$$
Mn=An=Sn,
\qquad
(H_3-E)\Psi_En=J_E^*Sn,
\qquad
\operatorname{Im}\langle n,Mn\rangle=0.
\tag{22}
$$

The zero-flux identity therefore holds even when the complete conormal residual $Sn$ is nonzero. A global eigenvector requires both rows of

$$
\boxed{
\begin{pmatrix}
P_{N_E}S|_{N_E}\\
P_{N_E^\perp}S|_{N_E}
\end{pmatrix}n=0.
}
\tag{23}
$$

In particular, compressing the conservative equation to $N_E$ loses a genuine compatibility condition. Its full positive quadratic certificate is

$$
P_{N_E}S^2|_{N_E}
=(P_{N_E}S|_{N_E})^2
+(P_{N_E^\perp}S|_{N_E})^*
 (P_{N_E^\perp}S|_{N_E}).
\tag{24}
$$

All pole coordinates, threshold components and eliminated exterior responses in that matching construction remain present. No evaluation or positivity of (24) is supplied here. The new local conclusion is that stationarity and flux alone cannot forbid a freely chosen corrected contact input; excluding its occurrence in an eigenfunction requires the global vector compatibility, or a stationary observation estimate on that compatible space.
