# Anisotropic threshold gluing

Date: 2026-10-12. Status: new occupation comparison and gluing deduction, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. The result extends the established near-rectangular method by changing its internal and core inputs; it does not replace any previously established geometric projection or charge-square estimate.

## Result and premise

Fix $0<a<M<\infty$ and write $r(\lambda)=(\lambda_2,\lambda_3,\lambda_4)$. The positive-fourth-row cone is

$$
ak\le\lambda_4\le\lambda_1\le Mk.
\tag{1}
$$

The following sharp upper is the only additional internal requirement for the occupation comparison:

$$
\tau^W_{\kappa,\chi}\le F(r(\kappa))+Ck^{1/3},
\qquad \chi=\pm1,
\tag{2}
$$

uniformly on the target cone and its bounded enlargements. These are the actual signed exact-superspin channel thresholds, not an arbitrary leading coefficient. The established lower theorem and the construction below supply the matching lower bound. The new [sharp scalar trial upper](su2-anisotropic-trial-remainder.md), combined with the existing constant fermion seeds, proves (2) when

$$
\kappa_2-\kappa_3\ge ak,\qquad
\kappa_3-\kappa_4\ge ak,
\tag{3}
$$

in addition to (1). No uniform upper through the lower-row walls is presumed.

Under (2), every neutral occupied fast level $n=N_b+N_f\ge2$ obeys

$$
\boxed{
e^{\rm enl}_{\lambda,n}\ge\tau^J_{\lambda,\chi}-Ck^{1/3}n,
\qquad
e^{\rm enl}_{\kappa,n}\ge\tau^W_{\kappa,\chi}-Ck^{1/3}n.
}
\tag{4}
$$

The enlarged internal infima allow all color representations and all internal first rows. There is no upper cutoff on $n$. At ordinary occupation zero, the exact scalar-vacuum threshold remains lossless. The second inequality does not assert that occupation projection preserves exact superspin.

If also the largest row is separated,

$$
\lambda_1-\lambda_2\ge ak,
\tag{5}
$$

the new [global anisotropic core](positive-potential-angular-core.md#global-core-with-a-separated-largest-row) and the unchanged geometric and Schur estimates imply the following conditional statement: on every cone satisfying (1), (2), and (5), both ordinary/sign and exact positive-superspin/sign restrictions have their own exact thresholds as spectral bottoms, have no subthreshold spectrum, and have no eigenvector at their thresholds, for sufficiently large $k$.

In particular, the established sharp scalar internal trial upper makes this a completed deduction on compact subsets of the strict four-row chamber

$$
\boxed{
\lambda_1-\lambda_2,\quad
\lambda_2-\lambda_3,\quad
\lambda_3-\lambda_4,\quad
\lambda_4\ \ge ak,
\qquad \lambda_1\le Mk.
}
\tag{6}
$$

Explicitly, if $H^J_{\lambda,\chi}$ or $H^{W,+}_{\lambda,\chi}$ denotes the corresponding restriction and $\tau$ its own exact threshold, then on (6), for sufficiently large $k$,

$$
\boxed{
\inf\sigma(H)=\tau,\qquad
\sigma(H)\cap(-\infty,\tau)=\varnothing,\qquad
\ker(H-\tau)=\{0\}.
}
\tag{6a}
$$

The two-sided internal input is stated explicitly below so that a one-sided lower remainder is never silently used as a threshold upper. The theorem concerns energies at or below the sector threshold. Embedded energies above it and the original all-rank positive-point-spectrum assertion remain open.

## Exact row support

The actual neutral occupation fiber is the one in [occupied-channel-label.md](occupied-channel-label.md). All one-quantum Spin(8) weights have coordinate magnitude at most one. The center Clifford module has coordinate magnitude at most two. Therefore a raw level-$n$ projection of an ordinary-$\lambda$ vector has internal ordinary support

$$
\mu_i\ge\lambda_{i+1}-n-2,
\qquad i=1,2,3.
\tag{7}
$$

This follows by Spin(9)-to-Spin(8) interlacing and the tensor-constituent weight bound, exactly as in the occupied-label proof; equality of the target rows is not used. For actual superspin $\kappa$, every ordinary constituent of $F_{256}\otimes V_\kappa$ differs coordinatewise from $\kappa$ by at most two. Hence the corresponding unconditional bound is

$$
\mu_i\ge\kappa_{i+1}-n-4,
\qquad i=1,2,3.
\tag{8}
$$

Neutrality forces $n$ to be even, with $n\ge2$ on the occupied complement, and residual color equivariance gives $j\le n/2$. The proof below does not need that last restriction: it is uniform over all color representations. Every nonzero internal ordinary type has $\mu_4\le6$, because scalar functions of the three internal color vectors have orbital fourth row zero and the finite fermion factor shifts a row by at most six.

## Controlling the internal first row

The new [anisotropic SU(2) remainder](anisotropic-su2-husimi-remainder.md) proves, for every fixed $a_0,M_0>0$,

$$
e_2(\mu,j)\ge F(\mu_1,\mu_2,\mu_3)-C_{a_0,M_0}k^{1/3}
\quad\text{if}\quad
a_0k\le\mu_3\le\mu_1\le M_0k,
\tag{9}
$$

uniformly in color. The upper restriction on $\mu_1$ in (9) cannot be dropped merely by monotonicity: its error constant is supplied on a compact scaled cone. Instead use the existing [color-uniform Casimir-confinement estimate](charged-su2-semiclassical-lower.md#coercivity-before-the-gauss-restriction), equation (3):

$$
e_2(\mu,j)\ge c_{a_0}\mu_1^{2/3}k^{2/3}
\quad\text{if}\quad \mu_2\ge a_0k,
\tag{10}
$$

for sufficiently large $k$, with no color restriction. Its ingredients are the accepted Gauss-free confinement comparison and the angular Casimir inequality. Before optimization they have the form

$$
H_2^{\rm ung}\ge \tfrac12T+c\mu_2|B|,
\qquad
T\ge c'\mu_1^2|B|^{-2}.
$$

Minimizing the sum in the radius yields (10). Fixed fermion shifts only change its large-label constants.

Choose $A_0$ larger than the maximum of $k^{-4/3}F(r(\lambda))$ on (1), with a fixed extra margin. Internal sectors with $e_2\ge A_0k^{4/3}$ already satisfy every lower comparison sought below. In the remaining sectors, (10) gives

$$
\mu_1\le M_0k,
\qquad M_0=(A_0/c_{a_0})^{3/2},
\tag{11}
$$

after increasing constants once. Thus (9) applies uniformly whenever the occupation loss keeps $\mu_3\ge a_0k$. This is a restriction by internal sector bottoms, not a projection cutting off the slow energy of the extracted coefficient. The final form inequality retains arbitrarily high slow energies.

## Occupation at every level

Write $v=r(\lambda)$ or $r(\kappa)$ and let $s=2$ or $4$ respectively. Fix $\varepsilon>0$ sufficiently small in terms of $a$, and first suppose $2\le n\le\varepsilon k$. Equations (7)–(8) give

$$
\mu_i\ge v_i-n-s\ge ak/2,
\qquad i=1,2,3,
\tag{12}
$$

for large $k$. Apply the preceding low-energy restriction, then (9) and monotonicity of $F$. On a compact positive three-row cone, homogeneity and smoothness give $|\partial_iF|\le Ck^{1/3}$. The entire segment between $v$ and $v-(n+s)(1,1,1)$ remains in such a cone. Therefore

$$
\begin{aligned}
e_2(\mu,j)
&\ge F(v-(n+s)\mathbf1)-Ck^{1/3}\\
&\ge F(v)-Ck^{1/3}(n+1).
\end{aligned}
\tag{13}
$$

The sectors above the auxiliary energy level $A_0k^{4/3}$ satisfy the same inequality directly. Taking the infimum over all admitted labels, including the enlarged all-color set, preserves (13).

For $n>\varepsilon k$, use the exact ungauged nonnegativity $H_2^{\rm ung}\ge0$, obtained from the sixteen-charge average. Since $F(v)\le C_0k^{4/3}$,

$$
0\ge F(v)-(C_0/\varepsilon)k^{1/3}n.
\tag{14}
$$

Together, (13)–(14) prove the unconditional all-level leading-value comparison

$$
\boxed{
e^{\rm enl}_{v,n}\ge F(v)-Ck^{1/3}(n+1),
\qquad n\ge2.
}
\tag{15}
$$

If the exact relevant threshold has upper bound $F(v)+C_Tk^{1/3}$, it replaces $F(v)$ in (15) after increasing $C$. Finally $n+1\le3n/2$ on occupied levels gives (4).

At $n=0$, the ordinary scalar vacuum is a color and Spin(8) scalar and is exactly ordinary-rotation/conjugation covariant. Residual gauge invariance makes its internal coefficient physical, so

$$
q_2[P_0u]\ge\tau^J_{\lambda,\chi}\|P_0u\|^2.
\tag{16}
$$

No constant loss is assigned to that level. Orthogonal summation in $n$, which commutes with the internal form, yields the exact ordinary principal input

$$
\boxed{
q_2[u]\ge\tau^J_{\lambda,\chi}\|u\|^2
-Ck^{1/3}\langle u,Nu\rangle.
}
\tag{17}
$$

For exact superspin, (16) is not imposed on the raw vacuum projection. Its target threshold is restored later by the finite Clifford average, as in the established superspin gluing proof.

## Signed threshold from a strict internal trial

The [anisotropic trial remainder](su2-anisotropic-trial-remainder.md) proves the following precise scalar upper: for triples $m_1\ge m_2\ge m_3\ge0$ of same-parity integers satisfying

$$
m_1-m_2\ge a_1k,\qquad m_2-m_3\ge a_1k,
\qquad m_3\ge a_1k,\qquad m_1\le M_1k,
\tag{18}
$$

there is a physical exact-highest-type scalar trial $f_mt$ of type $(m_1,m_2,m_3,0)$, with invariant scalar amplitude and harmonic polynomial $P_m$, whose energy is at most

$$
F(m_1,m_2,m_3)+Ck^{1/3}.
\tag{19}
$$

This is the proved upper theorem and physical Rayleigh quotient in [su2-anisotropic-trial-remainder.md](su2-anisotropic-trial-remainder.md#energy), not a remaining premise on the strict cone (18).

The same amplitude and polynomial multiplied by any fixed constant gauge-singlet highest fermion vector retains (19), with only its bounded highest-weight shift. Its norm and kinetic expectation are unchanged. Its pointwise Yukawa expectation vanishes: a gauge-singlet fermion expectation of a color-adjoint operator is zero. Even a mere fixed-matrix norm bound would give the allowed $O(k^{1/3})$ error on the uniformly bounded scaled support.

The [parity seed construction](superspin-parity-seed.md) now gives (2) without any additional variational calculation. For integral $\kappa$, put

$$
b=\kappa_3-1,\qquad
c=\lceil\kappa_4-1\rceil_b,\qquad
a'=\lceil\max\{b,\kappa_2-2\}\rceil_b,
\tag{20}
$$

where $\lceil x\rceil_b$ is the least integer at least $x$ of parity $b$. Multiply $P_{(a',b,c)}$ by the constant gauge-singlet highest vector of weight $(2,1,1,1)$. The resulting physical internal type is

$$
\mu=(a'+2,b+1,c+1,1).
$$

It and $\kappa$ share Spin(8) constituents $(\kappa_2,\kappa_3,\kappa_4,\pm1)$, which are exchanged by the antipodal involution. Therefore the same internal trial supplies both prescribed signs.

For half-integral $\kappa$, use

$$
b=\kappa_3-\tfrac12,\qquad
c=\lceil\kappa_4-\tfrac12\rceil_b,\qquad
a'=\lceil\max\{b,\kappa_2-\tfrac32\}\rceil_b,
\tag{21}
$$

and the constant gauge-singlet highest vector of weight $(\tfrac32,\tfrac12,\tfrac12,\tfrac12)$. The common Spin(8) constituents now have last coordinates $\pm\tfrac12$, again giving both signs. All polynomial rows in (20)–(21) differ from $r(\kappa)$ by bounded amounts. Under (1) and (3), they satisfy (18) on a fixed slightly larger cone. Applying (19), then the $O(k^{1/3})$ bounded-weight Lipschitz estimate for $F$, proves (2).

For the lower threshold, every exact superspin channel satisfies $\mu_i\ge\kappa_{i+1}$ for $i=1,2,3$. Equations (9)–(11) therefore give, uniformly for both signs,

$$
\tau^W_{\kappa,\chi}\ge F(r(\kappa))-Ck^{1/3}.
\tag{22}
$$

The exact [ordinary/superspin threshold relation](ordinary-superspin-threshold-relation.md) then gives the ordinary signed estimate as well:

$$
\tau^J_{\lambda,\chi}
=\min_{\kappa':\lambda\subset F_{256}\otimes\kappa'}\tau^W_{\kappa',\chi}
=F(r(\lambda))+O(k^{1/3}).
\tag{23}
$$

All contributing $\kappa'$ differ from $\lambda$ by at most two per coordinate. These bounded shifts preserve a slightly enlarged strict cone, and change $F$ by $O(k^{1/3})$. Consequently the scalar upper (19), together with the already established lower, proves the exact two-sided signed threshold remainder needed in (4), for both lattices.

## Ordinary exterior and core

The actual complementary-gap proof in [actual-threshold-complement-gap.md](actual-threshold-complement-gap.md) uses the angular label only through its exact ordinary scalar-vacuum threshold, occupation inequality (17), and threshold size $\tau\asymp k^{4/3}$. With these inputs it gives the same actual Dirichlet form compression

$$
QH^J_{\lambda,\chi}Q\ge\tau+cR
\tag{24}
$$

on compatible intrinsic slow-center annuli whenever

$$
R\ge Kk^{1/3},\qquad R^5\ge K(\tau+R)^2.
\tag{25}
$$

The covariant projection, exact density, tube cutoffs, and projection-domain statements are unchanged. This is not a replacement of the actual compression by the principal oscillator.

The unprojected retained coefficient has ordinary scalar-harmonic degree $\ell\ge\lambda_4-8$. Its bare internal fermion module and center Clifford module account for the bounded shift; the internal bosonic coordinate has only three color columns. Hence (1) gives

$$
q_s[f]\ge\tau\|f\|^2+b k^2R^{-2}\|f\|^2.
\tag{26}
$$

Prescribing a conjugation sign only removes harmonics and cannot weaken this estimate. The existing [retained diagonal comparison](covariant-channel-diagonal-form.md) and [restricted-input charge Schur identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output) are independent of rectangularity. With $h_R=1+\tau/(cR)$ they give

$$
\mathfrak f_{\lambda,\chi,\tau}[f]
\ge(1-Ch_RR^{-3})q_s[f]-\tau\|f\|^2-Ch_RR^{-2}\|f\|^2,
\tag{27}
$$

and the same complementary minimizer bound

$$
\|g_*(f)\|^2\le Ch_R(R^{-4}q_s[f]+R^{-3}\|f\|^2).
\tag{28}
$$

Choose

$$
R_k=k^{9/16},\qquad \frac8{15}<\frac9{16}<\frac7{12}.
\tag{29}
$$

For all $R\ge c_0R_k$, condition (25) holds for large $k$. The scale tests required by the original full-norm recovery are

$$
h_RR^{-3}=O(k^{-11/12}),\quad
\frac{1+\tau/R+\tau^2/R^2}{k^2}=O(k^{-11/24}),\quad
\frac{\tau^2}{R^5}=O(k^{-7/48}),
\tag{30}
$$

uniformly over larger annuli. Equations (26)–(30) give exactly the same actual local norm inequality as before:

$$
q_H[u]-\tau\|u\|^2
\ge c\min\{R,k^2/R^2\}\|u\|^2.
\tag{31}
$$

Under the largest-row gap (5), the new global supported core form is

$$
q_H[u]\ge\left[F(r(\lambda))+
\frac{\lambda_1^2}{176\mathcal R^2}\right]\|u\|^2,
\qquad \operatorname{supp}u\subset\{|X|\le\mathcal R\},
\tag{32}
$$

for $k^{1/3}\le\mathcal R\le\epsilon k^{7/12}$. At $\mathcal R=2R_k$, subtracting (23) leaves a positive margin of order $k^{7/8}$, uniformly in the cone. The bound applies to the entire ordinary isotypic component and survives the sign restriction. It is a supported form estimate, not merely small core norm for prospective eigenfunctions.

The regular-singleton number bound costs at least $ckR$, which exceeds $\tau=O(k^{4/3})$ for $R\ge c_0R_k$; the noncommuting-region bound $cR^4-CR$ also exceeds it. The invariant radial and shape partitions from [rectangular-global-gluing.md](rectangular-global-gluing.md#invariant-gluing) therefore apply unchanged. Their errors are $O(R^{-2})$ outside and $O(R_k^{-2})$ at the core transition. They are absorbed because

$$
\frac{\min\{R,k^2/R^2\}}{R^{-2}}
=\min\{R^3,k^2\}\longrightarrow\infty.
\tag{33}
$$

Thus the ordinary restriction has an everywhere positive bounded-weight lower comparison above its own exact threshold. It has no spectrum below that threshold and no eigenvector at it. Its essential threshold supplies equality of the spectral bottom.

## Exact superspin

Let $\mathcal B_\kappa$ be the ordinary support of $F_{256}\otimes V_\kappa$, and put

$$
\underline\tau=\min_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},
\quad
B=\max_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},
\quad
\Delta=\tau^W_{\kappa,\chi}-\underline\tau.
\tag{34}
$$

The exact threshold relation and (22)–(23) give

$$
\underline\tau\le B\le\tau^W_{\kappa,\chi},\qquad
\Delta=O(k^{1/3}).
\tag{35}
$$

All ordinary constituents remain in a fixed slightly enlarged cone. The ordinary conclusion and exact Clifford multiplicity decomposition already exclude a superspin eigenvalue $E\le B$. A prospective remaining eigenvector must have

$$
B<E\le\tau^W_{\kappa,\chi},\qquad
E\asymp k^{4/3},\qquad \delta=\Delta/E=O(k^{-1}).
\tag{36}
$$

Apply the normalized finite eigencharge-orbit average and the exact Clifford intertwiner from [superspin-threshold-gluing.md](superspin-threshold-gluing.md). On each annulus, if $f=L_R\zeta_I$ is the covariantly extracted coefficient and $\Pi$ the exact slow target projector, the unchanged identities give

$$
\mathbb E_I\|(1-\Pi)f\|^2
\le E^{-1}\sum_\alpha\mathbb E_I
\|(S_\alpha L_R-L_RQ_\alpha)\zeta_I\|^2,
\tag{37}
$$

and, because $H_2$ commutes with that projector,

$$
\langle f,H_2f\rangle
\ge\tau^W_{\kappa,\chi}\|f\|^2
-\Delta\|(1-\Pi)f\|^2.
\tag{38}
$$

The angular barrier is applied to the annular unprojected $f$, never to the nonlocally projected coefficient. Since $\lambda_4\ge ak-O(1)$ for every ordinary constituent, it still has size $bk^2/R^2$.

In the notation of the established orbit proof, its absorption coefficients retain the forms

$$
a_R=Ch_RR^{-3},\qquad
\beta_R=C\delta h_R^2R^{-6},\qquad
c_R^1=C\delta h_R^2R^{-5},\qquad
d_R=C\delta h_RR^{-3},
\tag{39}
$$

where now $h_R=1+E/(cR)$. At (29), the leading Schur-to-barrier ratio remains $O(k^{-11/24})$, and the transfer ratios are smaller. In particular

$$
a_R+\beta_R=o(1),\quad d_R=o(1),\quad
\frac{(a_R+\beta_R)E+Ch_RR^{-2}+c_R^1}{bk^2/R^2}=o(1).
\tag{40}
$$

All bounds are uniform on larger annuli. Moreover $\Delta=o(R)$, so (24) on the ordinary support gives a complementary gap above $E$ of size $cR$. The exact square completion, retained positive slow-form fraction, and full-norm recovery from the superspin proof consequently yield

$$
D_R\ge c\min\{R,k^2/R^2\}\,
\mathbb E_I\|\eta_R\zeta_I\|^2
-C\delta J_R^{\rm loc}.
\tag{41}
$$

Here $J_R^{\rm loc}$ is bounded by the ordinary IMS density, because it consists of physical first-order charge commutators with scalar spatial cutoffs. This is an eigencharge-orbit estimate, not an assertion of superspin invariance of those cutoffs or fast projections.

Each localized eigencharge vector has ordinary support $\mathcal B_\kappa$. Equations (32) and (35) therefore give the same positive core margin after subtracting $E$, and the singleton and noncommuting regions have their existing larger margins. Summing the eigenvector IMS identity over the finite orbit, (33) absorbs both its ordinary cost and the $O(\delta)$ extra cost in (41). A nonzero eigenvector would then have a strictly positive weighted norm bounded above by zero. This excludes (36), including equality $E=\tau^W_{\kappa,\chi}$.

The exact essential spectrum is already $[\tau^W_{\kappa,\chi},\infty)$, and the ordinary transfer bounds the whole positive restriction below by $B>0$. Any spectrum below its essential threshold would be discrete. Its exclusion proves the asserted exact-superspin spectral-bottom statement.

## Boundary

The all-occupation result (15) requires only a positive fourth target row and the established color-uniform lower estimates. Replacing its reference value by the actual threshold requires the sharp upper (2), now proved on strict dropped-row cones in [the trial remainder](su2-anisotropic-trial-remainder.md#signed-threshold-consequence). The constant fermion seeds and parity coupling then give the signed strict-chamber transfer without a new trial calculation.

Global gluing additionally uses a separated largest row for the supported core estimate. Lower-row ties would be allowed by that core and by the lower occupation estimate, but need a uniform trial upper through those ties. A tied largest row creates a downward cusp in the smooth angular-value argument; that wall is not covered by this deduction. The older bounded-offset near-rectangular theorem remains a separate valid result.

No conclusion here excludes energies strictly above a sector's own essential threshold or establishes any positive higher-rank eigenvalue.
