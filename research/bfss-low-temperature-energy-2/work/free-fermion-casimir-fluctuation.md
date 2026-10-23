# Free fermion Casimir fluctuation

The non-scalar flavor part of the free fermion Yukawa square has an exact nonnegative gauge-twisted second moment. Combining that identity with the [free holonomy antipodal moment](free-holonomy-antipodal-moment.md) gives its actual free physical variance at order \(N^4\), uniformly for \(0\le q\le1/4\). The remaining scalar flavor fluctuation is exactly the variance of the total fermion gauge Casimir.

Put \(d=N^2-1\), and retain the normalization in [free fermion Casimir](free-fermion-casimir.md). Let

\[
S_9=\sum_{I=1}^9\sum_a B_{Ia}^2,
\qquad C_{\mathrm F}=Q_{\mathrm F}^2.
\]

Choose one gamma matrix, split its sixteen real flavor eigenvectors into two groups of eight, and let \(C_+\), \(C_-\) be the commuting gauge Casimirs of those two halves. Define

\[
Z=C_++C_--\frac7{15}C_{\mathrm F}-\frac{32}{15}Nd.
\tag{1}
\]

For the actual free physical density \(\rho_q\), the result is

\[
\boxed{
\begin{aligned}
\operatorname{Var}_{\rho_q}(S_9-C_{\mathrm F})
&=54\langle Z^2\rangle_{\rho_q}
+\frac{64}{25}\operatorname{Var}_{\rho_q}(C_{\mathrm F}),\\
0\le\langle Z^2\rangle_{\rho_q}
&\le\frac{112}{15}N^2d\,
\mathbb E_{\mu_{N,q}}\sec^4\frac{\theta_1-\theta_2}{2}.
\end{aligned}
}
\tag{2}
\]

Thus the first term is bounded by \((2016/5)C_4N^2d\), with the explicit rank-independent \(C_4\) in the antipodal-moment note. The result applies to the full free physical state, including charged fermion sectors paired with charged boson sectors. It does not replace that state by a fermion singlet or a selected Gaussian vacuum.

The [entry](../ENTRY.md) was read in full. The charged flavor decomposition used below was established in [positive effective gauge reference](effective-gauge-positivity.md#charged-covariance-geometry). These deductions await independent review.

## Flavor reduction

Write \(\mathcal T_{16}\) for averaging an operator over flavor \(SO(16)\). The established quadratic identity is an operator identity after this averaging:

\[
\mathcal T_{16}(S_9)
=\frac{192}{5}Nd-\frac35 C_{\mathrm F}.
\tag{3}
\]

Set \(W_9=S_9-\mathcal T_{16}(S_9)\). For the selected direction, write \(C_1=\sum_a B_{1a}^2\). The two flavor-half currents give

\[
C_1=2(C_++C_-)-C_{\mathrm F},
\qquad
\mathcal T_{16}(C_1)=\frac{64}{15}Nd-\frac1{15}C_{\mathrm F}.
\tag{4}
\]

Consequently \(W_1=C_1-\mathcal T_{16}(C_1)=2Z\).

The charged flavor-projector calculation cited above shows that these centered observables couple only to the traceless Young \((2,2)\) flavor tensor. The squared norms of the relevant projectors have ratio \(27/2\). Schur's lemma for the symmetrized covariance therefore gives, for every flavor-invariant positive density,

\[
\langle W_9^2\rangle
=\frac{27}{2}\langle W_1^2\rangle
=54\langle Z^2\rangle.
\tag{5}
\]

This assertion does not require a maximally mixed state within each gauge isotypic component. Flavor invariance makes the covariance form invariant; the irreducibility of the flavor tensor fixes its form. Any remaining rank-two operator component is annihilated by these gamma projectors.

Both \(\langle W_9\rangle\) and \(\langle C_{\mathrm F}W_9\rangle\) vanish by flavor averaging. Subtracting \(C_{\mathrm F}\) from (3) gives

\[
S_9-C_{\mathrm F}
=\frac{192}{5}Nd-\frac85 C_{\mathrm F}+W_9.
\tag{6}
\]

Equations (5)–(6) prove the first identity in (2).

## Positive twisted identity

Equip \(SU(N)\) with the invariant metric induced by \(-\operatorname{Tr}\) on its Lie algebra. Let \(\Delta_G\) be the nonpositive Laplacian, so the adjoint character has eigenvalue \(-2N\). Let \(\chi_\rho\) be the character with highest weight the Weyl vector. It satisfies

\[
\Delta_G\chi_\rho=-c\chi_\rho,
\qquad c=\frac{Nd}{4}.
\tag{7}
\]

On the complement of its zero set put

\[
h=\log|\chi_\rho|,
\quad g=\nabla_G h,
\quad R=|g|^2,
\quad
\Gamma_2(h)=\|\nabla_G^2h\|_{\mathrm{HS}}^2+
\operatorname{Ric}(g,g).
\tag{8}
\]

Each eight-real-flavor half has character proportional to \(f=\chi_\rho^8=e^{8h}\); the full sixteen-real-flavor character is proportional to \(F=f^2\). The omitted constants are independent of the group point and cancel from every ratio below. Write \(T=C_++C_-\), \(\alpha=7/15\), and \(b=32Nd/15=128c/15\), so \(Z=T-\alpha C_{\mathrm F}-b\).

Gauge Casimir insertion is \(-\Delta_G\). On the tensor product of the two halves,

\[
\begin{aligned}
\operatorname{Tr}(U T)&\ \propto -2f\Delta_G f,\\
\operatorname{Tr}(U T^2)&\ \propto
2f\Delta_G^2f+2(\Delta_Gf)^2,\\
\operatorname{Tr}(U TC_{\mathrm F})&\ \propto
2\Delta_G(f\Delta_G f),\\
\operatorname{Tr}(U C_{\mathrm F}^2)&\ \propto\Delta_G^2F.
\end{aligned}
\tag{9}
\]

The scalar flavor identity gives \(\operatorname{Tr}(UZ)=0\) pointwise, or

\[
-2f\Delta_Gf+\alpha\Delta_GF-bF=0.
\tag{10}
\]

Combining (9)–(10), including all terms involving the constant \(b\), gives

\[
\frac{\operatorname{Tr}_{\mathcal F}(UZ^2)}
{\operatorname{Tr}_{\mathcal F}U}
=\frac{
2f\Delta_G^2f+2(\Delta_Gf)^2
-4\alpha\Delta_G(f\Delta_Gf)
+\alpha^2\Delta_G^2F}{F}-b^2.
\tag{11}
\]

Here the left side is the normalized gauge-twisted trace; it is not assumed positive in advance.

For completeness, the cancellations in (11) can be checked using only the product rule and Bochner identity. Put \(u=(\Delta_Gf)/f=-8c+56R\) and \(\beta=1-\alpha=8/15\). The numerator before \(-b^2\) can be rewritten as

\[
2\beta^2\,[f\Delta_G^2f+(\Delta_Gf)^2]
-8\alpha\beta\,\nabla_Gf\cdot\nabla_G\Delta_Gf
+4\alpha^2\Gamma_2(f).
\tag{12}
\]

The three factors divided by \(F\) are respectively

\[
\begin{aligned}
\frac{f\Delta_G^2f+(\Delta_Gf)^2}{F}
&=2u^2+112\Gamma_2(h)+784g\cdot\nabla_GR,\\
\frac{\nabla_Gf\cdot\nabla_G\Delta_Gf}{F}
&=64uR+448g\cdot\nabla_GR,\\
\frac{\Gamma_2(f)}{F}
&=64\Gamma_2(h)+512g\cdot\nabla_GR+4096R^2.
\end{aligned}
\tag{13}
\]

The coefficients of \(g\cdot\nabla_GR\), \(R^2\), and \(cR\) cancel. The remaining scalar term is exactly \(b^2\). Hence

\[
\boxed{
\frac{\operatorname{Tr}_{\mathcal F}(UZ^2)}
{\operatorname{Tr}_{\mathcal F}U}
=\frac{1792}{15}\Gamma_2(h)\ge0.
}
\tag{14}
\]

The inequality follows from the nonnegative Ricci curvature of the compact group. The identity is asserted on the full-measure regular set. Its unnormalized form extends across character zeros because the numerator is a finite-dimensional character insertion; the pole expressions on the right are integrable after multiplication by the sixteenth-power character.

## Root geometry and physical bound

Take tracezero eigenangles, \(x_{ij}=(\theta_i-\theta_j)/2\), and roots \(\alpha_{ij}=e_i-e_j\) of squared norm two. On a regular angular cell,

\[
h=\sum_{i<j}\log|2\cos x_{ij}|,
\qquad
H_0=-\nabla_\theta^2h
=\frac14\sum_{i<j}\sec^2x_{ij}\,
\alpha_{ij}\alpha_{ij}^{\mathsf T},
\]

\[
H_w=\frac12\sum_{i<j}\csc^2x_{ij}\,
\alpha_{ij}\alpha_{ij}^{\mathsf T}.
\tag{15}
\]

The group gradient of a class function is its Cartan gradient. Its Hessian has Cartan block \(-H_0\), and each two-dimensional root orbit plane has the repeated eigenvalue
\(\tfrac12\cot x_{ij}(g_i-g_j)\). Since \(\operatorname{Ric}=(N/2)\,\mathrm{metric}\) and \(\sum_{i<j}(g_i-g_j)^2=N|g|^2\),

\[
\begin{aligned}
\Gamma_2(h)
&=\operatorname{tr}H_0^2
+\frac12\sum_{i<j}\cot^2x_{ij}(g_i-g_j)^2
+\frac N2|g|^2\\
&=\operatorname{tr}H_0^2+g^{\mathsf T}H_wg.
\end{aligned}
\tag{16}
\]

There is also a direct radial check of (16). Write \(\Delta_G=\Delta_\theta+b_w\cdot\nabla_\theta\) on class functions, where \(b_w=\nabla_\theta\log\prod_{i<j}|2\sin x_{ij}|^2\). Expanding \(\Gamma_2(h)=\tfrac12\Delta_GR-g\cdot\nabla_\theta\Delta_Gh\) gives \(\|\nabla_\theta^2h\|^2-g^{\mathsf T}(\nabla_\theta b_w)g\). Since \(-\nabla_\theta b_w=H_w\), this is exactly the last line of (16), without needing a separate orbit-Hessian convention.

Thus the group-geometric expression is precisely the positive angular expression in the earlier [root estimate](fermion-antipodal-moment.md#root-estimate). That estimate is pointwise and independent of the angular probability law. With \(S_4=\sum_{i<j}\sec^4x_{ij}\), it gives

\[
g^{\mathsf T}H_wg\le N\operatorname{tr}H_0^2,
\qquad
\operatorname{tr}H_0^2\le\frac N8S_4,
\qquad
\Gamma_2(h)\le\frac{N(N+1)}8S_4.
\tag{17}
\]

Multiply (14) by the positive twisted boson character and integrate over the group. Haar projection gives the actual physical expectation, and the normalized positive weight is exactly \(\mu_{N,q}\). Exchangeability and (17) yield

\[
\begin{aligned}
\langle Z^2\rangle_{\rho_q}
&=\frac{1792}{15}\mathbb E_{\mu_{N,q}}\Gamma_2(h)\\
&\le\frac{1792}{15}\frac{N(N+1)}8
\binom N2\,
\mathbb E_{\mu_{N,q}}\sec^4x_{12}\\
&=\frac{112}{15}N^2d\,
\mathbb E_{\mu_{N,q}}\sec^4x_{12}.
\end{aligned}
\tag{18}
\]

This proves (2). At \(q=0\), \(C_{\mathrm F}=0\) on physical states and \(Z=2(C_+-\langle C_+\rangle_s)\). The result then reproduces the earlier singlet variance bound, providing a normalization check.

## Scope

The positive twist (14) and the decomposition (2) are exact. The rank-uniform antipodal estimate controls the non-scalar flavor contribution for all \(q\le1/4\). A bound for \(\operatorname{Var}_{\rho_q}(C_{\mathrm F})\) is still a separate ingredient, supplied on the smaller interval \(q\le1/32\) by [free gauge Casimir variance](free-gauge-casimir-variance.md).

This result concerns the free physical reference density. It neither imposes flavor \(SO(16)\) invariance on the interacting BFSS state nor bounds a nonzero-source cumulant remainder or a fixed-mass planar pressure.
