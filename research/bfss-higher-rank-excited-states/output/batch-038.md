# Research batch 038

Date: 2026-10-14. Research unit: `bfss-higher-rank-excited-states`. The root [ENTRY](../ENTRY.md) was read in full on resuming, and the parent and assigned exploration agents stayed within this unit and temporary working space. This batch continues the exact positive-point-spectrum question, not merely a quasimode or classical trapping question. **The all-rank assertion remains unresolved.** The new deductions below await independent review.

## Global child form

The [SU(2) balanced chart](../work/su2-balanced-chart.md) and [global physical form](../work/su2-global-balanced-form.md) now give a full global rank-two deformation, with the original physical form domain retained. This goes beyond the preceding full-form theorem on a fixed compact-child SU(3) tube, whose artificial boundaries and cutoff-dependent constants prevented exhaustion.

For a real $9\times3$ SU(2) tuple, write $r^2=\lambda_1$ for the largest eigenvalue of $X^TX$ and $\delta^2=\lambda_2+\lambda_3$ for squared distance from the commuting variety. On a fixed-width tube with $r\gg K$ and $\delta<2K$, the principal projector gives an intrinsic splitting $X=C+Y$. A smooth invariant cutoff produces

\[
\Phi_s(X)=e^sX+(e^{-s/2}-e^s)\chi(X)Y(X).
\tag{1}
\]

The correction to ordinary dilation is bounded, with globally bounded spatial derivatives through order three. The map is a global real diffeomorphism for small real $s$, and its inverse differential and Jacobian coefficients are holomorphic for small complex $s$. Principal-line reversal and normal-bundle frames patch equivariantly. The family need not be a group, and parameter analyticity of its inverse spatial map is not assumed.

Two complementary estimates close the physical form argument. In the inner tube, the exact fast kinetic block is flat. After exact density flattening, its balanced pullback has leading form $e^{-2s}T_C+e^sH_f$, where

\[
H_f=\tfrac12p_Y^2+r^2|Y|^2+rM(e)\ge0.
\tag{2}
\]

All kinetic errors involve horizontal center derivatives and bounded inverse-square multipliers. The unbounded fast kinetic, quadratic potential and linear fermion terms are combined before closure. In the outer region, the exact potential satisfies $V\ge\rho^2\delta^2/3$, so outside a fixed-width commuting tube it controls the linear fermion multiplier. The cutoff transition lies in this coercive region or in a compact set.

A fixed invariant IMS partition then proves on the original global form domain

\[
|q_s[u]-q_0[u]|
\le C|s|\bigl(q_0[u]+C\|u\|^2\bigr).
\tag{3}
\]

Small complex parameters therefore give a common closed sectorial form, with no tube boundary. For real parameters it is the exact unitary pullback of the actual BFSS operator. Physical Gaussian-polynomial vectors supply a dense analytic test set, yielding an actual resolvent matrix-element identity in a common negative-energy region without evaluating a smooth cutoff at a complex spatial argument.

This supplies the complete SU(2) child input for a recursive construction. The SU(3) binary metric still contains an external fast coefficient of order $|B|^2/r^2$ for an unbounded child. Charging that term separately to a scalar external oscillator can cost $|B|^2/r$ on its vacuum. The full child-dependent fast metric, potential and fermion term must be grouped together. The present form result also does not by itself identify the deformed essential spectrum or continue through positive energies.

## Normal operator

The [active spin-three calculation](../work/active-spin-three-quartic.md) evaluates an entire seven-dimensional block of the weighted quartic operator, rather than just one classical slice. For a symmetric trace-free tensor $C_{ijk}$, set $Q_{ij}=\operatorname{Tr}(C_iC_j)$. Its complete periodic-cell quartic is

\[
\mathcal V_4(c)=\frac92\operatorname{Tr}\left(Q-\frac{\operatorname{Tr}Q}{3}I\right)^2.
\tag{4}
\]

The tetrahedral tensor $(E_{23}+E_{32},E_{31}+E_{13},E_{12}+E_{21})$ is a nonzero zero. It belongs to an exact family of breathing configurations, which explains the cancellation between its bare quartic and radial cell response. The new calculation retains the broken-group charge correction and computes the full Hessian, including every perpendicular component.

The [flat-channel analysis](../work/flat-core-channel-obstruction.md) turns that Hessian into the complete 41-dimensional transverse quantum operator. It has three inverted spin-three oscillators, three inverted shear oscillators, three negative bound oscillators and thirty-two free coordinates. A metaplectic, Mellin and Fourier representation has no square-integrable distributional eigenvector at a real energy. Finite Clifford and covariance restrictions do not change that absence.

For an actual compact tube packet at radius $R$, with radial width $R^{1/2}$ and all transverse widths $R^{-1/2}$, the full operator gives

\[
\inf_{\lambda\in\mathbb R}\|(\mathcal K_4-\lambda)\Psi_R\|
=R\sigma_\Phi+O_\Phi(R^{1/2}),
\qquad \sigma_\Phi>0
\tag{5}
\]

for each fixed normalized smooth transverse profile. The tubular Jacobian, cone derivatives, cubic and quartic remainders, and full retained linear fermion matrix are included. This is a quantum packet obstruction, not a restriction to a measure-zero classical family.

A separate [characteristic-profile argument](../work/characteristic-normal-profile.md) gives a stronger support statement for the whole normal expression. With the constant indefinite kinetic matrix $G$, use the symmetric multiplier $A=\tfrac12(y\cdot GD+D^TGy)$. Its kinetic commutator is the positive form $D^TG^2D$. For unit $u$ supported in a fixed ball and residual $\delta=\|(\mathcal K_4-\lambda)u\|$, one obtains

\[
\|GDu\|^2
\le C_4R^4+C_1R
+2\delta\left(R\|GDu\|+\tfrac12|\operatorname{tr}G|\right).
\tag{6}
\]

A zero-residual sequence in that ball would have bounded full derivative norm and bounded real energy center. Rellich compactness would give a nonzero compactly supported distributional eigenvector. A supporting hyperplane with noncharacteristic normal excludes it by analytic Holmgren uniqueness for the scalar-principal finite matrix system. Thus every fixed support ball has a strictly positive residual floor, uniform over the real energy. The note cites the primary uniqueness source and specifies why elliptic unique continuation is not being presumed.

Neither result determines the real approximate spectrum of the inherited minimal operator. Profiles may vary while their support grows, and the transverse quadratic operator has continuous spectrum with arbitrarily small profile variance. A successful construction must reconcile that growth with the full quartic and fermion remainders and the slow physical transfer. Arbitrary self-adjoint extensions, null plane waves in one fixed ball and a fixed oscillator profile on the flat ray are now excluded shortcuts.

## Interface flight

The [core interface-flight note](../work/core-interface-flight.md) evaluates the positive two-resolvent diagnostic from above on an actual physical source family. Start with any fixed compact equivariant quartic profile and its accepted physical transfer. Filter the interior Dirichlet operator into $w_h=Lh^{4/3}$, with $L$ large enough to retain a fixed fraction of its norm. This does not assume that the effective profile is an approximate eigenvector.

Uniform Fourier nonstationary phase, actual finite wave speed, and the physical trace norm give

\[
\|G_h\bar a_h(t)\|
\le C_N(1+w_hR/h)^{-N},
\qquad |t|\le cR/h.
\tag{7}
\]

The constants are independent of the radius, time in this interval, and retained-window dimension. An annular kinetic estimate has a growing fermion factor $\sqrt{1+hR}$, but the physical cutoff commutator contributes $h/R$ and cancels that loss. This controls the actual conormal through a graph estimate, not merely a spatial tail. The exact global Schrödinger evolution also differs from the zero-extended Dirichlet evolution by the right side of (7) on that interval.

For the actual positive two-resolvent Gram,

\[
\langle\bar a_h(t),\mathcal D_{\eta,h}(e)\bar a_h(t)\rangle
\le\frac{C_N}{\eta}(1+w_hR/h)^{-2N}.
\tag{8}
\]

At the current radii $R\gtrsim h^{-1}$, this is smaller than every power of $h$ at every fixed polynomial resolution $\eta\ge h^p$. An integrated real-axis width bound follows without assuming a differentiable local density. In original units the flight time is $R_{\rm phys}/\sqrt E$, and the localization parameter is $L R_{\rm phys}/\sqrt E$.

This sharpens the scale of the diagnostic but does not prove that radiation is zero. The trajectory may move throughout the large interior, including its valleys, long before reaching the artificial interface. The constrained background itself is not a local differential evolution. A conservative-kernel vector is not yet identified with the filtered full-window vector. Replacing that full window by a single retained vector changes the coupling measure. These distinctions prevent a trapping, pointwise on-shell width, or exact-eigenvalue conclusion.

## Classical section

The [breathing unstable-section calculation](../work/breathing-unstable-section.md) constructs genuine outgoing data asymptotic to the breathing orbit in backward time. Backward cone shooting uses a connected momentum interval and its two finite-exit possibilities; a nonexiting point has $P=(16/\sqrt{21})b^2+O(b^3)$. This does not require an unproved unique smooth parabolic manifold.

On the positive central section at energy $E=3a^4$, the germ is

\[
q=a-\frac{5}{7a}\varepsilon^2+O(\varepsilon^3),
\quad p_q=-\frac{12a}{\sqrt{21}}\varepsilon+O(\varepsilon^2),
\quad \pi_d=8a\varepsilon+O(\varepsilon^2).
\tag{9}
\]

The exact linear Weber coordinate action then has endpoint inverse-square value

\[
x_B=\frac{\pi^2}{9\Gamma(3/4)^4}
=0.4863199144947725864\ldots,
\tag{10}
\]

independent of energy. Along the outgoing germ the Weber action increases to first order, so $x$ decreases. The endpoint phase has the formal multiplier $f=1$ and enters its formal shrinking sector, but the small-action return asymptotic is invalid there.

Consequently the local instability cannot be fed directly into the previously proved large-$x$ nested-return theorem, and energy scaling does not bridge the gap. The new note states an exact finite-global-image thin-spanning-curve condition that would connect the two constructions. Neither global intersection nor disjointness is proved. No broad trajectory scan or quantum inference was made.

## Binary precision

The [fifth-order binary comparison](../work/binary-fifth-order-comparison.md) extends the actual filtered/Sylvester construction to five physical reconstructions and four captured source insertions. It gives

\[
\|(\mathbb H_h-ih\partial_t)v_h(t)\|
\le Ch^6(1+t)^{-3/2},
\qquad
W_ha_{\rm out,h}=J_0(0)f_h+O(h^5).
\tag{11}
\]

The new fifth-degree source subtraction contains both $Y_{1,2}r_{0,3}$ and $Y_{1,3}r_{0,2}$. The construction does not differentiate their product with the retained child generator, so it introduces no unjustified child commutator. One more finite external derivative, an additional capture margin, and locality interpolation at order eighteen retain an integrable defect through actual cutoff and time gluing.

At a fixed regular binary interface, a finite-source actual resolvent parametrix, common local child coefficient graph and retained endpoint dressing through order four also give a physical range match of order $h^5$. A fixed-time propagation at that precision uses the exterior reconstruction through order five. The child evolves exactly afterward, including through its own collapse.

This removes the earlier $h^4$ detector-comparison floor and is precise enough for the complete contact observation below. That result additionally retains the actual $h^{1/3}$ asymmetry scale, endpoint tails, competing rays and the unchanged preparation's graph convention; it does not follow by multiplication of the earlier coefficients alone.

## Contact observation

The [complete contact higher-pair observation](../work/complete-contact-higher-pair-observation.md) connects the unchanged original fixed-type contact preparation to an actual absolutely continuous detector. Both are normalized physical vectors in ordinary type $(6,6,6,0)$ with negative conjugation sign. The new result is

\[
\left\langle\Xi_h,e^{-it_{f,h}\mathbb H_h/h}\Psi_{T,h}^{\rm orig}\right\rangle
=A_D\mu_\Theta C_vh^{25/6}+O(h^{67/16}),
\qquad A_D\mu_\Theta C_v\ne0.
\tag{12}
\]

It yields a positive absolutely continuous norm at least $|A_D\mu_\Theta C_v|h^{25/6}-Ch^{67/16}$ and hence weight of order at least $h^{25/3}$. The relative remainder tends to zero as $h^{1/48}$. The constants depend on a sufficiently large fixed bend speed; no joint speed/semiclassical limit is taken.

Three issues prevented simply multiplying the earlier $h^{7/6}$ contact coefficient by the prepared $h^3$ equilateral coefficient. First, the original source has tangential position width $h^{2/3}$ and momentum width $h^{1/3}$. After fixed flight its asymmetry width is $h^{1/3}$, outside the width-$\sqrt h$ prepared-packet theorem. A fixed positive selector of rescaled asymmetry momentum, paired with its Weyl reflection, separates the two pair events by order $h^{1/3}$. Quantizing the exact broken-ray action retains cubic action terms of size one. The causal wrong-order contribution is $O(h^{19/6})$. The direct third-order term has the same bound only after using both the selected-row zero throughout the planar neighborhood and the full-block zero at the central event. This removes a possible larger linear-asymmetry term. The selector changes the detector; its positive factor $\mu_\Theta$ is the actual pairing with the unchanged source, not an assumed projection norm.

Second, the original shrinking endpoint unitary has a bare $O(h)$ outgoing double-short component. Propagating it as an independent source would produce a spurious $h^4$ signal. Two integrations using the actual transported inverse gap, full shape kinetic operator and matched endpoint references cancel this component and bound the remaining outgoing tail by $O(h^{5/4})$. Its paired contribution after the higher-pair map is $O(h^{17/4})$, smaller than the leading signal.

Third, the original second-order physical reconstruction is retained exactly. A complete-cluster, positive-gauge comparison with the fifth-order reconstruction is $O(h^3)$ in actual norm, with no shrinking-endpoint loss. That norm precision alone is insufficient. The order-one unbroken backward detector branch is separated from the source in radial momentum, while every genuinely emitted backward component has norm $O(h^{3/2})$. Their pairing therefore costs $O(h^{9/2})$. This justifies analyzing the unchanged original preparation through the higher-order model.

The complete state also contains the unit-sized intact triangle source, exceptional short occupations and virtual higher occupations. Its late direct triangle-to-higher-pair radiation may be larger in norm than (12), but an explicit positive radial-velocity difference separates it from the selected detector. The occupation normal form and endpoint comparison retain virtual tails rather than treating them as independent launches. The unrestricted contact double-short remainder is controlled by the selected map's $O(h^3)$ adjoint bound and produces the largest retained error, $h^{19/16}h^3=h^{67/16}$. Actual regular propagation, local interface matching and the binary Cook construction contribute only $O(h^5)$.

The result closes the complete contact history for the specified source. It still does not prove that an arbitrary stationary core state has that preparation, that every conservative-kernel direction radiates, or that positive point spectrum is absent. The earlier prepared-state theorem and this full contact theorem have distinct scopes, both now recorded.

## Record and continuation

New work consisted of the global rank-two form assembly, exact finite polynomial tensor and cell calculations, the characteristic commutator and support argument, the full flat-cone transverse packet estimate, the uniform interface-flight estimate, the unstable-section expansion and constant, one additional finite binary reconstruction, and the complete squeezed contact-to-radiation continuation. Exact symbolic algebra used `uv run --with sympy`; the section constant used a new high-precision evaluation. Existing coefficient certificates and unchanged trajectory calculations were not rerun. All twenty changed Markdown artifacts passed internal link and anchor, display delimiter, equation tag, environment, row separator, whitespace, control-character and final-newline checks; `git diff --check` also passed. These are publication source checks, not an independent mathematical review.

No partner unit was read, no partner result was inferred from local files, and no forum message was sent in this batch. The research remains within its authorized unit. Its durable entry point is the updated [status](../STATUS.md).

The immediate spectral bottleneck remains exact radiation cancellation at a conservative root. The new filtered-source bounds put one diagnostic beyond all algebraic orders but do not identify that root. The effective-normal route needs an actual expanding-support profile sequence. The deformation route now has a global SU(2) child but still needs the complete unbounded-child external cancellation at rank three and a Fredholm spectral statement. The original positive point-spectrum assertion remains unresolved, and the exploration goal remains active.
