# Exact physical boundary matching

The subsequent [evanescent boundary-pole result](binary-evanescent-boundary-pole.md) retains an explicit nonzero inward open-channel component and shows that only the Dirichlet pole cluster converging to the whole zero kernel can cancel the leading $\sqrt R$ interior cost. Cauchy uniqueness makes both exact common-charge defects strictly positive for the literal normal-gated datum; pole cancellation and an ungated invisible branch remain unresolved.

## Result

The common sixteen-charge zero equation has an exact boundary reduction at every sufficiently large fixed physical radius. The exterior construction below uses the complete physical Hamiltonian and its actual zero-Dirichlet energy space. It retains the free open channel, every normal excitation and their coupling. Its solvability condition is a positive projection defect, rather than another coefficient condition for the formal evanescent branch.

Fix a rank $n\ge2$. Let $\mathcal Z_n=\ker H_n$ be the entire physical zero kernel. On the full ambient sphere $\Sigma_R=\{|X|=R\}$, there are nonnegative interior and exterior charge boundary forms $\mathcal B_{\mathrm{int},R}$ and $\mathcal B_{\mathrm{ext},R}$ with the following properties:

$$
\boxed{
\begin{aligned}
\ker\mathcal B_{\mathrm{ext},R}
&=\{\text{traces of exterior common-charge }L^2\text{ zero solutions}\},\\
\ker\mathcal M_R
&=\operatorname{tr}_{\Sigma_R}\mathcal Z_n,
\qquad
\mathcal M_R:=\mathcal B_{\mathrm{int},R}+\mathcal B_{\mathrm{ext},R},\\
\mathcal M_R[f]
&\ge c_nR^{-5/2}
\operatorname{dist}_{L^2(\Sigma_R)}\!
\left(f,\operatorname{tr}_{\Sigma_R}\mathcal Z_n\right)^2 .
\end{aligned}}
\tag{1}
$$

The form domain of $\mathcal M_R$ is the physical $H^{1/2}$ boundary space. It defines a nonnegative self-adjoint operator with compact resolvent. The constant $c_n>0$ and the starting radius are fixed-rank quantities; no rank-uniform lower bound is asserted. Boundary trace identifies its kernel with the full global zero kernel, without a uniqueness assumption.

At rank two, the [flat-residual evanescent section](binary-evanescent-formal-completion.md) supplies nonzero boundary data $f_R$ satisfying

$$
\boxed{
\frac{\mathcal B_{\mathrm{ext},R}[f_R]}
{\|f_R\|_{L^2(\Sigma_R)}^2}
\le C_MR^{-M}
\qquad\text{for every fixed }M<\infty.
}
\tag{2}
$$

The construction does not make the left side zero. The exact projection defect deciding that question is given in (10). Even when it vanishes, the independent interior form must vanish for global matching. Thus the new result gives an actual exterior solvability condition and a quantitative global boundary observation. It does not yet decide amplitude injectivity or the original finite-mass point-spectrum question.

## Physical domain and exterior input

Work in the original coordinate space $\mathbb R^{D_n}$, $D_n=9(n^2-1)$, with its finite fermion module and the gauge-physical subspace. Put $r=|X|$ and $\rho=\langle r\rangle$. On physical compact cores, each real normalized charge satisfies

$$
Q_\alpha^2=H_n,\qquad
[Q_\alpha,\varphi]=-i\,a_\alpha(d\varphi),
\qquad
a_\alpha(\xi)^2=\frac{|\xi|^2}{2}I.
\tag{3}
$$

Use the complete charge column and its form

$$
\mathscr D u=\frac14(Q_1u,\ldots,Q_{16}u),
\qquad
q[u]=\|\mathscr D u\|^2
=\frac1{16}\sum_{\alpha=1}^{16}\|Q_\alpha u\|^2 .
\tag{4}
$$

On the global physical form domain this equals the form of $H_n$. On a region with nonzero boundary trace, (4) is the definition; replacing it by a Schrödinger integral without its boundary term would change the problem.

The accepted [improved exterior estimate](binary-improved-threshold-inverse.md), equations (4) and (8), implies that for every fixed

$$
\frac12<\gamma<\frac{25}{8}
$$

there is a sufficiently large $R_*=R_{n,\gamma}$ such that

$$
q[v]\ge\gamma\|r^{-1}v\|^2,
\qquad
v\in C_c^\infty(\{r>R_*\})_{\mathrm{phys}}.
\tag{5}
$$

Indeed choose $c<7/(2\sqrt2)$ with $(c-1/\sqrt2)^2>\gamma$, and apply the weighted charge estimate to $r^{-1}v$. Only $\gamma>1/2$ is needed for the exterior $L^2$ argument. The same source proves the full-kernel reduced bound and finite-dimensionality

$$
\|\rho^{-1}(1-P_0)v\|^2\le C_n q[v],
\qquad
P_0=\mathbf1_{\{0\}}(H_n),
\qquad
\dim\mathcal Z_n<\infty.
\tag{6}
$$

These inputs use every physical fermion and angular component. The sphere is not a boundary of an artificially truncated normal tube.

## Exterior Poisson construction

Fix $R>R_*$. Write $\Omega_R^{\mathrm{ext}}=\{r>R\}$. Complete the physical zero-trace compact core in the norm $q^{1/2}$:

$$
\mathcal E_{\mathrm{ext},R}
=\overline{C_c^\infty(\Omega_R^{\mathrm{ext}})_{\mathrm{phys}}}^{\,q^{1/2}},
\qquad
\mathscr D_{\mathrm{ext},R}:
\mathcal E_{\mathrm{ext},R}\longrightarrow
L^2(\Omega_R^{\mathrm{ext}};\mathcal F_n^{\oplus16}).
\tag{7}
$$

The Hardy estimate embeds this space continuously in $L^2(r^{-2}dX)$. Local ellipticity gives $H^1$ on compact collars, including zero boundary trace. Consequently elements of the completion are actual distributions and $\mathscr D_{\mathrm{ext},R}$ is an isometry with closed range. Let $\Pi_{\mathrm{ext},R}$ be the orthogonal projection onto that range.

Let $f\in H^{1/2}(\Sigma_R;\mathcal F_n)_{\mathrm{phys}}$. Choose a bounded physical extension $E_Rf$ supported in a fixed compact exterior collar. A usual collar extension followed by compact gauge averaging supplies one. Define

$$
\boxed{
\mathcal P_{\mathrm{ext},R}f
=E_Rf-\mathscr D_{\mathrm{ext},R}^{-1}
\Pi_{\mathrm{ext},R}\mathscr D E_Rf .
}
\tag{8}
$$

The inverse in (8) acts on the closed range only. Changing the extension adds a zero-trace energy vector, so the formula is extension-independent. It is the unique minimizer of the complete charge form in $E_Rf+\mathcal E_{\mathrm{ext},R}$, and

$$
\begin{aligned}
\operatorname{tr}_{\Sigma_R}\mathcal P_{\mathrm{ext},R}f&=f,\\
q(\mathcal P_{\mathrm{ext},R}f,v)&=0
\quad(v\in\mathcal E_{\mathrm{ext},R}),\\
H_n\mathcal P_{\mathrm{ext},R}f&=0
\quad\text{weakly in }\Omega_R^{\mathrm{ext}} .
\end{aligned}
\tag{9}
$$

The second line retains the covariance between all sixteen rows. Harmonicity in the third line alone does not imply their individual vanishing. The exact common-charge obstruction is

$$
\boxed{
\begin{aligned}
\mathcal B_{\mathrm{ext},R}[f]
&:=q[\mathcal P_{\mathrm{ext},R}f]
=\|(1-\Pi_{\mathrm{ext},R})\mathscr D E_Rf\|^2,\\
\mathcal B_{\mathrm{ext},R}[f]=0
&\Longleftrightarrow
Q_\alpha\mathcal P_{\mathrm{ext},R}f=0
\quad(\alpha=1,\ldots,16).
\end{aligned}}
\tag{10}
$$

Thus an arbitrary boundary datum has an exact harmonic continuation, while its common-charge continuation exists precisely when the displayed projection defect vanishes.

## Exterior square integrability

The energy construction initially gives only $r^{-1}u\in L^2$ for $u=\mathcal P_{\mathrm{ext},R}f$. The following bootstrap proves the stronger statement needed for an actual physical exterior state.

Take a fixed radial $\chi$ which vanishes near $\Sigma_R$ and equals one outside a larger compact collar. For $\epsilon>0$ put

$$
m_\epsilon(r)=\frac{r}{1+\epsilon r}.
\tag{11}
$$

First insert an outer cutoff $\eta_T$. Since $\chi m_\epsilon\eta_Tu$ has compact support and zero trace, the harmonic form identity and the exact scalar symbol give

$$
q[\chi m_\epsilon\eta_Tu]
=\frac12\|d(\chi m_\epsilon\eta_T)u\|^2.
\tag{12}
$$

This follows by testing (9) against $\chi^2m_\epsilon^2\eta_T^2u$ and polarizing the scalar product rule. At fixed $\epsilon$, the outer error is bounded by

$$
\|m_\epsilon(d\eta_T)u\|
\le\frac{C}{\epsilon}
\|\mathbf1_{\{T<r<2T\}}r^{-1}u\|
\longrightarrow0.
\tag{13}
$$

Also $\chi m_\epsilon u$ has finite energy: $m_\epsilon$ is bounded, $\mathscr D u\in L^2$, and its differentiated multiplier is controlled by $r^{-1}$. These facts justify passing to $T=\infty$ before asserting $u\in L^2$.

Combine (5) and (12). Outside the fixed collar, $|m_\epsilon'|^2=(1+\epsilon r)^{-4}\le r^{-2}m_\epsilon^2$. All terms containing $d\chi$ lie in that collar and are bounded uniformly in $\epsilon$. Hence

$$
\boxed{
\left(\gamma-\frac12\right)
\left\|\frac{\chi u}{1+\epsilon r}\right\|^2
\le C_R\|u\|_{\mathrm{collar}}^2 .
}
\tag{14}
$$

Fatou gives $u\in L^2$. The compact collar norm is bounded by the extension norm and (5), so at fixed $R$ the map $\mathcal P_{\mathrm{ext},R}$ is bounded from $H^{1/2}(\Sigma_R)_{\mathrm{phys}}$ into the exterior $L^2$ charge graph space.

The correction $E_Rf-u$ consequently belongs to the ordinary zero-Dirichlet form domain, not merely its homogeneous completion. For smooth $f$, choose smooth $E_Rf$ and put $g=H_nE_Rf$, which is compactly supported and square integrable. With $H_{\mathrm{ext},R}^{D}$ denoting the full physical Dirichlet operator, (8) can then be written

$$
\boxed{
\mathcal P_{\mathrm{ext},R}f
=E_Rf-(H_{\mathrm{ext},R}^{D})^{-1}g .
}
\tag{15}
$$

Here the unbounded spectral inverse exists on this particular $g$: the energy solution just constructed lies in $L^2$, solves the weak Dirichlet equation, and therefore belongs to the operator domain. No bounded unweighted inverse on all of $L^2$ is claimed. In the corresponding form sense, $\Pi_{\mathrm{ext},R} =\mathscr D_{\mathrm{ext},R}(H_{\mathrm{ext},R}^{D})^{-1} \mathscr D_{\mathrm{ext},R}^*$. This is one complete physical inverse; it is not the frozen oscillator inverse or an isolated normal Schur inverse.

Conversely, any exterior $L^2$ common-charge solution with trace $f$ has finite charge graph norm, and its difference from $E_Rf$ lies in $\mathcal E_{\mathrm{ext},R}$. Outer cutoffs are justified by $r^{-1}u\in L^2$. It therefore equals (8). This proves the first characterization in (1).

## Interior construction and global kernel

On $\Omega_R^{\mathrm{int}}=\{r<R\}$, the zero-Dirichlet physical form has compact resolvent and a strictly positive first eigenvalue. Compactness follows from the ordinary local $H^1$ estimate and bounded matrix potential on the ball. If the first eigenvalue were zero, a nonzero zero-trace vector killed by every charge could be extended by zero to a compactly supported global common-charge zero vector. The first-order product rule creates no boundary distribution because its trace vanishes. Local unique continuation for the polynomial elliptic Hamiltonian excludes such a vector. This is the same compact-support argument used in [the compact-charge note](binary-compact-charge-data.md).

Thus the analogous zero-trace charge range is closed and gives an interior Poisson map $\mathcal P_{\mathrm{int},R}$ and positive boundary form

$$
\mathcal B_{\mathrm{int},R}[f]
=q_{\Omega_R^{\mathrm{int}}}[\mathcal P_{\mathrm{int},R}f].
\tag{16}
$$

Both Poisson maps preserve the full physical symmetry. Any additional invariant parity or Spin(9) subspace can be retained throughout, but none is imposed in the construction.

Glue them with their common trace:

$$
u_f=
\begin{cases}
\mathcal P_{\mathrm{int},R}f,&r<R,\\
\mathcal P_{\mathrm{ext},R}f,&r>R.
\end{cases}
\qquad
q[u_f]=\mathcal B_{\mathrm{int},R}[f]
+\mathcal B_{\mathrm{ext},R}[f]
=:\mathcal M_R[f].
\tag{17}
$$

The matching $H^{1/2}$ trace gives ordinary local $H^1$ regularity across the sphere. The exterior bootstrap supplies global square integrability, and all charge derivatives are in $L^2$. Therefore $u_f$ belongs to the original global physical form domain.

Positivity now makes the exact equivalence immediate:

$$
\boxed{
\mathcal M_R[f]=0
\Longleftrightarrow
u_f\in\mathcal Z_n,
\qquad
\ker\mathcal M_R=\operatorname{tr}_{\Sigma_R}\mathcal Z_n .
}
\tag{18}
$$

Trace on $\mathcal Z_n$ is injective. Indeed, a zero vector with zero trace has zero-Dirichlet restrictions on both sides; the positive interior gap kills its interior restriction, and unique continuation kills the vector. Every global zero vector minimizes both restricted charge forms, giving the other inclusion in (18).

## Closed boundary operator

The compact extensions in (8) and its interior analogue immediately give

$$
0\le\mathcal M_R[f]\le C_R\|f\|_{H^{1/2}(\Sigma_R)}^2 .
\tag{19}
$$

For the converse form-norm estimate, let $w=(1-P_0)u_f$. Equation (6) and a compact collar charge estimate bound its local $H^1$ norm by $C_R\mathcal M_R[f]^{1/2}$. In detail, $\mathscr D w=\mathscr D u_f$, multiplication by a compact collar cutoff costs its local $L^2$ norm, and the Yukawa potential is bounded below there. The trace theorem yields

$$
\|\operatorname{tr}_{\Sigma_R}w\|_{H^{1/2}}
\le C_R\mathcal M_R[f]^{1/2}.
\tag{20}
$$

On the finite-dimensional kernel, injective trace has a bounded inverse onto its range. Since $\operatorname{tr}P_0u_f=f-\operatorname{tr}w$, its boundary $H^{1/2}$ norm is controlled by its boundary $L^2$ norm. Consequently

$$
\boxed{
\|f\|_{H^{1/2}}^2
\le C_R\left(\mathcal M_R[f]+\|f\|_{L^2}^2\right).
}
\tag{21}
$$

Equations (19) and (21) identify the form norm with the physical $H^{1/2}$ norm. The form is closed, and the compact embedding $H^{1/2}(\Sigma_R)\hookrightarrow L^2(\Sigma_R)$ gives compact resolvent for its associated operator. This conclusion is obtained on the ambient sphere before any quotient-coordinate singularity can enter.

## Dirichlet-to-Neumann identity

For smooth boundary data, write the original charge near a boundary as

$$
Q_\alpha=-i\,a_\alpha(\nu)\partial_\nu+Q_{\alpha,\tan},
\qquad
Q_{\alpha,\tan}:=Q_\alpha+i\,a_\alpha(\nu)\partial_\nu ,
\tag{22}
$$

where $\nu$ is the region's outward unit normal. The raw tangential operator includes the full quadratic potential and the actual tangential differential expression. It is not a projected fast operator.

Let $\mathcal N_D f=\partial_\nu\mathcal P_Df$ be the outward Dirichlet-to-Neumann map for either region. With inner products conjugate-linear in the first argument, the charge Green identity gives

$$
\boxed{
\mathcal B_D[f]
=\frac12\operatorname{Re}\langle f,\mathcal N_Df\rangle
+\operatorname{Re}\frac1{16}
\sum_{\alpha=1}^{16}
\langle f,i\,a_\alpha(\nu)Q_{\alpha,\tan}f\rangle .
}
\tag{23}
$$

For the exterior, no flux at infinity is silently discarded. Use orthogonality to write $q[u]=q(E_Rf,u)$; its first factor has compact support, so Green's identity involves only the finite boundary. Boundary regularity defines the normal trace, and density extends the resulting form identity.

At the common sphere, the two outward normals are opposite and the raw tangential operator is the same. Their second terms therefore cancel exactly. Polarization gives

$$
\boxed{
\mathcal M_R
=\frac12\left(\mathcal N_{\mathrm{int},R}
+\mathcal N_{\mathrm{ext},R}\right)
}
\tag{24}
$$

as closed boundary forms. Each summand in (17) remains individually nonnegative in its charge representation. The cancellation in (24) is why ordinary normal-derivative matching and simultaneous charge matching describe the same global kernel, while an exterior harmonic solution alone need not be a common-charge zero solution.

## Radius dependence of the positive matching gap

The preceding compactness gives a positive gap at each fixed radius after removing the true zero traces. The actual BFSS coefficients and (6) give a uniform polynomial lower bound as the radius grows.

Let $R$ be large, $A_R=\{R-1<r<R+1\}$, and let $A_R'$ be a slightly wider fixed-width annulus. For $w=(1-P_0)u_f$, (6) gives

$$
\|w\|_{A_R'}^2\le C_nR^2\mathcal M_R[f].
\tag{25}
$$

Choose $\zeta_R$ equal to one on $A_R$, supported in $A_R'$, with uniformly bounded derivative. The exact charge product rule bounds $q[\zeta_Rw]\le2q[w]+C\|w\|_{A_R'}^2$. The original Hamiltonian has $V_B\ge0$ and the finite-rank pointwise Yukawa bound $Y(X)\ge-C_nr$. Its compactly supported Schrödinger form consequently gives

$$
\|\nabla w\|_{A_R}^2
\le\|\nabla(\zeta_Rw)\|^2
\le C_nR^3\mathcal M_R[f].
\tag{26}
$$

The radial trace estimate on a fixed-width annulus is

$$
\|\operatorname{tr}_{\Sigma_R}w\|^2
\le C_n\left(\|w\|_{A_R}^2
+\|w\|_{A_R}\|\partial_rw\|_{A_R}\right)
\le C_nR^{5/2}\mathcal M_R[f].
\tag{27}
$$

Its constant is independent of large $R$: differentiating the radial density $r^{D_n-1}$ contributes only $(D_n-1)/r$, which is bounded at fixed rank. One may first use slightly nested annuli in (25)–(27); this changes no power.

Set $\mathcal K_R=\operatorname{tr}_{\Sigma_R}\mathcal Z_n$ and let $\mathsf P_{\mathcal K_R}$ be its boundary $L^2$ projection. Since $f-\operatorname{tr}P_0u_f=\operatorname{tr}w$, (27) proves

$$
\boxed{
\|(1-\mathsf P_{\mathcal K_R})f\|
\le C_nR^{5/4}\mathcal M_R[f]^{1/2}.
}
\tag{28}
$$

This is the last line of (1). It needs no radius-uniform inverse for trace on the global kernel. In particular the least positive eigenvalue of the boundary matching operator is at least $c_nR^{-5/2}$. If a family of normalized boundary data has total matching cost $o(R^{-5/2})$, its distance from the entire true zero-trace space tends to zero.

## Application to the evanescent section

Specialize now to $n=2$. Distinguish the canonical center radius $s=|C|$ from the ambient boundary radius $R=|X|$. The preceding [formal completion](binary-evanescent-formal-completion.md), equations (1), (21) and (22), supplies the actual smooth section with

$$
S(s)=\frac{2k}{3}s^{3/2},
\qquad k=\sqrt{2\lambda},\quad \lambda=2\sqrt2,
\qquad
\|\Phi_\infty(s,e)\|_{\mathrm{fast}}^2
=e^{-2S(s)}s^{-1/2}(1+o(1)).
\tag{29}
$$

For this application multiply it by a fixed smooth invariant normal cutoff $\vartheta(|z|)$, equal to one near $z=0$ and supported in $|z|\le1$. For large $s$ this support lies strictly inside the established physical tube. The cutoff transition is at scaled $|x|\asymp\sqrt s$. The already proved uniform oscillator-Schwartz seminorms therefore make its extra charge commutator smaller than every inverse power times $e^{-S(s)}$. Call the resulting section $\widetilde\Phi_\infty$. Its leading norm and every formal coefficient are unchanged.

This extra cutoff also controls the passage to the ambient sphere. In the canonical orthogonal coordinate, $r^2=s^2+|z|^2$; hence on its support $r-s=O(r^{-1})$ and $S(r)-S(s)=O(r^{-1/2})$. The coarea factor is bounded above and below and tends to one. The physical density unitary is the same as in the formal construction. Thus, for $f_R=\operatorname{tr}_{\Sigma_R}\widetilde\Phi_\infty$,

$$
\begin{aligned}
\|f_R\|^2&\asymp R^{15/2}e^{-2S(R)},\\
q_{\Omega_R^{\mathrm{ext}}}[\widetilde\Phi_\infty]
&\le C_MR^{-M}\|f_R\|^2
\qquad(M<\infty).
\end{aligned}
\tag{30}
$$

The first estimate uses the nine-dimensional center density and the $s^{-1/2}$ fast norm. For the second, integrate the flat residual over $s\ge R-O(R^{-1})$; the elementary endpoint estimate $\int_R^\infty s^p e^{-2S(s)}\,ds =O(R^{p-1/2}e^{-2S(R)})$ absorbs any fixed polynomial factor. No unproved Gaussian-weighted summability or exponential inverse estimate is used.

The minimization property of (8) proves (2). More explicitly, let $e_R=\mathscr D\widetilde\Phi_\infty|_{\Omega_R^{\mathrm{ext}}}$. Its zero-trace correction and the exact remaining defect are

$$
\boxed{
\begin{aligned}
\mathcal P_{\mathrm{ext},R}f_R
&=\widetilde\Phi_\infty
-\mathscr D_{\mathrm{ext},R}^{-1}\Pi_{\mathrm{ext},R}e_R,\\
\mathcal B_{\mathrm{ext},R}[f_R]
&=\|(1-\Pi_{\mathrm{ext},R})e_R\|^2.
\end{aligned}}
\tag{31}
$$

All terms are actual physical vectors in the domains proved above. The correction uses the entire coupled system. Its known unweighted control does not preserve the exponential asymptotic class; it can introduce a free open-channel tail. Consequently a flat defect is not a vanishing defect, and the corrected harmonic continuation is not asserted to retain zero algebraic amplitude.

Even if the second line of (31) were proved to vanish, global matching would require $\mathcal B_{\mathrm{int},R}[f_R]=0$. For approximate matching, the quantitative conclusion is exactly

$$
\frac{\operatorname{dist}(f_R,\mathcal K_R)^2}{\|f_R\|^2}
\le C_nR^{5/2}
\left(
\frac{\mathcal B_{\mathrm{int},R}[f_R]}{\|f_R\|^2}
+C_MR^{-M}
\right).
\tag{32}
$$

The interior quotient in this formula has not been bounded. The earlier positive normalized cost of a compact radial cutoff is consistent with this unpaid boundary term.

## Remaining exact question

Equations (8), (10), (18), (24) and (28) replace the formal branch's undetermined correction by a defined physical Poisson problem, an exact nonnegative common-charge obstruction and a polynomially controlled global matching operator. They can be used on any boundary datum, including one produced by a future exact stable-manifold construction. They retain all charge rows, the full open response and the original physical domains.

The unresolved step is concrete: determine the projection defect in (31), or control the interior and exterior matching forms together on an amplitude-invisible datum. The all-order formal calculation alone supplies neither quantity. No nonzero invisible zero state, exclusion of such a state, amplitude injectivity or finite-mass positive point-spectrum conclusion is claimed.

## Provenance

The own-unit entry was reread in full for batch 82 and after context continuation. A focused helper supplied the energy-domain exterior Poisson construction, harmonic $L^2$ bootstrap and charge Green identity. The route lead assembled the exact global matching operator, derived its radius-dependent positive gap, and applied it to the completed evanescent section with a fixed physical normal cutoff. The accepted exterior Hardy, reduced full-kernel bound and preceding formal coefficients were used unchanged. Only this unit and temporary resources were used; no forum, partner, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. This is new forward exploration pending independent review; no shared metadata, old note or commit is changed by this route.
