# Distorted exterior matching

Date: 2026-10-12. Status: proved finite-channel exterior theorem under the global weighted interaction hypothesis below, with an exact matching criterion for the original Hamiltonian when its stated interface hypotheses hold. The [global exterior Feshbach reduction](global-exterior-feshbach.md) supplies the BFSS interaction and reconstruction inputs in its stated sector, and the [finite core radiation matrix](finite-core-radiation-matrix.md) supplies the full physical interface realization and finite reduction, including interior exceptional energies. These new deductions await independent review. The local annular estimate in [threshold local Schur comparison](threshold-local-schur-comparison.md) alone does not imply the global hypothesis. Radiation-map injectivity on the Hermitian matching kernel remains the unresolved spectral issue.

## Result

A Hermitian, possibly nonlocal and energy-dependent interaction of order $r^{-5/2}$ admits a genuine outgoing exterior inverse once the artificial inner radius is sufficiently large. The inverse includes all finitely many open, threshold, and retained closed channels simultaneously. It is a convergent Neumann inverse in weighted graph spaces, rather than a formal expansion or a prescription for a free residual.

The associated distorted exterior Dirichlet-to-Neumann form has the exact optical identity

$$
-\operatorname{Im}\langle b,\Lambda_{\rm ext}^+(E)b\rangle
=\frac12\sum_{a\in\mathcal O} k_a|\mathcal A_a(E)b|^2.
\tag{1}
$$

Here $b$ is the retained interface value and $\mathcal A(E)b$ is the actual outgoing amplitude of the distorted solution. Threshold channels contribute zero flux. A solution in the kernel of the complete outgoing matching operator therefore has no open-channel radiation; a weighted bootstrap then proves that it is square-integrable in every retained exterior channel.

Consequently, if the channel reduction, core matching, and complementary reconstruction are exact, the point-spectrum problem is equivalent to a nonzero outgoing matching kernel. Writing the matching operator as $M=A-iT^*T$, this kernel is

$$
\ker M=\ker A\cap\ker T.
\tag{2}
$$

The remaining exclusion estimate is injectivity of the distorted radiation map on the Hermitian matching kernel. Short-range decay does not establish this injectivity.

## Global hypothesis

Fix the energy $E$ and a finite set of angular and internal channels. After the unitary radial change $u(r)=r^4f(r)$ in nine center dimensions, the free energy operator on $r>R$ is the direct sum

$$
F_{0,a}=-\frac12\frac{d^2}{dr^2}
+\frac{\ell_a(\ell_a+7)+12}{2r^2}-\frac{k_a^2}{2},
\qquad k_a^2=2(E-e_a)\in\mathbb R.
\tag{3}
$$

The centrifugal coefficient equals $(\ell_a+4)(\ell_a+3)/2$. The set $\mathcal O$ consists of $e_a<E$, with positive wave number $k_a=\sqrt{2(E-e_a)}$; the set $\mathcal Z$ consists of $e_a=E$. The set $\mathcal C$ consists of the retained closed energies $e_a>E$, with $\kappa_a=\sqrt{2(e_a-E)}>0$. They remain in (3), where $-k_a^2/2=\kappa_a^2/2$, and are not eliminated again. Only the complement of the fixed retained window has been eliminated. Constants can depend on this finite channel set, the positive open wave numbers, and the positive retained closed gaps. Uniformity as a positive $k_a$ or $\kappa_a$ tends to zero is not asserted.

Let $X_q=H^1_q((R,\infty);\mathbb C^m)$, with norm equivalent, uniformly for $R\ge1$, to

$$
\|u\|_{X_q}^2=\|r^qu\|_2^2+\|r^qu'\|_2^2.
$$

Write $X_q^0$ for the closed subspace with zero trace at $R$. Every Dirichlet inverse below takes its values in this subspace. Let $Y_q$ be the corresponding weighted order-minus-one space: an interior distribution $g$ belongs to $Y_q$ if

$$
g=g_0+\partial_rg_1,\qquad r^qg_0,r^qg_1\in L^2,
$$

with the infimum norm over such representations. Its pairing uses $X_{-q}^0$. Conormal boundary forms use the underlying form on unrestricted $H^1$ functions, not a boundary delta hidden in this distribution notation.

Assume the exact reduced exterior energy form is

$$
F_E=F_0+V_E,
\tag{4}
$$

where $V_E$ is Hermitian at real $E$, extends boundedly as a form to unrestricted exterior $H^1$ data, and has the uniform global mapping property on the zero-trace space

$$
\boxed{\quad V_E:X_q^0\longrightarrow Y_{q+\beta},
\qquad \beta=\frac52,\quad
\|V_Eu\|_{Y_{q+\beta}}\le C_q\|u\|_{X_q}.\quad}
\tag{5}
$$

The constants in (5) are independent of sufficiently large $R$. This includes the first dyadic piece touching the Dirichlet interface; its estimate uses zero trace and is not an unrestricted boundary estimate. A bounded interval of $q$ containing $[-s,1/2]$ suffices for the inverse and square-integrability theorem, where $1<s<5/4$. More weights are required for higher multipole statements. Compact core or interface sources must lie in the corresponding $Y_q$ spaces. A source with faster-than-polynomial radial decay has this property.

For nonzero-trace inputs, only a bounded form extension with the same far-tail estimates is required. Its compact inner-collar interaction may have an arbitrary bounded constant depending on the chosen interface; no uniform $R^{-5/2}$ bound is imposed on that part. In particular, a fixed compact collar extension $e$ must have $F_Ee$ in every required finite-weight source space $Y_t$, with constants permitted to depend on $R$. This follows from the far-tail bounds and a bounded collar form. All contraction arguments use (5) solely on $X_q^0$; nonzero-trace solutions will first have their compact extension subtracted.

Equation (5) is a statement about the complete nonlocal operator, including interactions between different annuli. A separate diagonal form estimate on each annulus is insufficient. One way to obtain (5) is a uniformly summable off-annulus estimate for the complementary inverse, combined with the local Schur cancellation. This note does not replace that construction.

## Free inverse estimate

For a threshold channel put $\alpha=\ell+4$. The zero-energy Dirichlet Green kernel is exactly

$$
G_{0,\ell}(r,t)=\frac{2}{2\ell+7}
\left[r_<^{\alpha}r_>^{1-\alpha}
-R^{2\alpha-1}(rt)^{1-\alpha}\right].
\tag{6}
$$

The inner solution is $\phi_{\ell,R}(r)=r^\alpha-R^{2\alpha-1}r^{1-\alpha}$ and the outer solution is $r^{1-\alpha}$. Their Wronskian is $-(2\alpha-1)$; the derivative jump for $-\partial_r^2/2$ fixes the factor in (6). In particular $0\le G_{0,\ell}(r,t)\le C r_<^\alpha r_>^{1-\alpha}$.

For $s>1$, the square of the Hilbert-Schmidt norm of $r^{-s}G_{0,\ell}r^{-s}$ is bounded by

$$
C\int_R^\infty r^{2\alpha-2s}
\int_r^\infty t^{2-2\alpha-2s}\,dt\,dr
\le C_sR^{4-4s}.
\tag{7}
$$

One or two kernel derivatives have lower homogeneity. The mixed derivative also has the bounded diagonal multiplication term from the Green jump. Using the representation defining $Y_s$, integrating its derivative source against the kernel, and estimating these derivatives proves

$$
\|G_{0,\ell}\|_{Y_s\to X_{-s}}\le C_sR^{2-2s}.
\tag{8}
$$

For an open channel, use the Riccati-Hankel outgoing solution $h_a^+(r)$ normalized by $h_a^+(r)=e^{ik_ar}(1+O(r^{-1}))$ and the Dirichlet solution. Since the finitely many $\ell_a$ are fixed, take $R$ beyond all their turning radii. The outgoing solution, its derivative, the normalized Dirichlet solution, and its derivative are uniformly bounded there; their Green Wronskian is bounded away from zero. Thus the kernel and its first derivatives are bounded by constants depending on $k_a$ and $\ell_a$. The mixed derivative again contains only a bounded diagonal term in addition to a bounded kernel. Since

$$
\int_R^\infty r^{-2s}\,dr=\frac{R^{1-2s}}{2s-1},
$$

one obtains

$$
\|G_{0,a}^+\|_{Y_s\to X_{-s}}\le C_{a,s}R^{1-2s}
\qquad(s>1/2).
\tag{9}
$$

For a retained closed channel, the positive centrifugal potential and the Dirichlet condition give the massive Green domination

$$
0\le G_{0,a}^{\rm c}(r,t)
\le\frac1{\kappa_a}
\left(e^{-\kappa_a|r-t|}-e^{-\kappa_a(r+t-2R)}\right)
\le\frac1{\kappa_a}e^{-\kappa_a|r-t|}.
\tag{C1}
$$

The first inequality follows directly by comparing the Green equations: the difference between the free massive kernel and the kernel with the nonnegative centrifugal potential is the free inverse applied to that potential times the latter positive kernel. Positivity follows from the one-dimensional maximum principle, or from the positive decreasing and Dirichlet fundamental solutions. The modified Riccati-Bessel solutions give exponentially decreasing bounds for the first kernel derivatives; the mixed derivative adds the usual bounded diagonal term. With the finitely many $\ell_a$ and $\kappa_a$ fixed, these bounds are uniform for sufficiently large $R$.

Weighted Schur integration of these exponentially decreasing kernels, including the derivative-source representation, proves

$$
\|G_{0,a}^{\rm c}\|_{Y_s\to X_{-s}}
\le C_{a,s}R^{-2s},
\qquad
G_{0,a}^{\rm c}:Y_q\longrightarrow X_q.
\tag{C2}
$$

The second map is bounded uniformly for every prescribed finite interval of $q$, after increasing $R$: the ratio $(r/t)^q$ is bounded by $\exp(|q||r-t|/R)$ and can be absorbed into the kernel's exponential decrease. Thus a fixed closed gap loses no polynomial weight. In particular (C2) is stronger than the threshold estimate.

Combining (8), (9), and (C2), including all three kinds of channel, gives

$$
\boxed{\|G_0^+\|_{Y_s\to X_{-s}}\le C_sR^{2-2s},
\qquad1<s<5/4.}
\tag{10}
$$

The weight interval is nonempty precisely because the interaction decays faster than $r^{-2}$. The argument uses no assumption that the exterior is below every channel threshold.

## Distorted inverse

Equation (5) and the elementary inclusion $Y_{\beta-s}\subset Y_s$ give

$$
\|V_E\|_{X_{-s}^0\to Y_s}
\le C_sR^{2s-\beta}.
$$

Therefore

$$
\|G_0^+V_E\|_{X_{-s}^0\to X_{-s}^0}
\le C_sR^{2-\beta}=C_sR^{-1/2}.
\tag{11}
$$

For sufficiently large $R$, define the genuine outgoing inverse

$$
\boxed{G_E^+=(I+G_0^+V_E)^{-1}G_0^+
=G_0^+(I+V_EG_0^+)^{-1}.}
\tag{12}
$$

Both series converge in the displayed operator spaces, with the left inverse acting on $X_{-s}^0$, and $F_EG_E^+g=g$ distributionally with zero inner trace. The outgoing condition means that the open components are obtained by the outgoing free kernel, the threshold components use (6), and the closed components use the exponentially decreasing massive kernel (C1). It is stronger than membership in $X_{-s}$, which also contains incoming waves. Uniqueness in this outgoing class follows from the same contraction.

There is no exceptional energy of this exterior problem at the chosen $E$. On a compact energy set with fixed threshold pattern and open wave numbers bounded away from zero, the same conclusion holds with one sufficiently large radius. This is distinct from any possible exceptional energy of the core matching problem.

For interface value $b$, choose a compact collar extension $e_b$ with that trace and set

$$
P_E^+b=e_b-G_E^+F_Ee_b.
\tag{13}
$$

Here $F_Ee_b$ is the interior distribution defined by testing against zero-trace functions. The bounded collar extension and its far-tail estimates place this source in the required $Y_s$ space; its norm need not be uniformly small in $R$. Equation (12) then makes (13) an actual solution with trace $b$, independent of the extension, in the outgoing class. The smallness argument is applied only to the zero-trace correction $P_E^+b-e_b$. It includes all repeated nonlocal channel transitions. The full physical Poisson construction can equivalently use a physical collar extension and the inverse (P2) below.

## Distorted scattering test

The amplitude map can be constructed by exact adjoint tests. For an open channel $a$, let $\phi_a$ be its real free Dirichlet solution with $\phi_a(R)=0$ and $\phi_a'(R)=1$, placed in that channel and zero in the others. It is bounded, together with its derivative, so $\phi_a\in X_{-s}^0$. Thus (5) applies to this test without using the unrestricted form estimate. Let $G_E^-$ be (12) with the incoming free inverse. The same contraction constructs it, and Hermiticity gives the adjoint relation between $G_E^+$ and $G_E^-$. Define

$$
\boxed{\chi_a^-=(I+G_0^-V_E)^{-1}\phi_a
=\phi_a-G_E^-V_E\phi_a.}
\tag{S1}
$$

This is an actual zero-trace solution of $F_E\chi_a^-=0$. Its normalization fixes the outgoing component of the free standing wave; its added correction is incoming in the open channels, uses the zero-energy Green condition in the threshold channels, and uses the decreasing massive Green condition in the closed channels. It need not be square-integrable.

If $h_a^+$ is the outgoing solution used in (9), its Wronskian with $\phi_a$ is $-h_a^+(R)$. The outgoing amplitude of $G_E^+g$ is therefore exactly

$$
\boxed{a_a(g)=\frac{2}{h_a^+(R)}\langle\chi_a^-,g\rangle.}
\tag{S2}
$$

Indeed, the free amplitude is $2\langle\phi_a,h\rangle/h_a^+(R)$, with $h=(I+V_EG_0^+)^{-1}g$. Taking the adjoint of this bounded inverse gives (S1). The pairing is the weighted graph pairing; all source derivatives are retained. Thus (S2) is not a Taylor truncation of a scattering state.

For the Poisson solution (13), its compact extension contributes no outgoing wave, and

$$
\mathcal A_a(E)b
=-\frac{2}{h_a^+(R)}\langle\chi_a^-,F_Ee_b\rangle.
\tag{S3}
$$

Changing the collar extension by a zero-trace function does not change (S3), either by (13) or by the homogeneous adjoint equation for $\chi_a^-$. These finitely many explicitly constructed tests supply the radiation map used in the matching criterion below.

## Optical identity

Let $u=G_E^+g$ and put $h=g-V_Eu$. Then $u=G_0^+h$. The source $h$ has enough radial decay to define every open outgoing amplitude: for $g$ having the required source weights, including a compact collar source or the source $F_Ee_b$ above, (5) on $u\in X_{-s}^0$ gives $h\in Y_{\beta-s}$ with $\beta-s>1/2$. Integrating a derivative source against the bounded derivative of the free Dirichlet solution gives the same conclusion as an ordinary source.

Hermiticity of the globally defined form gives

$$
\operatorname{Im}\langle g,G_E^+g\rangle
=\operatorname{Im}\langle h,G_0^+h\rangle
=\frac12\sum_{a\in\mathcal O} k_a|a_a(g)|^2.
\tag{14}
$$

The first equality uses that $\langle u,V_Eu\rangle$ is real and absolutely defined by the $X_{-s}$--$Y_s$ pairing. The second is a direct identity for the free Green kernel; its threshold block (6) and its massive closed block (C1) are real. In the normalization $u_a(r)=a_a(g)e^{ik_ar}+o(1)$, the factor is $k_a/2$. For example, with no centrifugal term the open Dirichlet kernel is $2\sin(k(r_<-R))e^{ik(r_>-R)}/k$, whose imaginary part is the positive rank-one kernel $2\sin(k(r-R))\sin(k(t-R))/k$.

Define $\Lambda_{\rm ext}^+(E)$ by the exterior conormal form of (4), with the outward normal at the inner interface. For an ordinary second-order differential operator it is $-u'(R)/2$; if $V_E$ contains derivative or nonlocal form terms, use the complete form conormal, not this abbreviated expression. Applying the same Green identity to (13), or first cutting it off and then using (14), proves (1). The sign is negative because the inner outward normal of the exterior points toward decreasing $r$.

This is an identity for distorted outgoing solutions. It does not merely say that the Fourier restriction of a free residual vanishes.

## Zero radiation gives square integrability

The outgoing solution constructed above initially lies only in $X_{-s}$. Vanishing radiation must still be converted into $L^2$ before it can represent an eigenstate. This step follows from (5), rather than being an extra Rellich assertion.

For the threshold kernel (6), weighted Hardy integration of its two terms gives

$$
G_{0,\ell}:Y_{q+2}\longrightarrow X_q,
\qquad -\alpha-\frac12<q<\alpha-\frac32.
\tag{15}
$$

To see the endpoints, split the integral at $t=r$. The two terms have the form

$$
r^{1-\alpha}\int_R^r t^\alpha h(t)\,dt,
\qquad r^\alpha\int_r^\infty t^{1-\alpha}h(t)\,dt.
$$

After multiplying by $r^q$, the two weighted Hardy inequalities have respectively the upper condition $q<\alpha-3/2$ and lower condition $q>-\alpha-1/2$. The extra term imposing the Dirichlet trace has the same bounds. Kernel derivatives prove the graph-space version. Since $\alpha\ge4$, all weights needed to reach $q=0$ lie strictly inside this interval.

For an open component with zero outgoing amplitude, the free Green representation becomes a terminal integral. Its kernel is a bounded linear combination of $h_a^\pm(r)h_a^\mp(t)$ over $t\ge r$. The weighted Hardy inequality therefore gives

$$
\|u_a\|_{X_{t-1}}\le C_t\|h_a\|_{Y_t},
\qquad t>\frac12.
\tag{16}
$$

For a derivative source, integration by parts produces a bounded differentiated kernel and a local source term in $u_a'$, which obey the same estimate. The fixed centrifugal term is already included in these exact Bessel kernels.

Suppose $F_Eu=g$ and the inhomogeneous core source has all weights used below. For nonzero trace, fix a compact collar extension $e$ and set $w=u-e\in X_q^0$; for zero trace, set $e=0$. Its equation is

$$
F_0w=(g-F_Ee)-V_Ew.
\tag{B1}
$$

The extension source $F_Ee$ has the needed weights by the unrestricted far-tail and bounded collar hypothesis, even if its collar norm is not uniformly small. Equation (5) applies to $w$ and places the effective free source in $Y_{q+5/2}$. Equation (15) improves every threshold component of $w$ to $X_{q+1/2}$. Equation (16) improves each radiation-free open component at least as much, since subtracting $e$ changes no outgoing amplitude. Equation (C2) improves each retained closed component to $X_{q+5/2}$, without any radiation condition. Starting at $q=-s$, three iterations, followed by adding back the compact extension, give

$$
u\in X_{3/2-s}\subset H^1\subset L^2,
\qquad1<s<5/4.
\tag{17}
$$

Thus an outgoing matching solution with vanishing open amplitude is square-integrable. Conversely, a reconstructed $L^2$ eigenfunction cannot have a nonzero oscillatory amplitude, a growing threshold homogeneous branch, or a growing massive closed branch. A decreasing closed homogeneous solution with zero Dirichlet trace is zero, since its positive-gap energy form has no kernel. Its channel restriction is therefore the solution (13) by outgoing uniqueness. The complementary reconstruction must itself preserve $L^2$; this is an explicit requirement on the exact global reduction.

## Physical outgoing inverse

The exact reconstruction in [global exterior Feshbach reduction](global-exterior-feshbach.md) lifts (12) without another approximation. Use its isometric retained embedding $\mathcal I$, complementary projection $Q_{\rm c}$, positive-gap inverse $\mathcal R_E=(L_{\rm c}-E)^{-1}$, off-diagonal form map $b:f\mapsto b_f$, and reconstruction

$$
\mathcal T_E=\mathcal I-\mathcal R_Eb,
\qquad
\mathcal T_E^*s=\mathcal I^*s-b^*\mathcal R_EQ_{\rm c}s.
\tag{P1}
$$

Adjoints here are the form-duality adjoints at the fixed real energy. The globally weighted bounds in that construction define these maps on the weighted source and solution spaces; the complementary inverse is extended by zero on the retained subspace. For a physical exterior source $s$ with the required radial weights, put $j=\mathcal T_E^*s$. Exact block elimination gives the full physical outgoing solution

$$
\boxed{\begin{aligned}
\Psi^+&=\mathcal T_EG_E^+j+\mathcal R_EQ_{\rm c}s,\\
\mathcal G_{\rm phys}^+(E)
&=\mathcal T_EG_E^+\mathcal T_E^*
+\mathcal R_EQ_{\rm c}.
\end{aligned}}
\tag{P2}
$$

Indeed, the complementary equation is solved by $Q_{\rm c}\Psi^+=\mathcal R_EQ_{\rm c}s-\mathcal R_EbG_E^+j$, while the retained equation is exactly $F_EG_E^+j=j$. This verifies $(H_{\rm ext}-E)\Psi^+=s$ in the actual physical form-dual sense with the chosen exterior Dirichlet condition. Any other outgoing solution has zero complementary residual and retained component in the kernel excluded by (11), so (P2) is the unique physical outgoing inverse in this class. An incoming physical inverse is obtained by replacing $G_E^+$ with $G_E^-$.

Since $\mathcal R_E$ is Hermitian at real $E$, the full physical optical identity is

$$
\operatorname{Im}\langle s,\mathcal G_{\rm phys}^+(E)s\rangle
=\operatorname{Im}\langle j,G_E^+j\rangle
=\frac12\sum_{a\in\mathcal O}k_a|a_a(j)|^2.
\tag{P3}
$$

The physical distorted tests are equally explicit:

$$
\Xi_a^-=\mathcal T_E\chi_a^-,
\qquad
(H_{\rm ext}-E)\Xi_a^-=0,
\qquad
a_a(\mathcal T_E^*s)
=\frac{2}{h_a^+(R)}\langle\Xi_a^-,s\rangle.
\tag{P4}
$$

These are exact generalized physical exterior solutions and pairings, not retained vectors with the eliminated component omitted. Their zero inner trace and weighted meaning follow from the same reconstruction. For an actual eigenfunction, the compact cutoff source $s=[H,\zeta]\psi$ consequently satisfies all the finite conditions $\langle\Xi_a^-,s\rangle=0$. No assertion that these tests span all possible core defects follows from their existence.

## Core matching and exceptional energy

Assume a justified interface reduction identifies the interior conormal map $\Lambda_{\rm int}(E)$ and the exterior map just constructed. At an energy outside the interior Dirichlet spectrum, the exact matching equation is

$$
M^+(E)b=0,
\qquad M^+(E)=\Lambda_{\rm int}(E)+\Lambda_{\rm ext}^+(E).
\tag{18}
$$

The interior map is Hermitian at real $E$. Equations (1) and (17) show that a nonzero kernel of (18), with reconstruction, is equivalent to an $L^2$ eigenfunction. The matching kernel already forces zero radiation; it is unnecessary to impose an independent outgoing-amplitude condition after solving it.

An interior Dirichlet eigenvalue must not be discarded as an exceptional value where this argument simply stops. It has an explicit finite augmentation. Let $P$ project onto the finite-dimensional interior Dirichlet eigenspace at $E$, and let $R_D^\perp$ be the inverse of $H_D-E$ on its orthogonal complement. Choose the collar extension $e_b$ orthogonal to that eigenspace, and define

$$
u_b^{\rm reg}=e_b-R_D^\perp(1-P)(H-E)e_b,
\qquad C_Eb=P(H-E)e_b.
\tag{19}
$$

Then $(H-E)u_b^{\rm reg}=C_Eb$ and $Pu_b^{\rm reg}=0$. Solvability of the interior equation requires $C_Eb=0$, and its remaining freedom is an eigenspace vector $a$. Green's identity identifies $C_E^*a$ with the conormal trace of that vector. The regular interior conormal form $\Lambda_{\rm int}^{\rm reg}$ is Hermitian: the residuals in (19) are orthogonal to every $u_b^{\rm reg}$.

The complete matching equation at this exceptional energy is therefore

$$
\boxed{\quad
\begin{pmatrix}
\Lambda_{\rm int}^{\rm reg}(E)+\Lambda_{\rm ext}^+(E)&C_E^*\\
C_E&0
\end{pmatrix}
\begin{pmatrix}b\\a\end{pmatrix}=0.
\quad}
\tag{20}
$$

The radiation map acts on $b$ and is zero on the added coordinate $a$. Thus the same optical identity and equivalence with eigenfunction matching apply. An interior pole does not become an exterior failure of the inverse (12).

For a finite retained trace space, (18) or (20) is a finite matrix equation. For the full BFSS interface, finiteness of the retained scattering-channel count does not by itself make all core boundary data finite dimensional. The [finite core radiation matrix](finite-core-radiation-matrix.md) supplies the separate physical interface construction and elimination of high boundary modes, including the finite defect at an interior Dirichlet energy. This distinguishes the exact finite matrix from an unjustified replacement of all core boundary data by the scattering-channel count.

## Observable kernel criterion

Let $M$ denote either exact matching operator, including the augmentation when necessary. Put

$$
A=\frac12(M+M^*),
\qquad
T(b,a)=\left(\sqrt{k_a/2}\,\mathcal A_a(E)b\right)_{a\in\mathcal O}.
$$

The optical identity and polarization give $M=A-iT^*T$. Hence

$$
Mx=0\quad\Longleftrightarrow\quad Ax=0\ \hbox{and}\ Tx=0.
\tag{21}
$$

If $\ker A$ is finite dimensional, take any basis $x_1,\ldots,x_d$ and form the distorted radiation Gram matrix

$$
\Gamma_{ij}=\langle Tx_i,Tx_j\rangle.
\tag{22}
$$

Positive definiteness of $\Gamma$ excludes an eigenfunction at $E$. A null vector of $\Gamma$ lying in $\ker A$ produces an outgoing matching vector and, under the exact reconstruction hypotheses, an eigenfunction. Neither the decay exponent $5/2$ nor the existence of a nonzero coupling matrix element proves positive definiteness of (22).

Threshold multipole coefficients are additional core-to-tail observables, but they are not radiative losses. At a valid multipole-filtration stage, write the threshold part of $u-e_b$ as $G_{0,\ell}h_\ell$. If $\int_R^\infty\phi_{\ell,R}(t)h_\ell(t)\,dt$ converges, (6) gives its decaying coefficient

$$
c_\ell=\frac{2}{2\ell+7}
\int_R^\infty\phi_{\ell,R}(t)h_\ell(t)\,dt,
\qquad
f_\ell(r)=c_\ell r^{-\ell-7}+o(r^{-\ell-7}).
\tag{23}
$$

For a derivative source the integral is the corresponding distribution pairing. This coefficient is linear in the complete matched core data, through the distorted solution and $h_\ell=-(F_Ee_b)_\ell-(V_E(u-e_b))_\ell$. This expression applies the uniform weighted interaction estimate only to the zero-trace difference. Its absolute convergence requires the filtration or weighted hypothesis; the ordinary scattering weights alone do not justify it for every degree. A nonzero $c_\ell$ is compatible with $L^2$ in nine dimensions. It can become an exclusion condition only if an independently proved moment requirement forces that coefficient to vanish.

Growing threshold comparison functions require their own finite parametrix before the inverse (12) can be applied: $V_E(r^{\ell+4})$ generally lies outside $Y_s$. The present construction proves the compact-core outgoing problem and its optical matching criterion without assuming such a growing test already exists.

## Remaining spectral issue

The [global exterior Feshbach reduction](global-exterior-feshbach.md) supplies the actual operator satisfying (5) and the $L^2$-preserving reconstruction of the eliminated channels in its stated sector. The [finite core radiation matrix](finite-core-radiation-matrix.md) supplies the full physical interface realization, its exceptional-energy defect, and an exact finite matching reduction. Together these companions supply the prerequisites of the concrete kernel equation (21) with its exact distorted amplitudes. The remaining spectral issue is injectivity of the radiation map on the Hermitian matching kernel, equivalently positive definiteness of its radiation Gram matrix; these constructions do not establish it.
