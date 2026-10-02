# Adaptive normal derivative obstruction review

The source [adaptive-normal-derivative-obstruction.md](adaptive-normal-derivative-obstruction.md), equations (1)–(15), passes this independent audit. The counterexample concerns the covariant derivative of the actual compressed Gaussian vacuum, with the normal bundle carrying its induced Euclidean connection. It rules out an estimate uniform in corner amplitude at fixed rank and gap. It does not rule out the radial-core derivative estimate or any prescribed BFSS thermal limit.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), the definition of the actual [normal frame](normal-screen-frame.md), and the compressed oscillator definition in [normal-screen.md](normal-screen.md#contraction-and-static-squeeze) were read. The calculation below was rederived from the matrices and Gaussian normalization, rather than inferred from the source conclusion.

## Matrix check

Source (1) is an admissible traceless Hermitian corner tuple. Its nonzero squared contributions are

\[
A_1^2=\operatorname{diag}(R^2,0,4R^2,R^2),\qquad
A_2^2=\operatorname{diag}(1,1,0,0),\qquad
A_3^2=\operatorname{diag}(0,1,1,0).
\tag{R1}
\]

Their sum is exactly source (2), whose minimum eigenvalue is 2 for \(R\ge2\). Thus \(L\) has rank 4 and its complex normal complement has dimension \(36-4=32\). Adding the identity proves source (3), with the constants \(\omega_0=c_1=1\) allowed in the static source.

The matrix \(H\) in source (4) is traceless Hermitian and satisfies \(\operatorname{Tr}H^2=1\). Only one spatial component varies. Since that component vanishes at the reference point, its contribution to \(\sum_I A_I(t)^2\) is exactly \(t^2H^2\). This proves source (5), including preservation of the gap lower bound for real \(t\).

Directly applying the three nonzero matrices to the four color basis vectors gives all four columns in source (6). Their supports are disjoint, so the columns are mutually orthogonal, with squared norms

\[
\|l_1\|^2=R^2+1,\qquad
\|l_2\|^2=2,\qquad
\|l_3\|^2=4R^2+1,\qquad
\|l_4\|^2=R^2.
\tag{R2}
\]

In particular no simultaneous diagonalization of the corner tuple has been used.

## Connection and compression check

Let \(\Pi=LG^{-1}L^*\) be the orthogonal orbit projection. For an orthonormal normal frame \(V(t)\), the induced normal connection has matrix \(V^*V'\). Setting this matrix to zero at the point makes \(V'\) entirely orbit-valued. Differentiation of \(L^*V=0\) then gives

\[
L^*V'=-(L')^*V,\qquad
V'=\Pi V'=-LG^{-1}(L')^*V.
\tag{R3}
\]

This proves source (7) for the natural connection, with its stated sign. A parallel frame exists locally along the displayed smooth gapped curve; a global choice is unnecessary.

The vectors \(v,w\) in source (8) have disjoint support, unit norm, and are orthogonal to every \(l_a\). Put

\[
a=R^2+2,\qquad b=3,\qquad d=4R^2+2.
\tag{R4}
\]

On \(\operatorname{span}\{e_{2,1},e_{3,3}\}\), the ambient quadratic operator is \(\operatorname{diag}(a,d)\), while the orbit line is spanned by their sum. The normal projection of \(\mathcal C v\) is therefore \((a+d)v/2\). Also \(\mathcal Cw=bw\). This proves source (9): the eigenvalues are \(f_R=(5R^2+4)/2\) and 3.

The derivative \(L'\) inserts \(H\) in spatial coordinate 4. Thus \((L')^*v=0\), whereas \((L')^*w=-e_2/\sqrt2\). Since \(G^{-1}e_2=e_2/2\), equation (R3) proves source (10). At the reference point \(\mathcal C'=0\), so the covariant compression derivative obeys

\[
\begin{aligned}
\langle v,(\nabla F)w\rangle
&=\langle v',\mathcal Cw\rangle
+\langle v,\mathcal C'w\rangle
+\langle v,\mathcal Cw'\rangle\\
&=\frac{a-d}{4}
=-\frac{3R^2}{4}.
\end{aligned}
\tag{R5}
\]

This verifies source (11). The derivative is nonzero entirely because the normal subspace changes. Replacing the covariant derivative by the derivative of the ambient quadratic matrix would incorrectly give zero here.

## Gaussian check

Integrating source (12) over \(\mathbb C^{32}\), with ordinary Euclidean complex Lebesgue measure, gives norm one. The density \(|\phi_\Omega|^2\) is the centered proper complex Gaussian with covariance \(\Sigma=(2M\Omega)^{-1}\). For a Hermitian variation \(K=\nabla\Omega\), direct differentiation yields

\[
\nabla\log\phi_\Omega
=\frac12\operatorname{Tr}(\Omega^{-1}K)-Mz^*Kz.
\tag{R6}
\]

Its mean is zero. The complex Gaussian identity
\(\operatorname{Var}(z^*Kz)=\operatorname{Tr}(K\Sigma K\Sigma)\) then gives

\[
\|\nabla\phi_\Omega\|^2
=\frac14\operatorname{Tr}(\Omega^{-1}K\Omega^{-1}K).
\tag{R7}
\]

This independently checks both assertions in source (13), including the coefficient \(1/4\). The equivalent real Gaussian formula has coefficient \(1/8\) and real trace twice the complex trace. Changing the constant mass convention in the exponent leaves (R7) unchanged.

The connection preserves products, so differentiating \(\Omega^2=F\) gives \(\Omega K+K\Omega=\nabla F\). In an orthonormal eigenbasis of \(F\), this reads

\[
K_{ij}=\frac{(\nabla F)_{ij}}{\sqrt{f_i}+\sqrt{f_j}}.
\tag{R8}
\]

Substitution in (R7) proves the nonnegative sum in source (14). Since \(\nabla F\) is Hermitian, the two entries linking \(v\) and \(w\) have equal squared magnitude \(9R^4/16\). Their joint contribution is exactly

\[
\frac{9R^4}
{32\sqrt{3f_R}(\sqrt{f_R}+\sqrt3)^2}.
\tag{R9}
\]

Dividing by \(R\) and using \(f_R/R^2\to5/2\) gives

\[
\lim_{R\to\infty}\frac1R
\frac{9R^4}
{32\sqrt{3f_R}(\sqrt{f_R}+\sqrt3)^2}
=\frac9{80\sqrt{15/2}}
=\frac{3\sqrt{30}}{400}.
\tag{R10}
\]

Thus the finite-\(R\) inequality and positive asymptotic lower bound in source (15) both pass.

## Complete derivative check

An additional exact finite-matrix calculation checks the full normal compression derivative, rather than only the two selected entries. Besides \(v,w\), define the orthonormal normal vectors

\[
u=\frac{e_{1,1}-Re_{2,2}}{\sqrt{R^2+1}},
\qquad a_0=e_{4,1}.
\tag{R11}
\]

Their compressed quadratic eigenvalues are
\(f_u=(4R^2+2)/(R^2+1)\) and \(f_a=R^2+2\). The derivative of \(L\) uses only color 1 and color 2 in spatial direction 4. Meanwhile the normal projection of \(\mathcal C l_1\) is along \(u\), and that of \(\mathcal C l_2\) is along \(v\). Thus \(\nabla F\) vanishes outside the two orthogonal pairs \((v,w)\) and \((u,a_0)\). The second off-diagonal entry is

\[
\langle u,(\nabla F)a_0\rangle
=-\frac{R(R^2-1)}{\sqrt2(R^2+1)^{3/2}}
=:d_R.
\tag{R12}
\]

The full Gaussian derivative norm is consequently (R9) plus
\(\lvert d_R\rvert^2/[2\sqrt{f_uf_a}(\sqrt{f_u}+\sqrt{f_a})^2]\). This additional term is \(O(R^{-3})\). In particular the source's lower bound can be sharpened to an exact limit equal to \(3\sqrt{30}/400\). The source needs only the lower bound, so this strengthening is not required for its conclusion.

The exact [finite-matrix certificate](check-adaptive-normal-derivative.py) checks the traceless Hermitian tuple, unit variation, gap matrix, normal projection, orthonormal eigenvectors, complete derivative including its vanishing complement, and both asymptotic contributions. It uses the Gaussian metric formula established analytically above. Run from the repository root:

~~~sh
uv run --with sympy==1.14.0 research/bfss-low-temperature-energy/work/check-adaptive-normal-derivative.py
~~~

## Scope check

All ranks, the spectator tuple, the oscillator constants, and the exact lower gap remain fixed while \(R\) increases. The variation has unit corner Hilbert–Schmidt norm. Therefore (R9) disproves any universal bound for this intrinsic vacuum derivative depending only on those fixed data and the gap.

The same obstruction applies to the sum over an orthonormal basis of corner derivative directions: extend the displayed unit \(H\) to such a basis, then use positivity of every squared derivative norm. This is a statement about the Gaussian section in the normal-fiber Hilbert bundle; it does not claim a divergent derivative for every possible choice of covariance or carrier.

The source correctly computes \(\sum_I\operatorname{Tr}A_I^2=6R^2+4\). The sequence therefore leaves every fixed radial core at this fixed rank. An estimate retaining this trace, such as the separate [adaptive normal vacuum bound](adaptive-normal-vacuum.md), is fully compatible with the counterexample. No full physical tube metric, Jacobian, charged excitation, Hamiltonian expectation, singlet heat trace, or prescribed sequence of thermal limits is evaluated by this example.
