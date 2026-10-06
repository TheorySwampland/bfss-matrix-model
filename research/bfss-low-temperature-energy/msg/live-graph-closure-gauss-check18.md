# Physical Gauss closure independent check

## Disposition

**PASS.** This independent check read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [physical closure task](live-graph-physical-closure-task18.md), and [Gauss closure note](live-graph-closure-gauss18.md), including all 22 numbered displays and the final domain clarification. The committed slice, graph form, graph shift, and frozen heat theorem were treated as fixed inputs. The exact full-Fock Casimir in equation (7) was already independently passed; this check verifies its use rather than reopening that calculation. Separate narrow checks independently confirmed the matrix solve and kinetic split, and the covariance/localization/domain argument.

The proved endpoint is an exact first-order Gauss completion, its charge-only kinetic allowance, and a closed physical coherent comparison with the full reduced graph supercharge. The note does not identify that graph form with the frozen normal-fiber operator or establish a finite physical heat estimate. No frozen source, status file, journal, or commit was edited.

## Ordered Gauss solve

Equations (1)–(6) use the actual slice variables and uniform actual gap and cap bounds. The full map \(O_X\) is defined on every color generator; its restriction to fast input is used only for \(R_D,M\) and the solved part of Gauss. Thus the remaining original constraints and orbit-return conditions are still imposed on the physical image \(\mathcal M\).

The sign of the physical relation is correct: with \(P=-i\partial\), the orbital generator is \(-O_X(k)\cdot P\), so singlet equivariance gives \(O_X^*p=\mathsf C f\). The intrinsic tangent relations are

\[
p_N=\pi_Yf,\qquad \pi_Bf=p_S+Cp_L.
\]

After restriction to fast generators and left multiplication by \(\Omega^{-1}\), normalized Gauss reads

\[
(I+M^*R_D)p_L+M_S^*p_S+M_N^*p_N
=\Omega^{-1}\mathsf C_Ff.
\]

Since \(C=\Pi_{\rm diag}M\) has slow output, \(M_S^*C=C^*C\). Substitution therefore gives

\[
V^*p_L
=\Omega^{-1}\mathsf C_Ff-M_S^*\pi_Bf-M_N^*\pi_Yf.
\]

The inverse in (6) must consequently be \(V^{-*}\), as stated. Neither \(V^{-1}\) nor a reordered inverse-frequency expression would be equivalent. Every coefficient remains on the left of its displayed momentum. These are identities for first-order actions on the physical core, not declarations that the separate reduced momenta are self-adjoint. Coefficient derivatives would be required when expanding any adjoint square.

The uniform condition \(v=1-a-c^2>0\) gives \(\|V^{-1}\|\le v^{-1}\). Its estimate uses bounded off-diagonal amplitudes and the actual lower gap, with no upper fast-frequency assumption.

## Charge allowance and exact normal coefficient

The decomposition (8) retains both differential terms in \(\mathcal L_0\). Using the already checked total Casimir, the charge part obeys

\[
\frac{\|Cb_Ff\|^2+\|b_Ff\|^2}{2N}
\le\frac{1+c^2}{2Nv^2r^2}
\sum_{u\in F}\|C(t^u)f\|^2
\le\frac{12(N^2-1)(1+c^2)}{v^2r^2}\|f\|^2.
\]

This verifies the physical factor and constant in (9). No commutation between charge components is needed. The factor \(12(N^2-1)\) comes from dividing \(24N(N^2-1)\) by the kinetic normalization \(2N\).

Orthogonality of the slow, normal, and longitudinal ambient sectors gives the exact kinetic identity (10). Its slow/longitudinal pair is the sum of

\[
\bigl(\pi_Bf-C\mathcal L_0f,\mathcal L_0f\bigr)
\quad\text{and}\quad
\bigl(-Cb_Ff,b_Ff\bigr).
\]

Young's inequality applied only to that pair yields the coefficient \(1-\varepsilon\) and loss \(\varepsilon^{-1}-1\) in (11). The separate normal term \(\|\pi_Yf\|^2/(2N)\) retains coefficient one. At bounded amplitudes and large gap, the stated \(O(N^2/r^2)\) allowance for fixed \(\varepsilon\), or \(O(N^2/r^{3/2})\) for \(\varepsilon=r^{-1/2}\), follows. The positive differential orbital term still contains normal and slow momenta and is not replaced by a Casimir.

## Supercharge and coherent localization

Equations (12)–(15) reconstruct the full ambient momentum before contraction with the original Clifford coefficients. The order of that Clifford contraction and \(\mathsf C_F\) is retained. The full reduced physical supercharge maps the physical core into the physical image, whereas the graph column obtained by subtracting \(W_{\rm err}\) need not preserve that image. The latter is correctly treated as a map into the ambient weighted sixteen-column space.

The Haar step localizes the invariant full-supercharge density. It does not presume that a fixed graph remainder is invariant. The moving-frame multiplication column (16) is defined only inside the injective chart, where the coordinate representation is unique. Gauge covariance of the full supercharge then proves (17), and its Haar-weighted angle integral is exactly the weighted slice column norm. No global graph subgroup or globally equivariant graph projection is needed for this step.

The accepted [graph form](../work/sparse-root-graph-form.md) gives the exact bounded-column identity (18), with the orthogonal error sectors \(SC_{BY}\) and \(FC_{YY}\). Applying

\[
\|u+z\|^2\ge\theta\|u\|^2
-\frac{\theta}{1-\theta}\|z\|^2
\]

to the full sixteen-component column gives (19), with precisely \(\theta/(1-\theta)\) times \(N^2(2\Delta\sigma^2\tau^2+\tau^4)\). The mass remains \(Nm^2(|B|^2+|Y|^2)/2\), with coefficient one. The construction does not apply a supercharge to a cutoff-multiplied state or integrate by parts against the localizer, so no IMS term arises at this stage. It also does not substitute the graph potential into the earlier projected kinetic form.

For \(\tau=L/\sqrt r\) and \(\theta=1-r^{-1/2}\), the normalized scalar error is at most \(2\Delta\sigma^2L^2/r^{1/2}+L^4/r^{3/2}\). This verifies the stated scale on bounded graph and amplitude data.

## Density and translation ordering

Equation (20) has the correct sign. Scalar conjugation by \(W^{1/2}\) gives

\[
W^{1/2}(-iD_A)W^{-1/2}
=-iD_A+\frac i2D_A\log W.
\]

It must be inserted into every ordered momentum, including the occurrences inside \(\mathcal L\); the note does so. The equality is a first-order transport identity and supplies no independent bound on the density drift.

For \(Z=Y+s(B)\), the chain rule gives the positive affine term \((\nabla_B^{\rm nor}s)^*P_Z\) in (21). The local normal-frame expression \(D_B=\partial_B-(A_By)\cdot\partial_y\) indeed changes its translation coefficient to \(\partial_Bs+A_Bs\). All coefficients, superpotential columns, the cap, and the mass are evaluated at \(Y=Z-s(B)\). If density flattening follows translation, its horizontal derivative is the full translated lift acting on \(\log W_s\). No connection or half-density term is counted twice.

## Closure and boundary

The original physical column is defined by closure of its invariant compactly supported smooth Dirichlet core. On the bounded invariant domain, its squared norm divided by sixteen equals the physical massless Hamiltonian form, and the polynomial multiplication potential and regulator are bounded. Its graph norm, after a scalar norm shift, is therefore equivalent to the physical invariant Dirichlet \(H^1\) norm.

The exact isometry transports that closed column to the physical image. Equation (18) makes the graph-error column a bounded perturbation from this image into the full weighted column codomain. The reduced graph column is consequently closed on the same physical domain with equivalent graph norms, even though its output need not satisfy the physical cocycle. This proves the stated core-to-closure passage without a separate derivative bound on \(W\).

The maximal weighted weak-graph realization on the whole slice is closed by local distributional convergence, with a dense compact smooth domain. The physical image domain lies inside it by the core identity and graph convergence. Thus min–max gives the extended trace inequality (22), with exponent \(\beta\theta\mathcal E_{\rm err}/(1-\theta)\), the retained coefficient \(\theta\), and unscaled mass. No finiteness assertion is made for that trace.

The remaining boundary is correctly stated. The charge-only kinetic estimate does not control the entire Clifford-contracted Gauss correction (15) or its cross terms with the retained column. Its slow and normal differential terms remain present. The maximal weighted graph domain is not automatically the zero-extended moving-cap Dirichlet domain. Identifying the new physical graph form with the accepted frozen interacting fiber operator still requires the genuine density, domain, and complete reference comparison. The lemma resolves the exact Gauss and coherent-form step while leaving those further tasks open.
