# Single-trace Gibbs moment response

The requested actual Gibbs power gain is **not proved**. This assignment establishes the exact favorable cubic force/current reduction and identifies a specific thermal kinetic estimate that would prove it. The regularized equivariant Ward argument and its independent check are complete in [the stress derivation](single-trace-stress-response18.md); the exact fermion-current calculation and its independent algebraic check are complete in [the current derivation](single-trace-current-response18.md). The remaining constants, conditional implications, spectral criterion, and heat/recovery scope pass the [independent response review](single-trace-moment-review18.md). No full-sequence limit or low-temperature assertion follows from this response.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [task](single-trace-moment-task18.md) were read. The completed [interacting rank bound](../work/interacting-rank-control.md), [radial core reduction](../work/radial-core-reduction.md), [ordered live heat comparison](../work/ordered-live-reference-heat.md), [imbalance refinement](../work/ordered-imbalance-tree-heat.md), and [actual Gibbs recovery](../work/gibbs-mesoscopic-recovery.md) are inputs. Their settled proofs have not been re-audited. All statements below retain the original nine matrices, sixteen adjoint Majoranas, positive scalar mass, complete singlet trace, and fixed compact inverse-temperature interval.

## Moment and force

Put

\[
R^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,\qquad
A_4=\sum_{I=1}^9\operatorname{Tr}X_I^4,\qquad
S=\sum_{I=1}^9X_I^2.
\tag{1}
\]

The elementary Hilbert–Schmidt Cauchy–Schwarz inequality gives

\[
A_4\le\operatorname{Tr}S^2\le9A_4.
\tag{2}
\]

Thus a rank bound on either quantity has the same power. The completed radial tail gives, for each fixed positive integer \(k\),

\[
\langle R^{2k}\rangle\le C_{k,m,I}N^k.
\tag{3}
\]

Indeed, integrate the source's bound \(\Pr(R^2>uN)\le\min\{1,\exp[N^2(C-cu)]\}\) against \(k u^{k-1}du\), with \(c>0\) fixed on the temperature interval. Equation (3) ensures every fixed polynomial multiplication moment used here is finite; it alone still allows \(A_4\) of order \(N^2\).

Let \(P_0(B)=B-\operatorname{Tr}(B)\mathbf1/N\), and define the equivariant vector field \(f_I=P_0(X_I^3)\). It is the Euclidean gradient of \(A_4/4\) on the traceless configuration space. Write \(\delta_f\) for its directional derivative. The full original quartic potential obeys

\[
B_3:=\delta_fV_N
=N\sum_{I,J}\operatorname{Re}\operatorname{Tr}
\bigl([X_I,X_J]^*[X_I^3,X_J]\bigr)\ge0.
\tag{4}
\]

Diagonalizing \(X_I\), one ordered-pair summand is

\[
\sum_{a,b}(x_a-x_b)^2(x_a^2+x_ax_b+x_b^2)
|(X_J)_{ab}|^2\ge0.
\]

The mass derivative is exactly \(\delta_fM_N=Nm^2A_4\). The scalar subtraction in \(f_I\) contributes to neither commutator nor mass derivative.

For one original fermion direction, the complete CAR calculation gives

\[
\|F_I(Y)\|=8\sum_{a<b}|y_a-y_b|.
\tag{5}
\]

This is an exact operator norm on the full fermion fiber, without a charge or occupation restriction. Ordering the eigenvalues of \(X_I\) and using \(w_a=2a-N-1\) gives

\[
\|F_3\|:=\|\delta_fF_N\|
\le8\,9^{1/4}
\left[\frac{N(N^2-1)(3N^2-7)}{15}\right]^{1/4}
A_4^{3/4}
\le8(9/5)^{1/4}N^{5/4}A_4^{3/4}.
\tag{6}
\]

The one-matrix coefficient is sharp, with equality for eigenvalues proportional to \(w_a\). Consequently, for every \(\varepsilon>0\),

\[
\|F_3\|\le\varepsilon Nm^2A_4+
\frac{3888}{5\varepsilon^3m^6}N^2.
\tag{7}
\]

This resolves the fermion-current issue at precisely the scale needed for the requested moment, rather than replacing \(F_3\) by the coarser total-radius fermion norm.

## Quantum Ward reduction

Let \(p_\mu=-i\partial_\mu\) in the original real coordinates, and define the nonnegative quadratic form

\[
K_3=\frac1N\sum_{I,a,b}
p_I^a\,[Df_{X_I}]_{ab}\,p_I^b.
\tag{8}
\]

Here \(Df_X(A)=P_0(X^2A+XAX+AX^2)\). Its positivity follows from the nonnegative spectral divided differences of the cube. The divergence calculation is

\[
\operatorname{div}f=(2N-3/N)R^2,\qquad
\frac1{4N}\Delta\operatorname{div}f
=c_N:=\frac{9(2N^2-3)(N^2-1)}{2N^2}.
\tag{9}
\]

The exact core commutator with \(A_f=(f\cdot p+p\cdot f)/2\) is

\[
i[H_{N,m},A_f]=K_3-c_N-B_3-Nm^2A_4-F_3.
\tag{10}
\]

The rigorous passage uses

\[
h_L(t)=\frac{t^3}{1+t^2/L^2},\qquad
f_{L,I}=P_0h_L(X_I).
\tag{11}
\]

This has a complete globally Lipschitz equivariant flow and preserves the physical space. Its divided-difference Jacobian is nonnegative and increases to \(Df\); its quartic force is nonnegative. The finite-temperature first variation is obtained from entropy-preserving coordinate unitaries rather than cyclically tracing the unbounded operator \(A_f\). The stress derivation gives the full estimates and independently checked domain argument, including the uniform bound \(|\Delta\operatorname{div}f_L|/(4N)\le(27/2)N^2\). Equation (3) supplies domination of the limiting multiplication terms. This proves finiteness of \(\langle K_3\rangle\) without assuming it and gives the genuine full-singlet Gibbs identity

\[
Nm^2\langle A_4\rangle+\langle B_3+F_3\rangle
=\langle K_3\rangle-c_N.
\tag{12}
\]

The new reduction is then

\[
(1-\varepsilon)Nm^2\langle A_4\rangle
\le\langle K_3\rangle+
\frac{3888}{5\varepsilon^3m^6}N^2,
\qquad 0<\varepsilon<1.
\tag{13}
\]

The favorable \(-c_N\) and \(-\langle B_3\rangle\) have only been discarded in (13). There is no replacement of \(K_3\) by a classical expression.

## Missing thermal estimate

The stress appearing in the sufficient criterion is the full nonnegative form, so its upper bound must not be confused with the already known unweighted kinetic bound. A sufficient new actual-state estimate is

\[
\boxed{\langle K_3\rangle\le C_{m,I}N^2.}
\tag{14}
\]

Equations (2) and (13) would then prove the task's \(\langle\operatorname{Tr}S^2\rangle=O(N)\) target. More generally, for any \(0<\delta\le1\), the weaker input

\[
\langle K_3\rangle\le C_{m,I,\delta}N^{3-\delta}
\tag{15}
\]

would prove \(\langle\operatorname{Tr}S^2\rangle=O(N^{2-\delta})\). An absorbable estimate \(\langle K_3\rangle\le C N^2+\theta Nm^2\langle A_4\rangle\), with fixed \(\theta<1\), also suffices after choosing \(\varepsilon<1-\theta\).

The weaker object that is exactly needed is the excess \(E_3=K_3-B_3\). Equation (12) and (7) give, for every fixed \(0<\varepsilon<1\),

\[
(1-\varepsilon)Nm^2\langle A_4\rangle-C_{\varepsilon,m}N^2
\le\langle E_3\rangle
\le(1+\varepsilon)Nm^2\langle A_4\rangle+C_{\varepsilon,m}N^2.
\tag{15a}
\]

Thus an upper bound \(\langle E_3\rangle=O(N^2)\) is equivalent, with the stated fixed-mass constants and additive \(O(N^2)\) allowance, to the target \(\langle A_4\rangle=O(N)\). For \(0<\delta\le1\), an upper bound \(\langle E_3\rangle\le C N^{3-\delta}\) is similarly equivalent to the power-gain target. Estimating \(K_3\) alone is a stronger sufficient route; a mechanism that cancels its leading thermal force correlation against \(B_3\) could suffice instead.

None of (14), (15), their absorbable versions, or a power bound on this excess is established here. The known unweighted kinetic and radial bounds do not upper bound this correlation with the required power. The stress derivation does establish \(\langle B_3\rangle=O(N^3)\), by \(B_3\le12R^2V_N\) on the radial core and the sixth radial tail outside it; (12) then gives \(\langle K_3\rangle=O(N^3)\). This is enough to justify the identity but yields no power gain. Replacing its Jacobian by \(3R^2\) and applying global energy moments likewise loses the color structure that the task is trying to recover.

Componentwise KMS or equipartition also has a physical-space issue: a traceless color component of \(X_I\), \(P_I\), or \(X_I^2\) maps singlets into a charged sector. An ordinary Gibbs KMS spectral argument over singlets is valid for singlet-preserving operators. Summing charged component products into a final invariant expression does not make the intermediate charged spectral weight thermal. The complete equivariant differential operator in (10) avoids this issue but leaves its kinetic stress intact. The thermal matrix-bootstrap literature likewise formulates its adjoint-word thermal constraints for an **ungauged** matrix model; it is not an available theorem for the prescribed full-singlet BFSS state. See Cho, Gabai, Sandor, and Yin, [*Thermal Bootstrap of Matrix Quantum Mechanics*, §§2–3](https://arxiv.org/html/2410.04262v1).

## Spectral tail criterion

There is a simple precise way to state what a local heat approach would need. Put \(L_*(X)=\max_I\|X_I\|_{\mathrm{op}}\). For every \(0<\delta\le1\), the actual probability estimate

\[
\Pr_{\rho_N}\{L_*>L_0N^{(1-\delta)/2}\}
\le C N^{-2\delta}
\tag{16}
\]

with any fixed \(L_0=L_0(m,I,\delta)>0\) would imply the desired power gain. On its complementary event,

\[
\operatorname{Tr}S^2\le\|S\|_{\mathrm{op}}R^2
\le9L_0^2N^{1-\delta}R^2,
\]

whose expectation is \(O(N^{2-\delta})\) by (3). On the event in (16), use \(\operatorname{Tr}S^2\le R^4\), Cauchy–Schwarz, and \(\langle R^8\rangle=O(N^4)\), obtaining another \(O(N^{2-\delta})\). This implication uses the actual positive position measure of \(\rho_N\); it does not require an entrywise positive fermionic heat kernel.

Equation (16) is not proved by the completed radial tail: its Gaussian domination pays \(\exp(CN^2)\), whereas a single eigenvalue at the threshold in (16) has quadratic mass cost only of order \(N^{2-\delta}\).

The completed high-gap heat theorem is local on an actual ordered spectral box with row and column cross-coordinate caps. Its child reference retains complete charged multiplicity sectors. Applying it to (16) still requires all of the following inputs:

* An actual invariant cover of the spectral event with controlled localization and multiplicity cost, including the complement of its cross-coordinate cap.
* A heat comparison for the charged child sum relative to the **same original rank-\(N\)** denominator, with error smaller than the mass cost of the putative excursion.
* Control of the accumulated child coefficient, curvature, and scalar allowances on that cover, at the ranks and gaps that occur there.

These are not supplied by the completed recovery theorem. Its actual-input recovery replaces a rank-\(N-k\) charged corner by a rank-\(N-k+q\) singlet and, for one-color deletion, chooses \(q\) of order \(\sqrt N\). The resulting denominator is at a different rank; a return estimate cannot be assumed from the forward comparison. The theorem also concerns corners of the original Gibbs state after its prescribed radial conditioning, rather than every conditional state produced by an arbitrary spectral cover.

## Cap diagnostic

The missing cross-cap control can already be seen in a deterministic configuration within the known energy and radius scales. For any large \(N\), take

\[
X_1=\operatorname{diag}\left(L,-\frac L{N-1},\ldots,-\frac L{N-1}\right),
\qquad
X_2=a(E_{12}+E_{21}),\qquad X_3=\cdots=X_9=0,
\tag{17}
\]

with \(L=N^{1/2}\) and a fixed nonzero \(a\). The exact values are \(R^2=L^2N/(N-1)+2a^2\), \(V_N=Na^2[LN/(N-1)]^2\), and \(A_4=L^4[1+(N-1)^{-3}]+2a^4\). Thus \(R^2=O(N)\), \(V_N=O(N^2)\), and \(A_4\) has order \(N^2\). The one-color ordered gap has \(r\) of order \(\sqrt N\), but its squared rectangular Gram norm is \(a^2\), while the local physical cap requires a bound of order \(1/r\). Thus the cap is not a consequence of a radial core and quartic-energy scale. This is only a geometric diagnostic; it makes no claim about the Gibbs probability of such configurations and is not a counterexample to the target moment theorem.

## Conditional Gaussian attempt

A separate [checked conditional calculation](single-trace-excess-response18.md) tests the natural one-matrix route. Fixing the other eight bosonic paths and the holonomy leaves a quadratic bosonic action for the ninth matrix. Its equal-time covariance is bounded by \(N^{-1}(2m)^{-1}\coth(\beta m/2)\), and Wick contraction would give \(\mathbb E\operatorname{Tr}X_9^4\le3N[(2m)^{-1}\coth(\beta m/2)]^2\). This would have the desired rank power for a positive mixture of those centered conditional Gaussians.

The full prescribed weight also contains the time-ordered fermion trace and holonomy insertion. The completed Euclidean sign result prevents treating that expression as a positive conditional measure. Even with trivial holonomy and only a constant diagonal ninth matrix retained, the exact fermion factor is \(2^{8(N-1)}\prod_{i<j}[2\cosh(\beta(y_i-y_j)/2)]^{16}\). Including the mass gives log-weight curvature \(N\beta(4\beta-m^2)\operatorname{Tr}Z^2\) at zero along a constant traceless perturbation \(Z\), so the proposed log-concavity hypothesis fails at small mass. This identifies another failed proof mechanism, not a failure of the actual moment statement. The full calculation also explains why ordinary thermal supercharge cyclicity cannot supply a graded-trace cancellation.

## Handoff

The viable new input to pursue is a genuine upper bound on the stress (8), possibly after exploiting its thermal correlations with the favorable force (4). The current estimate (6) and the exact traceless correction (9) are settled and need not be reopened. Alternatively, an actual spectral probability estimate of the form (16) is sufficient, but the existing local heat and forward recovery results do not presently give its cover or denominator comparison.

The original moment task remains open. This response is a rigorous reduction and a scoped account of the missing inputs, not a proof that the desired estimate is false.
