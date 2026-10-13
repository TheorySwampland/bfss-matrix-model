# Rank-five radiation structure

Date: 2026-10-14. Batch 032. Status: direct angular and free-exterior derivation, together with a consequence for actual BFSS vacuum retention using the accepted singleton lift. The argument has not been independently reviewed. It does not construct the full rank-five scattering operator or prove absence of positive eigenvalues. The research [entry](../ENTRY.md) was read in full.

Batch 033 continuation: [singleton fast flux obstruction](singleton-fast-flux-obstruction.md) evaluates the actual pair-vacuum metric and frozen kinetic denominator, locates the collision layer, and proves that a globally continued inverse-square constituent is unbounded in the free-flux norm in every physical ordinary type. The complete interacting radiation map, its cancellations and collision-face reconstruction remain unresolved.

## Result

At rank five, fixing an ordinary Spin(9) type leaves a nine-dimensional angular shape space in the completely fragmented channel. Its shape frequency is unbounded even when the ordinary label is fixed. This has three concrete consequences.

* Every ordinary type has infinitely many exact free singleton angular channels. An explicit polynomial operation produces an infinite harmonic ladder while preserving the actual Weyl condition. The number of channels through angular frequency $L$ is at least $c_\lambda L^9$.
* A finite angular retention leaves zero-energy singleton trial states in its complement. Consequently the positive massive-complement construction used in the [SU(3) exterior reduction](global-exterior-feshbach.md) cannot be transferred by retaining finitely many rank-five singleton angular modes. The entire shape differential operator must remain in the retained exterior, or the omitted modes need a different, noncoercive treatment.
* For the free retained exterior, the boundary-to-radiation map is injective and has infinite rank. At fixed energy and fixed interface its singular multiplier on degree $\ell$ is

$$
s_\ell(E,R)=\frac{1}{\sqrt{\pi R}\,|H^{(1)}_{\ell+17}(\sqrt{2E}R)|}.
\tag{1}
$$

It decays as $\exp[-\ell\log\ell+O_{E,R}(\ell)]$. Thus the infinite channel count does not produce an elliptic radiation observation at a compact interface, even in the free model. No finite Sobolev loss gives a lower observation estimate on the complete fixed-type space.

The third statement concerns the exact free Cartan comparison, including its fermionic and Weyl constraints. Formula (1) is not asserted to be the singular decomposition of an actual BFSS radiation map. The second statement does use actual BFSS form trial states. These scopes are distinct.

## Shape symbol

Choose mass-normalized Jacobi coordinates and write the four relative vectors as the columns of

$$
C\in\mathbb R^{9\times4},\qquad G=C^{\mathsf T}C,\qquad r^2=\operatorname{tr}G.
\tag{2}
$$

The free singleton Hamiltonian is $H_0=-\Delta_C/2$ on the constant slow Clifford fiber $F_{\rm s}\cong(F^{(1)})^{\widehat\otimes4}$. It is restricted by the actual $S_5$ action on the Jacobi columns and the slow Clifford fiber. The fast vacuum is incorporated through the same physical Weyl identification as in [singleton threshold](singleton-threshold.md).

On the rank-four locus, $G>0$ determines the spatial rotation orbit. Indeed two full-rank matrices with the same Gram matrix differ by an SO(9) rotation: any orthogonal identification of their four-dimensional spans can have its determinant corrected in the five-dimensional orthogonal complement. The stabilizer lifted to Spin(9) is $K=\operatorname{Spin}(5)$. At $r=1$ the shape domain is therefore

$$
\mathcal S=\{G=G^{\mathsf T}>0:\operatorname{tr}G=1\},
\qquad\dim\mathcal S=9.
\tag{3}
$$

Generic points have trivial $S_5$ shape stabilizer. For example, pairwise distinct centered particle lengths exclude a nontrivial permutation realized by a spatial rotation. A small shape box can accordingly have disjoint Weyl translates.

For a scalar function $f(G)$, define its symmetric matrix derivative $D$ by $df=\operatorname{tr}(D\,dG)$. Direct differentiation gives

$$
\nabla_C f=2CD,\qquad |\nabla_C f|^2=4\operatorname{tr}(GD^2).
$$

Subtracting the radial component on $r=1$ yields the exact angular principal symbol

$$
\boxed{a_G(D)=4\bigl[\operatorname{tr}(GD^2)-(\operatorname{tr}GD)^2\bigr].}
\tag{4}
$$

The cotangent representative $D$ is defined modulo a multiple of $I_4$, and (4) is unchanged by this replacement. Weighted Cauchy–Schwarz shows $a_G(D)\ge0$; equality at $G>0$ implies $D=(\operatorname{tr}GD)I_4$. Thus (4) is positive definite on the nine-dimensional shape cotangent space. It is uniformly elliptic on every compact subdomain of (3).

After a fixed ordinary isotypic restriction, orbit derivatives act on a finite-dimensional representation space. Their terms, and the smooth orbit-frame connection, are lower order as differential operators in shape. The shape principal symbol remains (4) times the identity. Finite ordinary angular momentum therefore does not bound shape momentum.

## Exact harmonic ladder

Let $\mathcal A_\lambda$ be the physical ordinary-$\lambda$ subspace of $L^2(S^{35};F_{\rm s})$. The [singleton branching construction](singleton-threshold.md#every-spin9-type-is-available) proves $\mathcal A_\lambda\ne0$ for every ordinary type, including half-integral types. The angular Laplacian

$$
\Lambda=-\Delta_{S^{35}}
$$

commutes with Spin(9) and the physical Weyl action. Consequently some spherical harmonic degree contains a nonzero element of $\mathcal A_\lambda$. Let $p(C)$ be its homogeneous harmonic polynomial extension, of degree $d$, with values in $F_{\rm s}$.

Define the invariant polynomial

$$
P(C)=\operatorname{tr}\bigl[(C^{\mathsf T}C)^2\bigr].
\tag{5}
$$

It is invariant under all O(9) left rotations and O(4) right rotations, hence under the Jacobi $S_5$ action. Write $\mathsf H_m$ for top homogeneous harmonic projection in degree $m$. Then

$$
\boxed{p_n=\mathsf H_{d+4n}(P^np)\ne0,\qquad n=0,1,2,\ldots.}
\tag{6}
$$

All $p_n$ preserve the physical Weyl condition and ordinary type. They have distinct angular eigenvalues

$$
\Lambda p_n=(d+4n)(d+4n+34)p_n.
\tag{7}
$$

Here is a direct nonvanishing proof. Complexify the polynomial coordinates. The quadratic polynomial $r^2=\sum_{i,a}C_{ia}^2$ is irreducible in 36 variables and hence prime. The Fischer decomposition says that the top harmonic projection of a homogeneous polynomial vanishes exactly when that polynomial is divisible by $r^2$. A nonzero harmonic polynomial has a component not divisible by $r^2$. Also $P$ is not divisible by $r^2$: at the complex matrix with columns $e_1,ie_2,0,0$, its Gram matrix is $\operatorname{diag}(1,-1,0,0)$, so $r^2=0$ while $P=2$. Primality now rules out divisibility of $P^np$ componentwise. Harmonic projection is equivariant, establishing every assertion in (6).

For the scalar seed, the first member is particularly simple:

$$
\mathsf H_4P=P-\frac7{19}r^4.
\tag{8}
$$

Indeed $\Delta_C P=56r^2$ and $\Delta_C r^4=152r^2$. Formula (8) also makes explicit why scalar functions of shape remain nonconstant after fixing both the spatial rotation type and the radius.

This construction is intrinsic to the free singleton angular space. A polynomial harmonic is not used as an actual BFSS wavefunction across a collision face.

## Channel-count lower bound

The nine shape variables give a stronger count than the single ladder. Let $N_\lambda(L)$ count copies of $V_\lambda$ in physical angular harmonics with $\ell\le L$. There are constants $c_\lambda>0$ and $L_\lambda<\infty$ such that

$$
\boxed{N_\lambda(L)\ge c_\lambda L^9\quad(L\ge L_\lambda).}
\tag{9}
$$

Only a local variational proof is needed; no Weyl law on a singular quotient is assumed.

Choose a compact shape box $B\Subset\mathcal S$ with disjoint Weyl translates and use the representative $C(G)=(\sqrt G,0)^{\mathsf T}$. The corresponding angular patch is smoothly $(\operatorname{Spin}(9)/K)\times B$. By the established branching result choose a nonzero $K$-intertwiner $T:V_\lambda\to F_{\rm s}$. For a scalar shape function $\phi$ and $v\in V_\lambda$, define

$$
f_{\phi,v}(gC(G))
=\phi(G)\,\rho_{F_{\rm s}}(g)T\rho_\lambda(g^{-1})v.
\tag{10}
$$

The intertwining property makes (10) independent of the choice of $g$ in its coset. It realizes a copy of $V_\lambda$. Orbit integration and Schur's lemma give a positive multiple of $\|\phi\|^2\|v\|^2$ for its norm; the smooth positive shape density is uniformly equivalent to Euclidean measure on $B$. Derivative estimates on this compact patch give, for a $V_\lambda$-valued shape coefficient as well,

$$
q_{\rm ang}(f)\le C_\lambda\bigl(\|\nabla_G\phi\|^2+\|\phi\|^2\bigr).
\tag{11}
$$

Weyl averaging over the disjoint translates preserves these estimates and does not annihilate the section. A nine-dimensional box has at least $cK^9$ Dirichlet eigenfunctions with eigenvalues at most $K^2$, as follows directly by counting integer lattice points in its separated-variable sine basis. Extend their sections by zero. They belong to the angular form domain and supply at least $cK^9$ copies of $V_\lambda$ with Rayleigh quotient at most $C_\lambda(K^2+1)$. Min–max for $\Lambda$ restricted to the physical isotypic subspace proves (9). This is a lower bound, not a claim of a global asymptotic formula or uniformity in $\lambda$.

## Finite retention cannot have a massive complement

First consider the exact free singleton operator. Its angular decomposition, after the radial unitary $w=r^{35/2}u$, is

$$
H_{0,\ell}
=-\frac12\frac{d^2}{dr^2}
+\frac{(\ell+17)^2-1/4}{2r^2}.
\tag{12}
$$

Every fixed degree is open at every $E>0$ as $r\to\infty$. Removing finitely many angular modes leaves infinitely many operators (12), each with essential bottom zero. Treating large $\ell$ as permanently closed because $\ell^2/(2R^2)>E$ at one interface confuses an interface barrier with an asymptotic threshold.

There is an actual BFSS version of the zero-gap obstruction. Fix any finite-dimensional space $F$ of angular singleton coefficients in one ordinary type, independent of $r$. The smooth physical coefficients supported in the union of regular shape patches have infinite multiplicity by (10). Imposing orthogonality to $F$ gives finitely many linear conditions, so a nonzero smooth regular coefficient $f\in F^\perp$ still exists. Multiply it by a smooth radial annular cutoff.

Use the exact normalized vacuum embedding on that regular support, including its physical density and fast cutoff. The accepted [singleton charge estimate](singleton-threshold.md#charge-estimate-under-dilation) gives normalized actual physical states with

$$
q_5(\Psi_R)\le C_fR^{-2},\qquad\Psi_R\rightharpoonup0.
\tag{13}
$$

Their extracted vacuum angular coefficient lies exactly in $F^\perp$. Here an angular retention means the lift of $L^2(dr)\otimes F$ through this same normalized embedding; orthogonality follows from its isometry. Fast-cutoff normalization can be included in the embedding without changing (13). The construction takes place entirely in regular singleton patches, so no collision-face extension of a vacuum formula is required.

Thus a complementary form containing these omitted vacuum states cannot obey

$$
QH_5Q\ge(E+\delta)Q\qquad(E,\delta>0)
\tag{14}
$$

outside any fixed compact radius. This conclusion applies to finite, radius-independent singleton angular retention as just defined. It does not claim a theorem for an arbitrary radius-dependent projector or forbid an indefinite complementary resolvent. It identifies why the particular positive-gap elimination used in the rank-three high-row construction is unavailable here. A rank-five retained model must keep the shape continuum, or supply a replacement for (14).

## Free boundary radiation

Fix $E>0$, $k=\sqrt{2E}$, and an interface $r=R$. For an angular harmonic $Y_{\ell,a}$ normalized on $S^{35}$, use the unitary boundary coordinate

$$
b_{\ell,a}=R^{35/2}u_{\ell,a}(R).
$$

The unique outgoing free radial solution is

$$
w_{\ell,a}(r)
=\sqrt{\frac rR}\,
\frac{H^{(1)}_\nu(kr)}{H^{(1)}_\nu(kR)}b_{\ell,a},
\qquad\nu=\ell+17.
\tag{15}
$$

There are no zeros of $H^{(1)}_\nu$ on the positive real axis because $J_\nu$ and $Y_\nu$ cannot vanish together, by their Wronskian. The [large-argument Hankel formula](https://dlmf.nist.gov/10.17.E5) gives $w(r)=e^{ikr}a+o(1)$ modewise, with

$$
a_{\ell,a}
=\sqrt{\frac{2}{\pi kR}}\,
\frac{e^{-i(\pi\nu/2+\pi/4)}}{H^{(1)}_\nu(kR)}b_{\ell,a}.
\tag{16}
$$

Define the observation $T_0b=\sqrt{k/2}\,a$. This convention makes $\|T_0b\|^2$ the imaginary outward $+\partial_r/2$ boundary form. Equations (15)–(16) give (1) and

$$
T_0^*T_0=\operatorname{Im}\mathcal D_0^+,
\qquad
\operatorname{Im}\mathcal D_{0,\ell}^+
=\frac{1}{\pi R|H^{(1)}_\nu(kR)|^2}.
\tag{17}
$$

The derivative is in the direction of increasing $r$; using the exterior domain's outward normal reverses this sign. One can also derive (17) directly from $J_\nu Y_\nu'-J_\nu'Y_\nu=2/(\pi kR)$, with the factor $k$ from the radial derivative. This Wronskian is [DLMF 10.5.2](https://dlmf.nist.gov/10.5.E2).

Every multiplier is strictly positive. Therefore $T_0$ is injective on each physical ordinary type and has infinite rank by (6). In this free retained problem, all outgoing radiation amplitudes vanishing implies the entire outgoing exterior solution vanishes. This is the relevant free Rellich property; no finite-channel kernel remains.

For fixed $kR$, the [large-order Hankel asymptotic](https://dlmf.nist.gov/10.19.E2) instead gives

$$
s_\ell(E,R)
\sim\sqrt{\frac\pi R}\,
\frac{(kR/2)^\nu}{\Gamma(\nu)}
\sim\sqrt{\frac{\nu}{2R}}
\left(\frac{ekR}{2\nu}\right)^\nu,
\qquad\nu\to\infty.
\tag{18}
$$

Hence $T_0$ is compact and smoothing to every finite angular order. For every finite $m\ge0$ there is no constant $C$ such that

$$
\|b\|_{H^{-m}(S^{35})}\le C\|T_0b\|
\quad\text{on }\mathcal A_\lambda.
\tag{19}
$$

Indeed take unit normalized members of (6). Their left side is $(1+\ell(\ell+34))^{-m/2}$ while their right side is (18). The same argument excludes a lower estimate with any fixed finite pair of Sobolev norms. In particular the compact-interface radiation Gram has zero principal symbol of every finite pseudodifferential order; its strict positivity is an infinite-order observation, not ellipticity. This statement is compatible with the elliptic shape propagation symbol (4).

## Required rank-five improvement

The calculation distinguishes two limits. For every fixed angular mode, moving the interface to infinity reaches a propagating region. At any fixed interface, there remain arbitrarily high shape modes behind a centrifugal barrier. Fixing the ordinary representation does not make these limits uniform.

Suppose an actual BFSS construction eventually expresses its singleton radiation, on a specified space of compatible traces, as $T_E=T_0+\mathcal E_E$. A small operator norm for $\mathcal E_E$ between finite Sobolev spaces is insufficient by itself to preserve injectivity: (19) supplies no positive minimum singular value to compare it with. This is a stability conclusion about the explicitly computed BFSS free channel, not a claim that the actual coupling creates a kernel.

A sufficient replacement on that trace space would be the relative observation estimate

$$
\|\mathcal E_Eb\|\le\theta\|T_0b\|,
\qquad\theta<1,
\tag{20}
$$

because then $T_Eb=0$ forces $T_0b=0$ and hence $b=0$. An equivalent proposed factorization is $T_E=(I+K_E)T_0$ with $\|K_E\|<1$. Formula (18) shows the topology required by this particular route: $T_0^{-1}$ has angular weights comparable to $\Gamma(\ell+17)(2/(kR))^{\ell+17}$. Finite-order polynomial Born–Oppenheimer defect estimates do not imply (20). Restricting to an actual finite-dimensional matched space could change the needed bound, but determining that space and its smallest observed singular value remains substantive work.

A different route could prove an exact Rellich theorem for the full retained shape PDE and its reconstructed fast complement, avoiding (20). Such a theorem must control the collision faces and the nonlocal energy-dependent interaction introduced by exact fast elimination. The free computation establishes neither a local short-range form for that interaction nor a zero-Cauchy-data condition for the complete BFSS vector. Polynomiality of the ambient operator and its supersymmetry do not turn the free injectivity established here into that missing theorem without an additional estimate.

The resulting strategic change is concrete: retain a nine-dimensional shape PDE at rank five; do not import the finite radiation matrix of the special SU(3) high-row exterior; and distinguish injective free radiation from a stable observation of the actual matched solution. The higher-rank positive-point-spectrum assertion remains undecided.
