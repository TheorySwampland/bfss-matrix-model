# Quartic response thermal check

Status: the invariant physical double commutator gives an exact spectral formulation of both force targets. The weighted formulation uses the scalar multiplier \(RV\). Kubo–Mori, Wigner–Yanase, symmetric logarithmic derivative, and spatial Fisher identities do not close the missing upper estimate: their direct inequalities retain the momentum current or bound the force from below. No order \(N^4\) bound for the weighted force or response matrix is proved here.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [quartic corner moment](quartic-corner-moment18.md), and [existing cubic stress response](single-trace-stress-response18.md) were read. The [normalized quartic calculation](../work/normalized-quartic-control.md) supplies the exact quartic Laplacian. All arguments below concern the original ordinary full-singlet Gibbs state at fixed \(m>0\) and \(\beta\in I\Subset(0,\infty)\). They do not change the fermion trace or introduce charged intermediate states.

## Physical spectral form

Write \(d=N^2-1\), \(D=9d\), and

\[
H=-\frac{\Delta}{2N}+V+F+\frac{Nm^2}{2}R^2,
\qquad
H\psi_a=E_a\psi_a,
\qquad
p_a=Z_s^{-1}e^{-\beta E_a}.
\tag{1}
\]

Every \(\psi_a\) belongs to the physical singlet space. Let \(f\) be a real invariant locally Lipschitz scalar multiplier. The radial cutoff lemma in the moment note proves, whenever its two weighted integrability assumptions hold,

\[
f\psi_a\in\mathcal Q(H),
\qquad
\sum_b E_b|f_{ba}|^2
=E_a\langle f^2\rangle_a
+\frac1{2N}\langle|\nabla f|^2\rangle_a.
\tag{2}
\]

Here \(f_{ba}=\langle\psi_b,f\psi_a\rangle\), and the sum uses only the physical eigenbasis. Suppose also that the Gibbs average of the two terms on the right is finite. Then \(\sum_{a,b}p_a(E_a+E_b)|f_{ba}|^2<\infty\), so subtraction and symmetrization are justified. The physical double commutator, interpreted through this finite form, is

\[
\boxed{
C_f:=\langle[f,[H,f]]\rangle_\rho
=\frac1N\langle|\nabla f|^2\rangle_\rho
=\sum_{a,b}(p_a-p_b)(E_b-E_a)|f_{ab}|^2\ge0.}
\tag{3}
\]

The commutator notation in (3) asserts this form identity; it does not assert that \(f\psi_a\in D(H)\). Matrix potentials commute with scalar \(f\), and singlet invariance ensures that (2) has no omitted charged component. Thus (3) does not rely on cyclicity of an unbounded operator product.

Both \(f=V\) and \(f=RV\) satisfy these hypotheses by the complete mixed moment hierarchy and its eigenvector envelope. For the second multiplier, \(R\) is locally Lipschitz and its possible nondifferentiability at the origin is harmless. Quartic homogeneity gives, almost everywhere,

\[
\nabla(RV)=R\nabla V+\frac VR X,
\qquad
|\nabla(RV)|^2=R^2|\nabla V|^2+9V^2.
\tag{4}
\]

For example, the gradient square is at most \(16NR^4V+9V^2\), while \(\langle(RV)^2\rangle=\langle R^2V^2\rangle\). These and their eigenvector bounds are finite. The spectral fourth moment controls the Gibbs average of \(E_a\langle R^2V^2\rangle_a\), which is enough for the absolute rearrangement leading to (3). The exact targets become

\[
\begin{aligned}
C_V&=\frac1N\langle|\nabla V|^2\rangle,
&\langle|\nabla V|^2\rangle=O(N^3)
&\iff C_V=O(N^2),\\
C_{RV}&=\frac1N\bigl(\langle R^2|\nabla V|^2\rangle+9\langle V^2\rangle\bigr),
&\langle R^2|\nabla V|^2\rangle=O(N^4)
&\iff C_{RV}=O(N^3).
\end{aligned}
\tag{5}
\]

The second equivalence uses the established \(\langle V^2\rangle=O(N^4)\), and nonnegativity gives its reverse direction. The existing force and mixed moment bounds only give \(C_V=O(N^3)\) and \(C_{RV}=O(N^4)\). Equation (5) is a precise invariant reformulation, not a gain in rank order.

## Thermal metric

For a physical matrix array \(A_{ab}\), define its Kubo–Mori quadratic form by

\[
(A,A)_{\mathrm{KM}}
=\sum_{a,b}k_{ab}|A_{ab}|^2,
\qquad
k_{ab}=\begin{cases}
\dfrac{p_a-p_b}{\beta(E_b-E_a)},&E_b\ne E_a,\\[4pt]
p_a,&E_b=E_a.
\end{cases}
\tag{6}
\]

The coefficient is nonnegative. Put \(J_{ab}=i(E_a-E_b)f_{ab}\), the spectral current corresponding on the invariant smooth core to \(i[H,f]\). Finite spectral truncations and (3) give the exact identity

\[
\boxed{(J,J)_{\mathrm{KM}}=\frac{C_f}{\beta}.}
\tag{7}
\]

This is a finite Kubo–Mori form even if an ordinary operator product has not been specified. For scalar multiplication, the same core current is \(J=(p\cdot\nabla f+\nabla f\cdot p)/(2N)\). Thus (7) retains position-dependent momentum factors. It contains no replacement of that current by \(\Delta f\).

Let \(f_0=f-\langle f\rangle\). The scalar inequality \(\coth x-x^{-1}\le x/3\) for \(x>0\), applied to each spectral pair, proves

\[
0\le\operatorname{Var}_\rho(f)-(f_0,f_0)_{\mathrm{KM}}
\le\frac\beta{12}C_f.
\tag{8}
\]

One elementary proof of the scalar inequality differentiates \((1+x^2/3)\sinh x-x\cosh x\); its derivative is \(x(x\cosh x-\sinh x)/3\ge0\), and its value at zero is zero. Consequently (8) requires no imported operator inequality. It bounds the difference of fluctuation forms from above by the force; it does not bound the force from above by the ordinary variance.

The Wigner–Yanase form and the unitary-family symmetric logarithmic derivative Fisher form are

\[
\begin{aligned}
I_{\mathrm{WY}}(\rho,f)
&=\frac12\sum_{a,b}(\sqrt{p_a}-\sqrt{p_b})^2|f_{ab}|^2
\le\frac\beta8 C_f,\\
\mathcal J_\rho(f)
&=2\sum_{a,b}\frac{(p_a-p_b)^2}{p_a+p_b}|f_{ab}|^2
\le\beta C_f.
\end{aligned}
\tag{9}
\]

For an unordered pair with positive gap \(u\), the first ratio to its contribution in \(C_f\) is \(\tanh(\beta u/4)/(2u)\le\beta/8\); the second is \(2\tanh(\beta u/2)/u\le\beta\). This proves both constants. The same formulas show why a uniform reverse inequality fails at large gap.

For a concrete finite-dimensional test, take \(H_L=\operatorname{diag}(0,L)\), its Gibbs state at fixed \(\beta>0\), and the positive observable \(f=1+\sigma_x\). Then

\[
\begin{aligned}
\operatorname{Var}(f)&=1,
&C_f&=2L\tanh(\beta L/2),\\
I_{\mathrm{WY}}(\rho,f)&=1-\operatorname{sech}(\beta L/2),
&\mathcal J_\rho(f)&=4\tanh^2(\beta L/2).
\end{aligned}
\tag{10}
\]

All fixed moments of \(f\), and all fixed Gibbs energy moments, remain bounded as \(L\to\infty\), whereas \(C_f\) diverges. This rules out a generic upper inference from those moments or Fisher quantities alone. It is a test of a proposed spectral inequality, not a counterexample to the BFSS force target: a successful BFSS estimate could use additional Hamiltonian structure to control the transition gaps.

## Spatial Fisher identity

There is also an actual positive spatial density, independent of any path-integral representation. Using the physical spinor eigenfunctions, put

\[
w(X)=\sum_a p_a\|\psi_a(X)\|_{\mathrm F}^2,
\qquad
\int w=1,
\qquad
\mathcal I(w):=\int\frac{|\nabla w|^2}{w}
\le4\sum_a p_a\int|\nabla\psi_a|^2
=8N\langle T\rangle=O(N^3).
\tag{11}
\]

The norm in (11) is the finite fermion-space norm, and the Fisher integrand is assigned value zero where both numerator and density vanish. More explicitly, the vector-valued function \(\Psi(X)=(\sqrt{p_a}\psi_a(X))_a\) belongs to \(H^1\) with values in the Hilbert direct sum of the fermion spaces, since the actual kinetic energy is finite. Its norm is \(\sqrt w\), so the Lipschitz norm map and pointwise Cauchy–Schwarz give \(|\nabla\sqrt w|^2\le\sum_a p_a|\nabla\psi_a|^2\) almost everywhere. This proves (11) without an exchange of pointwise derivative series and does not identify \(w\) with a classical Gibbs weight.

The exact quartic Laplacian and integration by parts yield

\[
\Delta V=16N^2R^2,
\qquad
\int w\,\nabla V\cdot\nabla\log w=-\langle\Delta V\rangle,
\qquad
\langle\Delta V\rangle^2
\le\langle|\nabla V|^2\rangle\,\mathcal I(w).
\tag{12}
\]

The score product means \(\nabla V\cdot\nabla w\), including on a zero set. A smooth radial cutoff justifies integration by parts: \(\langle|\nabla V|^2\rangle\) and \(\mathcal I(w)\) are already finite, and the cutoff error is bounded by a constant times the tail of \(V\), using \(X\cdot\nabla V=4V\). Hence (12) is an actual quantum Gibbs marginal identity. Its Cauchy–Schwarz consequence again gives a lower force bound. The absent step would be an additional upper control relating the marginal score to the potential force; quantum Gibbs stationarity alone supplies no equality \(\nabla\log w=-\beta\nabla V\). The score and spectral-norm tail in the normalized quartic calculation belong to its Gaussian Yukawa-tilted trial law; only its algebraic Laplacian is used here.

## Hessian stress

For an invariant gradient coordinate flow, the actual quantum Ward identity retains \(N^{-1}\langle p\,\operatorname{Hess}V\,p\rangle\), with the Jacobian correction \(-(4N)^{-1}\Delta^2V\). The exact Laplacian gives

\[
\Delta^2V=288N^2d.
\tag{13}
\]

Knowledge of this scalar trace does not evaluate the stress: momentum and the position-dependent Hessian are correlated. Nor is the Hessian nonnegative in general. Restricting to \(X_1=xt^1\), \(X_2=yt^2\) in an orthonormal embedded \(SU(2)\) block gives \(V=Nx^2y^2\), whose two-coordinate Hessian at \(x=y=1\) has eigenvalues \(6N\) and \(-2N\).

A single quantum oscillator already disproves replacing this stress by a classical temperature times the Hessian trace. For \(H=p^2/(2N)+U(x)\), with \(U=N\omega^2x^2/2\),

\[
\langle(U')^2\rangle
=\frac1N\langle pU''p\rangle
=\frac{N\omega^3}{2}\coth(\beta\omega/2),
\qquad
\frac1\beta\langle U''\rangle=\frac{N\omega^2}{\beta}.
\tag{14}
\]

These expressions differ even though the quantum correction \(\Delta^2U\) vanishes. This example tests the proposed replacement, without making an assertion about its rank dependence in the interacting model.

Finally, the spectral formulas above require an operator preserving the physical subspace. A coordinate \(x_I^a\), momentum \(p_I^a\), or individual color component of \(\nabla V\) has no such property. Intermediate charged vectors are not equipped with the physical Gibbs weights in (1). Summing the color indices after inserting such intermediate states does not turn the corresponding componentwise KMS calculation into (3). The invariant scalar multipliers \(V\) and \(RV\), and the invariant coordinate-flow generator, avoid that problem but retain precisely the force or stress still requiring control.

## Check status

The author, the main force-note author, and an independent thermal reviewer each read the complete note, all fourteen displays, and all prose. The thermal reviewer independently verified the spectral constants, weighted scalar identity, form-domain justification, finite-dimensional examples, and spatial Fisher integration by parts, including the final regularity and trial-law scope clarifications. All checks passed. The outcome is a valid reduction and a diagnosis of specific unsuccessful inequalities; it neither excludes a stronger BFSS estimate nor proves the required Haar-variance improvement.
