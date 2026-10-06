# Exact axial physical closure review

## Verdict

**Pass.** Lacia independently read the complete [axial physical closure example](live-graph-closure-example18.md), including all 27 numbered displays, its explicit localizer, Dirichlet closure, increasing-domain limit, and regulator scope. No material correction is needed. The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [physical closure task](live-graph-physical-closure-task18.md) were read. The previously reviewed [direct bundle theorem](live-graph-slice-bundle-heat18.md) is used as an established heat-composition input.

The density and domain argument received a further independent check of the physical Cartan metric, Vandermonde harmonicity, mode count, closed sum inclusion, and scalar oscillator trace. The parent reports that the separate fermion audit and its second checker also pass the full-Fock norm and root normalization. The elementary derivations below independently verify the constants used by the assembled heat bound.

## Domain

Equations (2)–(5) define nonempty bounded invariant open domains for every \(N\ge2\) once \(M\) exceeds the stated threshold. The trace constraints use the induced Euclidean metric. There are \(9(N-1)\) real diagonal coordinates and \(8N(N-1)\) real axial fast coordinates. The Gram cap is a convex norm ball and gives \(|Y|_{\rm HS}^2<N\tau^2\), without imposing a stronger rank-independent Hilbert–Schmidt cap.

Ordered simple eigenvalues eliminate Weyl multiplicity. Every return between ordered axial representatives belongs to the actual diagonal torus \(T\), so \(G\times_T\mathcal Q_M\) is the correct smooth associated bundle, including points with additional stabilizer. Singlets correspond precisely to residual \(T\)-equivariant coefficient functions. The argument reduces the physical singlet space before discarding orbital kinetic energy; retaining unrestricted angular wavefunctions would invalidate the finite trace comparison.

The bump in (6) is smooth after zero extension. At the Gram boundary, derivatives of the inverse matrix have only finite-order poles in its smallest eigenvalue, while the exponential decays faster than every such pole. Its support is compact and remains separated from eigenvalue collisions. QR decomposition of \(I+z\), with positive triangular diagonal, gives a smooth flag section; its unitary has determinant one. The support \(|z|\le1\) is compact within that flag cell. The outer chart described in the source therefore contains the entire support of (7) strictly.

## Density

Torus invariance makes \(\eta_M=h^2\chi_M^2\) well defined. Left Haar averaging gives \(c_h\chi_M^2\) exactly. In the same flag coordinates, the finite-angle numerator is \(\mathfrak c_NP^2c_h\chi_M^2\). Both integrations use the same normalized quotient Haar density. Thus (10) is the actual weight, with no replacement of the denominator and no cutoff derivative or IMS allowance.

The constant in (9) is correct for physical Lebesgue measure. Gaussian integration on the full traceless Hermitian space gives \((2\pi)^{(N^2-1)/2}\); the ordered traceless eigenvalue integral is \((2\pi)^{(N-1)/2}\prod_{j=1}^{N-1}j!\). Their ratio is the displayed \(\mathfrak c_N\). In particular, \(N=2\) gives \(\mathfrak c_2=2\pi\).

The Vandermonde is translation invariant. Its ordinary Laplacian is alternating with degree lower than the minimum possible degree of a nonzero alternating polynomial, so it vanishes. Removing the common eigenvalue direction therefore leaves \(\Delta_{\mathfrak t}P=0\). For example, \(\lambda=(-t,t)\) has metric \(2\,dt^2\) and Cartan Laplacian \(\tfrac12\partial_t^2\), confirming the normalization at \(N=2\). Compact-core integration by parts proves (13); the scalar half-density potential is exactly zero. The constant \(\mathfrak c_N\) is removed by the unitary map and is not an entropy or trace factor.

## Form

The axial slice is a fixed linear subspace. Orthogonal gradient projection proves (11) with coefficient one on every retained derivative. Singlet equivariance and conjugation make this estimate valid at every flag point. No derivative of a moving fermion frame occurs along a fixed slice tangent.

On the physical compact core, half-density transport gives a compact smooth function in \(\mathcal Q_M\). Its zero extension belongs to the flat Dirichlet Sobolev domain. At finite \(M,N\), all actual multiplication coefficients are bounded. The fixed product cap therefore has the usual closed intersection form domain: Dirichlet base derivatives and Dirichlet fast derivatives, with the displayed multiplication terms. In particular, there is no moving-cap boundary term.

Equation (21) has the correct shift:
\[
\mathcal R_N=\mathcal E_D+16\sqrt2(N^2-1)\tau.
\]
Its right side is nonnegative. Applied to differences of compact-core approximants, and supplemented by the Hilbert norm, it controls the closed sum-form norm by the physical form norm. Completeness proves the asserted image inclusion and extends (17) to the physical Dirichlet closure. This is a proved Dirichlet inclusion, rather than a substitution of a Dirichlet domain for a maximal weighted domain.

## Fiber

The original bosonic normalization is \(N/2\) times the sum over unordered spatial commutator squares. Retaining precisely the pairs \((1,\mu)\) gives (14), because the transverse diagonal matrices commute with \(D_1\). The omitted squares and fast regulator are nonnegative.

For the Yukawa estimate, the Gram cap gives
\[
\sum_{\mu=2}^9\|[Y_\mu,Z]\|_{\rm HS}^2
\le 2\sum_{\mu=2}^9
\bigl(\|Y_\mu Z\|_{\rm HS}^2+\|ZY_\mu\|_{\rm HS}^2\bigr)
\le4\tau^2\|Z\|_{\rm HS}^2.
\]
The gamma row has norm \(\sqrt8\), hence \(\|\mathscr D(Y)\|\le4\sqrt2\,\tau\). The complete \(16(N^2-1)\)-dimensional Majorana coefficient matrix gives
\(\|F(Y)\|=\tfrac14\operatorname{Tr}|\mathscr D(Y)|\le16\sqrt2(N^2-1)\tau\).
This verifies the full-Fock constant in (15), including every Clifford block.

Each unordered root contributes sixteen real oscillators of frequency \(e_{ij}\) and sixteen complex fermions of excitation energy \(\omega_{ij}\). Their ground energies are \(8e_{ij}\) and \(-8\omega_{ij}\). Cartan fermions contribute \(2^{8(N-1)}\). The complete fast exponent is consequently \(16\binom N2=8N(N-1)\), as in (20).

The mismatch follows from
\[
\omega_{ij}-e_{ij}
=\frac{|b_i-b_j|^2}{\omega_{ij}+e_{ij}}
\le\frac{|b_i-b_j|^2}{2r},
\qquad
\sum_{i<j}|b_i-b_j|^2=N\sum_i|b_i|^2.
\]
This proves \(\mathcal E_D=4N^2b^2/r\). Dirichlet zero extension into the full oscillator form gives both \(h_D\ge-\mathcal E_D\) and the complete trace bound (20).

## Heat

After the physical form inclusion, relaxing residual torus equivariance is legitimate by min–max. The direct bundle theorem applies with the scalar Dirichlet base oscillator kernel and the nonnegative fiber family \(h_D+\mathcal E_D\). Only the fixed-parameter fiber trace is diagonalized; the total wavefunction is not transformed by a base-dependent oscillator or fermion diagonalizer.

The base kinetic coefficient \(1/(2N)\) and potential \(Nm^2|D|^2/2\) give frequency \(m\) in each of the \(9(N-1)\) physical diagonal directions. Dirichlet kernel domination therefore gives exactly \([2\sinh(\beta m/2)]^{-9(N-1)}\). The source enlarges only this scalar integral after applying the uniform fiber bound. It does not extend the gapped fiber family to inadmissible backgrounds. Equations (21)–(23) establish (1), with its scalar allowance counted once.

For the exhaustion, every compact physical core support in \(\mathcal O_\infty\) lies in some finite \(\mathcal O_M\). The zero-extended Dirichlet semigroups converge strongly to the Dirichlet semigroup on the union. Lower semicontinuity of the positive operator trace preserves the common finite upper bound. This argument requires neither scalar positivity of the fermionic heat kernel nor a global bound on the multiplication potential over the union.

## Regulator and scope

The three additional displays (25)–(27) pass. Tracelessness gives \(\sum_i\lambda_i^2=N^{-1}\sum_{i<j}(\lambda_j-\lambda_i)^2\). Adjacent separation gives \(\lambda_j-\lambda_i\ge r(j-i)\), and
\[
\sum_{i<j}(j-i)^2=\frac{N^2(N^2-1)}{12}.
\]
This proves (25) and the original mass bound (26). Half the base regulator supplies the constant \(m^2r^2N^2(N^2-1)/48\); the remaining half has oscillator frequency \(m/\sqrt2\). Thus the exponential and hyperbolic-sine factors in (27) are correct, and the same exhaustion applies.

Equation (27) is an additional bound. The source correctly takes the minimum with (1), without claiming an unconditional ordering between their right sides. Its \(N^4\) regulator cost explains why this all-separated axial family does not cover the planar thermal region at fixed positive mass. The vanishing normalized local allowance in (24), the distinction from a moving normal fiber, and the absence of any global cover or thermal-limit conclusion are all stated accurately.

Only this review file was created. The source, canonical status, journal, and commits were not changed.
