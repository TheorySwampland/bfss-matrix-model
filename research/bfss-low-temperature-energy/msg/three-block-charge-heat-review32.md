# Three-block charge-heat review

**Verdict: pass.** Lacia read every paragraph and checked all 25 numbered displays of [the source](three-block-charge-heat32.md), including the hypotheses, complete form domains, full edgewise connection, original interactions, heat assembly, unordered exchange, and final scope. No mathematical correction is required.

The frozen source SHA-256 is be1c01f7bfb292f754d24f080895c2c10d7bcf13cda589d7c8a779261d22c4e2. Its final changes record the audit provenance, specify the shell range \(j\ge0\), and state the temperature interval \([\beta_-/2,\beta_+]\) used in the energy estimate. Those three changes were read back and the final hash confirmed before this review was written.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were reread. The same focused collaborator checked the connection and cycle mechanism during development, then performed this separate complete-file audit. The review does not claim blind discovery. The relevant normal geometry, trace-gradient contraction, radial frame, and shrinking-gap heat premises were also checked.

## Domain and weak inertia

Displays (1)–(3) specify the canonical unordered \((N-2,1,1)\) tube with the full strong base-inertia gap. The cited global tube theorem applies because \(2r_0<\sqrt g/100\). Its inverse gives the actual nearest base, and the regular base includes all block-diagonal tangent variations. The two rank-one projectors are unordered; the rank-\((N-2)\) projector is distinguished for the stated \(N\ge4\).

The source is the ordinary Dirichlet restriction of the original coefficientwise charged Hamiltonian. The full fermion fiber, original kinetic coefficient, mass regulator, and multiplicity trace are retained. The denominator is the original unrestricted same-rank singlet trace at the same mass and final temperature. There is no carrier normalization or extra carrier factor.

For (4), true normality gives \(\mathcal I_Xt=\mathcal I_Yt\) on the two-dimensional block-scalar space. The mixed column satisfies \(M^*M\le4\rho^2Q\), so Young's inequality spends \(Q/2\) and at most \(8\rho^2\) of the strong block. The cone radius leaves at least \(g/4\) on the strong complement. Both eigenvalues of \(Q/2\) are below this retained strong value, making the subsequent eigenvalue ordering valid even when one weak eigenvalue vanishes.

The trace formula in (5) uses the correct Hilbert–Schmidt norm of each block-scalar difference functional. For ranks \((N-2,1,1)\), every coefficient \(1/n_i+1/n_j\) is at least one. Since the weak space has dimension two, \(\lambda_2(\mathcal I_X)\ge\rho^2/4\). This estimates the second eigenvalue and does not assert a first-eigenvalue floor from a single nonzero edge.

Display (6) uses the actual canonical distance gradient \(|\nabla\rho|=1\). The quadratic two-cutoff partition has physical IMS allowance at most \(2/(NR_N^2)\). Its outer nonzero support lies strictly in \(\{\lambda_2>N^{-1/2}\}\), and its inner nonzero support has \(\rho<4a\). Positive cutoff truncation and source form approximation justify the ordinary branch Dirichlet domains and the outer zero extension.

## Cycle and Jacobian

In (7), the full shape includes the orbit-orbit cycle block. The operator \(C_Y=O_B^*O_Y\) is self-adjoint on a true normal pair: its antisymmetric pairing is a normal pairing with \(O_B[K,L]\), which vanishes. The shape signs follow from pairing the second fundamental form with \(Y\).

The real cross-generator dimension is \(4N-6\), and the normal dimension is \(D=32N-48\). The mixed shape contributes at most two copies of \(\|O_Z\Gamma^{-1/2}\|_{\rm HS}^2\); the cycle block contributes at most one more. Full color completeness therefore gives \(6N|Z|^2/g\). Minimality follows by choosing a \(\Gamma\) eigenbasis separately within each edge: each diagonal orbit acceleration is block diagonal. The cited radius bound gives \(\|S_Y\|<1/4\) uniformly.

The Schur complement in (8) has the sign

\[
P_Y=\Gamma+C_Y-D_Y^*D_Y.
\]

It retains the cycle term and satisfies \(P_Y\ge\Gamma/2\). Symmetrizing \(C_Y\) off the normal constraint yields exactly the displayed free derivatives, with factors \(O_B+\tfrac12O_Y\) and \(\tfrac12O_B-P_{\rm diag}O_Y\). The trace-gradient contraction applies to their complete derivative functionals. The normalized norms are bounded without a cap on the base matrices.

For (9), conjugating the ambient normal-parallel derivative back to the moving block frame gives

\[
-S_Y\xi-[K,Y]
=O_B\Gamma^{-1}O_Y^*H-\Pi[K,Y].
\]

The cycle block removes the cross-orbit projection of \([K,Y]\); it is essential to this identity. The remaining two terms have the displayed \(2\rho/\sqrt g\) bounds. Combining the free derivatives with this actual normal derivative gives \(CN\mathcal R\) for the squared full horizontal row, with no extra tangent-dimension factor.

Display (10) follows from the linearity of the shape in the normal vector and minimality. Its Laplacian and normal-gradient bounds retain both terms in the Jacobian potential. Since \(D=O(N)\), the physical factor \(1/N\) gives the two-sided bound \(|V_J|\le C_gN\). The kinetic formula is exact after flattening only \(J\); it retains the induced base measure and the original complete coefficient fiber.

## Edgewise connection

Display (11) is an exact product radial isometry. Each displacement has norm \(a\), so the total displacement is \(\sqrt3a\). The derivative, inverse derivative, and determinant are the ordinary radial ones on the actual normal edge fiber. Permuting the two rank-one projectors permutes the edge factors and their dimensions, leaving the transformation and half-density unchanged. No global ordering or Hilbert-space label is needed.

For (12), each real edge dimension is \(D_e=16n_in_j\ge16\). The centrifugal coefficient is nonnegative, and additive radial translation decreases both angular and centrifugal terms while preserving the radial derivative. Fubini proves contraction of the complete flat normal kinetic form.

Block-diagonal base transport preserves the metric on each normal edge, so the product transformation commutes with that part of the connection. Cross-orbit transport has the skew normal endomorphism \(A_K=\Pi\operatorname{ad}_K\Pi\) in (13), with the displayed three-edge mixing. That mixing is explicitly retained.

The conjugation in (14) includes the entire half-density. With the stated horizontal convention, it is exactly

\[
\mathcal U_a^{-1}\mathcal H'_l\mathcal U_a-\mathcal H_l
=-\left(v_l\cdot\nabla+\tfrac12\operatorname{div}v_l\right),
\qquad
v_l=(DF_a)^{-1}A_lF_a-A_lY.
\]

The pullback uses \((DF_a)^{-1}\), which is a contraction. The linear map from an orthonormal orbit coefficient vector to the resulting \(v_l\) has norm at most \(2(|F_a|+\rho)/\sqrt g\). Its adjoint therefore bounds the entire first-order row. No sum of separate generator norm bounds, and hence no orbit-dimension factor, enters.

For (15), the change-of-variables divergence identity gives

\[
\operatorname{div}v_l
=-\langle(DF_a)^{-1}A_lF_a,\nabla\log J_F\rangle.
\]

The inverse radial derivative is the identity on the radial component, producing the displayed weights \((D_e-1)a/[r_e(r_e+a)]\). The amplitude row is one scalar Hilbert–Schmidt functional of the orbit generator:

\[
\tfrac12\operatorname{div}v_l
=\tfrac12\langle Z,[K_l,F_a]\rangle.
\]

Its full squared row is at most \(|F_a|^2|Z|^2/g\). This verifies the absence of an additional color or orbit factor in the amplitude estimate.

The edge Hardy inequality in (16) retains all other variables and arbitrary full-Fock and carrier coefficients. Its constant satisfies

\[
\frac{4(D_e-1)^2}{(D_e-2)^2}\le\frac{225}{49}.
\]

Thus the edge-dimension weights cancel uniformly. On \(\rho<4a\), both parts of the complete conjugation error have squared physical row at most \(C_g\sigma^2T_{\rm vert}\), with the original \(1/(2N)\) coefficient. This is an integrated form estimate; it does not rely on a false uniform pointwise smallness near each edge origin.

## Kinetic closure and target

The direct metric comparison before (17) retains the complete cycle shape and costs \(C_ga\). The original horizontal square and flat vertical form are each bounded by \(T+C_gN\). Young's inequality therefore gives the separate relative allowances \(a+\eta+\sigma^2/\eta\), the Jacobian drift cost \((1+\eta^{-1})N\), and the stated scalar correction from the connection term. With \(\eta=a\) and \(\sigma=(4+\sqrt3)a\), (17) follows at the claimed rate.

Each omitted edge origin has codimension \(D_e>2\). Their finite union has zero \(H^1\) capacity at fixed rank, allowing a compact core away from all origins. The radial identity and form bound give zero trace at every translated inner boundary. Compact-base exhaustion, gauge averaging, source Dirichlet approximation, and zero extension then prove the complete form-domain statement. The source boundary \(\rho=4a\), the base-gap boundary, and unordered exchange create no unaccounted cutoff term. Uniform capacity constants in rank are unnecessary.

For (18), the trace-zero relation gives the displayed norm of a block scalar. Keeping only the two edges joining the large block to the singleton blocks already gives \(Q_{F_a}>a^2I\). Applying (4) at the actual transported tuple, whose radius remains in the cone, yields \(\mathcal I_{B+F_a}>a^2I/2>hI\). The word frame thus uses an actual full inertia gap.

Displays (19)–(20) apply the original multiplication estimates with displacement norm \(b=\sqrt3a\). The quartic estimate requires no common radial direction. The mass estimate uses \(B\perp\Delta\) and \(\langle Y,\Delta\rangle\le bR_X\), and the Yukawa estimate acts on the entire prescribed fermion fiber. The exact radius change is \(2a\sum_er_e+3a^2=O(a^2)\). The half-density transports all multiplication expectations exactly. Original coercivity pays the relative kinetic and interaction errors while retaining the signed Hamiltonian, giving the claimed \(O(N^{7/4})\) scalar allowance before absorption.

## Frame and heat

Displays (21)–(22) retain the complete carrier row, its total Casimir estimate, and the gap-independent sampling constants. At \(h=N^{-1/2}/4\), the shell label logarithms are \(O(N(L_N+j))\). The explicitly stated range is \(j\ge0\). The scalar shell derivative adds only \(C/N\), its mixed term vanishes, and the assigned energies bound the full ancillary heat trace by one. Mass coercivity and the radius estimate after transport pay the entire expected label energy.

The physical frame row is \(O(N^{3/2}L_N)\). With \(\epsilon=N^{-1/4}\sqrt{L_N}\), its Young allowance and relative coercivity shift are \(O(N^{7/4}\sqrt{L_N})\), verifying (23). The target Hamiltonian explicitly retains \(I_{\mathbb C^{d_j}}\) in every ancillary summand. The uniform form bounds, locally finite shells, and mass estimate extend the composed isometry to the full source Hamiltonian domain. Its isometry preserves the nonzero spectrum and entropy of every source density operator for which the latter is defined.

Display (24) uses variational min--max with \(u=\beta/(1+\alpha_N)\). The label heat estimate applies because \(u\ge\beta_-/2\). The original full-singlet energy bound on the explicitly stated interval \([\beta_-/2,\beta_+]\) restores the original temperature at the claimed cost. No operator monotonicity of the exponential is used.

For (25), the outer branch is a genuine Dirichlet subregion of the previously proved shrinking-threshold region, so zero extension and min--max give its heat bound. The two-cutoff isometry then adds only the physical IMS allowance from (6). The outer rate \(N^{47/24}\sqrt{L_N}\) dominates the inner rate and gives the final comparison against the original same-temperature singlet trace. No carrier, edge, chart, or ancillary multiplicity is suppressed.

## Scope

The proved statement covers the full prescribed canonical unordered \((N-2,1,1)\) tube, including its edge origins through ordinary Dirichlet closure. The shrinking inner radius is essential to the complete connection estimate. The source correctly does not infer coverage of the entire \(\lambda_3>g\) region, other block ranks or weak-direction counts, actual Gibbs or deleted-corner localization, or the remaining leading rank defect. No prescribed planar, mass-removal, or low-temperature limit is claimed.
