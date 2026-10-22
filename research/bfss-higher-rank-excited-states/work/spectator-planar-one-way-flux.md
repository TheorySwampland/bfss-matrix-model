# Spectator planar one-way flux

Date: 2026-10-22. Batch: 074. Status: an actual full-transverse one-way factorization and endpoint source estimate on a planar outgoing phase cone, with the original weighted side observation retained. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [weighted tail current](spectator-planar-tail-weighted-current.md), its new [bounded regularization](spectator-planar-regularized-tail-current.md), the new [localized weighted-core approximation](spectator-planar-weighted-cutoff-domain.md), and the accepted [full operator](weighted-quartic-core-operator.md). No previous spectrum, flight, or quantum packet calculation is rerun.

The transverse space has all forty-four tangential configuration variables and the complete Clifford and physical coefficient fiber. It is the unreduced coefficient space with its inherited equivariance: the singular planar ray is not identified with a principal orbit stratum, and no quotient of a different dimension is substituted. Invariant cutoffs and auxiliary symbol extensions preserve that equivariance. All twenty-nine hyperbolic and sixteen elliptic canonical pairs of the full problem remain in the construction before selecting the radial direction; no oscillator occupation cutoff is used. The transverse instabilities contribute to the actual side source.

## Result

Keep

$$
P_{h,\zeta}
=\frac12(hD)^{\mathsf T}G(hD)+V_4(q)+hF(q)-\zeta h^{4/3},
\qquad F=F_1(s)+F_r(b),
\tag{1}
$$

with real \(\zeta\) in a fixed compact set. Fix sufficiently small nested planar outgoing cones and a sufficiently large fixed entry radius \(R_0\). Put

$$
c=\sqrt{\frac2{3\mu}},\qquad T_0=\frac c{R_0}.
\tag{2}
$$

For suitable proper padded localizations \(B_0,B_1\), with \(B_1=1\) microlocally near the support of \(B_0\), the construction below gives an outgoing flux coordinate

$$
w(t)\in\mathcal H_\Sigma,\qquad 0<t\le T_0,
\tag{3}
$$

and an exact source \(f_{\rm tail}\). The Hilbert space \(\mathcal H_\Sigma\) is the full tangential space, with its inherited physical equivariance when imposed. Define

$$
\begin{aligned}
\mathcal S_h(\psi)
={}&\|P_{h,\zeta}\psi\|
+h\mathcal Y_h(\psi)
+hR_0\mathcal Z_h(\psi)\\
&+h^2R_0^{-2}\|\psi\|.
\end{aligned}
\tag{4}
$$

Here \(\mathcal Y_h\) is the original padded \(r\)-weighted angular-side observation, and \(\mathcal Z_h\) is the bounded fixed inner-collar observation. They are the observations of the weighted-current construction, with the original side padding chosen to contain both the transitions of \(B_0\) and the outer transitions of \(B_1\). Separated \(B_1/B_0\) errors have uniformly bounded arbitrarily high powers of \(h\) in the shell calculus; no additional unobserved inner angular term is introduced.

For

$$
\psi\in D(P_{\min}),\qquad \mathcal Y_h(\psi)<\infty,
\tag{5}
$$

the maps satisfy

$$
\|w\|_{L^2(dt;\mathcal H_\Sigma)}\le C\|\psi\|,
\qquad
\|f_{\rm tail}\|_{L^2(dt;\mathcal H_\Sigma)}
\le C\mathcal S_h(\psi).
\tag{6}
$$

There is a complete Hermitian transverse generator \(K_t\), with unitary evolution on each compact subinterval of \((0,T_0]\), such that

$$
(-ih\partial_t+K_t)w=f_{\rm tail}.
\tag{7}
$$

The interaction-picture vector has zero trace at \(t=0\). Consequently,

$$
\boxed{
\begin{aligned}
\|w(T_0)\|
&\le \frac{C\sqrt{T_0}}h\,\mathcal S_h(\psi),\\
\|w\|_{L^2(dt)}
&\le \frac{CT_0}h\,\mathcal S_h(\psi),\\
\|t^{-1}w\|_{L^2(dt)}
&\le \frac C h\,\mathcal S_h(\psi).
\end{aligned}
}
\tag{8}
$$

These estimates concern the localized outgoing component \(B_1B_0\psi\). They do not assert weighted-core density of an arbitrary unlocalized minimal-domain vector, smallness of \(\mathcal Y_h\), or an endpoint selfadjoint coupling.

## Radial coordinate and root

Write

$$
c=r\omega,\qquad \omega\in S^6,\qquad
z=(s,a,b)\in\mathbb R^{38}.
\tag{9}
$$

The exact polar half-density map is

$$
(\mathcal U_{\rm pol}\psi)(r,\omega,z)
=r^3\psi(r\omega,z).
\tag{10}
$$

It is unitary from the original configuration measure to \(dr\,d\omega\,dz\). After this map,

$$
\widetilde P_{h,\zeta}
=-\frac\mu2(hD_r)^2+\mathcal A_r.
\tag{11}
$$

The operator \(\mathcal A_r\) retains the complete transverse kinetic energy, \(V_4(r\omega,z)\), \(hF(z)\), and the spectral shift. In particular its angular scalar term is

$$
\frac{\mu h^2}{2r^2}(\Delta_{S^6}-6).
\tag{12}
$$

The \(-6\) is the exact seven-dimensional polar half-density correction. Intrinsic Weyl quantization on angular half-densities has zero scalar subprincipal symbol for the Laplace operator; its remaining curvature contribution is of size \(h^2r^{-2}\).

Let \((\rho,\xi,\eta)\) be dual to \((r,z,\omega)\). The scalar tangential symbol, including the real spectral shift but excluding \(hF\), is

$$
a(r,z,\omega;\xi,\eta)
=V_4(r\omega,z)
+\frac12\xi^{\mathsf T}G_z\xi
-\frac{\mu}{2r^2}|\eta|_\omega^2
-\zeta h^{4/3}.
\tag{13}
$$

On the planar cone, \(|z|/r\), \(|\xi|/r^2\), \(|\eta|/r^3\), and the distance of \(\omega\) from the planar orbit are small. Since the actual profile has \(V_4(e_c)=3/4\), shrinking these fixed widths gives

$$
a\ge c_a r^4,\qquad
k=\sqrt{2a/\mu}\asymp r^2.
\tag{14}
$$

This uses the full quartic and both signs of transverse kinetic energy. The outgoing branch is \(\rho=-k\), and its radial velocity is \(\mu k>0\). The two radial roots are separated by \(2k\asymp r^2\).

The symbols may be extended outside the larger cone so that \(k/r^2\) is smooth, bounded, and strictly positive. This is an auxiliary transverse extension. Every place where it differs from the actual symbol lies outside the supported inner component; the padded cutoffs and the remainder below retain that distinction.

## Symmetric factorization

On a larger outgoing phase neighborhood containing the cutoffs, put

$$
q_0=\rho+k,\qquad
e_0=\sqrt{\frac\mu2(k-\rho)}.
\tag{15}
$$

Thus \(e_0\asymp r\) there, and

$$
e_0^2q_0=a-\frac\mu2\rho^2.
\tag{16}
$$

The actual matrix subprincipal term can be matched explicitly. Define

$$
b_1=\frac{F}{\mu k},\qquad
e_1=\frac{F}{4ke_0}.
\tag{17}
$$

Both are Hermitian matrices. The scalar denominators commute with \(F\), and

$$
\boxed{
e_0^2b_1+2e_0e_1q_0
=F\frac{k-\rho}{2k}
+F\frac{k+\rho}{2k}
=F.
}
\tag{18}
$$

Let \(\mathcal B_h(r)\) be a selfadjoint tangential realization with symbol \(k+hb_1\). Extend its normalized symbol smoothly outside the tangential window, so that

$$
\|\mathcal B_h(r)\|_{\mathcal H_\Sigma\to\mathcal H_\Sigma}
\le Cr^2
\tag{19}
$$

for each finite \(r\). This is a bounded operator on the complete tangential Hilbert space for each \(r\), rather than a finite-dimensional compression.

Choose a proper selfadjoint elliptic realization \(E_h\) with symbol \(e_0+he_1\). It can be chosen positive globally on the radial patch, as specified below. Write

$$
Q_h=hD_r+\mathcal B_h(r).
\tag{20}
$$

The scalar first Weyl correction in \(e_0\#q_0\#e_0\) vanishes:

$$
\{e_0,q_0\}e_0+\{e_0q_0,e_0\}=0.
\tag{21}
$$

Together with (18), this matches the full actual operator through order \(h\). Noncommuting matrix corrections first occur in the retained second-order remainder.

The uniform bound is particularly simple on a shell \(r\asymp R\). Scale

$$
(r,z)=R(\widehat r,\widehat z),\qquad
(\rho,\xi)=R^2(\widehat\rho,\widehat\xi),\qquad
\eta=R^3\widehat\eta.
\tag{22}
$$

The common semiclassical parameter is \(\varepsilon_R=h/R^3\). The symbols \(E_h,Q_h,\widetilde P\) have scales \(R,R^2,R^4\), respectively. The unmatched second-order term therefore has scale

$$
R^4\varepsilon_R^2=h^2R^{-2}.
\tag{23}
$$

This includes (12), ordering, proper realization, and the full matrix corrections. For a padded \(B_1\) supported strictly inside the factorization region,

$$
\mathcal R_h=\widetilde P_{h,\zeta}-E_hQ_hE_h
$$

obeys the actual operator bound

$$
\boxed{
\|\mathcal R_hB_1\|_{L^2\to L^2}
\le Ch^2R_0^{-2}.
}
\tag{24}
$$

Proper kernels connect only comparable \(c\)-radii. The shell errors in (23) decrease with \(R\), and bounded-overlap summation gives (24). Separated-support errors are taken to sufficiently high order before the shell sum. This is not a sum of unsupported global shell norms.

## Positive normalization and weight

The proper realization can be arranged in the form

$$
E_h=r^{1/2}C_hr^{1/2},
\qquad
0<c_CI\le C_h\le C_CI.
\tag{25}
$$

Here the normalized principal symbol is \(e_0/r\), extended as a positive scalar outside the factorization region. The matrix perturbation \(he_1/r\) is \(O(h/r^3)\). Uniform positivity follows for sufficiently small \(h/R_0^3\). Symmetric multiplication by \(r^{1/2}\) creates no additional first subprincipal term, so this realization changes only the remainder already included in (24).

For each fixed \(\beta\) needed here, the same proper calculus gives

$$
\|r^\beta C_hr^{-\beta}-C_h\|
\le C_\beta h/R_0^3.
\tag{26}
$$

The first commutator differentiates once in \(\rho\) and once in \(r\), hence has precisely the scale \(h/r^3\). Positivity and a Neumann argument then give bounded weighted inverses. In particular,

$$
\|r^{-1}E_hv\|\le C\|v\|,
\qquad
\|rE_h^{-1}f\|\le C\|f\|.
\tag{27}
$$

The reverse elliptic comparisons hold as well. The inverse in (27) need not be proper. Properness of \(E_h\), which is needed for the compact-core endpoint argument, is retained. This positive auxiliary operator is not a selfadjoint completion of \(P_{\min}\).

## Exact source map

All operators in this section act after the unitary map (10). Choose \(B_0\) as the actual inner outgoing localization, including a fixed radial onset. Choose \(B_1\) equal to one on a neighborhood of its phase support, with support still inside the factorization region, and set

$$
v=B_1B_0\mathcal U_{\rm pol}\psi,\qquad
w(t)=E_hv(r),\qquad t=\frac c r.
\tag{28}
$$

The time coordinate is a monotone radial coordinate on the entire cone. Its speed is comparable to the actual outgoing speed; it need not equal the flight time of every transverse characteristic.

The polar change (10) is an exact isometry, and \(v\mapsto r v/\sqrt c\) is the exact isometry from \(dr\) to \(dt\). Equation (27) shows that the flux normalization in (28) is uniformly equivalent to that volume isometry:

$$
\|w\|_{L^2(dt)}^2
=c\|r^{-1}E_hv\|_{L^2(dr)}^2
\le C\|v\|^2.
\tag{29}
$$

There is no assertion that an unnormalized configuration trace is already a flux amplitude.

The factorization yields the exact equation

$$
Q_hw
=E_h^{-1}\bigl(\widetilde P_{h,\zeta}v-\mathcal R_hv\bigr).
\tag{30}
$$

Since \(hD_r=-c r^{-2}hD_t\), define

$$
K_t=-\frac{r^2}{c}\mathcal B_h(r),
\qquad
f_{\rm tail}
=-\frac{r^2}{c}E_h^{-1}
\bigl(\widetilde P_{h,\zeta}v-\mathcal R_hv\bigr).
\tag{31}
$$

This is exactly (7). The generator is Hermitian on the complete section fiber and bounded for each \(t>0\), though its norm may grow like \(t^{-4}\). It is smooth on every compact subinterval of the half-open interval.

The source normalization has the bound

$$
\left\|\frac{r^2}{c}E_h^{-1}f\right\|_{L^2(dt)}
=c^{-1/2}\|rE_h^{-1}f\|_{L^2(dr)}
\le C\|f\|.
\tag{32}
$$

Moreover,

$$
\widetilde P\,B_1B_0\mathcal U_{\rm pol}\psi
=B_1B_0\mathcal U_{\rm pol}P\psi
+[\widetilde P,B_1B_0]\mathcal U_{\rm pol}\psi.
\tag{33}
$$

The original angular transitions give \(hr\) times the padded side observation. The transition of \(B_1\) is separated from the support of \(B_0\); its properly padded error is included in the same bound and the lower-order remainder. The fixed radial onset contributes the inner collar. Thus

$$
\|[\widetilde P,B_1B_0]\mathcal U_{\rm pol}\psi\|
\le Ch\mathcal Y_h(\psi)
+ChR_0\mathcal Z_h(\psi)
+Ch^2R_0^{-2}\|\psi\|.
\tag{34}
$$

Equations (24), (29), and (32)–(34) prove (6). Every side term is the actual source of the localized full operator.

For \(Q_h\), the positive one-way section current is exactly the squared norm of \(w\). At the outgoing characteristic, the principal normalization is

$$
e_0\big|_{\rho=-k}=\sqrt{\mu k},
\tag{35}
$$

the square root of the actual positive radial velocity. Hence (28) is a flux coordinate for the actual operator with \(\mathcal R_hv\) kept in its source. On a smaller finite section cap it is uniformly equivalent to the inherited positive Poisson-flux normalization: their principal ratio is one, and the remaining local order-zero change is \(I+O(h/R_0^3)\) in the normalized calculus. The factorization does not equate a bare pointwise trace with this flux coordinate or discard its source correction.

## Endpoint and actual domain

Let \(\mathcal U_K(t,s)\) be the unitary evolution of the complete \(K_t\) on compact subintervals of \((0,T_0]\), and set

$$
z(t)=\mathcal U_K(T_0,t)w(t).
\tag{36}
$$

Equation (7) gives, in distributions and then in the Hilbert-valued Sobolev sense,

$$
z'(t)=\frac i h\mathcal U_K(T_0,t)f_{\rm tail}(t).
\tag{37}
$$

Thus \(z\in H^1((0,T_0);\mathcal H_\Sigma)\). Its endpoint trace is continuous in the norm \(\|w\|_{L^2}+h^{-1}\|f_{\rm tail}\|_{L^2}\). No limit of \(\mathcal U_K(t,s)\) itself at \(t=0\) is needed.

For a physical compact smooth core input, properness of \(B_0,B_1,E_h\) implies that \(w\) vanishes at all sufficiently large \(r\). Consequently \(z(t)=0\) for all sufficiently small \(t\), and

$$
z(0)=0.
\tag{38}
$$

The new localized domain theorem applies (38) to the actual class (5). The regularized full current first gives the finite inner weighted norm. For

$$
v_0=B_0\mathcal U_{\rm pol}\psi,
$$

it supplies \(rv_0\in L^2\), and the localized momentum window supplies \(r^{-1}hD_cv_0\in L^2\). The concrete sequence

$$
v_M=B_1\kappa(r/M)v_0
\tag{39}
$$

is properly localized in the physical compact core and converges to \(v\) in the required graph and weighted-side norms. The exact configuration-cutoff commutator, rather than an unsupported weighted-density assumption, proves this assertion in the companion domain note.

In particular \(\widetilde Pv_M\to\widetilde Pv\). Also

$$
\mathcal R_hv_M
=\mathcal R_hB_1\kappa(r/M)v_0
\longrightarrow
\mathcal R_hB_1v_0
\tag{40}
$$

by the bounded operator (24) and ordinary \(L^2\) convergence. Equations (27), (29), and (32) show that \(w_M\) and \(f_{{\rm tail},M}\) converge in their respective \(L^2(dt)\) spaces. The interaction vectors converge in \(H^1\), so their zero endpoint traces pass to the limit.

This proves (38) for the localized component of every \(\psi\) in (5). It does not require global weighted-core approximation of \(\psi\) itself.

Finally, the elementary Hilbert-valued estimates for \(z(0)=0\) are

$$
\|z(T_0)\|\le\sqrt{T_0}\|z'\|_{L^2},\qquad
\|z\|_{L^2}\le\frac{T_0}{\sqrt2}\|z'\|_{L^2},
$$

$$
\|z/t\|_{L^2}\le2\|z'\|_{L^2}.
\tag{41}
$$

Pointwise unitarity in (36), (37), and the source bound (6) prove (8). The Hardy estimate also controls the radial weight of the inner component through the elliptic comparisons for \(E_h\).

## Scope of the boundary statement

The outgoing root exists on a full phase cone, not only on the codimension-three scalar escape graph. Its complete transverse generator includes every shear departure, spin-one direction, perpendicular copy, cubic shape, and Clifford coefficient. No finite-Fock approximation is needed for (7)–(8), and the canonical transverse evolution need not converge at the endpoint.

The auxiliary extensions outside the cone provide a convenient unitary reference evolution on the section Hilbert space. They do not identify an outgoing and incoming physical branch through infinity. Proper-core approximation forces zero interaction trace for the localized minimal-domain data, while (34) retains flux which leaves through the sides.

The resulting source estimate is therefore an actual one-way endpoint bound with the given lateral observation. A source-specific estimate which makes that observation small, and a complete exterior matching operator, remain separate requirements.
