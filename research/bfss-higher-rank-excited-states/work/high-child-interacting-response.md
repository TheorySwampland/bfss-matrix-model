# High-child interacting response

Date: 2026-10-16. Batch: 046. Status: an actual physical background-resolvent estimate suppresses the retained high-child response of the completed compact core at positive imaginary energy. It includes propagation through every complementary channel and holds in each selected exact parent superspin sector. At fixed physical imaginary height the bound is $O(e^{-c\sqrt E})$; it loses this suppression at the physical threshold-mesh scale $E^{-1/2}$. The exact Schur source formula identifies the remaining boundary-value obstruction. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the [genuine child inner barrier](high-child-inner-barrier.md), the [selected superspin threshold mesh](selected-superspin-threshold-mesh.md), the [actual deformed superspin channel](distorted-superspin-threshold-ray.md), and the [completed core leakage floor](completed-core-leakage-floor.md). The complement source formula uses [deformed binary Schur reduction](deformed-binary-schur.md) and [fixed-rank complement Schur](fixed-rank-complement-schur.md). No outgoing inverse norm is substituted for a compact-source response.

## Actual positive background

Work in original physical energy. Let $H=H_3\ge0$ be the self-adjoint physical Hamiltonian and let $J_E$ be the complete compact frame at energy scale $E=h^{-4/3}$. Put

$$
\Pi_E=J_EJ_E^*,\qquad Q_E=I-\Pi_E,\qquad
D_E=J_E^*HJ_E,\qquad F_E=Q_EHJ_E.
\tag{1}
$$

The columns of both $J_E$ and $F_E$ are smooth and supported in one invariant ball

$$
\mathcal B_E^{\mathrm{core}}=\{|X|\le r_E\},\qquad r_E=C_*E^{1/4}.
\tag{2}
$$

The completed-frame estimate gives $\|F_E\|\asymp1$. Only its upper bound is needed below. The whole frame is retained in (1).

Define the exact decoupled operator on the full physical Hilbert space by

$$
\widetilde B_E
=H-J_EF_E^*-F_EJ_E^*
=J_ED_EJ_E^*\oplus B_E,
\qquad B_E=Q_EHQ_E\big|_{Q_E\mathscr H}.
\tag{3}
$$

The two subtracted terms are bounded finite-rank operators, so $\widetilde B_E$ is self-adjoint on $D(H)$. The projection $\Pi_E$ preserves that domain. Its quadratic form is the sum of the two physical compressed forms, hence $\widetilde B_E\ge0$ and $B_E\ge0$. This proves positivity directly; the decoupling is not treated as an arbitrary signed perturbation.

The integral kernels of $J_EF_E^*$ and $F_EJ_E^*$ are supported in $\mathcal B_E^{\mathrm{core}}\times\mathcal B_E^{\mathrm{core}}$. Thus the nonlocal operation in (3) cannot send amplitude directly outside the core ball. Since $F_E$ takes values in $Q_E\mathscr H$,

$$
(\widetilde B_E-z)^{-1}F_E=(B_E-z)^{-1}F_E.
\tag{4}
$$

The physical projector onto the selected exact superspin $\kappa$ and canonical sign $\chi$ fixes both $J_E$ and $F_E$. It commutes with (3). We can therefore establish support estimates on the full physical space and then restrict the resulting vectors to that exact sector. No nonlocal superspin projection is inserted into a local propagation argument.

## Propagation estimate for the full interacting inverse

In trace-orthonormal ambient coordinates the principal differential part of $H$ is $-\frac12\Delta_X$. Its wave equation has propagation speed $v_*=1/\sqrt2$. The quartic and fermion terms are smooth matrix multiplication operators and do not change that speed. One may prove the statement by the local wave-energy estimate on a shrinking cone: on every finite cone the matrix potential is bounded, an added constant makes the local energy positive, and Gronwall controls its zero-order contribution. The gauge-invariant subspace is preserved by the wave evolution.

The compact nonlocal decoupling in (3) preserves propagation **from the core ball**. In fact, with $V_E=\widetilde B_E-H$, the wave Duhamel formula is

$$
\begin{aligned}
\cos(t\sqrt{\widetilde B_E})F_E
={}&\cos(t\sqrt H)F_E\\
&-\int_0^t
\frac{\sin((t-s)\sqrt H)}{\sqrt H}
V_E\cos(s\sqrt{\widetilde B_E})F_E\,ds.
\end{aligned}
\tag{5}
$$

Every source produced by $V_E$ is supported in $\mathcal B_E^{\mathrm{core}}$. Finite propagation for the two physical wave operators on the right gives

$$
\mathbf1_{\{|X|>r_E+v_*|t|\}}
\cos(t\sqrt{\widetilde B_E})F_E=0.
\tag{6}
$$

This argument does not assert ordinary off-diagonal locality between two arbitrary subsets inside the core. That stronger property is unnecessary. Positivity of $\widetilde B_E$ gives the independent norm estimate $\|\cos(t\sqrt{\widetilde B_E})\|\le1$.

Let $z=x+i\eta$, $\eta>0$, and choose the square root $q=\sqrt z$ with positive real and imaginary parts. The absolutely convergent wave representation is

$$
(\widetilde B_E-z)^{-1}
=\frac i q\int_0^\infty e^{itq}
\cos(t\sqrt{\widetilde B_E})\,dt.
\tag{7}
$$

For $r>r_E$, equations (4), (6) and (7) yield the actual source estimate

$$
\boxed{
\left\|\mathbf1_{\{|X|\ge r\}}
(B_E-z)^{-1}F_E\right\|
\le\frac{2}{\eta}
\exp\!\left[-\frac{\operatorname{Im}\sqrt z}{v_*}(r-r_E)\right]
\|F_E\|.
}
\tag{8}
$$

Here $|q|\operatorname{Im}q\ge\eta/2$ was used. All propagation through the interacting parent and all lower channels is included in the vector on the left. This is a source-distance estimate for the exact inverse, rather than an estimate of the norm of that inverse on all vectors.

Uniformly for

$$
c_0E\le x\le C_0E,\qquad 0<\eta\le E,
\tag{9}
$$

one has $\operatorname{Im}\sqrt z\ge c\eta/\sqrt E$. Thus travel from the compact scale $E^{1/4}$ to a fixed positive multiple of $E$ costs $e^{-c\eta\sqrt E}$ in (8).

## A complete high-child projection

For a selected $\kappa$, use its actual admitted mesh eigenvalues $e_a$ in the window $c_1E^{3/2}\le a\le c_2E^{3/2}$. Their ordinary types have fixed lower rows and their energies obey $e_a\le C a^{2/3}$. Enlarge each chosen ordinary eigenspace by its finite physical Clifford and Spin(9) orbit. Let $\mathsf M_E$ be the orthogonal projection onto the sum of these complete child modules.

This enlargement is useful because $\mathsf M_E$ commutes with the child Hamiltonian, all child charges, physical rotations, and grading. It therefore commutes, after tensoring with the relative factor, with the exact physical channel superspin and sign projection $P^{\mathrm{ch}}_{\kappa,\chi}$.

The child barrier survives the enlargement with constants independent of $E$. The active module is $44\oplus84\oplus128$. Passage from the initial ordinary type to a child superspin and back to a completed ordinary constituent changes each highest-weight coordinate by at most four. Consequently all completed ordinary constituents have first row $a+O(1)$ and lower rows in a fixed finite set. For a fixed completed ordinary type, only a bounded number of the original labels $a$ can contribute. Distinct energies within that type are orthogonal; Cauchy–Schwarz loses only that bounded number. Radial multiplication commutes with the ordinary isotypic projections.

Applying the established genuine-eigenfunction barrier on every such joint energy/type space therefore gives constants $\rho,c,C>0$ such that

$$
\boxed{
\|\mathsf M_E\mathbf1_{\{|B|\le\rho E\}}\|
\le C e^{-cE^{3/2}}.
}
\tag{10}
$$

For example choose $\rho E$ below one quarter of the smallest forbidden radius $b_a\asymp E$ in this window. This uses the genuine eigenspaces, including their whole Clifford closure. It does not rely on a trial eigenvector or a pure fast occupation. At the smaller core radius the earlier estimate retains its stronger logarithm; the larger radius in (10) is chosen to control the propagated interacting state.

## Actual retained channel coefficient

Let $\Gamma$ be the real physical binary-channel extraction: use the exact slice density, a bounded slow-cone localization, and contraction against the normalized covariant fast section, extending the resulting coefficient by zero to the full child-plus-center Hilbert space. A single normalized extraction is a contraction; a finite chart construction changes only a fixed constant. It satisfies the elementary support property

$$
\Gamma\mathbf1_{\{|X|\le r\}}u
\text{ is supported where }
|B|\le C_{\mathrm{geo}}(1+r).
\tag{11}
$$

Indeed the child block is part of the slow base in the actual normal-tube coordinates. Gauge conjugation preserves the ambient norm, and contraction in the fast fiber does not enlarge the child support. No estimate on a derivative of $u$ is required for (11).

Define the actual retained high-channel observation

$$
\mathcal C_E
=P^{\mathrm{ch}}_{\kappa,\chi}
(\mathsf M_E\otimes I)\Gamma.
\tag{12}
$$

The parent state entering this map belongs to the exact selected parent sector, and the output belongs to its admitted channel superspin sector. The finite-radius extraction $\Gamma$ is not assumed to intertwine the parent and channel superspin projectors exactly. Commutation of $\mathsf M_E$ with the **channel** projector suffices for the estimate.

Choose $r=c_*E$ so that $C_{\mathrm{geo}}(1+r)\le\rho E$ for large $E$, and split the exact solution $u_E(z)=(B_E-z)^{-1}F_E$ at $|X|=r$. Apply (10)–(11) to its inner part and (8) to its outer part. The result is

$$
\boxed{
\|\mathcal C_E(B_E-z)^{-1}F_E\|
\le\frac C\eta
\left(e^{-cE^{3/2}}+e^{-c\eta\sqrt E}\right)\|F_E\|,
}
\tag{13}
$$

under (9). In particular, after changing constants,

$$
\|\mathcal C_E(B_E-z)^{-1}F_E\|
\le\frac C\eta e^{-c\eta\sqrt E}\|F_E\|,
\qquad 0<\eta\le E.
\tag{14}
$$

This is a bound on a coefficient extracted from the **full interacting background solution**. It includes fast-complement excursions and lower-child excursions before extraction. The decoupled child-plus-center resolvent has not replaced $B_E$. Nor is (13) a bound on an asymptotically normalized outgoing scattering amplitude, which would require a separate limit and normalization.

## Positive imaginary-response decomposition

The actual complete-core self-energy is

$$
\Sigma_E(z)=F_E^*(B_E-z)^{-1}F_E.
\tag{15}
$$

Take $\Gamma$, and hence $\mathcal C_E$, to be a contraction; a fixed rescaling handles a larger extraction norm. With $u_E(z)$ as above, the exact physical identity is

$$
\begin{aligned}
\operatorname{Im}\Sigma_E(z)
&=\eta\,u_E(z)^*u_E(z)\\
&=\underbrace{\eta\,u_E(z)^*\mathcal C_E^*\mathcal C_Eu_E(z)}_{\mathcal I_{\mathrm{hi},E}(z)}
+\underbrace{\eta\,u_E(z)^*(I-\mathcal C_E^*\mathcal C_E)u_E(z)}_{\mathcal I_{\mathrm{rest},E}(z)}.
\end{aligned}
\tag{16}
$$

Both matrices on the last line are positive. All lower channels and all unobserved fast or spatial components remain in the second term; it is not set to zero. Equation (14) proves

$$
\boxed{
\|\mathcal I_{\mathrm{hi},E}(z)\|
\le\frac C\eta e^{-c\eta\sqrt E}\|F_E\|^2.
}
\tag{17}
$$

This is a positive decomposition of the physical imaginary response at $\eta>0$. It is not a decomposition of the analytic self-energy into independent channel resolvents, and the second positive matrix may dominate. In particular (17) does not show that the total radiation response is small.

## Height conversion and threshold scale

Let $\epsilon=\operatorname{Im}(z/E)=\eta/E$ be the normalized imaginary height for $P_h=E^{-1}H$. The parameter governing (14) is

$$
\eta\sqrt E=\epsilon E^{3/2}=\epsilon h^{-2}.
\tag{18}
$$

Thus the compact normal height $\eta\asymp1$ in original energy corresponds to $\epsilon\asymp E^{-1}=h^{4/3}$ and gives $e^{-cE^{1/2}}=e^{-c h^{-2/3}}$ suppression. More generally $\eta=E^{-M}$ with $0\le M<1/2$ gives a stretched exponential after the polynomial prefactor in (14). A height with $\eta\sqrt E\ge L\log E$ gives an algebraic gain whose power increases with $L$.

The normalized coupling and background are $F_h=E^{-1}F_E$ and $B_h=E^{-1}B_E$. For $w=z/E$, their response vector satisfies $(B_h-w)^{-1}F_h=(B_E-z)^{-1}F_E$, while their self-energy satisfies $\Sigma_h(w)=E^{-1}\Sigma_E(z)$. Thus the response and imaginary-response bounds above have a direct normalization conversion without changing their exponential parameter.

The physical admitted threshold mesh has spacing $O(E^{-1/2})$, or $O(h^2)$ in normalized energy. At $\eta\lesssim E^{-1/2}$, equivalently $\epsilon\lesssim h^2$, the exponent in (14) is no longer large. Therefore the estimate does not resolve the dense thresholds, give a boundary value as $\eta\downarrow0$, or continue the source response into the outgoing lower half-plane. The dense distorted rays and the failed circular norm majorant remain consistent with (13).

## What the exact Schur source still requires

For completeness, the actual fast-complement reduction has block form

$$
H-z=\begin{pmatrix}A-z&N\\M&D-z\end{pmatrix},\qquad
R_Q(z)=(D-z)^{-1},\qquad
S(z)=A-z-NR_Q(z)M.
\tag{19}
$$

For a source $(f_P,f_Q)$, its retained equation is exactly

$$
S(z)f=g(z),\qquad
g(z)=f_P-NR_Q(z)f_Q.
\tag{20}
$$

The inverse in (19) is the actual fast complementary inverse on the stated form domain. Its coercive estimate does not imply compact child support of $R_Qf_Q$. In an exterior localization of the original compact source problem, the local source also contains commutator/interface data from the actual solution.

Suppose a legitimate global retained realization has been supplied, and split it into high child $H$ and its entire complement $L$. If $S_{LL}(z)$ is invertible, the next exact Schur equation is

$$
\begin{aligned}
T_H(z)&=S_{HH}-S_{HL}S_{LL}^{-1}S_{LH},\\
b_H(z)&=g_H-S_{HL}S_{LL}^{-1}g_L,\\
f_H&=T_H(z)^{-1}b_H(z).
\end{aligned}
\tag{21}
$$

There is a separate left transformed source in a source pairing; at complex distortion it cannot be replaced by the adjoint of the right transformed source at the same parameter. The child barrier controls the spatially inner direct term. It does not by itself control either the high part of $NR_Qf_Q$ or the lower-channel feed $S_{HL}S_{LL}^{-1}g_L$.

Also, a child spectral projection does not preserve the local Dirichlet cone $|B|<\varepsilon|C|$. Equation (21) is therefore not silently applied inside the annular Schur theorem. It requires global extension and gluing, or another realization on which the projection preserves the actual domain.

The limitation is substantive even for a small coupling. The positive two-dimensional retained matrix $K=eI+\varepsilon(|H\rangle\langle L|+|L\rangle\langle H|)$, $e>\varepsilon>0$, with source $F=L$ has zero direct high projection, but

$$
\left|\langle H,(K-e-i\eta)^{-1}F\rangle\right|
=\frac{\varepsilon}{\eta^2+\varepsilon^2}.
\tag{22}
$$

This is a counterexample to an inference from overlap and small remainder norms alone, not a proposed BFSS coefficient. The known algebraic Schur form bounds have no independent high-child suppression that would exclude such feeding. Finite Cartesian polynomial degree likewise does not establish bandwidth or an analytic angular bound after the covariant fast projection and exact complementary inverses.

The new unconditional result is (13) for the actual physical retained response, and its positive self-energy consequence (17), above the mesh-resolution scale. Boundary control still needs an estimate of the induced high source in (20)–(21), with the full lower complement retained, or another actual source-specific propagation argument that remains effective at $\eta\lesssim E^{-1/2}$. No resonance, common parity center, or normalizable excited state follows from the present estimate.
