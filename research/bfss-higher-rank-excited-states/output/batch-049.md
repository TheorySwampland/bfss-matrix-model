# Research batch 049

Date: 2026-10-16. The assertion that the positive point spectrum is unbounded at every fixed rank $N\ge3$ remains **unresolved**. This batch establishes an actual forced response at a fixed small physical phase-space section, closes the all-rank bulk source estimate, and proves comparable-scale SU(4) refinement matching. It also gives a polynomial SU(2) point-band budget and an exact zero-charge recurrent torus of the full scalar normal dynamics. None of these results constructs a new parent eigenvalue or excludes all such eigenvalues. The new deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The preceding goal turn made substantive progress and was published as [batch 048](batch-048.md). This batch retains the supplied source authority, the complete physical Clifford modules, and the distinction between an actual physical response and a normal-model boundary condition.

## Fixed-section physical response

Put $\varepsilon=h^{1/3}$, $E=\varepsilon^{-4}$, and $T_h=E(P_h-1)$. Keep a fixed nonreal original-energy offset $z=x+i\eta$, $\eta>0$, and the same compact forced source $F_h=I_hf_*$ used by the growing-detector theorem. The exact outgoing eikonal, complete transverse Hessian, and full central finite-fiber transport now produce an actual stationary connecting tube from $r_0=\varepsilon L$, $L=h^{-1/30}$, to one fixed small radius $\delta>0$ in the physical canonical chart.

The new periodic metaplectic calculation averages the full symplectic transverse matrix, including its flat and mixed blocks. The full flat correction has entry size $r_0^2+r_0^3/\varepsilon$, which is larger than the massive correction but has vanishing physical longitudinal cost. The complete finite-fiber mean is retained. Exact Bohr/Maslov and Clifford orbit transport remove the constant order-$h$ core term; the remaining central coefficient starts with $hr\overline F_1$. An unresolved constant order-$h$ matrix would invalidate the derivative estimate, so its absence is an explicit input of the construction.

The first mixed-cubic Duhamel interaction and its fast-angle integration by parts give the required longitudinal derivatives as well as the earlier transverse estimate. The compact physical periodic generator has an exact unitary quantization. Its differentiated comparison with the old first correction controls the complete entry current, including the noncommuting linear Clifford primitive. The old and new packets share the leading forced $c^2w$ evolution throughout the entry collar; their remaining amplitude error is $O(L^{-1})$, rather than the insufficient $O(L^{-1/2})$.

The resulting physical tube $V_h$ satisfies

$$
(T_h-\overline z)V_h=-J_{{\rm entry},h}+J_{\delta,h}+e_h,
\qquad
\|V_h\|=O(L^{-1/2}),\quad \|e_h\|=o(1),\quad
\|J_{\delta,h}\|\le C_\delta\varepsilon^{-1/2}.
\tag{1}
$$

The whole physical resolvent has norm at most $\eta^{-1}$. Its exact Green identity transfers the previously positive unnormalized entry pairing to the outer source. Thus, for the normalized source $\widehat F_h$ and the orthogonal projection $\Pi_{\delta,h}$ onto the actual physical probe,

$$
\boxed{
\|\Pi_{\delta,h}(T_h-z)^{-1}\widehat F_h\|
\ge c_{\delta,z}h^{1/6}=c_{\delta,z}E^{-1/8}.
}
\tag{2}
$$

The estimate is uniform over the actual finite occupation, superspin, and carrier selections. It reaches a fixed small phase-space section, extending the former shrinking-neighborhood result. The probe need not have sharp configuration-space annular support after the graph FIO. This is a forced response at fixed $\eta>0$; it does not determine the subsequent reflection, net escaping flux, a real-axis width, or the original radial-bump column's boundary pairing.

Derivation: [physical stationary detector](../work/nonlinear-stationary-physical-detector.md), [periodic metaplectic transport](../work/periodic-metaplectic-flux-transport.md), [unitary entry comparison](../work/unitary-quartic-entry-comparison.md), and [physical Green gluing](../work/stationary-outgoing-green-gluing.md).

## Actual compact-frame choice

The allowed compact high-angular profile can be chosen to have either zero or nonzero boundary response at a prescribed nonreal normal energy, while preserving exactly the original finite active leading-selection set. This makes source choice an actual part of the problem.

For the original profile $\phi_0$, the compact polynomial profile $\phi_d=[(K-x)^2+\eta^2]\phi_0$ has zero projection onto both conjugate deficiency spaces in every active selected quotient. A new finite higher periodic preparation controls three centered Hamiltonian powers; it is not an assumption about the old preparation's higher moments. Applying $p_z(T_h)=(T_h-z)(T_h-\overline z)$ to that prepared compact vector gives an actual physical complete frame $J_h^d$ for which $(T_h-z)^{-1}J_h^d$ is exactly compactly supported. The exact matrix Schur identity

$$
(B_h^d-z)^{-1}\mathbf F_h^d
=J_h^d-(T_h-z)^{-1}J_h^d
\bigl[(J_h^d)^*(T_h-z)^{-1}J_h^d\bigr]^{-1}
\tag{3}
$$

then gives an exactly compact response of the entire complementary background coupling at that chosen nonreal energy.

Conversely, one common compact truncation $\phi_b=\zeta_R(K-z)U$ of the outgoing fourth-jet packet supplies a positive boundary pairing in every active selection. The actual complete-frame Schur identity transfers it to the new frame's background coupling, with a uniform lower bound detected by finitely many actual compact physical probes. This profile can be exactly the source in (2), with the same original transfer and finite selection. The completed frame remains microlocal at the breathing base, so its overlap with the fixed-section probe is $O(h^\infty)$. The same Schur identity therefore gives an actual background response of at least $c\eta h^{1/6}-O(h^\infty)$ at that fixed outgoing section. The construction retains the whole frame and the actual background resolvent; it selects no normal self-adjoint extension. The originally fixed radial bump is not evaluated by either profile change. Exact compact response at a parameter-dependent nonreal point also says nothing by itself about a real conservative zero.

Derivation: [compact-frame boundary profile choice](../work/compact-frame-boundary-profile-choice.md).

## Fixed-rank source and nested neck

For every fixed proper partition, the actual true-normal retained supercharge has the improved bound

$$
\|(J^*Q_\alpha J-S_\alpha)f\|
\le C\bigl(\|r^{-3}\kappa f\|+
\|r^{-3}\nabla f\|+\|r^{-5/2}f\|\bigr).
\tag{4}
$$

The leading orbit-spin scalar contraction cancels the exact half-density derivative even for noncommuting children. The remaining covariance coefficient vanishes on every commuting root, including internal off-diagonal slow colors. The complete bracket, normal connection, and Berry inventory supplies the remaining vanishing premise for the curvature estimate. Triangle terms and the full child Clifford modules are included.

Combining (4) with the original eigenvector's complementary reconstruction proves the actual $5/2$-weight bulk source estimate. For an eigenvector charge orbit $\zeta_I$, extraction $L=J^*\tau$, defect $F_{\alpha,I}=S_\alpha L\zeta_I-LQ_\alpha\zeta_I$, and cutoff source $N_{\alpha,I}=J^*[Q_\alpha,\tau]\zeta_I$,

$$
\boxed{
\sum_{\alpha,I}\|r^{a+5/2}(F_{\alpha,I}-N_{\alpha,I})\|^2
\le C_{N,M,a}\sum_I\|\rho^a\zeta_I\|^2,
\qquad 0<E\le M.
}
\tag{5}
$$

It holds on complete child graphs, without angular, child-energy, point-spectrum, or threshold-distance restrictions. The unrestricted channel regularizer preserves this gain. Slow conic and shape cutoff sources remain explicit; (5) does not silently assign them the same weight.

In the comparable-scale SU(4) $3+1\leftrightarrow2+1+1$ collar, the nested and direct actual extractions now match in the full $H_2+T_{18}$ graph by $O(R^{-3/2})$ on the original eigenvector charge orbit. Their leading shared-cutoff charge sources cancel up to $O(R^{-5/2})$. The calculation retains the actual positive-overlap phase difference, inner fast complement, and scalar IMS term. The complete Hamiltonian neck current with weight $R^b$ is bounded by $CR^{b-1}n_R^2$, hence is summable at linear weight.

The remaining SU(4) gap is an explicit deep nested interior. If $1\ll L=|x|\ll R=|y|$, the inner bulk source has only $L^{-5/2}$ decay; assigning it the total-center $R^{5/2}$ source weight loses $(R/L)^5$ after squaring. A positive SU(2) point energy can also occur as a threshold inside the continuous SU(3) child sector, where the child center kinetic current tends to zero. The corresponding eighteen-dimensional product threshold has favorable free division, but an actual multiscale interacting equation or weighted current must connect it to the coarse $H_3+T_9$ coefficient. The comparable-scale collar does not make that identification globally. No SU(4) first-moment or point-finiteness theorem follows yet.

A separate exact scalar binary calculation checks the leading static Schur coefficient for every $N=n+m$. With $I=2nm(n+m)$, the Born--Huang, quartic, and virtual Yukawa terms are $(9/2)I/r^2$, $(7/2)I/r^2$, and $-8I/r^2$; the gauge and density contributions sum to zero. Thus the complete coefficient vanishes on the full slow Clifford module. This statement is at zero child matrices and zero slow momentum, not a uniform dressed-channel remainder.

Derivation: [retained supercharge](../work/fixed-rank-retained-supercharge.md), [bulk threshold source](../work/fixed-rank-bulk-threshold-source.md), [SU(4) refinement neck](../work/su4-refinement-neck-current.md), and [scalar binary Schur cancellation](../work/scalar-binary-schur-cancellation.md).

## Point-band energy budget

The actual SU(2) positive point spectrum has a fixed positive floor by its established finite count below every ceiling. Quantitative free-shell division costs only $(1+\Lambda)^{1/2}$. Using the actual complementary reconstruction with inner radius $C(1+\Lambda)$ and the polynomial transverse spectral estimate gives, for every fixed $q\ge0$,

$$
\boxed{
\|\rho^q\psi_E\|\le C_q(1+E)^{q+1}\|\psi_E\|,
\quad N_{\rm p,+}(\Lambda)\le C(1+\Lambda)^{54},
\quad \|\rho^qP_{(0,\Lambda]}^{\rm p,+}\|
\le C_q(1+\Lambda)^{q+28}.
}
\tag{6}
$$

The count uses compact spatial localization and an explicit ambient 27-dimensional Dirichlet kinetic count before summing individual eigenvectors. All multiplicities and low ordinary types are included. In particular the child $3/2$ moment and its adapted current on this point band are at most $C(1+\Lambda)^{59/2}$. The fixed ground-space estimate can be added for that weight. There is no positive-eigenvalue spacing hypothesis.

This closes the formerly qualitative low ordinary point-band factor. The continuous-child time average still has no upper-energy rate, so the unrestricted SU(3) weighted point-projection budget and the global sharp-energy comparison jet remain open.

Derivation: [SU(2) point-band energy budget](../work/su2-point-band-energy-budget.md).

## Binary source and return

The same prepared comparison, all four retained histories, and the completed defect $\mathcal F_h^\sharp=O(h^6(1+t)^{-3})$ remain fixed. A separated-compression Sylvester identity and the actual local covariant commutator give a potential two-power high-output filter gain. The transfer from a bounded drift clamp to the global laboratory spectral filter is still a specified unproved localization step; the global gain is not claimed. The existing finite dynamical columns do have their corresponding laboratory intertwining identity with the actual collar errors retained.

An exact nonlocal radial integration by parts now controls the common derivative $\partial_E+\partial_{E'}$ without dividing by child-energy differences or setting the two energies equal. Both inner Cauchy contributions survive. The actual Feshbach resolvent and reconstructed source retain closed, threshold, and complementary channels. After global matching, the remaining derivative contains the full source-specific term

$$
T_E'M_E^{-1}e_f-T_EM_E^{-1}M_E'M_E^{-1}e_f
+T_EM_E^{-1}(\partial_E+\partial_{E'})e_f.
\tag{7}
$$

The exterior polynomial budget does not bound this whole expression. Point-state pole residues vanish in its complete radiation product, but this gives no uniform derivative bound near every matching energy.

The complete physical core impedance map gives the exact residence identity $-ihR_i^*R_i'=P_i^*P_i$. Once the actual local reconstruction is supported outside the chosen interface, its compact exterior source has a correlated temporal derivative, $\mathcal J_Eq=(E-ih\partial_t)\mathcal J_Ev_{\rm loc}$. Integrating it retains that interval's prepared endpoint; it does not cancel the core residence contribution or bound an integral of graph norms. The earlier interval retains its actual interior forcing and both interface rows. Normalization by the original incoming extractor replaces the finite matching denominator by the source-dependent $M-\eta T$ and leaves the component in the extractor's kernel. These are actual source identities, not arbitrary-source counterexamples.

The complete incoming-port range test also retains a shared principal-value conormal response, beyond the outgoing-minus-incoming resolvent jump. For a compact source whose complement connects the complete interface to infinity, exact membership in that incoming range forces zero core forcing and radiation by elliptic Cauchy uniqueness. The same late local reconstruction has wave-operator pullback norm at least $1-Ch$, so this exact factorization fails on a positive-measure energy set for that reconstruction. This does not evaluate the smaller completed defect, select its prescribed energy, or give a quantitative approximate-factorization estimate.

The outstanding bridge is still $\int\|T_K\Pi W_h^*\mathcal F_h^\sharp(t)\|dt\le Ch^6$, or a sufficient source-specific substitute. No polynomial loss for this full wave-operator graph has been established. Increasing a finite exterior reconstruction order cannot be assigned a compensating exponent until that loss is controlled.

Derivation: [two-energy cutoff](../work/binary-two-energy-cutoff.md), [nonlocal radial graph matching](../work/binary-radial-graph-matching.md), and [source return and residence](../work/binary-source-return-dwell.md).

## Recurrent normal dynamics

The full scalar quartic Hamiltonian has an exact invariant subsystem with one spin-one vector and one occupied perpendicular spin-two column. In canonical coordinates it is

$$
\mathfrak h=\tfrac14(|p_B|^2-|p_y|^2)
-k|y|^4-2k|y|^2|B|^2+\beta|B|^4.
\tag{8}
$$

Set $\nu=\sqrt{1+\beta/k}-1$. Circular motions with $|y|^2=\nu|B|^2$ and frequency ratio $\sqrt\nu$ give $T=V_4=0$. A specific spin-two plane makes the opposite-sign kinetic color moments cancel exactly; the perpendicular spatial moment also vanishes. The resulting periodic or quasiperiodic torus is a genuine recurrent zero-energy set satisfying the leading physical moment constraint. Homogeneity places such tori at arbitrary radius $R$ with momentum of order $R^2$.

This rules out a smooth bounded classical observable with strictly positive Hamilton derivative on the whole physical zero-energy set. It does not rule out a quantum estimate using instability and uncertainty. The two restricted radial directions are analytically elliptic. A new numerical integration of the actual unused-spatial variational equation finds three hyperbolic multiplier pairs in each of five copies; those modes satisfy the linearized physical moment constraint. This is a diagnostic, not an interval-certified full stability result. The exact recurrent torus itself does not depend on that numerical calculation.

At the natural quantum scale $h=R^{-3}$, an original residual $o(1)$ requires scaled error $o(h^{4/3})$. Classical recurrence alone does not construct such a full-Clifford, minimal-domain approximate vector. The new bounded-commutator identity retains the entire matrix term, while the recurrent invariant measure obstructs its simplest strictly positive classical premise. No global residual gap or quantum Weyl sequence has been obtained.

Derivation: [zero-charge recurrent torus](../work/zero-charge-recurrent-torus.md), with its new [diagnostic script](../work/zero-charge-recurrent-torus.py) and [recorded output](../work/zero-charge-recurrent-torus.txt).

## Remaining decision

The fixed-section response now supports investigation of the actual subsequent nonlinear return, with its complete Cauchy data and full finite fiber. The permissible profile choice connects a source-specific response to a complete compact-frame background, while the original radial-bump pairing remains a separate question. A real-energy conservative zero and its radiation still have not been evaluated.

For higher-rank localization, the next obstruction is the deep nested threshold sector, rather than the already closed bulk or comparable-scale neck. For the binary sharp-energy route, it is the source-specific global return/residence graph, rather than another formal exterior coefficient. For the normal minimal-domain route, the exact zero-charge recurrent set makes the natural-scale quantum trapping problem concrete. Each is still capable of changing the exact parent point-spectrum decision; none can be replaced by a qualitative spectrum or an unevaluated matching inverse.

## Publication record

All research writes are confined to this unit and temporary locations. The supplied authority remains unchanged, and the partner's local work was not used. All delegated branches finished. No unchanged numerical certificate was rerun; the new Floquet equation was computed once and its numerical status is explicit. The 20 changed artifacts comprise 18 Markdown files, one diagnostic Python script, and its recorded output. They passed local-link and anchor, equation-tag, display and environment, syntax, control-character, newline, and whitespace checks as applicable. The final summary edits received a targeted check with the other artifact hashes held fixed. These source checks do not constitute mathematical review. The assertion remains unresolved and the exploration goal remains active.
