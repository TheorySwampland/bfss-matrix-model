# Operator curvature Gibbs review

## Scope

The research lead read all twenty-one numbered displays and the complete prose of [Scalar curvature and an operator curvature counterexample](operator-curvature-gibbs-probe21.md). The scalar Cameron--Martin argument and the rotating-kernel counterexample were developed jointly with the author. This is a separate complete proof check of that shared construction, not a claim of a third independent derivation. No additional reviewer or numerical Hamiltonian certificate is used.

The complete note passes. Its positive theorem concerns a scalar oscillator curvature, bounded linear internal sources, and the ordinary unprojected trace. Its negative theorem concerns an extension based solely on directional operator-order curvature. The actual BFSS tail remains unresolved.

## Scalar theorem check

The oscillator form absorbs the bounded internal linear source, giving finite heat traces. The periodic covariance has equal-time value
\[
c_\beta=\frac{\coth(\beta m/2)}{2Mm},
\qquad
\int_0^\beta C_\beta(\tau,0)\,d\tau=\frac1{Mm^2}.
\tag{1}
\]
The second identity, including its lack of an extra factor of \(\beta\), fixes the source displacement.

The original time-ordered internal trace need not be positive along a path. Its norm is bounded by a Gaussian-integrable linear exponential. Cameron--Martin translation therefore applies to that matrix functional directly. It produces exactly the deterministic bounded perturbation \(sC_\beta(\tau,0)J(v)\) of the same Hamiltonian, not a new reference partition function.

For each Dyson term, the heat intervals sum to \(\beta\). Schatten exponents \(\beta/t_i\) consequently produce exactly one factor of the actual \(Z\). The bounded insertions contribute their operator norms, and the ordered simplex sums to the scalar exponential. This proves the claimed moment-generating function with its original normalization. The positive measured position law then permits Chernoff's inequality. Displays (1)--(9) pass, including noncommuting \(B,J_a\), arbitrary real \(s\), and every direction \(v\).

## Counterexample check

| Display | Check |
| --- | --- |
| (10)--(12) | \(P(x)=r^2I-xx^{\mathsf T}\) is nonnegative and has the stated directional Hessian. The claimed finite-coupling covariance violation follows after the limit and moment steps below; it is not inferred from a ground-state substitution alone. |
| (13)--(14) | The kernel consists of \(fn\). The section has unit norm, zero scalar connection, and derivative square \(2/r^2\). Its kinetic form therefore adds exactly \(1/(Mr^2)\). Smooth sections away from the origin are dense in the constrained form domain. |
| (15)--(17) | The Friedrichs radial equation gives \(\nu_\ell(\nu_\ell+1)=\ell(\ell+1)+2\). The lowest value is \(\nu_0=1\), so the ground energy is \(5m/2\). The vector \(x e^{-Mm r^2/2}\) is an exact eigenvector for every penalty strength. Dilation gives radius \(E/(Mm^2)\) in each radial eigenstate. |
| (18) | The increasing-form limit acts on the proper closed kernel subspace and is extended by zero outside it. The lead checked the cited Simon Theorems 4.1--4.2. Oscillator compactness plus min--max identifies the complete limiting eigenvalue sequence, and the oscillator heat supplies a summable domination. |
| (19)--(20) | The multiplier \(r\wedge R\) has gradient at most one. Its form identity controls the fourth moment before the unbounded multiplier is used. The exact trial lower bound on \(Z_\kappa\) and the oscillator upper heat bound give uniform thermal fourth moments. Trace-norm convergence plus truncation therefore proves convergence of the actual radius. |
| (21) and scope | The full symmetrized Hessian block has value \(-6\) on \(u_a=e_a\), despite directional positivity and positivity of the unsymmetrized Gram block. The note does not conflate these notions. |

The final strict comparison is
\[
\frac{5}{2Mm}>
\frac{3}{2Mm}\coth(\beta m/2)
\quad\Longleftrightarrow\quad
\beta m>\log4.
\tag{2}
\]
The positive gap survives at every sufficiently large finite penalty. Joint rotations and parity then give a centered covariance exceeding the scalar Gaussian covariance in each unit direction.

For integer spin \(S\), a real spherical-harmonic basis makes the normalized kernel section and its zero scalar connection explicit. The addition theorem gives derivative square \(S(S+1)\), and its solid-harmonic Gaussian is an exact eigenvector at \(m(S+3/2)\). The same fixed-\(S\) compactness and moment argument applies. Thus this extension also correctly excludes an internal-dimension-independent radius bound based only on the stated directional curvature. It assumes no rate uniform in \(S\).

## Limitation

The counterexample's quadratic coefficient operators do not commute, whereas the actual BFSS bosonic coefficients are commuting multiplication operators in the other matrix coordinates. The scalar theorem also does not supply a projected trace estimate: fixed directional color sources can leave the singlet subspace, and the unrestricted Hölder bound has the ambient heat normalization. Both limitations are explicit in the source. This batch establishes the stated theorem and counterexample, with no new actual BFSS moment bound or requested limit.
