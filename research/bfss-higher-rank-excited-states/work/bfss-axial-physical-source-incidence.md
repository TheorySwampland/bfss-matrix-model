# BFSS axial physical source incidence

Date: 2026-10-23. Batch: 090. Status: exact stabilizer and coefficient admission for a new nonzero physical source centered on the corrected axial aperture. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the accepted [fixed-type coefficient and half-return construction](squeezed-quantum-core.md#fixed-type-section-and-half-return), [axial normal source](spectator-planar-logarithmic-quantum-itinerary.md#nonzero-physical-initial-class), [exact factor](bfss-axial-cubic-factor.md), and [corrected physical aperture](bfss-axial-corrected-aperture.md). No trajectory, sixth-order coefficient, or prior check is rerun.

The existing nonzero coefficient \(F_\chi\) is admitted at the corrected central launch, with its exact gauge-trivial, ordinary \(\lambda_0=(6,6,6,0)\), canonical-conjugation-minus covariance. Its restriction and induction have an explicitly positive norm. A direct coherent-orbit construction gives actual same-sector fields without an unestimated group-projection denominator. This reuses the coefficient class; it does not identify the earlier normal-model Poisson germ with the new exact Cartesian germ.

## Phase stabilizer

At the central corrected launch, \(b=0\), while \(p_b\ne0\). In original matrix variables,

$$
\begin{aligned}
X_1&=aT_1,&X_2&=aT_2,&X_3&=cT_3,\\
P_1&=v_aT_1+v_bC_1,&
P_2&=v_aT_2+v_bC_2,&
P_3&=v_cT_3,
\end{aligned}
\tag{1}
$$

with \(a,c>0\), \(a\ne c\), \(v_b=p_b\ne0\), and all inactive components zero. The accepted launch intervals ensure all these strict conditions.

Let \(G=SU(3)\times\operatorname{Spin}(9)\), with its actual actions and inherited central identifications. The effective bosonic stabilizer of (1) is

$$
D_{3,\rm diag}\times SO(6).
\tag{2}
$$

Write \(H_{\rm ax}\) for its actual preimage in \(G\), including the already inherited centers and covering identifications. Then

$$
H_{\rm ax}\subset
K=\operatorname{Spin}(3)_{\rm diag}\times\operatorname{Spin}(6),
\qquad
\dim(G/H_{\rm ax})=44-15=29.
\tag{3}
$$

Here is a direct stabilizer argument. The configuration Gram matrix has distinct positive eigenvalues \(2a^2\) and \(2c^2\), of multiplicities two and one, and a six-dimensional zero space. A stabilizing spatial transformation preserves these subspaces. A stabilizing color transformation must normalize the principal Lie algebra \(\operatorname{span}(T_1,T_2,T_3)\). Its action on that algebra is an \(SO(3)\) automorphism; after compensation by the corresponding principal real rotation, irreducibility leaves only the gauge center. Configuration stabilization therefore reduces the active diagonal rotation to \(S(O(2)\times O(1))\subset SO(3)\), and the inactive spatial part to \(SO(6)\).

The \(T\)-part of the momentum has the same axial symmetry. The nonzero \(C\)-part is the spin-three harmonic proportional to \(x_1^3-3x_1x_2^2\). Inside that axial \(O(2)\), its stabilizer consists of rotations by \(2\pi/3\) and the three half-turns about in-plane axes, exactly \(D_3\). Thus it is the phase stabilizer, rather than the larger configuration stabilizer, that gives (2).

The full bosonic Gauss and spatial moments vanish at this launch. Hence the group orbit
\(\mathcal O=Gz_0\simeq G/H_{\rm ax}\) is isotropic, and its Liouville form vanishes on every group tangent:

$$
\lambda(\xi\cdot z_0)=\langle\mu(z_0),\xi\rangle=0,
\qquad
\omega(\xi\cdot z_0,\eta\cdot z_0)
=\langle\mu(z_0),[\xi,\eta]\rangle=0.
\tag{4}
$$

This assertion does not require a smooth spatial zero-moment quotient.

## Restricted coefficient

The accepted construction supplies

$$
F_\chi\in
\operatorname{Hom}_{K}
(V_{\lambda_0},\mathscr F_{C=-1}),
\qquad F_\chi\ne0,\qquad \chi\in\{+1,-1\}.
\tag{5}
$$

It uses the complete physical Clifford module \(\mathscr F\). Restriction along (3) gives the same nonzero map in
\(\operatorname{Hom}_{H_{\rm ax}}(V_{\lambda_0},\mathscr F)\), including the inherited center relations. No new branching calculation or projection is necessary.

For \(v\in V_{\lambda_0}\), define

$$
f_v(gH_{\rm ax})
=U_{\mathscr F}(g)F_\chi D_{\lambda_0}(g)^{-1}v,
\tag{6}
$$

where \(D_{\lambda_0}\) is trivial on the gauge factor. The \(H_{\rm ax}\) intertwining makes (6) well defined. With normalized invariant quotient measure, Schur orthogonality gives

$$
\boxed{
\int_{G/H_{\rm ax}}\|f_v(gH_{\rm ax})\|^2\,dg
=\frac{\operatorname{Tr}(F_\chi^*F_\chi)}
{\dim V_{\lambda_0}}\|v\|^2>0
\quad(v\ne0).
}
\tag{7}
$$

This is the original positive coefficient norm, now on the correct new phase orbit.

## Exact conjugation

Canonical conjugation acts on bosonic matrices by
\(X_I\mapsto-X_I^{\mathsf T}\), and likewise on \(P_I\).
It fixes the \(T\)-profiles and reverses the \(C\)-profiles. Let \(k\in K\) be the simultaneous principal-color and active-spatial rotation through \(\pi/3\) about the third axis. This preserves the axial \(T\)-part and reverses the spin-three \(C\)-part. Therefore

$$
Cz_0=kz_0,\qquad k^2\in H_{\rm ax}.
\tag{8}
$$

Thus \(C\) preserves the new phase orbit, although it does not fix the central phase point. It is unnecessary to project an arbitrary packet onto conjugation sign minus.

Let \(\sigma\) be the gauge automorphism induced by \(C\); it is complex conjugation on \(SU(3)\), while the ordinary spatial factor is unchanged. The principal real rotation \(k\) is fixed by \(\sigma\). On induced sections the conjugation action is

$$
(\mathscr C f_v)(gH_{\rm ax})
=U_{\mathscr F}(C)\,
f_v(\sigma(g)kH_{\rm ax}).
\tag{9}
$$

Use the already exact relations

$$
U_{\mathscr F}(C)F_\chi=-F_\chi,
\qquad
U_{\mathscr F}(k)F_\chi D_{\lambda_0}(k)^{-1}=F_\chi,
\qquad
D_{\lambda_0}(\sigma(g))=D_{\lambda_0}(g).
$$

Substitution into (9) proves

$$
\boxed{\mathscr C f_v=-f_v.}
\tag{10}
$$

The norm in (7) therefore already belongs to the required conjugation sector. There is no potentially vanishing projection norm.

## Direct coherent admission

Let \(h\) denote the original energy-one BFSS semiclassical parameter. For \(z=(X,P)\), take the normalized full 72-coordinate coherent packet

$$
\psi_{z,h}(Q)
=(\pi h)^{-18}
\exp\left[-\frac{|Q-X|^2}{2h}
+\frac{i}{h}\left\langle P,Q-\frac X2\right\rangle\right].
\tag{11}
$$

The actual bosonic \(G\) and \(C\) actions are orthogonal cotangent lifts, so these packets transform exactly by their centers. In particular, \(H_{\rm ax}\) fixes \(\psi_{z_0,h}\); no scalar metaplectic character has to be guessed.

Define the full Clifford-valued orbit integral

$$
A_hv=
\int_G
\psi_{g z_0,h}\,
U_{\mathscr F}(g)F_\chi D_{\lambda_0}(g)^{-1}v\,dg.
\tag{12}
$$

The integrand is right \(H_{\rm ax}\)-invariant, so this is equivalently an integral over \(\mathcal O\) with normalized quotient measure. A change of integration variable proves the exact intertwining law

$$
U_{\rm total}(a)A_hv=A_hD_{\lambda_0}(a)v.
\tag{13}
$$

Hence the field is gauge invariant and has ordinary type \(\lambda_0\). Combining \(Cz_0=kz_0\) with the change of variable \(g\mapsto\sigma(g)k\) proves \(CA_hv=-A_hv\) directly, using the same two identities as (10).

There is a concrete positive Gram estimate. Coherent overlaps have modulus

$$
|\langle\psi_{z,h},\psi_{w,h}\rangle|
=\exp\left[-\frac{|z-w|^2}{4h}\right].
\tag{14}
$$

The double group integral localizes on equal orbit points. Moment zero removes the linear overlap phase; isotropy removes its quadratic part. After rescaling group-normal coordinates by \(h^{1/2}\), the leading integral is a strictly positive real Gaussian. If \(\operatorname{Vol}_{\rm ph}(\mathcal O)\) denotes the volume for the metric induced by \(|dX|^2+|dP|^2\), this gives

$$
\boxed{
A_h^*A_h
=c_0h^{29/2}\bigl(I+O(h^{1/2})\bigr),
\qquad
c_0=
\frac{(4\pi)^{29/2}}{\operatorname{Vol}_{\rm ph}(\mathcal O)}
\frac{\operatorname{Tr}(F_\chi^*F_\chi)}
{\dim V_{\lambda_0}}>0.
}
\tag{15}
$$

The error is uniform on the finite-dimensional source representation. Equivalently, exact intertwining makes \(A_h^*A_h\) scalar by Schur's lemma, and the local Gaussian calculation computes its positive leading coefficient. Thus the normalization is \(h^{-29/4}\) times an \(h\)-uniformly bounded positive factor. It is not a normalization by an unestimated type projection.

For an invariant source section, put \(\mathcal Q=\langle X,P\rangle\) and let \(\mathcal Q_0\) be its value at the central launch. Quartic homogeneity gives

$$
\Sigma_1=\{H=1,\ \mathcal Q=\mathcal Q_0\},
\qquad
X_H\mathcal Q=6T-4<-3.99
\tag{16}
$$

at this launch, where \(T=|P|^2/2\). Thus \(\Sigma_1\) is transverse and contains the entire group orbit. Its full raw trace has 71 canonical pairs: the orbit supplies 29 cotangent pairs and the remaining symplectic normal fiber supplies 42 pairs, with its actual stabilizer action. These are original BFSS section variables; they are not the forty-four trace pairs of the separate quartic normal model.

An elliptic mixed-polarization flow-box trace therefore admits a nonzero leading Cauchy coefficient from (12), with the complete Clifford factor. This is the local source-admission statement. Proper spatial/phase cutoffs, the neighboring-energy section, precise spectral localization, and the interior/endpoint source budget are additional parts of the main construction.

## Inherited finite label

Keep the original normalizer lift \(n\) and its exact coefficient relation

$$
U_{\mathscr F}(n)F_\chi D_{\lambda_0}(n)^{-1}
=\chi F_\chi.
\tag{17}
$$

It still normalizes \(H_{\rm ax}\), and (6) obeys
\(f_v(gnH_{\rm ax})=\chi f_v(gH_{\rm ax})\).
This is a valid inherited finite-copy label of the admitted coefficient. Both choices of \(\chi\) remain nonzero by (7) and (15).

The new BFSS trajectory is not a periodic breathing orbit. No assertion that its finite return equals the action of \(n\), no new half-action quantization, and no new monodromy eigenvalue follows from (17). The old half-return condition belongs to its original breathing-base construction. One may retain its chosen sequence of \(h\)'s and the label \(\chi\), without identifying that condition with a dynamical half-return of the new flight.

## Quantum charge and full fiber

The exact classical Gauss and spatial zeros specify the principal center. They are not the quantum covariance equations with the Clifford part deleted. In Hermitian-generator conventions, those equations read schematically

$$
\widehat{\mathcal G}_{\rm bos}u
=-hS_{\rm gauge}^{\mathscr F}u,\qquad
\widehat{\mathcal J}_{\rm bos}u
=h\bigl(D_{\lambda_0}-S_{\rm spatial}^{\mathscr F}\bigr)u.
\tag{18}
$$

In body coordinates the bosonic operators include the actual orbit derivatives and the normal orbital generators. They must all remain. Their finite-representation incidence is of order \(h\), with zero classical principal moment. The ambient estimate underlying the [full matrix return tube](bfss-axial-ambient-return.md) holds before intersecting with the exact classical constraint set, so small quantum momentum fluctuations are not excluded by its analytic perturbation argument.

The original Yukawa coefficient is a finite Hermitian matrix linear in \(X\). On the axial factor it has the form

$$
V_F(X)=aM_{T_{12}}+cM_{T_3}+bM_C,
\tag{19}
$$

with fixed matrices on the complete \(\mathscr F\). Its norm is bounded on the certified compact trajectory, and its full time-ordered transport is unitary. The matrices in (19) need not commute. The initial coefficient range is not declared invariant under each matrix, and transport is not projected back to \(F_\chi\) or to an instantaneous Clifford eigenspace.

The scalar orbit construction and subsequent equivariant cutoffs preserve the complete fixed-type coefficient. Any selected cap or endpoint observation still has its complementary output; the [finite quantum map's rest-port identity](spectator-planar-finite-quantum-map.md#rest-port-and-physical-sector) remains applicable. Representation admission does not discard independent side data or rest amplitudes.

The new conclusion is exact same-sector admission at a concrete corrected aperture. Equality with the old physical source germ would require an actual microlocal identification carrying its center, phase, full coefficient and retained outputs to this aperture. Restricting the intertwiner supplies none of those geometric identifications by itself.
