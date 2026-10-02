# Native screen Ward review

The complete [source](native-screen-ward.md), including equations (1)–(22), its differentiability argument, and its physical-coordinate restriction, passes this independent review. The conclusion is an exact operator identity and derivative decomposition. It does not establish the missing charged native-weight inequality or an integrated replacement with the requested kinetic remainder.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [native energy source](native-screen-energy.md), and relevant actual carrier in [Adaptive partial screen](radial-screen-control.md) were read before this audit. The review retains the common flavor label, full fermion target, operator Gram, and arbitrary external correlations.

## Native map

Equations (1)–(5) use the actual complex dimensions \(8nq\) and \(9nq\). Frame covariance and the determinant identity imply \(w_{A^U}(UY)=w_A(Y)\). Since the frame is a Hilbert–Schmidt isometry, the common support lies in the fixed Euclidean ball \(\|Y\|_2\le a\sqrt{9q}\). Conversely the native domain contains an open Euclidean ball about zero. Polynomial injectivity therefore proves strict Gram positivity, without a uniform lower eigenvalue estimate.

The exponent \(p/2=9q\ge9\) makes both the weight and its first base derivative vanish at the moving boundary. On a compact set of bases, the polynomial expression and its first derivative are uniformly dominated on the common compact coordinate support. This justifies local continuous differentiability of the stacked map and its Gram. Finite-dimensional positive spectral calculus then gives the same regularity for the inverse square root. The all-orders orbit statement is restricted to the finite-dimensional Gram functions and their inverses, whose conjugation laws directly imply smoothness; in particular the second Gram derivative in (22) is justified. The target representation has unbounded infinitesimal generators, so its finite covariance alone does not imply all-orders Hilbert-space differentiability of \(\mathsf B\) or \(\mathsf J\). Only their continuously differentiable regularity is used. No boundary distribution is omitted.

## Covariance and Ward identity

Equations (6)–(10) follow with the displayed signs. The target representation differentiates to \(\mathcal S_t=\tau_{\mathcal F}(t)-\mathscr L_t\), because its coordinate argument is \(U^*Y\). Thus \(D_{X_t}\mathsf B=\mathcal S_t\mathsf B-\mathsf B\tau_E(t)\), and all Gram functions transform by carrier conjugation. Differentiating the normalized covariance, rather than a scalar normalization, gives the same exact Ward equation for \(\mathsf J\).

For a coefficient section, the extra term is exactly \(\mathsf J(D_{X_t}\xi-\tau_E(t)\xi)\). The input singlet equation with the external corner fermion generator therefore becomes the output singlet equation with both fermion generators retained. Tensoring the identities with the external identity preserves arbitrary correlations. No factorization or separate averaging over positive and negative carriers enters the calculation.

## Normalized connection

Equation (11) depends on the reality of the weight and on the absence of other base-dependent factors in \(\mathsf B\). Its two matrix adjoints coincide, giving \(\mathsf B^*D_v\mathsf B=\tfrac12D_v\mathsf G\). This identity remains an operator identity when the Gram is not diagonal.

Writing \(\mathsf G=\mathsf H^2\), direct differentiation gives

\[
\mathsf J^*D_v\mathsf J
=\frac12\mathsf H^{-1}(D_v\mathsf G)\mathsf H^{-1}
-(D_v\mathsf H)\mathsf H^{-1}
=\frac12[\mathsf H^{-1},D_v\mathsf H].
\]

This verifies (12), including anti-Hermiticity. Substitution of \(D_{X_t}\mathsf H=[\tau_E(t),\mathsf H]\) proves (13); compression of the differentiated covariance proves (14). In a positive eigenbasis the coefficient is exactly \((h_i-h_j)^2/(2h_ih_j)\), proving (15). The two-dimensional example is correctly described as an algebraic indication of missing Gram information, without claiming its realization by an actual native carrier.

## Positive derivative remainder

The orthogonal projection onto the image of the unnormalized map is \(\Pi=\mathsf B\mathsf G^{-1}\mathsf B^*\). Projecting \(D_v\mathsf J=(D_v\mathsf B)\mathsf H^{-1}+\mathsf B D_v\mathsf H^{-1}\) off this image removes the second term. Expanding the projected square and using (11) gives exactly (16), with the ordered middle product \((D_v\mathsf G)\mathsf G^{-1}(D_v\mathsf G)/4\). Positivity follows from the projection expression and requires no commutation hypothesis.

The range component of \(D_v(\mathsf J\xi)\) is \(\mathsf J(D_v\xi+\alpha_v\xi)\); its orthogonal component is \(\beta_v\xi\). Their squared norms add, proving (17). Young's inequality applied only to the range component gives (18), with coefficient \(1+\eta\) on the original corner kinetic form and coefficient \(1+\eta^{-1}\) on the connection square. The positive orthogonal remainder retains coefficient one. The source correctly leaves the resulting remainder unbounded.

Equation (19) is the Euclidean least-squares formula for a gradient expressed through spanning orbit vector fields. The Moore–Penrose inverse retains both the actual inertia and stabilizer kernel. There is no replacement by an unweighted color Casimir.

## Full gradient distinction

Equation (20) follows from differentiation of the polynomial intertwiner. Its carrier factor is \(\mathsf H\tau_E\mathsf H^{-1}\), with exactly that order. The actual fermion generator cannot be deleted. This is the polynomial color-angular derivative; the Ward identity for the full wavefunction also contains the derivative of the weight.

For (21), let \(R_Y:t\mapsto tY\) between the real Hilbert spaces with their Hilbert–Schmidt metrics. The bound \(\|R_Y\|\le\|Y\|_{\mathrm{op}}\) implies \(R_YR_Y^*\le\|Y\|_{\mathrm{op}}^2I\). Composing with the polynomial differential gives the first operator inequality in (21). The support bound gives the second. Its direction only bounds color-angular derivatives by the full Euclidean derivative; it does not estimate the latter from the former.

Finally, in the stated auxiliary scalar-fermion case,

\[
\sum_a[\tau_a,[\tau_a,\mathsf G]]
=-2C_E\mathsf G-2\sum_a\tau_a\mathsf G\tau_a,
\]

while the angular form is \(-\sum_a\tau_a\mathsf G\tau_a\). This verifies the sign and factor \(1/2\) in (22). The source correctly withholds this simplified equation for the actual nontrivial fermion target.

## Scope

Every derivative in the source is taken in fixed reference coordinates, with fixed measure and the stacked flavor label. Passing to physical normal coordinates introduces \(DV\), and a tube half-density introduces additional derivatives. These terms do not satisfy (11) merely because the original real-weight map did.

The source identifies the exact connection and positive metric that an integrated Ward argument would need to control or cancel. Neither covariance nor the charge bound alone supplies that estimate, and the full polynomial derivative has directions absent from the color Ward equation. The source makes no assertion about the full physical screen, the entropy comparison, the actual Gibbs input, or a BFSS limit.
