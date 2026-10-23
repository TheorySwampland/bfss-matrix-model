# Research batch 088

Date: 2026-10-23. This batch continues [batch 087](batch-087.md), published at 05824b3. The unit [ENTRY](../ENTRY.md) was read fully on continuation and after the context transition; the unit tree was initially clean. The preceding goal turn made concrete progress through the published batch. The forum remains closed and there is no partner unit. **The assertion of unbounded positive point spectrum at every fixed rank remains unresolved.** No new BFSS eigenvalue or point-spectrum exclusion is established here.

## Retained core coupling

The [core conormal](../work/su3-retained-core-conormal.md) identifies an exact subspace on which every completed fast and coherence return vanishes. The full physical Dirichlet form space of the fixed ball $\Omega=\{\rho<1\}$ sits inside the flat core of the retained cover. For its zero extension $I_\Omega$,

$$
GI_\Omega=I_\Omega,\qquad E_\chi I_\Omega=0,\qquad b_\chi I_\Omega=0,
\qquad I_\Omega^*\mathcal S(z)I_\Omega=H_{\Omega,D}-z.
$$

This last equality is a form compression. The interior is not a reducing subspace of the global physical operator. For an actual interior Dirichlet eigenvector $\phi$ at energy $\lambda$,

$$
\mathcal S(z)I_\Omega\phi
=(\lambda-z)I_\Omega\phi+\operatorname{tr}_\Sigma^*B_\lambda\phi,
\qquad B_\lambda\phi=\tfrac12\partial_n\phi.
$$

The retained surface source is therefore the genuine remaining coupling. It cannot be suppressed by making the exterior fast gap larger.

The [quantitative residue](../work/su3-retained-core-residue.md) computes its strength using the exact homogeneities of the quartic and Yukawa terms. On the full physical eigenspace,

$$
B_\lambda^*B_\lambda
=\lambda I-3P_\lambda VP_\lambda-\tfrac32P_\lambda FP_\lambda,
\qquad
(\lambda-45)I\le B_\lambda^*B_\lambda\le(\lambda+42)I.
$$

The actual core Dirichlet-to-Neumann map has residue $B_\lambda B_\lambda^*/(z-\lambda)$. An explicit trace extension and the Poisson energy identity give, in the fixed natural $H^{1/2}\to H^{-1/2}$ trace norm,

$$
\|-\operatorname{Im}\Lambda_\Omega(\lambda+i\zeta)\|
\ge\frac1{16\zeta},\qquad \lambda\ge90.
$$

At the active observation height this is at least $2^{19496}M^{-1/2}(1+M)^5$ along the unbounded actual Dirichlet sequence $M=\lambda$. The full conormal of a degenerate eigenspace cannot cancel internally. Its projection onto radiating exterior channels has not been bounded below.

This result rules out treating the literal unscreened core response as a uniformly small correction. The artificial Dirichlet poles may cancel after matching the complete exterior conormal. Neither the pole nor its response lower bound is a physical eigenvalue, resonance or lower bound for the full resolvent. The outgoing inverse remains unproved; the next estimate must retain that boundary matching and its pole coordinates.

## Canonical sixth momentum

The [bare quartic lift](../work/bfss-axial-bare-quartic.md) first records the exact radial/Floquet canonical chart, including its fast action and phase changes through the breathing collapse. Its ordinary quartic has two additional fast-action terms beyond substitution into the physical quartic potential. The chart itself also contains a cubic configuration kernel coefficient $-1/(60A^2)$, which enters the eventual orthogonal adjustment.

The [complete momentum calculation](../work/bfss-axial-sixth-momentum.md) uses the physical linearized equations and averaged symplectic normalization in the already fixed orthogonal dynamical gauge. Combined with batch 087's four configuration coefficients, it determines the full scalar weight-six symbol of the exact three-amplitude factor. Put

$$
U_2=\langle U^2\rangle,\qquad k_0=\langle qU\rangle,
\qquad B=\langle W^2\rangle,\qquad
\ell=\langle g^2\rangle-\langle C,J_b^\dagger C\rangle=2\Delta.
$$

The five momentum coefficients, before the common amplitude factor $A^{-2}$, are

| Monomial | Coefficient |
| --- | --- |
| $x^2P_s^2$ | $9U_2/2$ |
| $y^2P_s^2$ | $-25/6$ |
| $x^2P_c^2$ | $29/12-5k_0/2-9\mu^2-9\mu B-18\mu^2\ell$ |
| $y^2P_c^2$ | $53\mu/4-9B/2$ |
| $xyP_sP_c$ | $5k_0/\mu+25\mu/3+36\mu\ell$ |

The new [symbolic source](../work/bfss-axial-sixth-momentum.py) and [record](../work/bfss-axial-sixth-momentum.json) check the physical momentum cell, first symplectic normalization and complete symmetric kinetic matrix. New interval arithmetic combines accepted enclosures with Cauchy, Poincare and the known Jacobi gap; no old Green solver is rerun. The archived decimal combinations are explicitly only guides.

At the original phase port $x=\delta$, $y=0$, $P_s=\eta\delta^2$, $P_c^2=(\eta^2+\kappa/2)\delta^4/\mu$, all sixth-weight terms combine to $A^{-2}\delta^6C_{\mathrm{port}}$, where

$$
C_{\mathrm{port}}
=a_{\mathrm{cell}}+\frac92U_2\eta^2
+B_{xx}\frac{\eta^2+\kappa/2}{\mu}.
$$

Here $B_{xx}$ is the coefficient of $x^2P_c^2$ in the table. For the admitted $\eta=-93/100$, the coarse rigorous enclosure lies inside $(-6.53,-5.47)$. Thus the configuration-only sixth coefficient does not give the complete energy correction at that nonzero-momentum port.

At fixed total energy, this exact canonical port has the formal action correction $I-I_0=-A^{-2}C_{\mathrm{port}}\delta^6/\omega(A)+O(\delta^7)$, with positive leading sign at that direction. The older truncated physical representative also omits launch terms that affect energy at weight six, so this coefficient is not assigned to its previous numerical flight.

This closes the formal axial scalar weight-six coefficient problem in the specified canonical gauge. It does not give a numerical nonlinear remainder, a controlled launch neighborhood, the full transverse return, or a quantum continuation of the physical source germ.

## Analytic band and physical localization

The [analytic child band](../work/nonlinear-affine-analytic-child.md) extends the exact nonlinear affine spectral projector to the complex child ball $|B-B_0|<c_Km$. The actual positive normal quartic, common operator domain and fixed Riesz contour remain. Subtracting the scalar child potential avoids moving the contour by a large scalar translation. The entire neutral band is enclosed together.

For every fixed normal Schwartz seminorm $q$,

$$
\|\partial_B^jP_m(B_0)\|_q
\le C_{K,q}j!(c_Km)^{-j}.
$$

The exact normalized column has the same holomorphic extension and bounds. The radius is independent of the derivative order and normal seminorm. The constants $C_{K,q}$ have not been controlled as $q$ grows, so this does not yet bound the full physical correction recursion at optimal order.

The [fixed child localization source](../work/survivor-fixed-child-localization-source.md) isolates a separate obstruction. For any nonzero exact physical SU(2) eigenvector and any fixed nonzero smooth compact child cutoff with an open plateau,

$$
\delta_{\psi,\chi}=\|[H_2,\chi]\psi\|>0.
$$

Otherwise $\chi\psi$ would be a nonzero compactly supported eigenvector of the ambient analytic elliptic matrix operator. The conclusion uses the full gauge-equivariant equation and does not require a regular gauge quotient or nondegenerate eigenvalue.

On the actual dressed binary reconstruction, for the specified normalized center packet and fixed local coefficient graph,

$$
\|[H_3,\chi]\mathcal J_{2,R}(\rho\psi\otimes g_R)\|
\ge\delta_{\psi,\chi}-C_{\psi,\chi}/R.
$$

Thus improving only the internal fast residual cannot make this fixed preparation's absolute cutoff-source integral small on a growing time interval. This is not a physical escape theorem or a lower bound for an oscillatory propagated amplitude. A growing child collar with quantitative tail and graph bounds, or an oscillatory boundary treatment, remains possible. Unrestricted coefficient momenta also prevent an all-orders statement on coefficient $L^2$ alone. Finally any exponential source rate must be compared with the actual odd-crossing duration, which grows exponentially with the crossing number.

## Coupled retained source

The [coherent retained neck](../work/su4-coherent-retained-neck-source.md) estimates the actual homogeneous current assembled from one physical field on the original comparable refinement collar. The complete child remains in $K_{\mathrm f}=H_2+T_x+T_y$, and the original cutoff may depend on that child.

The actual extraction difference costs $R^{-3/2}$ from the physical form graph to Hilbert space. The child-dependent kinetic current costs $R^{-1/2}$ between the corresponding form and Hilbert legs. Combining these gives $R^{-2}$ for both ordered families

$$
\sum_jJ_j\theta_j[K_{\mathrm f},\theta_j]L_j,
\qquad
\sum_jJ_j[K_{\mathrm f},\theta_j]\theta_jL_j.
$$

Their opposite scalar IMS terms remain in the separate families and cancel only in their complete sum. Literal physical cutoff transport contributes at most $R^{-2}$, and the inner full-fast companion has source weight $3/2$. Thus the physical currents obey

$$
\widetilde{\mathcal C}_o:\mathcal D_{4,-1}\longrightarrow\mathcal Y_{4,1}
\quad\text{bounded},\qquad
\widetilde{\mathcal C}_o:\mathcal D_{4,-1}\longrightarrow\mathcal Y_{4,t}
\quad\text{compact for }\tfrac12<t<1.
$$

The same-side strict physical reference propagates this compact leg. Endpoint compactness in weight one and application of the complete product inverse below that weight are not claimed. An independently selected old coefficient differs from the same-field extraction by its actual $d_j$; its current remains principal.

The [source Gram cancellation](../work/su4-coupled-source-gram-cancellation.md) resolves the separate nonlocal reference mismatch by using the entire source constraint first:

$$
a^*f+d^*h=A^*u=\xi-r_a.
$$

Every literal source-inclusion discrepancy, cut-Gram term, model penalty current and source part of the full fast feedback then combines exactly to

$$
\boxed{\mathcal P_N=C_3r_{\mathrm{old}}-E_NAr_a.}
$$

The cancellation retains $M_d^{-1}$ and all source cross entries; it does not estimate individual large terms as small. The reference leg $-E_NAr_a$ has the supplied positive residual weight, including $\sigma\in(1/2,1)$. The whole sum has that placement only when the old residual also does. Its previously completed mixed negative graph does not supply positive weight automatically.

The remaining unpadded problem is therefore more specific: control the independent old/global mismatch current, its unpenalized child equation and residual placement, together with the exact endpoint source requirements. Neither result sets $\Delta_N$ to zero or proves whole $\Phi=-\Omega f$ convergence.

## Infinite source realization

The [coupled radial wave](../work/binary-source-coupled-radial-wave.md) gives an exact equivalent form of the full forced scalar-reference hierarchy. With $x=s^2$, $u_l=s^lv_l$, and

$$
L_b=A+\delta(x)-2h^2(x\partial_x^2+b\partial_x),
\qquad z=v_5+xv_7,\qquad
w=v_5'+(x\partial_x+10)v_7,
$$

the two original equations become

$$
L_{10}z=f_5+xf_7-2h^2w,
\qquad
L_{10}w=f_5'+(x\partial_x+10)f_7-\delta_xz.
$$

The inverse is $v_7=(w-z')/9$, $v_5=z-xv_7$. Its initial datum keeps the forcing correction $w(0)=(d-f_5(0))/(18h^2)$. The literal cut source is $2s^7\kappa Gw+s^6\kappa'Gz$, so the collar remains.

Every Taylor observation row is an explicit coefficient of $Gw$. Replacing the coefficients' argument by $x=-\tau^2$ defines a separate smooth auxiliary radial wave system, with $\partial_\tau^2+19\tau^{-1}\partial_\tau$. This realizes all homogeneous row pairings simultaneously on a fixed regular chart. It is not analytic continuation of an unknown physical eigenfield.

The auxiliary energy estimate does not control arbitrary derivative combinations in the norm of the corresponding $q_n$ combination. The required bound for $T_0^*$, closability of $T_0q_n=r_n$, and possible vertical limits remain open. Smoothness also does not make the zero-time jet determine the observation on an interval. The batch records this exact reformulation and the point where its proposed completed-graph argument stops; no infinite observation theorem is claimed.

## Complete bosonic interaction coefficient

The [SU(2) Gauss coercivity](../work/su2-one-loop-gauss-coercivity.md) removes the earlier two-Pauli restriction from the static leading one-loop coefficient. For all nine child matrices $B_i=X_{ia}\sigma_a$ and velocities $P_{ia}$, put

$$
H_{\mathrm c}=\operatorname{tr}(P^TP)+4\operatorname{tr}(\operatorname{adj}(X^TX)),
\qquad X^TP=P^TX.
$$

The Pauli symmetrized fourth trace is ten times spherical color averaging. At each color direction, the magnetic two-form is simple, giving the commuting invariant

$$
(|B_n|^2-|E_n|^2)^2+4|E_n\wedge B_n|^2.
$$

After putting $X$ in a spatial/color singular-value frame, the actual Gauss relations turn the difference $\mathcal I_{\mathrm c}-4H_{\mathrm c}^2/9$ into five nonnegative square or positive-matrix terms. No division by a singular value or compactness of an energy surface is used. Hence

$$
\boxed{\frac49H_{\mathrm c}^2\le\mathcal I_{\mathrm c}\le2H_{\mathrm c}^2,}
\qquad
-\frac{15H_{\mathrm c}^2}{8m^7}
\le\mathcal V_1\le-\frac{5H_{\mathrm c}^2}{12m^7}.
$$

The lower constant is not claimed sharp. Omitting Gauss permits an explicit positive-energy datum with $\mathcal I_{\mathrm c}=0$. A new [symbolic calculation](../work/su2-one-loop-gauss-coercivity.py) and [record](../work/su2-one-loop-gauss-coercivity.json) verify the ten-dimensional Lorentz identity, spherical moment formula, complete Gauss remainder and that counterexample.

This fixes the attractive sign of the leading static coefficient on the complete bosonic SU(2) Gauss surface. It remains the prescribed-background first-loop action term from the primary sources linked in the note. Fermions at the same order, quantum ordering, the physical Gauss generator and a uniform dynamical remainder remain. It supplies no full neutral-Clifford operator inequality or normalizable state amid open channels.

## Record

This batch adds ten research notes, three new symbolic sources, their recorded results, and the two summary updates. The full-color Gauss identities, bare canonical quartic and complete momentum matrix calculations passed their new exact checks. The momentum calculation also performs new 224-bit interval arithmetic on accepted input enclosures and analytic bounds. Its decimal guides are distinguished from those rigorous bounds. No earlier Green solver, Floquet expansion, trajectory or certificate was rerun.

Authors checked their new notes and calculation records. The root read every new note and symbolic source, checked its own new source and records, and checked the new report and changed status scope. Two serialization errors encountered while reading the new conormal and radial-wave notes were corrected only in the affected formulas. These source checks do not replace independent mathematical review.

The primary effective-action formula was consulted at its stated bosonic first-loop scope. No new external higher-rank spectral theorem was assumed. No forum or partner communication occurred, and no other unit's research was used or staged. All delegated work for this batch finished.

The remaining global spectral obligation is nonperturbative core/exterior matching with all physical child branches. The survivor needs joint graph, localization and long-time control. The axial scalar coefficient problem now gives way to a bounded nonlinear launch and full transverse return. The original infinite source graph still lacks an adjoint-domain estimate; rank four still retains the independent old/global mismatch and its endpoint source requirements. All new deductions await independent review. The assertion remains unresolved and the exploration goal remains active.
