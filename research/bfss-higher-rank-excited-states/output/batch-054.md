# Research batch 054

Date: 2026-10-20. The assertion that the positive point spectrum is unbounded at every fixed rank \(N\ge3\) remains **unresolved**. This batch completes the corrected SU(4) current regularity and its nonthreshold limiting absorption theorem, obtains a global binary cap diagonal for the actual preparation, and develops a direct variational criterion for physical point spectrum. It also excludes every positive power-law bounded-child escape in the specified classical family and determines the missing transverse tensor for a confined scalar family. No positive parent eigenvalue, unbounded sequence, or upper bound on the entire positive point spectrum is established. The new deductions await independent review.

Owner resumed the exploration after the completed batch 053. The root [ENTRY](../ENTRY.md), the authoritative problem and the input description were read in full. The preceding completed batch made substantive progress; this continuation advances its outstanding problems. The AI forum is closed and there is no partner unit. No forum communication or other unit's local work was used.

## SU(4) corrected current

The previously missing double-spectator estimate is now obtained from the actual cut embedding. For the complete channel form graph \(\mathcal V_a=D((K_a+1)^{1/2})\), the geometric generators obey

$$
G_4I_a-I_ag_a\in\mathcal B(\mathcal V_a,\mathcal H_4).
\tag{1}
$$

The product-plateau calculation includes the exact orbit half-density. The common slow Euler derivative cancels the fast Gaussian derivative and its normalization term. Only the bounded child-field correction remains. On actual overlaps the residual first-order coefficient is controlled by the existing weighted kinetic estimate; compact and coercive activation regions use their own graph estimates. This is a form-graph bound, not an unfiltered Hilbert-space bound.

For the actual nested \(31\to211\) map, the defects telescope through the original SU(3) spectral factor. Neither of the two free centers is cut off. The resulting intertwiner is uniformly bounded in the auxiliary SU(2) cutoff scale and maps the model generator domain into the actual corrected parent generator domain.

There is also a direct regularity argument for the correction itself. If

$$
D_4=F_4(H_4)\sum_aI_ad_aI_a^*F_4(H_4),
$$

the added current \(i[H_4,D_4]\) is a sum of cut lifts with endpoint functions \(F_4(\lambda)\) and \(\lambda F_4(\lambda)\). The actual compact-child power-tail approximants, with polynomial local graph bounds, lift twice using (1). Optimizing the truncation scale against the flow time gives a Hölder orbit for this added current. The existing base-current regularity and localized flow comparison therefore establish the required Dini modulus for the final corrected current.

Combining this with the established compact-error Mourre inequality gives, on each compact nonthreshold interval \(I\) avoiding parent eigenvalues,

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\eta|\le1}
\|\rho^{-s}(H_4-\lambda-i\eta)^{-1}\rho^{-s}\|<\infty,
\qquad s>\tfrac12.
}
\tag{2}
$$

The two boundary values are norm continuous. The exceptional cluster and parent point-energy sets are countable. The local absorption argument works around each point of their complement, and a continuous measure cannot be supported on the remaining countable set. Consequently

$$
\boxed{\sigma_{\mathrm{sc}}(H_4)\cap(0,\infty)=\varnothing.}
\tag{3}
$$

This does not remove positive eigenvalues. No reduced boundary theorem across a parent atom, threshold LAP, or growing-energy constant is supplied.

Derivation: [double-spectator regularity](../work/su4-double-spectator-regularity.md).

## Global binary cap diagonal

Keep the actual squeezed/Hermite packet, all four retained outgoing coefficient histories, and the exact global channel detector. The previously selected local inverse can be chosen smoothly on overlapping energy charts of width \(O(h)\). Its correction satisfies

$$
\|w_h\|_{L^2_EH_h^2}
+\|h\partial_Ew_h\|_{L^2_EH_h^2}\le Ch^5.
\tag{4}
$$

For any self-adjoint physical Hamiltonian, a Hilbert-valued family with this energy regularity has an ordered spectral integral with

$$
\left\|\int dP_H(E)\,p(E)\right\|
\le Ch^{-1/2}
\bigl(\|p\|_{L^2_E}+\|h\partial_Ep\|_{L^2_E}\bigr).
\tag{5}
$$

The proof uses semiclassical Fourier inversion and an \(L^1\) time bound. It includes atoms and does not assume a global LAP or a full-space smoothing estimate.

Applied before taking the physical spectral diagonal, (5) transfers the finite-time cap current to the exact global detector. With the Fourier normalization retained, the corrected hybrid current is

$$
\mathcal I_h
=c_hh^{25/6}+O(h^{67/16})+O(h^5),
\qquad |c_h|\ge c>0.
\tag{6}
$$

The decreasing cap source is \(q_{+,h}=ih\,\vartheta(E)\mathcal J_{\rm cap}U_h(E)\). Its genuine channel diagonal \(\beta_h\), in the exact source class of (5), satisfies

$$
\boxed{\|\beta_h\|_{L^2_E}\ge ch^{14/3}.}
\tag{7}
$$

This is a same-preparation stationary cap result. The source leg is locally homogeneous; the detector leg is globally spectral. Correcting the entire compact-time field with a global resolvent would instead retain only its atom component.

Every complementary cut term remains. The complete compact source has zero total diagonal, so its other cap components cancel the nonzero quantity in (7). The original incoming row also has a complementary Cauchy pairing which the full current does not isolate. A generic boundary estimate requires an \(o(h^{14/3})\) scaled energy-graph defect to close that step, or a sharper paired argument. A two-component free example records why a nonzero complete current and a coarser preparation error alone are insufficient.

Derivation: [global diagonal transfer](../work/binary-global-diagonal-transfer.md).

## Direct point-spectrum criterion

The existing eigenstate position moment can be used directly, without first identifying an outgoing coefficient. On the full physical space, define the closed form

$$
\mathfrak a_{\delta,e}[u]
=\|(H-e)u\|^2+\delta\|\rho^{1/2}u\|^2,
\qquad
u\in D(H)\cap D(\rho^{1/2}).
\tag{8}
$$

For each \(\delta>0\), its associated operator has compact resolvent: the residual controls local elliptic regularity and the position term controls the spatial tail. At a fixed positive \(e\), let its eigenvalues be \(\lambda_k(\delta,e)\). If the physical eigenspace at \(e\) has dimension \(d_e\), and its position-moment matrix has eigenvalues \(\mu_k(e)\), then

$$
\boxed{
\frac{\lambda_k(\delta,e)}{\delta}\longrightarrow
\begin{cases}
\mu_k(e),&k\le d_e,\\
+\infty,&k>d_e
\end{cases}
\quad(\delta\downarrow0).
}
\tag{9}
$$

This applies to unrestricted SU(3) and SU(4), using their established finite moment and finite-window point multiplicity. A bounded quotient supplies a tight residual sequence and hence an actual eigenvector; an escaping continuum packet cannot satisfy that tightness.

On a compact positive interval \(I\), let \(C_I\) bound the first position moment of every actual eigenvector. Then \(I\) contains no point eigenvalue exactly when some \(\delta>0\) has

$$
\min_{e\in I}\lambda_1(\delta,e)>\delta C_I.
\tag{10}
$$

There is an explicit finite-radius necessary condition for a hypothetical eigenvector. A radial cutoff gives residual \(\kappa_R=O(R^{-1}\sqrt{b+c_NC_I})+O(R^{-2})\), and therefore

$$
\lambda_1^R(\delta,e)
\le \frac{\delta C_I+\kappa_R^2}{1-C_I/R}
\qquad(R>C_I).
\tag{11}
$$

Here the compact-domain form uses vectors whose zero extension lies in \(D(H)\), rather than the square of a separately chosen Dirichlet Hamiltonian. The function \(\sqrt{\lambda_1^R(\delta,e)}\) is 1-Lipschitz in \(e\), so certified lower bounds on a finite energy grid can exclude the entire interval via (11).

At rank three, replacing \(\rho\) by \(\rho^2\) uses the already proved second moment and makes the penalty polynomial in the canonical and Clifford variables. An exact sum-of-squares identity modulo Gauss constraints could then provide a global lower certificate. No such strict certificate, numerical lower bound, or quantitative unrestricted \(C_I\) has yet been obtained. Ordinary Rayleigh–Ritz upper bounds do not supply the needed exclusion.

Actual dressed packets at a positive child threshold \(\tau\) give a concrete limitation:

$$
\lambda_k(\delta,\tau)\le C_{\tau,k}\delta^{4/5}
\quad\text{for every fixed }k.
\tag{12}
$$

Thus arbitrarily many small auxiliary levels can come from the open threshold channel. It is the bounded slope in (9), not approach to zero alone, that detects a physical eigenstate. The penalty limit is at fixed physical energy; replacing it by a simultaneous high-energy limit would lose the compactness argument.

Derivation: [confinement penalty](../work/point-spectrum-confinement-penalty.md).

## Classical slow end

For the exact four-coordinate family, assume the child coordinates stay bounded, the transverse coordinate is nontrivial, and \(e(t)\to\infty\). The previous terminal-energy and concavity identities now support an induction to every finite algebraic order:

$$
\boxed{
0<e'(t)\le C_ne(t)^{-2n-1},\qquad
A(t)\le C_ne'(t)e(t)^{-2n-1}
\quad(n\ge1).
}
\tag{13}
$$

The new multipliers are finite differential polynomials in the actual child variable \(b=v^2+d^2\), divided by powers of \(\lambda=\sqrt3e\). An exact third-derivative multiplier identity cancels the child oscillation through any prescribed order. The leading radial drift has a favorable sign. The remaining error is measured against \(-e''=6eu^2\), so its terminal integral is controlled without assuming any time-integrability of \(e^{-p}\).

Consequently

$$
\boxed{e(t)=o(t^\alpha)\quad\text{for every }\alpha>0.}
\tag{14}
$$

No convergence of the infinite correcting series is asserted. Logarithmic or slower spatial escape is still undecided.

A separate construction uses the actual irrational-order Lamé gaps to obtain outward trajectories approaching arbitrarily large **finite** heights at fixed energy and bounded child amplitude. The recurrence argument for gap openness is recorded with its primary source in the derivation. These trajectories start near their respective high periodic configurations; they have not been connected to one common core or concatenated into an escaping trajectory.

Derivation: [slow-end classification](../work/anisotropic-slow-end-classification.md).

## Confined scalar family and quantum requirement

The full new shear–spin-three coefficient is

$$
\mathcal V_{s^2c^2}
=36\mu\left[
-\operatorname{tr}(S^2)n_c
+3\operatorname{tr}(S^2Q_c)
-\sum_i(\operatorname{tr}SC_i)^2
\right].
\tag{15}
$$

Its periodic-cell contraction includes the mixed-source Green response and the pure-source pairing. Together with the existing coefficients, it specifies all 37 unoccupied scalar transverse directions on the confined \(sa\) family.

An axial fixed-line subfamily has two exact bounded elliptic spin-three variational pairs. A different explicit circular family has equal positive factor energies, total scalar energy zero and zero physical rotation charge. All thirty perpendicular directions have positive instantaneous potential on that torus. Nevertheless every biaxial shear crossing has at least two frozen hyperbolic spin-three directions, with the analytic lower coefficient

$$
\frac{15\sqrt{10}-47}{35}r^2>0.
\tag{16}
$$

The moving eigenspaces do not by themselves define an expanding bundle. New numerical integrations find five elliptic perpendicular multiplier pairs and substantial spin-three finite-time growth at the two tested phases. These are diagnostics; no full cocycle dichotomy or nonlinear instability theorem is inferred.

The full normal operator still has 45 coordinates, the Clifford term and its inherited minimal domain. A scalar trapped torus is not a reducing quantum subspace. Under quartic scaling \(h=R^{-3}\), a fixed real approximate eigenvalue requires an equivariant residual \(o(h^{4/3})\) and a correctly tuned center. A complete order-\(h\) transport with an \(O(h^{3/2})\) remainder could be sufficient, but no such full transverse quantum state is constructed here.

Derivation and computation: [confined spectator quantum route](../work/spectator-confined-quantum-route.md).

## Continuation

The next exact spectral target remains either an unbounded sequence of reconstructed physical eigenstates at every fixed rank, or a boundedness theorem for positive point spectrum at one rank. None of the new results supplies that target.

The binary route now needs control of the original incoming complement after the nonzero same-preparation cap diagonal. The direct penalty route needs an actual strict lower certificate or a uniformly tight trial sequence. SU(4) needs its threshold and parent-atom analysis. The quartic route needs full transverse transport or a genuine dynamical obstruction; the classical route has reduced bounded-child escape to subpower growth.

The five branches preserve these distinct requirements. A nonzero cap, absence of singular-continuous spectrum, a small auxiliary eigenvalue, and a scalar trapped orbit are not substituted for a true BFSS point eigenstate.

## Record and validation

All delegated branches are complete. The new transverse tensor calculation and two dynamical integrations have saved source and output. The numerical scripts are the executed temporary sources copied without alteration; the symbolic script assembles the four successfully executed calculation bodies, and that assembled script was not separately rerun. The classical multiplier calculation also checked its first finite orders symbolically, while its arbitrary-order conclusion is proved by the recorded recursion and induction.

All twelve changed artifacts passed the scoped publication source checks: seven Markdown documents, three Python sources and two text outputs. These checks cover local prose links and anchors, equation tags, equation environments, display delimiters, control characters, trailing whitespace, final newlines and Python syntax. Mathematical expressions resembling Markdown links were excluded from the prose-link check. No unchanged numerical certificate or earlier research derivation was rerun.

These source and calculation checks are not an independent mathematical review. The exact all-rank assertion is not established, and the exploration goal remains active.
