# Capacity shape flow and the critical residue

Batch-94 update: [angular capacity leakage](binary-capacity-angular-leakage.md) proves a quantitative natural-layer dichotomy in the actual datum complement. A capacity ratio bounded below forces the integral of leakage plus interior matching cost to be at least $cR^{-3}$. Strong matching therefore forces leakage at that subleading scale, with full source, tangential and lift costs paid. This is compatible with the vanishing integral required for leading cancellation below and does not supply a strict leading coefficient.

## Result

The actual global capacity has an exact radius evolution with a positive resistance correction. For the BFSS operator this correction cannot vanish on any radius interval. Its size is not uniformly bounded below. On the authorized single invisible zero line, the same global evolution gives a quantitative Riccati identity for the critical source coefficient. Sustained leading cancellation forces a new vanishing observation of the transverse capacitary flux on every natural decay layer.

Keep the whole-kernel notation of [global zero-mode capacity](binary-global-zero-capacity.md): $\mathcal J_R$ is restriction, $D_R=H_R^D$, $\mathsf T_R$ is the true trace map, and

$$
\mathsf A_R=(\mathcal J_R^*D_R^{-1}\mathcal J_R)^{-1},
\quad \mathsf K_R=\mathcal J_R^*\mathcal J_R,
\quad \mathsf W_R=\mathsf T_R^*\mathsf T_R.
\tag{1}
$$

In one fixed global zero-mode basis define

$$
\mathcal U_R=D_R^{-1}\mathcal J_R,
\quad \mathcal V_R=\mathcal U_R\mathsf A_R,
\quad n_R=\partial_\nu\mathcal U_R,
\quad N_R=\partial_\nu\mathcal V_R=n_R\mathsf A_R,
\quad \mathsf E_R=(1-P_{\mathsf T_R})n_R.
\tag{2}
$$

All normal traces are on the original ambient sphere. The new global identities are

$$
\boxed{
\mathsf A_R'=-\tfrac12N_R^*N_R,
\qquad
(\mathsf A_R^{-1})'
=2\mathsf K_R\mathsf W_R^{-1}\mathsf K_R
+\tfrac12\mathsf E_R^*\mathsf E_R.
}
\tag{3}
$$

When the whole zero kernel is nonzero, the last term has a nonzero positive-semidefinite integral on every nonempty radius interval. All whole-kernel capacity statements are vacuous for an empty kernel. If the authorized uniqueness theorem is adopted, the correction has a strictly positive scalar integral. This fixed-interval strictness alone gives no strict asymptotic coefficient for the residue.

For a possible unique invisible mode $\Omega$ of norm one, write $A_R$ for the scalar capacity, keep the actual normalized datum $f_R$, and set

$$
\theta_R=\sqrt R\,
\frac{|\langle\operatorname{tr}\Omega,f_R\rangle|^2}{A_R},
\qquad
\nu_R=\frac{\|(1-|f_R\rangle\langle f_R|)N_R\|^2}{2A_R}.
\tag{4}
$$

Then $\theta_R$ is bounded, $\nu_R\ge0$, and

$$
\boxed{
\theta_R'
=2k\sqrt R\,\theta_R(k\theta_R-1)
+\nu_R\theta_R+O(R^{-1/4}),
\qquad k=2\cdot2^{1/4}.
}
\tag{5}
$$

The error is paid through the actual tail and capacity estimates. The full source, its open feedback and the raw/intrinsic lift remain. No positive lower coefficient for $\nu_R$ is proved. The resulting strict criterion and necessary cancellation condition are stated below. This batch-93 derivation awaits independent review; the original spectrum question remains unresolved.

## Fixed-domain shape derivative

Radial dilation sends the physical Dirichlet ball to a fixed unit-ball domain. Its differential operator has coefficients $R^{-2}$, $R^4$ and $R$ multiplying the original kinetic, quartic and Yukawa terms. The restricted global zero basis is smooth in this parameter. Since the Dirichlet operator is strictly positive at each finite $R$, the columns in (2) depend smoothly on radius locally. No radius-uniform resolvent bound or moving eigenframe is used.

In ambient Eulerian differentiation the inhomogeneous equation is $H_2\mathcal U_R=\Omega_{\mathrm{basis}}$, with a fixed right side. Consequently

$$
H_2\dot{\mathcal U}_R=0,
\qquad \operatorname{tr}\dot{\mathcal U}_R=-n_R,
\qquad
(\mathcal J_R^*D_R^{-1}\mathcal J_R)'
=\tfrac12n_R^*n_R.
\tag{6}
$$

The last identity follows from Green's formula with kinetic coefficient $-1/2$. Equivalently one may differentiate the constrained minimum: the derivative of $\mathcal J_R^*\mathcal V_R=I$ has no moving-boundary term because $\mathcal V_R$ has zero trace. The interior variation therefore vanishes, leaving $-N_R^*N_R/2$ for the energy derivative. This proves the first identity in (3).

Green's identity with the actual global zero basis also gives

$$
\mathsf T_R^*n_R=-2\mathsf K_R,
\qquad \mathsf K_R'=\mathsf W_R,
\qquad
n_R=-2\mathsf T_R\mathsf W_R^{-1}\mathsf K_R+\mathsf E_R.
\tag{7}
$$

The two terms in the last decomposition have orthogonal boundary ranges. Substitution into (6) proves the second identity in (3), with its displayed order of matrix factors. In particular

$$
\boxed{
\mathsf A_R^{-1}
=\mathsf A_{R_0}^{-1}
+2\int_{R_0}^R\mathsf K_s\mathsf W_s^{-1}\mathsf K_s\,ds
+\tfrac12\int_{R_0}^R\mathsf E_s^*\mathsf E_s\,ds.
}
\tag{8}
$$

This is an equality for the true minimizing extension. The radial resistance is accompanied by a positive correction; it has not been promoted from an upper capacity trial to a lower capacity bound.

## Creation of orthogonal capacitary flux

Use the complete tangential boundary operator $\overline B_R$ from [the Cauchy observation](binary-zero-tail-cauchy-observation.md), and put $\kappa=26/R$. The common-charge equation and surface measure give

$$
\mathsf W_R'=\kappa\mathsf W_R
+2\mathsf T_R^*\overline B_R\mathsf T_R.
\tag{9}
$$

For derivatives at fixed angular coordinate, the inhomogeneous equation at the zero boundary of $\mathcal U_R$ gives $\partial_r^2\mathcal U_R=-\kappa n_R-2\mathsf T_R$. Its shape derivative is the harmonic continuation of $-n_R$. Thus the actual interior Dirichlet-to-Neumann map satisfies

$$
n_R'=-\mathcal N_{\mathrm{int},R}(0)n_R-\kappa n_R-2\mathsf T_R.
\tag{10}
$$

At a radius $R_*$ where $\mathsf E_{R_*}=0$, differentiate the orthogonal projection onto the true trace range and use $\mathcal N_{\mathrm{int},R}(0)\mathsf T_R=\overline B_R\mathsf T_R$. The result is

$$
\boxed{
\mathsf E_{R_*}'
=4(1-P_{\mathsf T_{R_*}})\overline B_{R_*}\mathsf T_{R_*}
\mathsf W_{R_*}^{-1}\mathsf K_{R_*}
=:\mathsf D_*.
}
\tag{11}
$$

The same identity holds after unitary transport to the fixed unit sphere; the added scalar curvature terms vanish under $1-P_{\mathsf T_R}$. If $\mathsf D_*\ne0$, the new resistance correction has the local expansion

$$
\tfrac12\int_{R_*}^{R_*+\ell}\mathsf E_s^*\mathsf E_s\,ds
=\frac{\ell^3}{6}\mathsf D_*^*\mathsf D_*+o(\ell^3).
\tag{12}
$$

This is a local production law for actual orthogonal flux, not a formal evanescent coefficient calculation.

The correction cannot vanish identically on any radius interval. Suppose it did. Equations (11) and the invertibility of $\mathsf W_R$ and $\mathsf K_R$ would force $(1-P_{\mathsf T_R})\overline B_R\mathsf T_R=0$ throughout that interval. The common-charge radial equation would then make the finite-dimensional angular trace range independent of radius. Write the actual global zero basis as $\Xi(\omega)Y(r)$ there, with $Y(r)$ invertible.

Project the original BFSS equation onto the orthogonal complement of this fixed angular space and multiply by $r^2$. The radial derivatives drop out of that projection, leaving

$$
P^\perp\left[-\tfrac12\Delta_S\Xi
+r^6V_B(\omega)\Xi+r^3Y_{\mathrm{Yuk}}(\omega)\Xi\right]=0.
\tag{13}
$$

Three distinct radii separate these three coefficients. In particular the finite angular space would be invariant under multiplication by the scalar quartic $V_B(\omega)$. The actual BFSS quartic on the sphere is a nonconstant polynomial: it vanishes on commuting configurations and is positive on noncommuting configurations. Its level sets have measure zero. A nonzero finite-dimensional invariant subspace of this self-adjoint multiplication operator would contain an eigenvector supported on one such level set, which is impossible in $L^2$.

This contradiction proves the stated nonzero positive-semidefinite integral on every interval. It does not prove positive definiteness in every kernel direction when the kernel has dimension greater than one, or any lower coefficient as $R\to\infty$.

## Paid flow of the actual observed trace

For the remainder specialize only to the authorized one-dimensional invisible alternative. No nonvanishing of the algebraic amplitude is inferred. Transport the native-sphere trace and normalized datum unitarily to a fixed angular Hilbert space, and write $t_R$ for the transported trace of $\Omega$. Its exact radial equation is

$$
t_R'=\mathcal C_Rt_R,
\qquad
\mathcal C_R=\overline B_R+\frac{\kappa}{2}I,
\qquad \mathcal C_R^*=\mathcal C_R,
\tag{14}
$$

where the unitary conjugation of $\overline B_R$ is understood.

The actual normalized evanescent family comes from the completed physical section. Its radial normalization has logarithmic derivative $\ell_R=-k\sqrt R+15/(4R)+O(R^{-5/2})$, and its derivative $f_R'$ has scaled Gaussian graph size $O(R^{-1})$. Its common-charge residual is flat in every required fixed graph norm. Thus $\mathcal C_Rf_R=\ell_Rf_R+f_R'$ up to that flat graph error. The same assertions hold for the constructed smooth flat analytic repair.

Set $b_R=\langle t_R,f_R\rangle$. Self-adjointness in (14) gives $b_R'=\ell_Rb_R+2\langle t_R,f_R'\rangle$ up to the flat observation. The finite-profile observation proved in [critical tail observation](binary-critical-tail-observation.md) bounds a graph-$R^{-1}$ datum by $CR^{-1/2}\mathsf G_R[\Omega]^{1/2}$. Since $A_R\ge c\mathsf G_R[\Omega]$, this proves the actual relative differential estimate

$$
\boxed{
b_R'=\ell_Rb_R+e_R,
\qquad |e_R|\le CR^{-1/2}\sqrt{A_R}.
}
\tag{15}
$$

No absolute error is divided by an unknown exponentially small tail in this step.

## Paid flux observation and Riccati identity

Keep the complete inward source $g_R=H_2E_R$, and let $a_R=\langle\Omega,g_R\rangle$. The capacity minimizer obeys $P_0(\Omega-\widetilde{\mathcal V_R})=0$ and has reduced energy $A_R$. Reduced Hardy and $\|\rho g_R\|=O(R^{-1/2})$ therefore give

$$
|\langle\mathcal V_R,g_R\rangle-a_R|
\le CR^{-1/2}\sqrt{A_R}.
\tag{16}
$$

Its exact Green identity retains the lift term:

$$
\langle\mathcal V_R,g_R\rangle
=A_R\langle\mathcal J_R\Omega,E_R\rangle
+\tfrac12\langle N_R,f_R\rangle.
\tag{17}
$$

The first term divided by $\sqrt{A_R}$ is negligible at the following scale by the established capacity upper bound and $\|E_R\|=O(R^{-1/4})$. The complete Cauchy-error transfer gives $|a_R+k\sqrt R\,b_R|\le CR^{-1/2}\sqrt{A_R}$. Combining these actual estimates yields

$$
\boxed{
\frac{\langle N_R,f_R\rangle}{2\sqrt{A_R}}
=-k\sqrt R\,\frac{b_R}{\sqrt{A_R}}+O(R^{-1/2}).
}
\tag{18}
$$

Put $u_R=b_R/\sqrt{A_R}$. The critical estimate gives $u_R=O(R^{-1/4})$. Splitting the normal flux along the exact unit datum $f_R$, the shape law in (3) now gives

$$
\boxed{
\frac{A_R'}{A_R}
=-2k^2\sqrt R\,\theta_R-\nu_R+O(R^{-1/4}).
}
\tag{19}
$$

Differentiate $\theta_R=\sqrt R|u_R|^2$ using (15) and (19). The scalar radial term is $8\theta_R/R+O(R^{-5/2})\theta_R$; the observed derivative error is $O(R^{-1/4})$. Boundedness of $\theta_R$ absorbs the former and proves (5). In particular the true pole-energy factor has not been replaced by a chosen exponential rate.

## Consequence on a natural radius layer

For any fixed $L>0$, integrate (5) over $[R,R+L/\sqrt R]$:

$$
\boxed{
\int_R^{R+L/\sqrt R}\nu_s\theta_s\,ds
=\theta_{R+L/\sqrt R}-\theta_R
+2k\int_R^{R+L/\sqrt R}\sqrt s\,\theta_s(1-k\theta_s)\,ds
+O_L(R^{-3/4}).
}
\tag{20}
$$

The preceding capacity-source theorem states $\mathcal S_R^{\mathrm{inv}}/\sqrt R=k^2\theta_R+O(R^{-3/4})$. Hence sustained leading cancellation at every sufficiently large radius would force $\theta_R\to1/k$. Equation (20) then proves the new necessary condition

$$
\boxed{
\int_R^{R+L/\sqrt R}\nu_s\,ds\longrightarrow0
\qquad\text{for each fixed }L>0.
}
\tag{21}
$$

This concerns the actual global capacitary normal flux orthogonal to the full evanescent datum. It is not a statement about unnormalized small eigenvalues or a sparse sequence of matching radii.

Conversely, if a future estimate proved the genuine eventual margin $\nu_R\ge2k\delta\sqrt R$ for one fixed $0<\delta<1$, then (5) and boundedness would imply

$$
\boxed{
\limsup_{R\to\infty}\theta_R\le\frac{1-\delta}{k},
\qquad
\limsup_{R\to\infty}\frac{\mathcal S_R^{\mathrm{inv}}}{\sqrt R}
\le k(1-\delta).
}
\tag{22}
$$

Indeed, above $(1-\delta)/k+\epsilon$ the differential lower bound is strictly positive and grows like $\sqrt R$; a solution crossing that barrier at sufficiently large radius could never return and would become unbounded. No such flux margin is proved here.

## Distinct transverse directions and remaining gap

The resistance correction $\mathsf E_R$ is orthogonal to the true zero-trace range. The nonnegative $\nu_R$ in (4) is instead orthogonal to the actual datum $f_R$. These projections cannot be identified. In the scalar case let $\eta_R=\langle t_R/\|t_R\|,f_R\rangle$ and $h_R=-A_R'/A_R$. Their exact triangle comparison is

$$
\sqrt{\frac{\|(1-P_{t_R})N_R\|^2}{2A_R}}
\le\sqrt{\nu_R}
+\sqrt{h_R-\nu_R}\sqrt{1-|\eta_R|^2}.
\tag{23}
$$

Thus strict creation of resistance on every finite interval does not by itself supply the asymptotic margin required in (22). One still needs quantitative information about its normalization and its direction relative to the original datum. The all-orders local evanescent mechanism remains compatible with a vanishing normalized transverse flux on the natural scale.

The new progress is the exact global resistance evolution, its unavoidable BFSS creation mechanism, and the paid differential criterion (20)–(22) for the actual critical residue. The strict coefficient remains unresolved. The raw/intrinsic bridge and its lift correction are retained; none of the errors here reaches the smaller $R^{-5/2}$ matching precision. No amplitude-injectivity theorem or answer to the original finite-mass existence question is claimed.

## Provenance

The own-unit entry was reread in full for batch 93. A focused helper derived the fixed-domain capacity shape law, flux-creation identity and strict BFSS interval obstruction. The route lead derived the actual normalized trace flow, paid the complete source and lift errors, and obtained the Riccati identity and natural-layer criterion. The whole zero kernel is retained until the explicitly authorized scalar specialization. Only the affected interface was explored; no broad audit of unchanged proofs was performed. Only this unit and temporary resources were used; no other unit, forum or AGENTS2.md was consulted. The Markdown style skill is applied. Only this new note is written by this route; shared metadata and publication remain with the root.
