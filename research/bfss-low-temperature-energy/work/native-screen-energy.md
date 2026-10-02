# Native screen energy

A determinant weight imposed directly in an arbitrary complex normal subspace gives a compact bosonic vacuum with the desired \(nq/a^2\) kinetic scale. This avoids any need for the normal frame to preserve a reference matrix operator-norm ball. The same argument reduces the charged problem to one explicit weighted polynomial-gradient estimate relative to its Gram matrix; that remaining estimate is not proved here.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The actual normal-space dimensions and kinetic normalization are those of [Normal screen frame](normal-screen-frame.md), and the charged reference carrier is the one in [Adaptive partial screen](radial-screen-control.md). The separately proved [compact reference source](compact-screen-source.md) uses a different support construction.

Equations (1)–(16), their domain statements, the full normal-vacuum completion, and the hard-charge simplification pass the complete [independent review](native-screen-energy-review.md).

## Vacuum statement

Let \(1\le r\le s\le n\), and let
\[
V:M_{n,r}(\mathbb C)\longrightarrow M_{n,s}(\mathbb C),
\qquad V^*V=1,
\tag{1}
\]
be any complex Hilbert–Schmidt isometry. No compatibility with the left or right matrix indices is assumed. For \(a>0\), define

\[
\begin{aligned}
\mathcal D_{V,a}&=\{Y:\|VY\|_{\rm op}<a\},\\
w_{p,V,a}(Y)
&=\det\!\left(1_s-(VY)^*(VY)/a^2\right)^{p/2}
\mathbf1_{\mathcal D_{V,a}}(Y).
\end{aligned}
\tag{2}
\]

Take \(p>s\) and \(p>1\). The normalized function \(\varphi_{V,a}=w_{p,V,a}/\|w_{p,V,a}\|_2\) belongs to \(H_0^1(\mathcal D_{V,a})\), has support \(\|VY\|_{\rm op}\le a\), and obeys

\[
\frac1{4M}\|\nabla\varphi_{V,a}\|_2^2
\le
\frac{p}{4M(p-s)a^2}
\left[pns+(n+s)nr\right].
\tag{3}
\]

In particular \(p=2s\) gives

\[
\boxed{\quad
\frac1{4M}\|\nabla\varphi_{V,a}\|_2^2
\le
\frac{4ns^2+2(n+s)nr}{4Ma^2}.
\quad}
\tag{4}
\]

Here and throughout, gradients and Laplacians use the real Euclidean structure on complex matrix entries. The coefficient \(1/(4M)\) is therefore the physical cross-boson kinetic coefficient. This is a scalar normalized state, so its norm is exactly one even though the unnormalized scalar Gram depends on \(V\).

## Restricted determinant

It suffices to work at \(a=1\). Put \(Z=VY\), \(d=nr\), and

\[
u(Y)=-\log\det(1_s-Z^*Z),\qquad
R=(1_s-Z^*Z)^{-1},\qquad
T=\operatorname{Tr}(R-1_s).
\tag{5}
\]

The function \(u\) is convex as a function of the real and imaginary matrix entries. One direct proof is
\[
u(Z)=-\log\det
\begin{pmatrix}1_n&Z\\Z^*&1_s\end{pmatrix},
\]
where the block matrix is positive precisely on the operator-norm unit ball. The negative logarithm of its determinant has positive Hessian under an affine Hermitian variation.

Since \(V\) is an isometry, the input Laplacian traces this positive ambient Hessian over a real subspace. It is therefore no larger than its full trace. Direct ambient differentiation gives

\[
\begin{aligned}
\Delta_Yu
&\le\Delta_Zu\\
&=4\left[(n-s)\operatorname{Tr}R+
(\operatorname{Tr}R)^2\right]\\
&=4\left[ns+(n+s)T+T^2\right].
\end{aligned}
\tag{6}
\]

For example \(\partial_{\bar z_{ia}}u=(ZR)_{ia}\), and summing its holomorphic derivatives gives the middle expression. This Hessian comparison is where the ambient matrix structure, rather than only the number \(2nr\) of real coordinates, enters the estimate.

Radial differentiation and the isometry give

\[
\langle Y,\nabla_Yu\rangle=2T,\qquad
\|Y\|_{\rm HS}^2=\|Z\|_{\rm HS}^2\le s,
\qquad
|\nabla_Yu|^2\ge\frac{4T^2}{s}.
\tag{7}
\]

The last inequality is ordinary real Cauchy–Schwarz. In particular it remains true even when the normal projection removes some components of the ambient determinant gradient.

Let \(\mathbb E_0\) denote expectation for the normalized density \(e^{-pu}\). Integrating the radial divergence \(Y e^{-pu}\), and then the Laplacian of \(e^{-pu}\), gives

\[
p\,\mathbb E_0T=d,\qquad
\mathcal E_0:=
\frac{\int|\nabla w_{p,V,1}|^2}{\int w_{p,V,1}^2}
=\frac{p^2}{4}\mathbb E_0|\nabla u|^2
=\frac p4\mathbb E_0\Delta_Yu.
\tag{8}
\]

Equations (6)–(8) imply

\[
\mathcal E_0
\le pns+(n+s)d+p\,\mathbb E_0T^2
\le pns+(n+s)d+\frac{s}{p}\mathcal E_0.
\tag{9}
\]

Absorbing the final term proves (3) at \(a=1\). Rescaling the Euclidean coordinates gives \(a^{-2}\), and \(p=2s\) gives (4).

## Boundary

The domain \(\mathcal D_{V,1}\) is a bounded convex neighborhood of zero: the isometry implies \(\|Y\|_{\rm HS}^2\le s\) on its closure, and it contains the Hilbert–Schmidt unit ball. Its boundary is Lipschitz. The determinant \(g(Y)=\det(1-(VY)^*(VY))\) is polynomial, positive in the domain, and zero on its boundary.

For \(s\ge2\), the assumption \(p>s\) gives \(p>2\). The amplitude gradient has the form \((p/2)g^{p/2-1}\nabla g\), which is bounded on the closed domain and has square-integrable zero extension. It has zero Sobolev trace. The density \(g^p\) and its first derivative vanish at the boundary. Adjugate formulas show that the inverse-square quantities in (6)–(8), multiplied by \(g^p\), are integrable, with nonnegative determinant exponents. Thus smooth interior approximation gives both integrations by parts without a boundary contribution.

If \(s=1\), then \(r=1\) and the image consists of column vectors. Its operator norm equals its Hilbert–Schmidt norm, so \(\mathcal D_{V,1}\) is an ordinary Euclidean ball. The only possibly singular exponent is \(p-2>-1\), giving the same conclusions.

At the chosen value \(p=2s\), the amplitude is the polynomial \(g^s\) inside the domain and has zero boundary trace. The argument is especially direct. These statements prove the asserted \(H_0^1\) membership and justify (8) on the actual subspace, rather than importing a full-matrix integration formula.

## Actual normal vacuum

For the BFSS cross normal frame, take \(r=8q\), \(s=9q\), and \(9q\le n\). The nine cross matrices are concatenated into \(Z\in M_{n,9q}\); their normal subspace is the image of the exact isometry \(V=\mathcal V(A)\). At every fixed positive-gap base the preceding construction is therefore a wavefunction on the actual eight-direction normal fiber. With \(M=n+q\) and \(p=18q\), equation (4) becomes

\[
\boxed{\quad
T_{\rm cross}(\varphi_{V,a})
\le\frac{4n^2q+117nq^2}{Ma^2}
\le\frac{17nq}{a^2}.
\quad}
\tag{10}
\]

The deterministic support implies \(\|Z_I\|_{\rm op}\le a\) for every cross block. This addresses only the cross part of normal support. The spectator normal block and the relative scalar normal coordinates still require their own factors and a compatible division of the available tube radius.

For this full-normal completion, additionally assume the fixed spectator has scalar joint commutant, equivalently a positive adjoint gap on its traceless matrices; the condition is vacuous at \(q=1\). This regular-spectator hypothesis is needed for the spectator normal dimension below, and is not needed for the cross estimate (10). At such a fixed base these missing factors can be supplied by the construction in [Normal cutoff Gram](normal-cutoff-gram.md#full-normal-support-and-scale), equations (16)–(17). Use the present cross vacuum at radius \(a/3\), and tensor the fixed spectator normal and relative scalar functions with their block operator norms less than \(a/3\). The resulting state occupies the full normal space of real dimension \(16nq+8(q^2-1)+9\), is normalized, and has support \(\max_I\|Y_I^{\rm full}\|_{\rm op}<a\). The extra vertical kinetic cost is at most \(C[(q^3+1)+(1/q)]/(Ma^2)\). Since \(1\le q\le n\le M\), this is bounded by \(Cnq/a^2\), as is the cross cost after the fixed radius reduction. Thus a full pointwise normal vacuum with this vertical kinetic scale is available. This tensor completion proves neither a corner-derivative estimate nor a charged screening statement.

The normalization is pointwise in the corner variable. Its scalar Gram may depend on the moving normal subspace. The construction has the residual covariance of the actual frame because the determinant and fiber measure are invariant under the corresponding left color action and scalar phase. It can be tensored with the complete physical cross-fermion space. Equation (10) does not estimate the corner derivative of the normalized state, the derivative of its scalar Gram, the orbit connection, or the tube Jacobian.

## Harmonic charged reduction

Let \(P\) be a nonzero homogeneous harmonic polynomial of total degree \(L\) on the input complex space, possibly with values in a fixed finite fermion space. Harmonicity means \(\Delta_Y P=0\) componentwise; holomorphicity is not required. This includes the prescribed mixed carrier before and after a common right flavor rotation. At \(a=1\), define

\[
\begin{aligned}
I_P&=\int w_{p,V,1}^2|P|^2,&
\mathbb E_P f&=I_P^{-1}\int w_{p,V,1}^2|P|^2 f,\\
D_P&=\frac1{2I_P}\int w_{p,V,1}^2|\nabla P|^2,&
\mathcal E_P&=I_P^{-1}\int|\nabla(w_{p,V,1}P)|^2.
\end{aligned}
\tag{11}
\]

All these quantities are finite at \(p=2s\). Harmonicity cancels the polynomial-gradient cross term in the full kinetic form, while radial homogeneity changes the Euler identity. Precisely,

\[
\begin{aligned}
\mathcal E_P
&=\frac{p^2}{4}\mathbb E_P|\nabla u|^2,\\
p\,\mathbb E_PT&=nr+L,\\
\mathcal E_P&=D_P+\frac p4\mathbb E_P\Delta_Yu.
\end{aligned}
\tag{12}
\]

For the last line, use
\(\Delta |P|^2=2|\nabla P|^2\) and integrate the Laplacian of \(e^{-pu}\) against \(|P|^2\). The factor \(1/2\) in \(D_P\) is required by the real-gradient convention; for a holomorphic scalar polynomial it equals the sum of squared complex holomorphic derivatives.

The same Hessian and radial inequalities now give the exact useful reduction

\[
\boxed{\quad
\mathcal E_P\le
\frac p{p-s}
\left[D_P+pns+(n+s)(nr+L)\right].
\quad}
\tag{13}
\]

This is a statement about the native weighted measure. It does not replace \(D_P\) by its Gaussian or untransported matrix-ball value.

For clarity, the corresponding flavor-averaged operator statement can be recorded without dividing by an individual Gram eigenvalue. Let a finite carrier \(E\) consist of fermion-valued harmonic polynomials of the same degree \(L\), and let \(P_g(Y):E\to\mathcal F\) denote its right-flavor-rotated evaluation map. At arbitrary \(a>0\), define quadratic forms

\[
\begin{aligned}
\mathsf G&=\int_{U(r)}\int w_{p,V,a}^2 P_g^*P_g\,dY\,dg,\\
\mathsf D&=\frac12\int_{U(r)}\int
w_{p,V,a}^2(\nabla P_g)^*(\nabla P_g)\,dY\,dg,\\
\mathsf K&=\frac1{4M}\int_{U(r)}\int
\bigl(\nabla(w_{p,V,a}P_g)\bigr)^*
\bigl(\nabla(w_{p,V,a}P_g)\bigr)\,dY\,dg.
\end{aligned}
\tag{14}
\]

Applying (13) to every vector and scaling the coordinates proves

\[
\boxed{\quad
4M\mathsf K\le
\frac p{p-s}\left[
\mathsf D+
\frac{pns+(n+s)(nr+L)}{a^2}\mathsf G
\right].
\quad}
\tag{15}
\]

The inequality is an operator inequality on \(E\), so it also applies to arbitrary external correlations. Haar averaging is used only to express the charged problem in its proposed form; the preceding scalar bound holds separately for every \(g\).

For \(r=8q\), \(s=9q\), \(p=2s\), and the actual degree bound \(L\le2C_\lambda/n\), the remaining estimate sufficient for the requested kinetic scale is

\[
\mathsf D\ \le\
\frac{C}{a^2}
\left(n^2q+\frac{nC_\lambda}{q}\right)\mathsf G.
\tag{16}
\]

If (16) were established uniformly, (15) and \(M\ge n\) would give
\(\mathsf K\le C(nq+C_\lambda/q)a^{-2}\mathsf G\).
Equation (16) is not established here. In particular the separate positive and negative generators of a mixed polynomial cannot be treated as unitary irreducible generators in the native weighted inner product merely because that was true for an untransported Schur factor.

On the actual hard charge range \(C_\lambda\le32nq^2\), the expression \(n^2q+nC_\lambda/q\) lies between \(n^2q\) and \(33n^2q\). Up to an absolute constant, the missing estimate on that range is therefore exactly \(\mathsf D\le Cn^2q\,a^{-2}\mathsf G\). The charge restriction alone does not prove this weighted derivative inequality.

## Scope

The proven native vacuum bound (10) removes the generic support-transport loss for a bosonic vacuum at a fixed actual normal fiber. It does not construct the arbitrary charged screen required by the full input state. Equations (13) and (15) isolate the additional weighted derivative estimate needed for that problem and retain its operator Gram exactly.

No corner-derivative, entropy-channel, tube-Jacobian, or complete interacting-energy conclusion is inferred from these vertical kinetic statements. The prescribed BFSS limits and coefficient remain outside the scope of this result.
