# Scalar connection in the actual partial integral

## Result and boundary

The retained partial integral has a strong five-halves contraction on a genuine compatible finite-cut column. This conclusion uses the actual physical synthesis before any Gaussian or phase comparison. Fix one original output cut $c$, refine that output by the accepted universal auxiliary map, and retain all finite physical first-cut labels $d$ as copies over this one output family. Its actual leading partial integral $\mathscr L^c$ satisfies

$$
\left\|\Omega_A^{5/2}\sum_d r_d(b_A)
\mathscr L^c_{d,\alpha}\widehat\chi\right\|_{\ell^2(A),{\rm rms}}
<\infty.
\tag{1}
$$

The corresponding coefficient column is $r_d(b_A)G_cw$ modulo a three-halves error. No input projection is replaced, no relative fast variable is set to zero, and the original scalar factors, gates and Gaussian phases stay inside the integral.

For the original selected row $d=c$, a second result gives one charge-independent refined-output corrector:

$$
\mathscr L^c_{c,\alpha}\widehat\chi
=[T_{A,\alpha},r_c(b_A)]G_cw
+(T_{A,\alpha}+B^c_\alpha-q\Gamma_\alpha^R)k^c
+h^c_\alpha,
\qquad
\Omega_A^{3/2}k^c,\ \Omega_A^{5/2}h^c\in L^2.
\tag{2}
$$

The complete correction $B^c$ is retained. Formula (2) is established on the actual refined output; it does not assert that its charge derivative can be transported back through an auxiliary adjoint without an additional argument.

The Gaussian phase and the relative fast Clifford component can also be reduced directly. A linear-curvature comparison replaces the normalized Gaussian part of the actual partial row by a coherent root product, with a global strong five-halves error. All scalar factors remain at their original arguments. A copied-space full-fast capture estimate then makes the relative fast Clifford contribution strong on the actual compatible input. The surviving component is the slow Clifford scalar connection in (2).

The remaining step is precise. The original equation selects $d=c$ in distinct output families $G_c$. Equation (1) contracts all $d$ inside one fixed family. The reconstruction relation below does not yet identify those different selected rows with one charge- and stopped-band-preserving contraction. Unweighting the first cut exposes the literal bare collar source, which has only weight one. Its cancellation after multiplication by $r_c$ is known on the actual kernel, but cannot be assigned as spatial support to a stopped spectral projection.

This is a fifty-first-batch forward derivation. The entry was reread in full. The full diagonal and global orbital five-halves theorems in [Refined transport](stopped-refined-transport.md) are accepted inputs and are not re-audited. No full positive stopped-band theorem or conclusion about the original point-spectrum question is asserted.

## Actual compatibility and notation

Work on an original physical prefix with its unchanged radial localization:

$$
T_\alpha w=qw\Gamma_\alpha+f_\alpha,
\qquad \|\Omega f\|_{\rm rms}<\infty.
\tag{3}
$$

Let $R=(r_d)_d$ be the finite real first-cut column from [First-cut source](stopped-first-cut-source.md). Its decorations have already been contracted by the accepted unit-column construction. The suffix labels remain inside each $P_d=H_d\Gamma_d$. Thus

$$
R^*R=1,\qquad
\mathsf P=\operatorname{diag}_d(P_d),\qquad
C_{r,\alpha}=L_{r,\alpha}R^*+RL_{r,\alpha}^*,
\qquad L_{r,\alpha}=[T_\alpha,R].
\tag{4}
$$

In particular,

$$
C_{r,\alpha}R=L_{r,\alpha},\qquad
\sum_d r_d[T_\alpha,r_d]=0,\qquad
\|\Omega C_r\|+\|\Omega L_r\|\le P_N.
\tag{5}
$$

Use the actual finite-cut coefficient $\widehat\chi$, including the accepted three-halves coefficient corrections. Its two compatibility statements are

$$
\mathsf P^*\widehat\chi=Rw-\widetilde d,
\qquad
\widehat\chi=\mathsf PRw+\widetilde e,
\qquad
\|\Omega^{3/2}\widetilde d\|
+\|\Omega'^{3/2}\widetilde e\|<\infty.
\tag{6}
$$

These are the actual copied reconstruction and coefficient-transport conclusions of [First-cut source](stopped-first-cut-source.md) and [Resonant transport](stopped-resonant-transport.md). They are not assumptions about an arbitrary vector in a terminal product space.

Fix $c$. Let $F_c$ be the single universal auxiliary output refinement from the fiftieth batch, and set

$$
G_c=F_cP_c,\qquad
S_{A,d}=r_d(b_A),\qquad
u^c=G_cw.
\tag{7}
$$

Here $A$ is an actual output label of this family and $b_A$ is its embedded ancestor. The original proof necks are understood; their discarded and bounded-radius contributions already have the required band source weights. The finite column $(S_{A,d})_d$ is a pointwise real isometry.

The original scalar transport argument applies to the whole finite column $r$. For

$$
D_{c,d}=G_cr_d-S_dG_c
\tag{8}
$$

it gives the fixed weighted bounds

$$
\boxed{
\|\Omega_A^{p+3/2}D_{c,d}\Omega^{-p}\|\le P_N,
\qquad p=0,1.
}
\tag{9}
$$

One may sum the finite cut copies, rather than estimate any decorated-tree count. At an extraction, the scalar difference is bounded by $P_N|t|/\Omega$ and its Gaussian row has first moment $P_N\Omega^{-1/2}$. The same estimate in the synthesis direction supplies the weighted endpoint versions. Telescoping through the unchanged suffix and the verified auxiliary maps proves (9). This uses only first weak derivatives of $r_d$; no eigenvalue Hessian or derivative of $\beta_{de}$ is taken.

## Contraction of the genuine partial integral

Keep a copied index $d$ over the one fixed output family $G_c$. Define its actual augmented source

$$
\mathscr K^c_{d,\alpha}\widehat\chi
=G_c\sum_e(C_{r,\alpha})_{de}P_e^*\widehat\chi_e.
\tag{10}
$$

This introduces finitely many physical first-cut copies. It does not copy the output by an input terminal-tree label. Let $\mathscr L^c_{d,\alpha}$ be the actual zero-argument partial integral of (10), obtained exactly as in [Refined transport, equation (33)](stopped-refined-transport.md#exact-integral-between-unequal-products). Its amplitude contains $C_{de,\alpha}$ at its original point, the exact relative half-density, all phases and gates, and the complete $\tau,s$ integration.

The universal output flag refines every original input flag on the joint kernel. The accepted global orbital proof therefore applies to (10). Fixing the extra finite indices $c,d,e$ costs only a polynomial factor. Equation (6), followed by (5), gives

$$
\begin{aligned}
\mathscr K^c_{d,\alpha}\widehat\chi
&=G_c[T_\alpha,r_d]w
-G_c(C_{r,\alpha}\widetilde d)_d,\\
\mathscr L^c_{d,\alpha}\widehat\chi
&=G_c[T_\alpha,r_d]w+h^c_{d,\alpha},
\qquad
\|\Omega_A^{5/2}h^c\|_{\ell^2(A,d),{\rm rms}}<\infty.
\end{aligned}
\tag{11}
$$

The copied defect in the first line has weight three-halves, and $C_r$ is critical, so this part is already strong. The second line retains the actual partial integration. Its derivation synthesizes the compatible input before simplifying any Gaussian.

Now contract in $d$. By the second identity in (5),

$$
\begin{aligned}
\sum_dS_dG_c[T_\alpha,r_d]w
&=\sum_d(S_dG_c-G_cr_d)[T_\alpha,r_d]w\\
&=-\sum_dD_{c,d}[T_\alpha,r_d]w.
\end{aligned}
\tag{12}
$$

The input to $D_{c,d}$ has weight one. Its weighted bound (9) with $p=1$ proves (1), simultaneously for all sixteen charges. Original phases cancel here as part of the physical synthesis identity. There is no assumption that phases in distinct original charts agree.

This contraction acts on an actual compatible column. Define

$$
Z^c_d=G_cP_d^*\widehat\chi_d.
\tag{13}
$$

Equations (6), (8) give

$$
\boxed{
Z^c_d=S_du^c+e^c_d,\qquad
e^c_d=D_{c,d}w-G_c\widetilde d_d,\qquad
\|\Omega_A^{3/2}e^c\|_{\ell^2(A,d)}<\infty.
}
\tag{14}
$$

The original selected coefficient obeys

$$
\begin{aligned}
F_c\widehat\chi_c-Z^c_c
&=F_c\widetilde e_c+G_c\widetilde d_c
\in L^2(\Omega_A^3),\\
F_c\widehat\chi_c
&=S_c\sum_dS_dZ^c_d+e^c_{\rm rec},
\qquad e^c_{\rm rec}\in L^2(\Omega_A^3).
\end{aligned}
\tag{15}
$$

Thus both the source contraction and its coefficient compatibility are quantitative statements about the original maps. Equation (15) involves multiplication by the actual scalar column, with no division by a possibly small $r_c$.

## One common refined-output corrector

Retain the complete correction $B^c$ belonging to the analysis $G_c$, including its original suffix and auxiliary insertions. Put

$$
\mathcal Q^c_\alpha=T_{A,\alpha}+B^c_\alpha-q\Gamma_\alpha^R,
\qquad
E^c_\alpha=(T_{A,\alpha}+B^c_\alpha)G_c-G_cT_\alpha.
\tag{16}
$$

The bare coefficient $G_cw$ has an ordinary canonical graph and a one-power source by the original collar argument and the forced auxiliary recurrence. For the selected row set

$$
S=S_c,\qquad u=G_cw,\qquad
k^c=(G_cr_c-SG_c)w.
\tag{17}
$$

This is the same $k^c$ for every $\alpha$, and $\Omega_A^{3/2}k^c\in L^2$ by (9). Both terms in (17) belong to the ordinary graph, since the scalar multiplier has the first-derivative budget.

The product rule, with all corrections retained, gives the exact identity

$$
\begin{aligned}
G_c[T_\alpha,r_c]w
&=[T_{A,\alpha},S]u+\mathcal Q^c_\alpha k^c+h_\alpha,\\
h_\alpha
&=-(G_cr_c-SG_c)f_\alpha
-E^c_\alpha(r_cw)
+SE^c_\alpha(w)
+[B^c_\alpha,S]u.
\end{aligned}
\tag{18}
$$

The first error is strong by (3), (9). The second is the actual weighted-row forced source: its scalar branch is exactly $r_cw$, on the original collar.

For the third term the literal bare collar source must be kept. The original collar equals one wherever the original $r_c(X)w(X)$ is nonzero on the gated kernel. Therefore

$$
r_c(X)[T_\alpha,\vartheta_c]w=0.
\tag{19}
$$

Transport $S$ backwards through the actual suffix using the two-sided scalar estimate. Its difference from the corresponding scalar at the first retained slice gains three-halves. At that first slice, multiplication of the collar row by $r_c(b_c)$ can be written as multiplication by $r_c(b_c)-r_c(X)$, by (19). This difference is at most $P_N|t|/\Omega$ on the original gated kernel. Its Gaussian first moment multiplies the critical collar derivative to give weight five-halves. The other bare intrinsic remainders follow from the forced local tube argument on the original collared localization. Thus

$$
\|\Omega_A^{5/2}SE^c(w)\|_{\rm rms}<\infty.
\tag{20}
$$

Equation (20) does not improve the weight of $E^c(w)$ itself.

The fourth term in (18) has a useful operator bound:

$$
\boxed{\|\Omega_A^{5/2}[B^c_\alpha,S]\|\le P_N.}
\tag{21}
$$

For a local insertion $U=PCP^*+W$, the diagonal multiplier $W$ commutes with the scalar. Let $s$ be the same scalar on the common physical input, so that $[C,s]=0$. Then the commutator with $S_{\rm out}$ is a sum of
$(S_{\rm out}P-Ps)CP^*$ and $PC(sP^*-P^*S_{\rm out})$.
Each endpoint scalar-transport defect gains three-halves, while $C$ has weight one. The same two-sided identity handles a conjugation by an original suffix. Summing its original insertion levels proves (21) with the existing weighted analysis/synthesis budget, not a terminal-label count.

Combining (11) for $d=c$ with (18)--(21) proves (2). In this precise sense the original partial integral has been reduced to the scalar retained derivative $[T_A,r_c(b_A)]G_cw$, modulo a single common coefficient coboundary and a strong source.

## Coherent comparison of the normalized Gaussian row

The next independent conclusion describes the partial integral itself more explicitly. It is not needed for (1) or (2).

On a refined block let $S$ denote the original input $D$ interblock fast roots, and let $R$ denote the additional relative roots with coordinate $\tau$. Keep the exact input $\Xi_{AD}(x,\tau)$ from the fiftieth-batch partial slice. In particular all of its relative fermions remain present.

At the common fine zero section, the linear change of gauge slice is a direct sum over fine cross-root spaces. It does not mix the $S$ and $R$ root sets. Its coefficients are formed from the oriented color differences $\Delta_i$, the inverse selected axial difference, and fixed spin or coordinate matrices. Under the actual linear change, the finite normalized boson and fermion covariance matrices belong to the ordered calculus established in [Refined transport](stopped-refined-transport.md#a-linear-curvature-diagonal-estimate).

The two scalar-root physical vacua agree when the retained matrices commute. The multiplicative defect of that calculus is bounded by $P_N\delta_A/\Omega^2$. Consequently, in dimensionless coordinates and the corresponding conditioned metrics,

$$
\|\Sigma_A-(\Sigma_{D,S}\oplus\Sigma_{A,R})\|
+\|C_A-(C_{D,S}\oplus C_{A,R})\|
\le P_N\frac{\delta_A}{\Omega^2}.
\tag{22}
$$

The comparison changes only the normalized output Gaussian into the coherent product of the original input $S$ Gaussian and a relative $R$ Gaussian. All original scalar amplitudes, including $\beta_{cd}$, are left at their original arguments.

For completeness, the finite vacuum continuity estimate can be used with an envelope suitable for the global sum. Write $\epsilon_A=\delta_A/\Omega^2$ and let $n\le8N^2$ be the relevant oscillator dimension. On
$P_N\epsilon_A\le c/n$, normalized Gaussian differentiation and finite pure-vacuum differentiation give the pointwise bound

$$
|\Phi_A-\Phi_{D,S}\Phi_{A,R}|
\le P_N\epsilon_A(1+\Omega|t|^2)\,\widetilde g_A.
\tag{23}
$$

Constant label phases are understood here and are specified below. The normalized positive envelope $\widetilde g_A$ depends only on $A$. Its precision is that of $g_A$ multiplied by $1-c/n$. Determinant normalization costs at most $\exp(Cn\,c/n)$, and its fixed Gaussian moments keep polynomial bounds. Thus one does not sum norms of $A,D$-dependent interpolating Gaussian operators. Small Taylor changes on the input side can likewise use a broadened envelope depending only on $D$.

Choose a proof-only scalar $\vartheta_A=\vartheta(\epsilon_A/c_N)$ supported in this small-curvature region and equal to one on a slightly smaller region. It is independent of $D$. No derivative of this cutoff is taken. On its complement, the original critical kernel is already a strong source. Indeed the exact relative slice and diagonal pinching give

$$
\delta_A(x)\le P_N\bigl(\delta_D(y(x,\tau))+|\tau|^2\bigr).
\tag{24}
$$

For the affine block decomposition, the retained commutator is the diagonal part of the full commutator minus the diagonal quadratic fast commutator. The exact relative color transformation preserves its norm; the already controlled quadratic coordinate correction changes only the stated polynomial bound. Multiplying by the critical factor and $\Omega_A^{5/2}$ therefore uses the actual weighted curvature norm $\|\Omega_D^{-1/2}\delta_D\xi_D\|$ and the Gaussian second moment. Both are available from the accepted full canonical graph.

The difference between the exact fast-coordinate change and its linear part is $O(P_N|t|^2/\Omega)$. Its effect on the normalized Gaussian, the relative half-density and the finite fermion implementation is bounded by $P_N|t|/\Omega$ times a fixed Gaussian polynomial. Gaussian moments give a three-halves row bound; multiplication by the original critical one-form gives five-halves. This comparison is made in the existing exact $(\tau,s)$ variables: it changes the Gaussian factors expressed in those variables, not the argument of $\Xi_{AD}$. No derivative of $\beta$ is required.

Use the original positive-kernel two-Cauchy--Schwarz proof with the $A$-only and $D$-only envelopes just described. The actual scalar columns and half-density remain in place. Equations (22)--(24), the large-curvature estimate and the weighted canonical form yield a coherent partial operator $\Lambda_{AD,\alpha}$ with

$$
\boxed{
\left\|\Omega_A^{5/2}\sum_D
\bigl(L^0_{AD,\alpha}-\vartheta_A\Lambda_{AD,\alpha}\bigr)\xi_D
\right\|_{\ell^2(A)}
\le P_N
\left[\sum_D
\bigl(\mathfrak q_{T_D}[\xi_D]+\|\xi_D\|^2\bigr)\right]^{1/2}.
}
\tag{25}
$$

On the large-curvature complement it is the original operator that is put in the remainder; no global estimate of a comparison Gaussian there is needed. Equation (25) retains arbitrary actual graph input in the relative variables. It neither inserts a projection on $\Xi_{AD}$ nor evaluates it at $\tau=0$.

## Original phase and the surviving Clifford term

The phase comparison in (23) can retain the original phase conventions. Contract the internal matrices of every fine leaf linearly to its nine-dimensional scalar center. Every selected axial interval stays ordered along this contraction: an interleaf axial difference is the convex combination of its original positive operator and its positive scalar-center difference. The gaps therefore remain macroscopic, and retained curvature scales by the square of the homotopy parameter.

In a common linear slice representation, the Berry derivative contributed by the change of Gaussian representation is again a finite covariance trace with one slow-direction insertion. The commutative-root symbol is zero. The same trace ordering used for the original diagonal phase gives a derivative bound $P_N\delta_A/\Omega^3$ and, after integrating a path of length $P_N\Omega$, a phase error $P_N\delta_A/\Omega^2$.

At scalar centers the boson Gaussian is positive, and the occupied fermion determinant line has zero Berry curvature. The gapped ordered-center overlap can be taken in its fixed connected component. Its remaining phase is constant. With a common phase-neutral root section, the constants are label factors

$$
\lambda_{AD}^{\,0}=\overline{c_A}\,c_D,\qquad |c_A|=|c_D|=1.
\tag{26}
$$

Even root vacua introduce no odd interchange sign. This is a description of the original section in a common representation, not a change of its phase, and no assertion $\lambda_{AD}^{\,0}=1$ is made.

After the $S$ Gaussian integration, the coherent partial row has the form

$$
\Lambda_{AD,\alpha}\xi_D
=\overline{c_A}c_D
\int d\tau\,\Phi_R^*
\left[
\int ds\,|\Phi_S|^2
a_{\rm sc}^{\rm original}\,
c_{b,R,\alpha}(\beta_{b,R}^{\rm original})
\right]\Xi_{AD}(x,\tau).
\tag{27}
$$

The notation $b,R$ includes the retained slow Clifford part and the relative fast Clifford part. The scalar factor in (27) retains every original profile, collar, gate and exact argument. Only the $S$ Clifford generators have vanished at this stage: their vacuum matrix element is odd. The relative $R$ fermions belong to $\Xi_{AD}$, so parity alone cannot remove the $R$ term for an arbitrary input.

## Copied full-fast capture

The relative fast term can be removed on the actual compatible input, using copied-space capture. This step requires more than the norm of a synthesized Gram defect.

Write an actual extraction step, including its exact coordinate identification, as

$$
G_j=J_j^*A_j,
\tag{28}
$$

where $J_j$ is the normalized common Gaussian isometry and $A_j$ contains the original scalar column, collar, fast gate and band cutoff. Let $\mathcal J_j$ be the nested Gaussian lift through the previous steps, $u_j$ the fully copied physical input with all previous scalar and gated factors retained, and $\eta_j$ the actual analyzed prefix. Then

$$
e_j=u_j-\mathcal J_j\eta_j,\qquad
\eta_j=\mathcal J_j^*u_j.
\tag{29}
$$

Lift the next scalar and coordinate operation to all earlier fast variables as $\widetilde A_j$. It acts only on the current retained variables before the next extraction, so
$\widetilde A_j\mathcal J_j=\mathcal J_j^{\rm copy}A_j$.
The next normalized lift is $\mathcal J_{j+1}=\mathcal J_j^{\rm copy}J_j$. Substitution gives the exact copied-tree identity

$$
\boxed{
e_{j+1}
=\widetilde A_je_j+
\mathcal J_j^{\rm copy}(I-J_jJ_j^*)A_j\eta_j.
}
\tag{30}
$$

For the initial bare cut use precisely the original localized tube
$\phi_c=\vartheta_c\sigma_cU_c\zeta_c\kappa_cw$,
where $\kappa_c$ is the physical proof multiplier from [Resonant transport, equations (29)--(32)](stopped-resonant-transport.md#bare-extraction-on-its-original-collar). The tube retains the original collar and gates; no ungated input or enlarged common-band region is substituted. The proof multiplier has the first-power derivative budget and is one on the relevant source kernel.

The accepted forced local complement estimate applies to $(I-J_jJ_j^*)A_j\eta_j$. The initial input is the just specified original collared tube. Every subsequent input has the original one-power canonical source by the bare-row theorem and the forced auxiliary recurrence. Every auxiliary active gap was verified in the fiftieth batch; a stop row has zero complement. Thus each new copied defect in (30) has weight three-halves.

The scalar copied operations are contractions. A normalized Gaussian lift preserves a fixed positive radius weight with a per-step bound $1+P_N/L^3$ on these macroscopic necks: the radius-square increment is a fast Gaussian second moment, of order $\Omega^{-1}$ relative to $\Omega^2$. The product through at most $N$ steps is bounded at the chosen polynomial floor. Applying (30) and summing the local defect budgets proves

$$
\boxed{
\|\Omega_A^{3/2}Q_Au_A^{\rm copy}\|_{\ell^2(A)}
\le P_N\mathcal E,\qquad
Q_A=I-\mathcal J_A\mathcal J_A^*.
}
\tag{31}
$$

Here $u_A^{\rm copy}$ is the actual copied localized input. In the shorthand $Q_A(\chi_A\kappa_cw)$, $\chi_A$ includes the original tube factors just retained in (28)--(30); it is not an ungated scalar root column. Formula (29) identifies the final defect with the copied complement in (31). This establishes (31) directly in the copied tree. It makes no inference from a bound on $(I-F_c^*F_c)w$ to a square-root or copied defect.

To apply (31) to (27), first restore the $S$ Clifford components whose coherent-vacuum matrix elements are zero. The relative Clifford term becomes the complete $A$-fast Clifford row, independent of how a particular input $D$ divided the fast variables into $S$ and $R$. Use (6) to synthesize the actual $D$ coefficients before applying capture. The original three-halves copied discard multiplied by the critical row is strong. All original scalar factors remain in their positions, and the remaining physical input is the copied localized input of (31).

On its normalized Gaussian component, total fast fermion parity gives pointwise

$$
\mathcal J_A^*c_{A,{\rm fast},\alpha}(\beta)
\mathcal J_A=0.
\tag{32}
$$

The scalar $\beta$ need not be frozen or even in the fast coordinates. Its fermion parity is what matters. Finite frame and nonlinear slice differences have already been included in (25). Only the complement in (31) remains, so

$$
\boxed{
\text{the relative fast Clifford part of (27), on the actual compatible input, is a strong five-halves source.}
}
\tag{33}
$$

The conclusion uses actual reconstruction and copied capture. It is not a parity assertion for arbitrary $\Xi_{AD}$, and it adds no new input projection. The surviving Clifford part is the retained slow scalar connection.

## A useful frozen-column bound

One narrow estimate records why a small coefficient cannot be transported through an adjoint Gaussian lift solely from its norm. In dimensionless fast coordinates $v=\sqrt B\,t$, write the actual common vacuum as $e^{i\phi}g_Z(v)\xi_C$ and the frozen charge as
$E_\alpha=\sqrt B\,\theta\cdot(A_\alpha p_v+B_\alpha v)$.
With the consistent covariance sign, put

$$
\Pi_C=(I+iC)/2,\qquad
M_\alpha=\Pi_C(iA_\alpha Z+B_\alpha).
\tag{34}
$$

The annihilator part kills the fermion vacuum. Hence $E_\alpha\chi$ is the Gaussian times the one-fermion creation coefficient $\sqrt B\,M_\alpha v$. This finite matrix belongs to the same ordered calculus; its scalar-root symbol is zero. Therefore

$$
\|M_\alpha\|\le P_N\delta_b/B^2,\qquad
\|E_\alpha\chi(b,t)\|_{\rm ferm}
\le P_N\frac{\delta_b}{B^{3/2}}
|\sqrt B\,t|\,g(b,t).
\tag{35}
$$

All fixed oscillator moments obey the same linear-curvature bound. The original phase does not affect this frozen action. The unweighted consequence is consistent with the accepted common-band ground-energy estimate; the pointwise Gaussian envelope is useful for an actual row kernel.

For the specific $k^c$ in (17), its scalar kernel difference is $O(P_N|t|/\Omega)$. Combining (35) with this additional actual factor and the curvature pinching estimate controls the frozen-column contribution to an attempted adjoint transport with five-halves weight. The abstract assertion $\Omega^{3/2}k^c\in L^2$ alone would not do so. Other adjoint first-order terms are not disposed of by (35); no full adjoint-synthesis transport theorem is claimed here.

## Precise remaining connection

After the accepted fiftieth-batch errors and the new comparisons, the selected row still has the exact normal form (2). The finite-copy contraction (1) shows that its leading partial integral has no component along the actual unit column when all cut copies are placed over one fixed fine output.

The original source, however, is the collection

$$
\bigl(\mathscr L^c_{c,\alpha}\widehat\chi\bigr)_c,
\tag{36}
$$

where the subscript $c$ selects one component in a different family $G_c$. Equation (15) reconstructs its coefficient from the contracted column up to the required small error, but does not identify the respective charge equations or their stopped spectral filters.

In particular the contracted coefficient $u^c=G_cw$ satisfies

$$
(T_{A,\alpha}+B^c_\alpha-q\Gamma_\alpha^R)u^c
=G_cf_\alpha+E^c_\alpha(w).
\tag{37}
$$

The latter term contains the original bare collar row
$\sigma_cJ_c^*[T_{\rm slice,\alpha},\vartheta_c]U_c\zeta_c\kappa_cw$,
transported through its actual suffix. Its established general bound is

$$
\|\omega_0\,\sigma_cJ_c^*
[T_{\rm slice,\alpha},\vartheta_c]
U_c\zeta_c\kappa_cw\|_{\rm rms}
\le P_N\|w\|.
\tag{38}
$$

Multiplication by the original $r_c$ kills this row on the actual kernel; its transported version $r_c(b_A)$ makes it strong by (19)--(20). A stopped filter is not a multiplication operator in those internal coordinates. Thus the support cancellation in (19) cannot simply be applied after filtering, and the unweighted term in (37) has not been placed in $F_{5/2}$ and $G_{3/2}$.

The remaining task is therefore to contract or glue the distinct selected rows (36), with a controlled charge equation and the original stopped-band ordering, or to control the exposed collar contribution by another actual source identity. Neither a new projection nor a frozen scalar model resolves that step. The phase comparison, the relative fast parity closure, and the contracted-column theorem above leave this boundary explicit.

## Source use

The arguments use this unit's accepted [refined transport](stopped-refined-transport.md), [common refinement](stopped-common-refinement.md), [first-cut source](stopped-first-cut-source.md), [resonant transport](stopped-resonant-transport.md), [cross-cut kernel](stopped-cross-cut-kernel.md), [common fast band](common-fast-band.md), [block fast line](block-fast-line.md), [block line connection](block-line-connection.md), and [block line row](block-line-row.md). The original question was also reread from its local input file. No external literature, webpage or forum was consulted, and no numerical or symbolic research calculation was run. Only this new note was written in this batch.

## Fifty-second-batch continuation

The [filtered-connection theorem](stopped-filtered-connection.md) gives the fixed-family scalar sandwich two radius powers and turns its smooth-filter connection defect into one common all-sixteen-charge correction. The original flat angular zero supplies a strong bare collar in the precise order $P\,r_c f(H_s)E_{\rm coll}$. The actual bounded auxiliary module also permits one-sided passage to a finest-leaf window containing zero. Different output families still need a common retained-product comparison; the original sharp-filter commutator and stopped/free marking remain explicit boundaries.
