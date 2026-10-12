# Superspin exterior threshold

Research date: 2026-10-12. This third-batch derivation uses the authorized source and the already derived ordinary exterior comparison. It does not review those unchanged inputs.

Subsequent result: for sufficiently large superspin weights within any fixed bounded displacement from a four-row rectangle, [superspin-threshold-gluing.md](superspin-threshold-gluing.md) proves that this exact essential threshold is the full spectral bottom and is not an eigenvalue, for either sign. It uses a label-uniform finite Clifford transfer; it does not exclude eigenvalues above the threshold or in arbitrary angular families.

## Result

Let \(W\) denote the exact normalized-charge superspin action on the positive spectral space of \(h_3\). Fix the color-conjugation lift \(C\) by its natural exterior action in the supplied manuscript's polarization; its empty vector is fixed. Define

\[
\tau^W_{\lambda,\chi}
=\inf\left\{
\inf\sigma(h_{2,\mu}):
\mathcal H_{2,\mu}\ne0,\quad
V_\lambda\subset V_\mu\otimes V_{(\ell,0,0,0)},\quad
(-1)^\ell=\chi
\right\}.
\tag{1}
\]

The exact joint essential spectrum is

\[
\boxed{
\sigma_{\mathrm{ess}}
\left(h_3\big|_{\mathcal H^+_{3,\lambda,\chi}}\right)
=[\tau^W_{\lambda,\chi},\infty)
}
\qquad(\lambda_3>2).
\tag{2}
\]

The proof first transfers exact normalized charges on fixed positive spectral windows. Zero requires a separate argument: source profile compactness forces hypothetical narrow spectral packets with energies \(E_j\downarrow0\) to escape beyond the scale \(E_j^{-1/2}\); charge-dependent fast projections then transfer normalized charges without an error proportional to \(\delta/\sqrt{E_j}\). The equivariant scalar projection is substituted only after normalization. This closes the zero edge rather than taking a fixed-window estimate to zero. In fact zero is absent from the entire spectrum of the specified positive joint restriction.

## Input

* [Low-rank superspin channel](low-rank-superspin-channel.md): exact channel recoupling, the representation in (1), singleton exclusion for \(\lambda_3>2\), and channel coverage.
* [Positive-energy projection](positive-energy-projection.md): scalar fast extraction on the intrinsic \(2+1\) slice, with an exactly ordinary-rotation-equivariant map.
* [SU(3) exterior threshold](su3-exterior-threshold.md): invariant annular partition and the actual ordinary-sector exterior inequality.
* [Normalized-charge transfer](normalized-charge-transfer.md): the new functional-calculus lemma, including its proof.
* [Zero superspin edge](zero-superspin-edge.md): the energy-dependent rescaling and the uniform normalized-charge comparison needed to exclude zero.
* The supplied threshold manuscript, [Section 4](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex): the exact slice formula, scalar fast line, and its phase convention.
* The same manuscript, [Section 5](../input/openai/threshold-bound-state/sections/05-lifts.tex), Proposition prop:test-lifts, and [Section 6](../input/openai/threshold-bound-state/sections/06-profiles.tex), Proposition prop:profile-compactness and Lemmas lem:collision-removal and lem:intermediate-scales: corrected charge tests, exact local norm exhaustion, and removal of collision boundaries used at zero.

All new conclusions share the unit's research-derivation status and have not received independent review.

## First-order transfer controls normalized charges

Let \(A\) and \(B\) be self-adjoint operators on two Hilbert spaces, and let \(L\) be bounded with \(L D(A)\subset D(B)\). Suppose

\[
F=BL-LA,\qquad
\|Fu\|\leq\epsilon\|Au\|+\eta\|u\|.
\tag{3}
\]

For \(0<a<b<\infty\), let \(P=\mathbf1_{[a,b]}(A^2)\), \(s_A=\operatorname{sgn}A\), \(s_B=\operatorname{sgn}B\). Then

\[
\boxed{
\|(s_B L-Ls_A)P\|
\leq\frac{2(\epsilon\sqrt b+\eta)}{\sqrt a}.
}
\tag{4}
\]

There is no gap assumption on \(B\). Put \(Y=(s_B L-Ls_A)P\). The exact identity

\[
|B|Y+Y|A|
=(F-s_BFs_A)P
\]

has the convergent solution

\[
Y=\int_0^\infty
e^{-t|B|}(F-s_BFs_A)P e^{-t|A|}\,dt.
\]

The right exponential is bounded by \(e^{-t\sqrt a}\), which proves (4). The same argument gives target-zero-mode leakage at most \((\epsilon\sqrt b+\eta)/\sqrt a\).

Apply (4) to each full charge \(D_\alpha\), slow charge \(D_\alpha^s\), and an exterior extraction map. Since \(D_\alpha^2=H\), all source normalized charges \(c_\alpha=\operatorname{sgn}D_\alpha\) preserve the same band \(P\). Telescoping therefore transfers every finite Clifford word. The implementing rotation \(V_c(g)\) is a polynomial in this finite-dimensional Clifford algebra, with coefficients uniformly bounded on Spin(9). Exact ordinary-rotation covariance of \(L\) then transfers the superspin Haar projector:

\[
\|P_\lambda^{W_s}LP-LP_\lambda^W P\|
\leq
C_\lambda\frac{\epsilon\sqrt b+\eta}{\sqrt a}.
\tag{5}
\]

For a spatial cutoff alone, take \(L=\zeta\) and \(F=[D_\alpha,\zeta]\). Equation (4) proves the required commutator bound on a positive band. A spatial cutoff does not exactly preserve superspin, and none of the arguments below assumes that it does.

## Exterior map and its defect

Use the invariant annular partition from the ordinary exterior proof, preceded by a radial cutoff outside radius \(R_0\). Average its scalar cutoff construction over color conjugation as well; all relevant strata are invariant under that finite symmetry. Keep both the \(2+1\) and regular singleton components. Contract each with its scalar fast vacuum, and place the outputs in an orthogonal direct sum of copies of the corresponding full slow Hilbert space. The annulus label is a spectator with trivial group action.

Call this map \(L_{R_0,\delta}\), and let \(K\) be the direct sum of the channel Hamiltonians. It is a contraction. The slice density is included exactly. Its ordinary rotation and color-conjugation covariance are exact.

The first-order projection argument gives, simultaneously for every charge,

\[
\|(D_\alpha^s L_{R_0,\delta}
-L_{R_0,\delta}D_\alpha)u\|
\leq a_\delta\|H^{1/2}u\|
+b_{\delta,R_0}\|u\|,
\tag{6}
\]

where

\[
a_\delta\longrightarrow0\quad(\delta\downarrow0),
\qquad
\limsup_{R_0\to\infty}b_{\delta,R_0}
\leq C\delta.
\]

For the \(2+1\) part, this is the projected charge identity before taking the triangle inequality in the local form comparison. Its fast contribution is bounded by \(C\delta(\|H^{1/2}u\|+\|u\|)\). The projected remainder and the derivative of the scalar bra cost \(O(R^{-1})\). For the regular singleton part the internal perturbation is absent; its constants can depend on \(\delta\), while the defect vanishes as \(R_0\to\infty\). Partition derivatives cost \(O_\delta(R_0^{-1})\). Squared bounded overlap lets these estimates sum over all annuli without multiplying by their number.

For a normalized weakly null sequence of bounded form norm, the same raw commutator estimate and fast concentration as in the ordinary proof give

\[
\lim_{\delta\downarrow0}\liminf_{R_0\to\infty}
\liminf_n\|L_{R_0,\delta}\psi_n\|=1.
\tag{7}
\]

The radial interior disappears by local elliptic compactness. The noncommuting component disappears by the raw potential bound. The \(2+1\) extraction retains its norm up to \(O(\delta^2)+O(R_0^{-1})\); the regular singleton extraction retains its norm up to a vanishing error. At this stage no singleton component is discarded on a superspin argument.

Apply (5) with (6), first letting \(R_0\to\infty\) and then \(\delta\downarrow0\), on any fixed source band \([a,b]\subset(0,\infty)\). This proves that the extracted state becomes arbitrarily close in norm to the same exact channel superspin and conjugation sector. This step handles the nonlocal normalized-charge projection; ordinary covariance alone would not suffice.

## Color-conjugation convention

The canonical lift used here is the natural exterior action of the real color automorphism \(X\mapsto-X^t\) in the manuscript's \(T=\gamma^1\gamma^2\gamma^3\) polarization. It fixes the empty vector.

The source fixes the scalar fast vacuum over last-six-axis center configurations by requiring positive overlap with that empty vector. Color conjugation maps the fast Hamiltonian at \(c\) to the one at \(-c\) and fixes the empty vector. It therefore sends

\[
C_{\mathrm{fast}}\chi_0(c)=\chi_0(-c)
\tag{8}
\]

with sign \(+1\). Covariance and connectedness extend this phase relation to all center directions. The fast ground section is even, so rearranging slow and fast Clifford factors produces no extra sign.

Internal SU(2) conjugation is its inner gauge action, with the same exterior vacuum convention, and hence acts trivially on physical internal states. In the relative free Clifford factor, conjugation is fermion parity together with \(y\mapsto-y\). The exact free-factor trivialization and recoupling in the low-rank note convert this into plain antipodal pullback on the scalar multiplicity. Thus the actual convention in (1) is \(\chi=(-1)^\ell\), without an undetermined fast sign.

Replacing the full symmetry operator \(C\) by \(-C\) would exchange the names of the two sectors. That is a relabeling of the involution, not a change of the spectrum or of the argument.

## Exclusion below the positive threshold

Fix \(0<a\leq b<\tau^W_{\lambda,\chi}\). Suppose the spectral projection of the exact joint restriction onto \([a,b]\) had infinite rank. Choose an orthonormal sequence \(\psi_n\) in that projection. It is weakly null, and \(q_3(\psi_n)\leq b\).

Apply the exterior map. By (5)–(7), its projection \(f_n\) to the exact target joint sector has norm tending to one in the successive limits. The target superspin projection reduces \(K\), so it does not increase the form norm. Equation (6) and the contraction property of \(L\) give

\[
\limsup q_K(f_n)\leq b.
\tag{9}
\]

For \(\lambda_3>2\), the singleton superspin component of this exact target projection vanishes. The remaining \(2+1\) component satisfies the exact channel inequality

\[
q_K(f_n)\geq\tau^W_{\lambda,\chi}\|f_n\|^2.
\tag{10}
\]

Equations (9)–(10) contradict \(b<\tau^W_{\lambda,\chi}\). Therefore every such positive-band spectral projection has finite rank:

\[
\sigma_{\mathrm{ess}}
\left(h_3|_{\mathcal H^+_{3,\lambda,\chi}}\right)
\cap(0,\tau^W_{\lambda,\chi})=\varnothing,
\qquad \lambda_3>2.
\tag{11}
\]

This proof transfers the full superspin label. It does not infer the sharp value from a finite sum of ordinary sectors.

## Upper bound at the sharp value

For \(\lambda_3>2\), every admissible internal type in (1) has \(\mu_2\geq\lambda_3>2\). The previous SU(2) exterior argument makes the whole reducing sum over \(\mu_2>2\) compact, with a positive spectral gap. Thus a channel energy below any number greater than \(\tau^W_{\lambda,\chi}\) can be chosen as an actual internal SU(2) eigenvalue \(e>0\), with a finite rotation and Clifford orbit.

Fix \(E>e\), with \(k=\sqrt{2(E-e)}\). The exact recoupling of the internal normalized charges and the relative free charges gives angular amplitudes in the desired superspin and conjugation type. Multiply such an amplitude by a smooth large-radius radial annulus and \(e^{ik|y|}\). On the finite internal eigenspace, the leading channel charges are

\[
\sqrt e\,a_\alpha+\sqrt{E-e}\,b_\alpha(\widehat y)
=\sqrt E\,c_\alpha^{\mathrm{lead}}(\widehat y),
\]

and their normalized matrices obey the exact Clifford algebra. The scalar fast lift has charge defect tending to zero for this prepared channel state and every finite Clifford-multiplied amplitude. Internal spatial cutoffs may first approximate the eigenvectors in charge norm; sending the outer radius to infinity sufficiently rapidly removes their finite-moment requirement.

Applying the charge relation twice in the closed form produces a form Weyl sequence at \(E\). The normalized-charge spectral-calculus argument in the superspin route then shows that exact full-operator superspin and conjugation projection preserves its norm up to \(o(1)\). These reducing projectors preserve the Weyl residual and weak convergence to zero. Hence

\[
[\tau^W_{\lambda,\chi},\infty)
\subset
\sigma_{\mathrm{ess}}
\left(h_3|_{\mathcal H^+_{3,\lambda,\chi}}\right),
\qquad\lambda_3>2.
\tag{12}
\]

The endpoint follows by closedness. This construction approaches the sharp channel threshold with vanishing relative kinetic energy only after fixing each positive total energy \(E\); it does not require uniform normalized-charge control at zero.

## Exclusion of the zero edge

The estimates in (4)–(5) contain \(a^{-1/2}\). Taking \(a\downarrow0\) at fixed spatial cutoff would be invalid. Two additional steps remove that difficulty. The detailed proof is recorded in [zero-superspin-edge.md](zero-superspin-edge.md).

Suppose zero belonged to the spectrum of the selected positive joint restriction. Choose \(E_j\downarrow0\), \(\varepsilon_j\downarrow0\), and normalized packets \(\psi_j\) supported in mutually disjoint spectral bands \(E_j[1-\varepsilon_j,1+\varepsilon_j]\). They are weakly null. Every normalized-charge descendant stays in the same band, so the same is true of their finite Clifford orbit. This construction uses spectral projections and does not assume the packets are eigenstates or rely on (11).

Set \(L_j=E_j^{-1/2}\), dilate \(X=L_jx\), and put \(h_j=L_j^3\). For any one fixed unit charge, the rescaled pair corresponding to \(\psi_j\) and \(c_\alpha\psi_j\) satisfies

\[
D_\alpha(h_j,0)f_j=g_j+o(1),\qquad
D_\alpha(h_j,0)g_j=f_j+o(1).
\tag{13}
\]

The supplied profile compactness theorem applies to this pair, whose global graph norms are bounded. Corrected test lifts pass (13) to every proper cluster profile:

\[
D_\alpha^C F_C=G_C,\qquad
D_\alpha^C G_C=F_C.
\]

Collision removal gives these equations on the full center space. Hence
\(-\frac12\Delta_C F_C=F_C\). The internal profile factors lie in actual zero kernels, and the remaining center space is Euclidean with dimension at least nine; its free Hamiltonian has no positive \(L^2\) eigenstate. Every proper profile therefore vanishes. The source's exact norm-measure exhaustion makes the norm on every fixed rescaled annulus tend to zero.

Norm cannot hide at the rescaled origin. One may apply the source's intermediate-scale estimate directly, combined with local compactness and weak convergence of the original packets. Equivalently, the stronger annular constant in its exterior proof yields an exterior Hardy inequality \(q(F)\geq a_H^2\|F/r\|^2\) with \(a_H^2>1/2\). The IMS identity applied to \(g_R\psi_j\), where \(g_R=\eta(r)\min(r,R)\) and \(\eta\) cuts off a fixed core, gives

\[
(a_H^2-\tfrac12)
\int_{2R_0<r<R}|\psi_j|^2
\leq (1+\varepsilon_j)E_jR^2+C_\eta
\int_{R_0<r<2R_0}|\psi_j|^2.
\tag{14}
\]

The packet error is controlled by \(\|(H-E_j)\psi_j\|\|g_R^2\psi_j\|\leq\varepsilon_jE_jR^2\). Setting \(R=\varepsilon/\sqrt{E_j}\) and then taking \(j\to\infty\), \(\varepsilon\downarrow0\), excludes subscale mass. Consequently

\[
\int_{\{|X|\sqrt{E_j}\leq A\}}|\psi_j|^2
\longrightarrow0
\quad\text{for every fixed }A<\infty.
\tag{15}
\]

The same statement holds simultaneously for the finite Clifford orbit. Choose \(A_j\to\infty\) sufficiently slowly that a radial exterior cutoff at \(R_j=A_j/\sqrt{E_j}\) retains the norm of that entire orbit.

For the normalized-charge comparison in this regime, use the exact charge-dependent fast extraction \(T_\alpha\) associated with \(P_\alpha(b)\), rather than the common scalar extraction. Its projected fast charge vanishes exactly. The source's projected identity and the bounded derivatives of its kernel section give, on the \(2+1\) annulus,

\[
\|(D_\alpha^sT_\alpha-T_\alpha D_\alpha)u\|
\leq C R^{-1}\|u\|
+C R^{-3/2}\|D_\alpha u\|.
\tag{16}
\]

The constants are uniform over a fixed small \(2+1\) tube. The ordinary scalar extraction \(T_0\) satisfies
\(\|T_\alpha-T_0\|\leq C\delta\), by the source's fast-projection perturbation estimate and its compatible phase convention.

Apply the normalized-charge lemma to \(T_\alpha\), including the spatial localization commutators. Only after that step replace \(T_\alpha\) by \(T_0\). Since normalized charges are bounded, this replacement costs \(O(\delta)\), yielding

\[
\|(c_\alpha^sL_0-L_0c_\alpha)\psi_j\|
\leq C\delta+
O_\delta\bigl((R_j\sqrt{E_j})^{-1}\bigr)+o_j(1).
\tag{17}
\]

The same estimate holds for every required Clifford word. Singleton charts have no internal perturbation and use their exact scalar fast projection. Because \(R_j\sqrt{E_j}=A_j\to\infty\), the normalized-charge error tends to \(O(\delta)\), uniformly at the vanishing energies. Exact ordinary covariance of \(L_0\) now transfers the superspin projector with error \(O_\lambda(\delta)\).

The extraction \(T_\alpha\) is allowed to depend on the charge index. No common exact fast kernel is assumed away from commuting internal blocks. Only its bounded-distance comparison with the common scalar extraction is used after the individual charges have been normalized.

The scalar extraction retains norm \(1-O(\delta)\), while its form energy is at most \(O(\delta^2)+o_j(1)\) by the earlier local comparison. Project it to the exact channel joint sector. The singleton part vanishes because \(\lambda_3>2\); the \(2+1\) part has the strictly positive threshold (1). Taking \(j\to\infty\) and then \(\delta\downarrow0\) contradicts its channel form inequality. Zero is therefore absent from the spectrum of the positive joint restriction. Combining this with (11)–(12) proves (2) for every \(\lambda_3>2\).

## Consequence

The threshold in (2) is finite and positive. Since admissible internal types satisfy \(\mu_2\geq\lambda_3\), the earlier SU(2) Casimir estimate gives

\[
\tau^W_{\lambda,\chi}
\geq c(\lambda_3-C)_+^{4/3}.
\tag{18}
\]

This removes the finite fermion shift from the actual full-operator threshold comparison, rather than only from the asymptotic model. It applies to both conjugation signs in the stated exterior convention.

A strictly subthreshold variational state would now prove an eigenvalue in the exact joint sector. No such state is produced here, so the original positive-point-spectrum assertion remains unresolved.
