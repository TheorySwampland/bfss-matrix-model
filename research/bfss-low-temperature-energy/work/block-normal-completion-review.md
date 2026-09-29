# Block-normal completion review

This is an independent written audit of [block-normal nonlinear completion](block-normal-completion.md), read in full, including its quadratic input from [block normal quadratic comparison](block-normal-quadratic.md). The normalization was checked against the [problem](../input/problem.md), the complete fermion coefficient estimate, and the Gaussian transport argument in [Gaussian fast quartic control](gaussian-fast-quartic.md).

**Verdict.** Equations (1)–(16) pass as statements about the frozen adapted normal fiber and its stated Dirichlet cone. They retain the actual curvature pairing, every normal cubic and quartic term, and the complete fermion space. They do not establish a comparison with the varying physical kinetic operator or an actual singlet heat trace.

## Normalization and quadratic input

For a complex block pair of dimension \(h=n_sn_t\), \(R^*R=K\ge g^2\) makes \(R\) injective. Its normal complement therefore has complex dimension \(8h\), or real dimension \(16h\). Restoring the conjugate block doubles the squared Hilbert–Schmidt norm of a raw complex entry. In orthonormal real coordinates, this gives bosonic ground energy \(\tfrac12\operatorname{Tr}_{\mathbb R}\Omega=\operatorname{Tr}_{\mathbb C}\Omega\), with no additional factor in the frequency.

The linear commutator map satisfies \(L^*L=1_9\otimes K-RR^*+E\). The background pairing contributes one further \(E\); its real quadratic form is exactly \(N\langle Y,EY\rangle/2\). Compression to \(\ker R^*\) consequently gives the displayed \(\Omega^2=P(1_9\otimes K+2E)P\). Assumption (2) implies \(\Omega^2\ge g^2/2\).

The quadratic source's vacuum estimate was checked with its gauge compression retained. For \(M=1_9\otimes K+2E\), trace-square-root compression gives

\[
\operatorname{Tr}_{P}\sqrt{PMP}
\ge\operatorname{Tr}\sqrt M-
\operatorname{Tr}\sqrt{W^*MW},
\qquad W=RK^{-1/2}.
\]

The linear trace perturbation vanishes because \(E_{II}=0\), and \(\|2E\|_{\mathrm{HS}}^2=8J^2\), where \(J^2=\sum_{I<J}\|[R_I,R_J]\|_{\mathrm{HS}}^2\). The quadratic remainder costs \(2\sqrt2J^2/g^3\). The exact gauge compression and its favorable weighted commutator sign bound the remaining excess by \(J^2/g^3\). The Clifford-curvature term has zero spin trace, so tangent concavity gives \(\operatorname{Tr}|\Gamma\cdot R|\le16\operatorname{Tr}\sqrt K\). These steps establish the coefficient \(1+2\sqrt2\) used in (15).

For each block pair, the cross fermion ground energy is \(-\operatorname{Tr}|\Gamma\cdot R|/2\). Traces of block commutators vanish, eliminating the mixed term in the Hilbert–Schmidt square of their left-minus-right action. Summing block pairs gives \(\sum J^2\le2V_{\rm int}\), with the original total-rank coupling \(N\). Thus both inequalities in (15) have the stated normalization.

## Arbitrary covariance bound

The proof of (8) does not assume that the commutator mean vanishes. For each spatial pair and output color, the real symmetric quadratic coefficient has squared Hilbert–Schmidt norm \(N\). Its centered Gaussian variance is therefore at most \(2Nc^2\) for any ambient covariance \(0\le C\le c1\). Summing gives the first \(18d/(N\rho_{\rm f}^2)\).

The structure-constant rows are orthogonal with squared norm \(2N\). Hence their action on the cross-spatial covariance block satisfies

\[
\sum_a|m_a|^2\le2N\|C_{IJ}\|_{\rm HS}^2
\le2Ndc^2.
\]

This contributes the second \(18d/(N\rho_{\rm f}^2)\). The total constant \(36\) is correct, including degenerate ambient covariance and arbitrary correlations within its intrinsic support.

The oscillator ground-state transform, Gaussian logarithmic Sobolev inequality, and transport inequality use only the largest covariance eigenvalue. Spectral clipping supplies the same Lipschitz constant \(8\epsilon_Y\rho_{\rm f}\) on every normal subspace. Minkowski's inequality followed by \((x+y)^2\le2x^2+2y^2\) consequently gives exactly \(128\epsilon_Y^2N_b+36d/\rho_{\rm f}^2\) in (9). Summing auxiliary components introduces no dimension factor.

## Nonlinear identity and excitation

Every background map in (10) preserves an unordered block pair. The output \(st\) of \(Q_{\rm cross}\) contains only products through a third block, and therefore no coordinates from the pair \(st\). This remains true after imposing the adapted normal constraint or diagonalizing \(\Omega\) within that pair. It proves \(\operatorname{div}b=0\) without requiring rootwise diagonality inside a block pair.

The complete potential expansion is (5): its quadratic term already includes the internal curvature pairing; its cubic term is precisely the pairing with \(Q_{\rm cross}\); and \(V_Q\) contains both diagonal and cross quartics. Substituting \(b=\Omega^{-1}L_X^*Q_{\rm cross}\) reproduces that entire cubic term. The exact remainder in (12) is therefore \(V_Q-N|b|^2/2\), with no omitted term.

Since \(L_X^*L_X=\Omega^2-PEP\) on the normal space, \(\|\Omega^{-1}L_X^*\|^2\le3/2\). The remainder need not be positive, but the proof correctly retains it when recovering ordinary excitation:

\[
N_b\le2K_{\rm B}+4V_Q,
\qquad
K_{\rm B}\ge
\left(\frac12-256\epsilon_Y^2\right)N_b
-\frac{72d}{\rho_{\rm f}^2}.
\]

No canonical commutation relation for the nonlinear first-order operators is needed.

## Fermion constant and domain

The complete coefficient estimate \(\sum_{I,a}B_{Ia}^2\le240Nd\) passes to any orthonormal real normal restriction: completing that restriction to an orthogonal basis preserves the total sum of squares, and the omitted squares are positive. Commutation between distinct fermion matrices is unnecessary. With the background frozen, the ordinary annihilator cross term is exactly \(F_Y\), yielding \(120d/(\delta\rho_{\rm f}^2)\).

The choices \(\epsilon_Y=1/64\) and \(\delta=1/8\) leave \(5N_b/16\), with scalar constant \(72+960=1032\). Thus (14) and (16) are all-state form comparisons with the displayed constants.

At each fixed background and rank, the stated cone is bounded and its polynomial coefficients are bounded on the closure. Compact-core identities therefore extend to the Friedrichs Dirichlet form domain. No uniform bound on the largest background frequency is needed for that pointwise closure argument or for the displayed numerical estimates.

The note correctly leaves the varying normal metric, horizontal connection, Jacobian, coordinate cover, collision region, and internal kinetic comparison outside this theorem. In particular, the internal quartic deficit cannot simply be dropped, and no fermion excitation gap or complete physical heat factorization is claimed by (16).
