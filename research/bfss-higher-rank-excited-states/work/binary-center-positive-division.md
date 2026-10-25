# Binary center positive-energy division

Date: 2026-10-25. Batch: 107. The [entry](../ENTRY.md) was reread fully, together with the current next step. For the actual finite ground center operator, a square-integrable stationary solution gains every source weight minus one. The endpoint of that one-weight loss is valid when the source has the endpoint weight. The proof retains the radiation cancellation forced by square integrability and the complete finite matrix potential; no incoming or outgoing condition is imposed.

The actual operator and exterior coefficient are those of the [finite center comparison](binary-center-smoothing-comparison.md). This is a conditional weighted regularity and division statement for a given solution. It neither constructs a solution for arbitrary forcing nor supplies a separate spectral-exclusion argument.

## Statement

Let \(\mathfrak g=\operatorname{Ran}G\), including the complete finite center Clifford spectator, and put

\[
h_R=-\tfrac12\Delta_C+V_R(C),\qquad
V_R(C)=a_R(C)A,\qquad A=G\mathcal MG>0.
\tag{CPD1}
\]

The fixed Hermitian matrix is retained without selecting an eigenvector. The actual smooth coefficient obeys

\[
|a_R(C)|\le C_0(R+|C|)^{-5},\qquad R\ge1,
\tag{CPD2}
\]

with the stated exterior value \(m(C)^{-5}\). Write \(\rho=\langle C\rangle\) and \(\|u\|_s=\|\rho^su\|_{L^2_C\otimes\mathfrak g}\). In particular

\[
B_5:=\sup_C\rho^5\|V_R(C)\|\le C_0\|A\|,
\qquad
b_1(R):=\sup_C\rho\|V_R(C)\|
\le C_0\|A\|R^{-4}.
\tag{CPD3}
\]

Fix \(E>0\) and \(1\le s<8\). Suppose

\[
v\in L^2,\qquad (h_R-E)v=f
\quad\text{in distributions},\qquad f\in L^2_s.
\tag{CPD4}
\]

Then

\[
\boxed{
v\in L^2_{s-1},\qquad
\|v\|_{s-1}\le C_{s,E,B_5}\bigl(\|f\|_s+\|v\|\bigr).
}
\tag{CPD5}
\]

The constant is independent of \(R\) when (CPD3) is uniform. It can be chosen uniformly for \(E\) in a fixed compact subinterval of \((0,\infty)\), and depends on the finite carrier only through the potential bound. Explicit division and bootstrap constants are given below.

Once this membership is established, the useful stronger norm estimate is

\[
\boxed{
\|v\|_{s-1}
\le\frac{\mathcal C_s(E)}{1-\mathcal C_s(E)b_1(R)}\|f\|_s,
\qquad \mathcal C_s(E)b_1(R)<1.
}
\tag{CPD6}
\]

This estimate is still conditional on the given \(L^2\) solution. The compatibility of the forcing with such a solution is part of the proof, not an existence assertion.

## Flat normal division

The needed local fact can be proved directly. Use flat variables \((t,y)\in\mathbb R\times\mathbb R^8\) and allow values in \(\mathfrak g\). If

\[
F\in H^s(\mathbb R^9;\mathfrak g),\qquad s\ge1,
\qquad F/t\in L^2,
\tag{CPD7}
\]

then its trace at \(t=0\) vanishes. Indeed \(F\in H^1_t(L^2_y)\), so it has a continuous \(L^2_y\)-valued representative. A nonzero trace would give \(\|F(t)\|_{L^2_y}\ge c>0\) for all sufficiently small \(|t|\), contradicting the integrability of \(F/t\).

For a smooth trace-zero field and an integer \(k\ge1\), the identity

\[
\frac{F(t,y)}t=\int_0^1\partial_tF(\theta t,y)\,d\theta
\tag{CPD8}
\]

gives, whenever \(a+|b|\le k-1\),

\[
\begin{split}
\left\|\partial_t^a\partial_y^b(F/t)\right\|
&\le\int_0^1\theta^{a-1/2}d\theta\,
\left\|\partial_t^{a+1}\partial_y^bF\right\|\\
&=\frac1{a+1/2}
\left\|\partial_t^{a+1}\partial_y^bF\right\|.
\end{split}
\tag{CPD9}
\]

This is the normal Hardy estimate with its higher derivatives. It is a Hilbert-valued estimate, so no component-dependent constant appears.

For completeness, the noninteger interpolation can be performed with one fixed trace-zero projection. Let \(\mathcal TF=F(0,\cdot)\), and define an extension by its tangential Fourier transform:

\[
\widehat{\mathcal Eh}(t,\eta)
=e^{-t^2\langle\eta\rangle^2}\widehat h(\eta).
\tag{CPD10}
\]

Fourier Cauchy--Schwarz in the normal frequency gives
\(\mathcal T:H^q\to H^{q-1/2}\) for every \(q>1/2\). Fourier transformation of the Gaussian in (CPD10), followed by scaling its normal frequency by \(\langle\eta\rangle\), gives

\[
\|\mathcal Eh\|_{H^q}^2
=c_q\|h\|_{H^{q-1/2}}^2,
\qquad \mathcal T\mathcal E=I.
\tag{CPD11}
\]

Thus \(\Pi=I-\mathcal E\mathcal T\) is the same bounded projection onto zero trace on every \(H^q\), \(q>1/2\). Approximate by smooth fields and use (CPD9) to obtain a single operator

\[
\mathcal QF=(\Pi F)/t,
\qquad \mathcal Q:H^k\longrightarrow H^{k-1},
\qquad k=1,2,\ldots.
\tag{CPD12}
\]

Interpolation of these bounded operators in the Fourier Sobolev Hilbert scale gives \(\mathcal Q:H^s\to H^{s-1}\) for every real \(s\ge1\). For a trace-zero field, \(\Pi F=F\). Consequently

\[
\boxed{\|F/t\|_{H^{s-1}}\le C_s\|F\|_{H^s},
\qquad s\ge1,\quad \mathcal TF=0.}
\tag{CPD13}
\]

In particular there is no loss of a further \(\epsilon\) at a noninteger source weight. Conditions (CPD7) identify exactly the trace-zero field to which (CPD13) applies.

## Free positive-energy shell

Suppose first that

\[
(-\tfrac12\Delta_C-E)w=g,\qquad
w\in L^2,\qquad g\in L^2_s,
\qquad E>0, s\ge1.
\tag{CPD14}
\]

Fourier transformation gives

\[
(|\xi|^2/2-E)\widehat w(\xi)=\widehat g(\xi),
\qquad \widehat g\in H^s_\xi.
\tag{CPD15}
\]

At unit shell radius, a fixed finite smooth partition covers the sphere by normal-coordinate charts. In each chart take \(t=|\xi|^2-1\), with eight smooth tangential coordinates. Localize inside the chart and include its square-root Jacobian in both fields. The equation is exactly \(tW=F\). Smooth coordinate changes on these compact chart supports preserve all the Sobolev spaces used here; the integer bounds follow from the chain rule and bounded Jacobians, and the intermediate bounds from interpolation.

Since \(W\in L^2\), the trace in (CPD7) must vanish. Equation (CPD13) gives the localized \(H^{s-1}\) bound. Away from the shell, multiplication by the smooth quotient \((1-\chi_{\rm shell})/(|\xi|^2-1)\) is bounded on these Sobolev spaces. Summing the chart and off-shell bounds gives the unit-shell estimate. No delta distribution on the shell can be added, because \(\widehat w\) is an \(L^2\) function.

Let \(k_E=\sqrt{2E}\) and rescale \(\xi=k_E\eta\) by the unitary Fourier dilation. The resulting estimate is

\[
E\|\langle k_E C\rangle^{s-1}w\|
\le C_s\|\langle k_E C\rangle^sg\|.
\tag{CPD16}
\]

Therefore

\[
\boxed{
\|w\|_{s-1}\le\mathcal C_s(E)\|g\|_s,
\quad
\mathcal C_s(E)
=C_sE^{-1}\max\{1,k_E\}^s
\max\{1,k_E^{-1}\}^{s-1}.
}
\tag{CPD17}
\]

This explicit energy dependence is a sufficient upper bound, not an optimal resolvent constant. It is locally bounded for positive \(E\); at small energy its displayed growth is \(O(E^{-(s+1)/2})\). The proof imposes neither selected boundary value of a resolvent. The shell cancellation follows from the assumed square integrability of the solution itself.

## Actual matrix bootstrap

Return to (CPD4) and put

\[
g=f-V_Rv.
\tag{CPD18}
\]

The bounded potential and \(f,v\in L^2\) imply \(\Delta_Cv\in L^2\), hence \(v\in H^2\). The free Fourier equation with right-hand side (CPD18) is therefore the actual distributional equation. Its shell trace, once the indicated source weight is available, is the trace of \(\widehat{f-V_Rv}\). It is not the trace of \(\widehat f\) alone.

If \(1\le s\le5\), then

\[
\|V_Rv\|_s\le B_5\|v\|.
\]

One application of (CPD17) gives

\[
\|v\|_{s-1}
\le\mathcal C_s(E)\bigl(\|f\|_s+B_5\|v\|\bigr).
\tag{CPD19}
\]

For \(5<s<8\), set \(p=s-4\), so \(1<p<4\). The first division is legitimate because \(p<5\), and yields

\[
\|v\|_{s-5}
\le\mathcal C_{s-4}(E)
\bigl(\|f\|_s+B_5\|v\|\bigr).
\tag{CPD20}
\]

Now the actual matrix product satisfies

\[
\|V_Rv\|_s\le B_5\|v\|_{s-5}.
\]

The second division gives the endpoint estimate

\[
\begin{split}
\|v\|_{s-1}\le{}&
\mathcal C_s(E)
\bigl(1+B_5\mathcal C_{s-4}(E)\bigr)\|f\|_s\\
&+B_5^2\mathcal C_s(E)\mathcal C_{s-4}(E)\|v\|.
\end{split}
\tag{CPD21}
\]

Equations (CPD19)--(CPD21) prove (CPD5), with explicit constants. The proof uses the actual finite operator norm of \(V_R\); it neither drops its matrix part nor replaces it by a scalar compression on a chosen vector.

After membership is known, \(\|V_Rv\|_s\le b_1(R)\|v\|_{s-1}\). Apply (CPD17) once more and absorb this term when its coefficient is less than one. This proves (CPD6). The absorption is uniform on a fixed compact positive-energy interval for all sufficiently large \(R\), using (CPD3).

The same membership also gives a weighted ordinary elliptic consequence:

\[
\sum_{|\eta|\le2}\|\rho^{s-1}\partial_C^\eta v\|
\le C_{s,E,\|V_R\|_\infty}
\bigl(\|f\|_s+\|v\|_{s-1}\bigr).
\tag{CPD22}
\]

Indeed the equation bounds \(\rho^{s-1}\Delta v\), and fixed-radius local elliptic estimates, summed with weights comparable on each enlarged ball, control every first and second derivative. No derivative of the forcing is needed for this consequence.

## Endpoint and scope

If the actual forcing is known only in \(L^2_s\) for every \(1\le s<\Sigma\), where \(1<\Sigma\le8\), then the conclusion is \(v\in L^2_t\) for every \(t<\Sigma-1\). When \(\Sigma<8\), an endpoint weight \(\Sigma-1\) requires the corresponding source hypothesis at \(s=\Sigma\). In particular, a separately proved forcing estimate at every weight \(s<\gamma+5/2\), with \(5<\gamma<11/2\), yields every solution weight \(t<\gamma+3/2\). The constants above are not uniform as \(E\downarrow0\), and this is not a zero-energy division theorem.

The lemma starts from an actual weighted \(L^2\) forcing. Applying it to a forcing initially given only in a weighted negative Sobolev space requires a separately justified regularization and its commutators. It does not supply that step, or infer a source weight from a formal projection identity.

The conclusion retains the \(L^2\)-imposed shell cancellation and the entire finite ground center potential. It is a stationary weighted bootstrap for a given solution, without an extra radiation condition, a completeness assumption, or a conclusion about the parent point spectrum. These new deductions await independent review.
