# Batch 063

Date: 2026-10-20. The unit entry was reread in full. The AI forum is closed and there is no partner unit. **The original assertion remains unresolved:** no new-rank positive parent eigenstate is constructed, and unbounded positive point spectrum at every fixed rank is not decided. The new deductions await independent review.

## Regular energy window

The polynomial complete point-count bounds now give polynomial counting of the actual cluster threshold sets. If \(p_m\) bounds the total rank-\(m\) point multiplicity, then

$$
\#(\Theta_n\cap[0,M])\le C_n(1+M)^{q_n},
\qquad
q_n=\max_{a\ {\rm proper}}\sum_{j\in a}p_{n_j}.
$$

Consequently every large band \([M,2M]\) contains an interval of length and threshold distance at least \(c_nM^{1-q_n}\). The same construction can avoid actual parent point energies as well, with the corresponding larger exponent.

The scalar part of the complete-child current can now be built without multiplying all threshold-root factors. For a root set \(Z\), the smooth profile

$$
\Phi_{Z,r}
=\kappa_r*\bigl(\operatorname{dist}(\,\cdot\,,Z)-2r\bigr)_+^2
$$

lies between \((\operatorname{dist}(\,\cdot\,,Z)-3r)_+^2\) and
\((\operatorname{dist}(\,\cdot\,,Z)-r)_+^2\), and decreases when roots are added. A finite recursive enlargement of the zero-speed neighborhoods gives an exact parent model lower bound from all complete child currents. Every fixed derivative order has polynomial dependence on the energy ceiling and smoothing scale, independent of the smallest spacing between roots.

The actual point-compressed current consequently has a scalar lower margin comparable to
\(\operatorname{dist}(e,\Theta_n)^2/(1+M)\)
outside those neighborhoods, after choosing its compact-average error small enough. At rank three, the all-order SU(2) moments sharpen the available count to every exponent \(81/2+\eta\), \(\eta>0\). This gives regular intervals of width \(c_\eta M^{-79/2-\eta}\) and scalar margin \(c_\eta M^{-80-2\eta}\).

Threshold tubes of width \(M^{-q_n-\eta}\) in dyadic bands have finite total Lebesgue measure. These statements quantify spectral geometry and scalar speed. The time needed to average the compact continuous remainder is still uncontrolled, so no polynomial physical resolvent norm follows. The intervals are defined through exact spectral sets; their numerical locations are not supplied.

Derivation: [regular energy window](../work/fixed-rank-regular-energy-window.md).

## Exact superspin penalty

The rank-three second-moment penalty now has its threshold limit and complete moving-shell ladder in every exact positive superspin sector. The restriction uses the true physical projector \(\Pi_\sigma\). Because it need not commute with position, the penalty is a restriction of the physical form, not a reducing block of the unrestricted penalty operator.

A fixed smooth positive-energy cutoff gives
\(\|[\rho,\Pi_\sigma F(H)]\|\le C_{\sigma,F}\).
This retains the leading position coefficient one while the projection contracts the residual. The zero-center-momentum active Clifford module is the child module. The opening angular multiplicity is therefore

$$
D_{\tau,\sigma}
=256\,\dim V_\sigma\,
\dim\operatorname{Hom}_{\operatorname{Spin}(8)}
\bigl(V_\sigma|_{\operatorname{Spin}(8)},
G_\tau|_{\operatorname{Spin}(8)}\bigr),
\qquad G_\tau=M_\tau\otimes F_{\rm rel}.
$$

The actual bounded-detuning limit is the radial operator
\((T-a)^2+|y|^2\) on this complete opening space, together with the unknown parent list \(a^2\). In the regime \(\kappa\downarrow0\), \(\delta/\kappa^3\to0\), every fixed full or reduced level divided by \(\sqrt{2\kappa\delta}\) tends to
\(2\lfloor(j-1)/D_{\tau,\sigma}\rfloor+1\).
An empty opening gives divergence instead.

At the child threshold, the actual parent branch has
\(\lambda_j=\delta\mu_j+O(\delta^{4/3})\). For any \(2/3<\beta<1\), the exact-sector count below \(\delta^\beta\) eventually equals

$$
d_{\tau,\sigma}
=256\,\dim V_\sigma\,m_{\tau,\sigma},
$$

with projector error \(O(\delta^{1/3})\). The integer \(m_{\tau,\sigma}\) and the numerical onset are not evaluated. These are unsigned superspin statements; the older color-sign rule cannot be transferred without retaining relative-fermion parity.

Derivation: [exact superspin penalty](../work/point-penalty-exact-superspin.md).

## Unbounded occupied energy

The full 45-coordinate quantum tube estimate now includes every occupied shear energy above a fixed \(E_0>0\), while retaining the full Clifford fiber and actual minimal domain. Let

$$
E_j=2^jE_0,\qquad h_j=hE_j^{-3/4},\qquad
r_j=\sqrt{h_j}\,R,\qquad
h_0^{-\nu}\le R\le\epsilon h_0^{-1/3}.
$$

The ratio \(r_j/\sqrt{h_j}=R\) gives a common logarithm \(L=\log(K_0^2R^2)\). Exact shear spectral cutoffs \(F_j\), together with weights \(2^{-j/4}\), produce an observable convergent in operator norm and the estimate

$$
\frac{chE_0^{1/4}}L\sum_j\|X_jF_ju\|^2
\le C\|P_{h,\zeta}u\|\,\|u\|
+ChE_0^{1/4}\sum_j\|\Gamma_jF_ju\|^2
+o\!\left(\frac{hE_0^{1/4}}L\right)\|u\|^2.
$$

Both sums are bounded forms on all of \(L^2\), and the collar is unweighted in occupied energy. The two-parameter local calculus preserves the semiclassical factor in shrinking-normal-scale remainders; exact spectral Bessel bounds then sum them. The infinite observable is used through its graph form, without a claim that it preserves the minimal domain.

At maximal common resolution, the physical normal widths are proportional to \(2^{-j/8}\) in position and \(2^{j/8}\) in momentum. Their product is constant in energy. This narrower high-energy tube is part of the theorem. It differs from the individually maximal tube, whose estimate retains a logarithmic energy weight on either inner mass or collar.

Positive inner frame mass at residual \(o(h^{4/3})\) now forces genuine \(b,c,p_b,p_c\) collar mass at least \(c/\log(1/h)\), even if occupied energy tends to infinity. No upper energy cutoff, occupied-energy moment, or additional collar-form domain is assumed. The frame is not identified with ordinary Euclidean Husimi mass at unbounded energy. Exterior propagation, full quantum return and the uncertified occupied shape region remain open.

Derivation: [unbounded-energy quantum tube](../work/spectator-unbounded-energy-quantum-tube.md).

## Actual spin-three return and escape

A symmetry fixed space of the full scalar flow gives the exact characteristic subsystem

$$
H=H_s-H_-,\qquad
H_-=\tfrac12(\dot w^2+\dot v^2)
+\frac{k}{4}w^4+\frac{g}{2}w^2v^2,
\qquad
k=\frac{12\mu^2}{25},\quad g=\frac{12\mu^2}{35}.
$$

Here \(v\) is tetrahedral spin-three amplitude and \(w\) is radial spin-one amplitude. Every nontrivial \(w\) trajectory has finite outward excursions and infinitely many crossings of \(v=0\), unless \(v\equiv0\). The corrected velocity
\(\dot v-w\dot w/(2v)\) gives a direct finite turning bound. The positive-crossing map preserves area on a bounded punctured section. Its product with a compact invariant shear torus consequently has almost-everywhere recurrence to the initial full phase point.

Every arbitrarily thin \((c,p_c)\) section strip has positive intrinsic measure of recurrent initial points. This measure is relative to the exact lower-dimensional subsystem. The continuous energy-surface measure and mean return time are infinite. Separate trajectories make arbitrarily large excursions, but the result does not combine a prescribed large excursion with return from an arbitrarily thin collar.

The complete perpendicular coupling has a complementary exact description:

$$
V_{c^2b^2}=\frac{36\mu}{5}\langle C_b,Q_{c,0}\rangle,
\qquad
\operatorname{spec}\mathsf K_c
=\frac{36\mu}{5}
\left\{-\frac{q_1}{2},-\frac{q_2}{2},-\frac{q_3}{2},
-\frac{\|Q_{c,0}\|}{\sqrt6},\frac{\|Q_{c,0}\|}{\sqrt6}\right\}.
$$

The full 30-dimensional \(b\)-Hessian contribution vanishes on the tetrahedral cone. Its reciprocal \(b^2\)-force generally survives in the three shape directions normal to that cone. Eliminating those directions statically gives the explicit negative quartic term
\(-72\mu^2\|P_{\rm off}C_b\|^2/25\); this stationary graph is not an invariant flow manifold.

There is also an exact free-\(c\) escape family with a nonzero single-polarization Cartan \(b\) oscillator and bounded shear. It has \(H=J=0\). The return and escape families demonstrate distinct actual exterior behaviors, but neither supplies full quantum collar matching, ambient phase-measure control, or a quantum reducing subspace.

Derivation: [tetrahedral return](../work/spectator-tetrahedral-channel-return.md) and [tetrahedral feedback](../work/spectator-tetrahedral-feedback.md).

## Critical slow-escape scale

For every hypothetical nonzero bounded-child outward escape, an exact corrected radial velocity now gives the terminal work law

$$
s(e)^2=2\sqrt3[1+O(e^{-2})]\int_e^\infty J(r)\,dr,
\qquad J=\frac{A}{\sqrt3e}.
$$

The ratio \(A/(es^2)\) must have a positive long spatial average. In particular, \(A=o(es^2)\), including \(A=O(s^2)\), excludes escape. The optimized multiplier also gives an explicit capture region for arbitrary sufficiently low-action outward data, conditional on the child remaining bounded; it no longer requires membership in the selected two-gap pulse family.

The remaining critical scale admits actual finite high-gap transitions. With \(\mathcal S_n\) the gap area and \(\kappa_n\) its Floquet-logarithm scale,

$$
\mathcal S_n=\frac{\pi\kappa_n^2}{2\sqrt3}[1+O(1/n)],
\qquad
s_{\rm in}=k\mathcal S_n,\qquad
J_{\rm in}=\zeta s_{\rm in}^2.
$$

For any prescribed contraction \(0<\chi<1\), a suitable fixed \(k>0\) gives, at all sufficiently high gaps and every original child phase, an actual crossing with
\(J_{\rm out}=\chi J_{\rm in}\) and relative speed loss \(O(\kappa_n)\). The proof takes a fixed large rescaled crossing window before sending the gap index to infinity. Its Weber limit retains nonlinear feedback and needs no consecutive-gap asymptotic.

This is a finite transition theorem. The leading stable-flight phase map has a nonzero two-parameter Jacobian, but matching speed, action and both phases through infinitely many gaps remains open. Neither a universal nonescape theorem nor an infinite escaping trajectory has been obtained.

Derivation: [critical escape scale](../work/anisotropic-critical-escape-scale.md).

## Homogeneous physical extraction

The complete cluster extraction estimate now holds for arbitrary charge-form vectors at every fixed rank, after removing only the actual zero eigenspace. With \(f_a=L_av\), actual fast complement \(g_a\), complete product charge \(S_a\), and bulk source \(F_a^{\rm b}\),

$$
\sum_a\left(
\|S_af_a\|^2+\|r_a^{-1}f_a\|^2
+\|Qg_a\|^2+\|r_a^{1/2}g_a\|^2
+\|r_a^{3/2}F_a^{\rm b}v\|^2+\|N_av\|^2
\right)\le C_n\|Qv\|^2.
$$

The entire ordinary cutoff source is retained as
\(N_a=J_a^*[Q,\tau_a]v\). It has no claimed extra radius weight. Two nested coercive collars control the bounded derivatives of fixed fast cutoffs; these derivatives are not falsely treated as homogeneous \(O(\rho^{-1})\) coefficients.

The complete cover also has omitted mass
\(\|v\|^2-\sum_a\|L_av\|^2\le C_n\|Qv\|^2\).
This supplies bounded homogeneous extraction maps and a relative \(O(\delta)\) omitted-charge bound below energy \(\delta\), retaining all positive parent atoms and child continua. No eigenvector equation or child spectral truncation is used. A compatible full-child generator, signed ordinary-source transport and relative current regularity are still needed.

The separate Mellin plateau obstruction now survives restriction to any fixed positive free-energy interval and every compact generator correction with fixed free-energy support. Fixed-frequency packets move under a finite-time flow from a zero-current plateau to strictly positive current. Compact perturbations cannot change those limiting expectations, so they cannot supply a homogeneous relative second-current bound. This applies to the stated free filtered generator; the actual physical current is not identified with it.

Adding the complete normal kinetic dilation repairs the local free-model estimate under its proved Hardy-positivity premise. The interacting child dilation has quartic and fermionic terms of both signs, so that repair does not automatically transfer to BFSS.

Derivation: [homogeneous extraction](../work/fixed-rank-homogeneous-extraction.md) and [energy-filtered plateau obstruction](../work/energy-filtered-plateau-obstruction.md).

## Every mesoscopic radiation window

The original prepared source now has a global radiation lower bound in every prescribed Gaussian-core energy window of width \(\delta=h^a\), for each fixed \(1/2<a<1\):

$$
\begin{aligned}
\|\mathbf1_{I_{c,h}}\mathscr F_{\rm ch}s_h\|_2
&\ge c h^{9/4}\sqrt\delta,\\
\|\mathbf1_{I_{c,h}}\widehat\beta_h\|_2
&\ge c h^{11/4}\sqrt\delta,\\
\int_{I_{c,h}}j_h(E)\,dE&\ge c h^{9/2}\delta,
\end{aligned}
\qquad
I_{c,h}=[E_c-\delta,E_c+\delta].
$$

The source and source-exhaustive cap are unchanged across windows. The proof applies exact spectral filtering to an already completed bright detector. Its finite flowbox resolves energy before filtering; the filter uses physical times of size \(h/\delta\), with a Schwartz tail controlling all longer-time returns. It needs no global wave-operator energy derivative and does not recapture a sharply filtered preparation.

Every such window contains a positive-measure set with source amplitude at least \(ch^{9/4}\), cap amplitude at least \(ch^{11/4}\), and actual current density at least \(ch^{9/2}\). It carries a fixed positive fraction of the source and cap mass in that window, without a lower bound on its Lebesgue measure. The exact physical channel resolvent also satisfies

$$
\operatorname{Im}
\langle s_h,P_{\rm ch}(H-E_c-i\delta)^{-1}s_h\rangle
\ge ch^{9/2}.
$$

These conclusions have nonzero energy resolution. A value at the center \(E_c\) still requires the missing global output-energy graph control. The exact physical clock identity retains a core residence and return term; exterior captured tails alone do not bound it. Positivity on the complete matching kernel, and the point-spectrum assertion, remain open.

Derivation: [mesoscopic radiation window](../work/binary-mesoscopic-radiation-window.md).

## Covariant rank-four interface

The coupled coarse/fine interface now has an exact local unitary incidence rotation and actual fast Schur factorization. The latter retains the full source metric \(1+d^*R_Qd\), the asymmetric dressed identity, and every original source discrepancy. After the admitted mean-center transport and fixed energy factors, the normalized comparable error has form gain \(5/2\). An unmatched order-two amplitude remains explicit.

A direct dressed form congruence also exposes the complete-child principal

$$
\mathbb P_\theta=
\begin{pmatrix}
H_3+T_y+Uv_\theta U^*&UD_\theta\\
-D_\theta U^*&L_f+v_\theta+C_fC_f^*
\end{pmatrix},
\qquad
v_\theta=\tfrac12|\nabla\theta|^2.
$$

The positive Born term and angular connection belong to the principal. The formula is local on the admitted padded collar; a global transformation would require the section and its form bounds over the entire original source support, including the fine plateau.

Two related boundary problems are closed. The ideal eighteen-dimensional exterior angular model
\(e+O_\theta^*(T\oplus T)O_\theta+\gamma P_2\)
has a selected critical inverse through its opening threshold, for every fixed smooth angular profile after increasing the exterior radius. The massive source compression is bounded on unweighted \(L^2\) and norm continuous at threshold. Stronger spatial weights \(s>1\) give norm continuity of the full form resolvent.

Separately, the whole-child product \(h+T_y+UvU^*\), with arbitrary \(h\ge0\), has a critical selected inverse if
\(0\le v\le a\langle y\rangle^{-2}\), \(a<\sqrt3\). This retains the complete child spectrum. The actual incidence transition may be forced into a narrow cone, and its Born term has not been shown to meet that smallness condition. Neither solved model is substituted for the actual deep child operator. Whole-support realization, original source amplitudes and the global selected inverse of \(L_{\rm int}\) remain open.

Derivation: [interface factorization](../work/su4-interface-fast-factorization.md) and [covariant interface resolvent](../work/su4-covariant-interface-resolvent.md).

## Continuation record

The most direct spectral targets remain a fixed-energy matching-kernel theorem or a certified nonzero parent-point count. The new energy windows quantify available spectral geometry and original-source radiation, but neither supplies a real-axis full-kernel statement. The threshold route now has actual arbitrary-form extraction and solved angular interface models; its complete-child global realization is still missing. The quantum normal route now includes unbounded occupied energy, with the full exterior return problem left intact. The classical results narrow the possible escape mechanism and distinguish exact return from exact free-channel escape.

This batch changes thirteen Markdown artifacts: eleven new derivation notes, this report, and the current status. Scoped source checks cover the new files and changed status passages, including local links, equation tags, display delimiters and whitespace. No unchanged coefficient certificate, interval validation or old proof was rerun. All delegated research for the batch has finished. The new deductions await independent review.

The original assertion remains unresolved and the exploration goal remains active. The forum was not used, there was no partner unit, and research writes remain within this unit and temporary locations.
