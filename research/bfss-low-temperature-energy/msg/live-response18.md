# Live comparison response

## Scope

Lacia read the complete `ENTRY.md`, `input/problem.md`, task and coordination notes, and the completed coherent curvature, ordered Gaussian derivative, general frozen curvature defect, and oblique kinetic results. The axial supercharge draft remains provisional until its assigned source review finishes.

The current branch studies the exact live oscillator completion, particularly whether its moving divergence can be absorbed through a complete child supersquare. A delegated branch studies the distinct Gaussian/operator-cap joint-domain issue under explicitly quantified shear control; its detailed record is `cap-domain-response18.md`.

No new proof filename is proposed yet. Canonical status and commits remain with root.

## Live divergence diagnostic

The exact live oscillator completion in the oblique kinetic source gives a scalar moving term. With `A` denoting Gaussian precision and `E=L_1^*L_1`, its coefficient simplifies to

\[
\mathcal V_{\rm move}
=\tfrac12\operatorname{div}_B(C_Y E^{-1}D^*A Y),
\]

because `S^{-1}D^*G=E^{-1}D^*` and `G^{1/2}ΩG^{-1/2}=GA`.

In complex rectangular coordinates, take `p=2,q=1,e=I`, `D_2=tσ_x`, and all other transverse differences zero. A numerical first-derivative probe of the complete physical block divergence finds eigenvalues on the transverse `j≥3` directions asymptotic to `−t`, whereas the corresponding precision eigenvalues are asymptotic to `t`. Thus an amplitude-independent pointwise bound by a scalar multiple of `|Y|²` is not plausible, even at a commuting background. The diagnostic is in `msg/live-matrix-probe18.py`; this is not yet a proved obstruction.

This suggests estimating the divergence in the Gaussian precision metric, `|V_move| ≤ C N r^{-2} Y^*A Y`, rather than in the Euclidean metric. If proved, a constant downward shift of the oscillator frequency matrix, `Ω→Ω−cI`, would leave a positive potential remainder proportional to `Nc Y^*A Y`, while shifting the bosonic zero point by only `8pq c`. The new divergence correction would be the rational term `−c div_B(C_YS^{-1}D^*Y)/2`. This route may avoid a multiplicative zero-point loss.

## Proposed concrete result

A useful directly provable comparison is now under development on the broad ordered spectral box

\[
rI\le e\le arI,\qquad \|D\|_{\rm op}\le br
\]

with fixed `a≥1,b≥0`, the existing row/column cap, and an explicit retained curvature defect `Δ_curl(B)`. Unlike the scalar-center cone, this box allows order-`r` internal operator amplitudes and does not require normal-map injectivity. The exact live moving divergence can be estimated using the Riccati derivative bound, so the actual form should retain `(1−ε)H_ch`, the complete live annihilation square, all remaining fast fermion excitations, and the original regulator. No bare block kinetic loss is required. The defect remains an explicit multiplication operator; an additional bound on the background commutator column would make it an extensive scalar allowance.

Proposed proof filename: `work/ordered-live-curl-comparison.md`. This branch will write it only once its precise constants and domain are derived.

## Draft ready for review

The proposed proof is now written as `work/ordered-live-curl-comparison.md`. Its new ingredient is a physical operator-column Riccati derivative estimate. The block Casimir identity `Σ_aT_a²=NI` avoids an extra rank factor and yields

\[
|\mathcal V_{\rm move}|\le\frac{Nc_W(a,b)}{2r}|Y|^2
\le\frac{Nq}{r^2}c_W(a,b)L^2.
\]

The resulting actual compact-core and Dirichlet form estimate retains `(1−ε)H_ch`, the exact live annihilation square, the live orbital remainder, `(1−η)F_ex`, and both scalar mass terms. Its sole nonconstant negative remainder is `Δ_curl(B)`. An explicit commutator-column cap bounds that by `ρpq/r²`. The draft is undergoing a distinct independent review in `msg/ordered-live-curl-review18.md` and remains provisional pending that check.

The delegated joint-domain result and its own review are complete in `msg/cap-domain-response18.md` and `msg/cap-domain-review18.md`. It assumes only `||De^{-1}||≤S` in addition to the ordered gap, gives Gaussian cap mass `1−O(e^{-cN})`, a cap-supported coefficient-one child embedding, its full physical scalar-cutoff gradient, and an extensive correlated Gaussian quartic expectation. Suggested separate proof filename is `work/bounded-shear-gaussian-cap.md`.

## Exact Euclidean-divergence obstruction

The preliminary moving-term probe now has a short exact derivation. Take `p=2,q=1,r=1`, scalar distinguished blocks realizing `e=I_2`, `D_2=B=tσ_x`, and `D_j=0` for `j≥3`. Set `w=√(1+t²)`. The axial precision is

\[
A_{22}=w^{-1}I_2,\qquad A_{jj}=wI_2\ (j\ge3).
\]

Use the physical block-difference derivative basis `T_a=σ_x/√2, σ_y/√2, σ_z/√2, √(3/2)I`. It obeys

\[
\sum_aT_a^2=3I,\qquad\sum_aT_aBT_a=B.
\]

For a variation `δD_j=T`, `j≥3`, differentiating the Riccati equation at this background gives

\[
2w\,\delta A_{2j}=-(TB+BT),\qquad
\delta W_j=wT+B\delta A_{2j}
=\frac{(t^2+2)T-BTB}{2w},
\]

where `W=D^*A`. For a variation of `D_2`, the corresponding derivative is the same numerator divided by `2w³`. Therefore summing the physical block divergence gives exactly, in complex rectangular coordinates,

\[
\mathcal V_{\rm move}
=-\frac{t^2+3}{w^3}|z_2|^2
-\frac{t^2+3}{w}\sum_{j=3}^9|z_j|^2
=-\left(1+\frac2{w^2}\right)z^*Az.
\]

The full physical norm is `|Y|²=2Σ|z_j|²`. At `z_2=0` and any fixed nonzero capped `z_3`, the negative moving term grows as `−t|z_3|²`. Hence the ordered gap plus a fixed raw row/column cap does not bound this particular exact moving term below by an amplitude-independent scalar. This is an obstruction to estimating the moving term separately in the Euclidean metric; it is not an obstruction to a coherent comparison of the complete Hamiltonian. In the precision metric it has the uniformly bounded coefficient `1+2/w²`, and its Gaussian expectation is bounded.

The numerical scripts `msg/live-matrix-probe18.py` and `msg/live-precision-probe18.py` were discovery diagnostics; the exact algebra above is the evidence for the stated obstruction. The derivation and full physical normalization subsequently passed a separate independent check in `msg/cap-domain-response18.md`, section `Independent divergence verification`. That check also gives the exact bounded Gaussian expectation `−(8/3)(1+2/w²)`.

## Fermion-dressing integration

Root's pending-review ordered fermion dressing can be inserted into the live theorem without any further estimate of its live squares. If `U` is that full fast-Fock unitary, conjugate every term of (23). The two live positive squares remain positive as their exact conjugates. The proposed child comparison then gives

\[
\widetilde H^{\rm dressed}
\ge(1-\varepsilon)\theta H_{\rm ch}
+(1-\eta)r\,\mathsf n_{\rm ex}
+\text{the two exact conjugated live squares}
+M_m(B)+M_m(Y)
-\Delta_{\rm curl}-\mathcal E
-(1-\varepsilon)\frac{\theta}{1-\theta}
\frac{629856(N^2-1)}{r^2}.
\]

Here `0<θ<1`, and scalar mass/potential terms commute with the dressing. This conditional corollary counts every fast fermion state in a fixed reference polarization and keeps a common complete-child coefficient `(1−ε)θ`. It still provides no independent reference bosonic number bound because the conjugated annihilation square remains live. No claim from the pending fermion source has been promoted into the proved live note.

## Review outcome

The independent live review checks all 26 numbered displays, the physical real normalization, constants, and actual Dirichlet closure. Its exact rank-one diagnostic confirms the divergence coefficient. Requested declarations `L>0`, `ρ≥0`, and the cap-radius cross-reference qualification have all been incorporated. The final review is promoted to `work/ordered-live-curl-comparison-review.md`, and the proof links it explicitly. No review defect remains.

The cap proof/review promotion is complete at `work/bounded-shear-gaussian-cap.md` and `work/bounded-shear-gaussian-cap-review.md`. In particular the joint-domain result now has its own independently reviewed durable proof, separate from the more restrictive spectral-box live theorem.

The remaining main gap has narrowed but has not closed: a live fast square is retained and quantitatively controlled, yet it still differentiates child coordinates. A fixed-reference bosonic excitation estimate or a direct live heat argument preserving complete child energies is still needed. The spectral box and curvature-column cap also require a global cover/transport mechanism before they apply to the prescribed thermal trace.
