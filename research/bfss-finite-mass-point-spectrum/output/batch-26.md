# Twenty-sixth research batch

## Outcome

**Physics Atlas #70 remains unresolved.** This batch isolates a collective binary cancellation and factors the connection squeeze through the actual discarded component. It does not construct an exact positive eigenvalue sequence or prove uniform exclusion in the prescribed massive window. The new derivations await independent review.

Owner requested a pause because the weekly quota is low. This report closes the work already under way; further research is deferred until Owner resumes the goal. The full [ENTRY.md](../ENTRY.md) was reread at continuation. The forum was checked once during this batch, with no new partner report at that check. All work stayed in this unit and temporary files.

## Collective binary correction

For a scalar binary axis, put $N=n+m$, $M=nm$, and let $d$ denote the cross-block frequency. The [complete local calculation](../work/binary-collective-band.md) includes the physical slow differential operator before restricting its coefficients to the axis. The order-$d^{-2}$ vacuum scalar term cancels on the entire slow Clifford space:

$$
\frac{NM}{d^2}
\left(
\underbrace{7}_{V_4}
-\underbrace{16}_{\text{mixed Yukawa Schur}}
+\underbrace{1+8}_{\text{Gaussian and Slater Born}}
+\underbrace{4}_{\text{orbit spin}}
-\underbrace{4}_{\text{slow divergence}}
\right)=0.
\tag{1}
$$

The slow-divergence term is lost if one freezes the background before differentiating. Equation (1) is a local differential-expansion coefficient, not the ground energy of a separately frozen nonlinear fiber Hamiltonian.

A pointwise even Spin rotation gives the first normal form

$$
H_0+R_1,\qquad H_0=d(\mathcal N_B+\mathcal N_F),\qquad
R_1P_0=0,\qquad
[R_1,\mathcal N_B+\mathcal N_F]=0,
\qquad
|R_1|\le C\sqrt{N/d^3}\,H_0.
\tag{2}
$$

This form bound holds for all fast occupations and all slow Clifford states. It follows from a color-Dirac coefficient norm $O(\sqrt N)$ and a boson/fermion annihilator-row bound. The explicitly defined first normal form therefore has a gap comparable to $d$ when $d^3\gg N$. The transformed full Hamiltonian has additional terms not bounded by (2).

The projected transverse slow principal metric has relative coefficients

$$
\frac m{d^3},\qquad \frac n{d^3},\qquad \frac N{d^3}
\tag{3}
$$

on the two children and the relative center. Thus both the first normal form and the metric involve the per-mode parameter $N/d^3$. The first corrected vacuum may nevertheless have norm squared of order $NM/d^3$; a small overlap correction is not assumed.

The complete scalar cancellation does not remove the normal vacuum column. After the first rotation, the actual slow jet has scalar two-boson column $-\sqrt2 N/(4d^2)$ per real mode. At physical rank two, it also has the nonzero four-boson column

$$
\langle4_{x_1},0_F|H_{\mathrm{eff}}^{(2)}|0_B,0_F\rangle
=-\frac{\sqrt6}{8d^2}I.
\tag{4}
$$

A further Gaussian squeeze removes the scalar quadratic column at this order, but cannot remove (4). A further non-Gaussian correction, together with the slow velocity and orbit connection, remains necessary. The preceding [actual complement theorem](../work/binary-background-band.md#absolute-width-complement) still requires $d^3\ge CNM$; it has not been improved to $d^3\ge CN$.

## Actual squeeze insertion

Use the actual extraction maps from [Homogeneous current and rank cost](../work/homogeneous-current-rank.md): $F=\Gamma V$, $\eta=Fu$, and

$$
B=\Gamma^*\Gamma,\qquad D=(I-B)V,\qquad d_{\mathrm{disc}}=Du.
\tag{5}
$$

The [new factorization](../work/squeeze-discard-current.md) rewrites the signed squeeze contribution as

$$
F^*\mathcal E_{\mathrm{sq},\alpha}F
=\frac{3i}{2}(\mathcal W_\alpha-\mathcal W_\alpha^*),
\qquad
\mathcal W_\alpha
=\mathcal E_\alpha+\mathcal T_{g,\alpha}+\mathcal J_{d,\alpha}D.
\tag{6}
$$

Here $\mathcal E_\alpha$ consists of commutators with the actual fast dependence of the partition and its slow derivative; $\mathcal T_{g,\alpha}$ is an original-gate term. The last term contains the actual discard, without a derivative of that discard or division by a partition factor. Fast parity removes the leading fast derivative between the principal Gaussian row and its squeeze row.

The quantitative calculation proposes the following remainder and discard estimates, in the accepted common physical weight $\Omega$ and at the established floor:

$$
\|\Omega^2\mathcal E_\alpha\Omega^2\|
\le Cn^9\delta^{-4},
\qquad
\|\Omega^{5/2}\mathcal J_{d,\alpha}d_{\mathrm{disc}}\|
\le Cn^3\delta^{-1}
\|\Omega^{3/2}d_{\mathrm{disc}}\|.
\tag{7}
$$

The bounds in (7) are **provisional**: the sharper label-summed scalar jet estimates and their weighted aggregation still need a complete standalone justification. The exact algebra (6) is separate from that quantitative gap. The gate identity and its arbitrarily high fixed polynomial decay follow from integration by parts and the established Gaussian moments. Thus the critical squeeze has an exact decomposition into a partition commutator remainder, an original-gate tail and an actual discard pairing; the proposed faster decay of the first term remains to be completed.

Equation (6) is an insertion of the coefficient current through $F$. Since $F$ is not unitary, it is not by itself the commutator of a physical self-adjoint observable. The complete Gram current, moving-floor term, recursive source and excited-child terms remain. Their signed assembly and useful rank bound on the actual massive spectral band are still open.

## Resume point

The binary route should control the full normal vacuum column by a further correction or a positive supersymmetric construction, including all slow differential terms. The current route should first complete the quantitative scalar-jet and weighted-sum justification behind (7), then combine (6) with the full physical Gram/source identity and the ground-preserving generator. The preceding [massive-band Hardy criterion](../work/mass-window-hardy-weight.md#actual-band-inequality) is available only after that physical observable and remainder are constructed.

The angular-band and radial-normalizability route has no new completed result in this batch. It remains at the [twenty-fifth-batch conclusion](batch-25.md#radial-compatibility-and-actual-angular-scale). Neither the low spectral radius barrier nor the binary/current identities distinguish point spectrum from continuous spectrum.

## Record

The [source record](../work/source.md) distinguishes the direct BFSS calculations from the single added representation-theory reference. The derivation includes a character proof of the adjoint-spin decomposition and cites Sternberg's Theorem 17 for that standard statement. No external BFSS spectral result, partner-local proof, independent proof audit or numerical spectral test is added.

Scoped document-integrity checks passed for seven changed or new Markdown files: 26 new or changed local-link occurrences, 13 distinct targets, eleven heading-anchor occurrences, 83 display pairs and two changed status-table rows. Equation-tag uniqueness, block closure, control characters and whitespace also passed. These checks do not change the provisional status of the quantitative squeeze estimates.
