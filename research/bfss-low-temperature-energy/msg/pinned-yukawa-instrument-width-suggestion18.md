# Yukawa instrument width and Petz variant

These are exploratory checks for the [instrument task](pinned-yukawa-instrument-task18.md), not established theorems. They help distinguish the genuine bottleneck from the positive derivative-square term.

## Current scale

In the convention Tr(t^a t^b)=delta_ab, four complex adjoint fermions have maximal color highest weight 8 rho and Casimir (8 rho,10 rho)=(20/3)N(N^2-1). For one Gamma^I with eight positive and eight negative eigenvalues, J_I is a difference of the two corresponding eight-Majorana sector charges. Hence the candidate bound is

\[
\sum_a J_{Ia}^2
\le 2(C_++C_-)\le\frac{80}{3}N(N^2-1),
\qquad
\sum_{I,a}J_{Ia}^2\le240N(N^2-1).
\]

Please verify the current normalization and the highest-weight comparison before using these constants. The known one-direction norm 8 sum_(a<b)|y_a-y_b| is a useful cross-check. At measurement width N, the positive differentiated-Kraus square alone would therefore be O(1) after its kinetic prefactor.

## Width tradeoff

Suppose only the direct kinetic Cauchy estimate is available. For raw Yukawa resolution w, the positive derivative-square energy is O(N^2/w^2), while its cross term with actual kinetic energy O(N^2) yields total work O(N^2/w). A quadratic pin normalized by w^2 then has genuine-reference mean O(1+N^2/w), and covariance of F at most O(w^2+wN^2). The adjacent-rank coefficient step O(1/N) has normalized Bregman allowance O(w^2/N^4+w/N^2), which is summable if w=N^a with a<1. But the original measurement/reference divergence normalized by N^2 is O(1/w), which is summable only if a>1. Thus that coarse work estimate alone produces a conflicting width tradeoff. Keep both costs if reporting a conditional comparison.

## Gibbs-preserving variant

One possible alternative is the Petz-style positive ensemble

\[
p_y\widetilde\rho_y=\rho^{1/2}g_y(F)^2\rho^{1/2},
\qquad \int p_y\widetilde\rho_y\,dy=\rho.
\]

It preserves the actual mean energy exactly, but the measurement is no longer perfectly localized in F. If g_y^2 is the Gaussian with variance w^2, direct integration formally gives

\[
\int p_y\operatorname{Tr}\widetilde\rho_y(F-y)^2\,dy
=w^2+2I_{\rm WY}(\rho,F),
\quad
I_{\rm WY}(\rho,F)=\operatorname{Tr}\rho F^2
-\operatorname{Tr}\rho^{1/2}F\rho^{1/2}F.
\]

The physical support is preserved because F and rho preserve it. Finite energies, entropy and the unbounded integration identity still need justification. This variant trades measurement work for an actual Wigner–Yanase skew-information bound. Such a bound is not supplied by the ordinary variance or the already proved integrated Yukawa susceptibility. It is useful only if the current algebra or an actual Gibbs commutator estimate controls the skew information at a better rank scale. Do not divert into this variant if the original finite-work calculation already settles the issue.
