# Radiation-free source division

Date: 2026-10-16. Batch: 052. Status: the actual regular reference admits a source-specific radiation-free division theorem. A sufficiently localized form source with zero imaginary boundary pairing has an unweighted charge-form response. The proof uses a finite rank perturbation and the existing local Dini Mourre theorem; it needs no energy derivative of the reference resolvent. These deductions await independent review.

Subsequent result: [radiation-free current bound](radiation-free-current-bound.md) uses the unweighted response proved here in an inhomogeneous virial identity. It gives a uniform fixed-window bound on radiation-free sources in terms of the strict current margin and the source current graph, together with a positive spectral-window test for optical injectivity on a specified finite matching subspace. No high-energy rate or positive BFSS matrix margin is supplied by that extension.

The unit [entry](../ENTRY.md) was read in full. The actual operator and domain inputs are the [positive threshold penalty reference](positive-threshold-penalty-reference.md), the [current domain](su3-low-current-domain.md), and the [local Dini criterion](local-mourre-dini-criterion.md). The source to which this applies is the regular reconstruction source in the [mixed threshold reference](mixed-positive-threshold-reference.md). All constants and auxiliary perturbations below concern one fixed energy and one fixed source.

## Statement

Write $K=H_{\mathrm r}$ for the actual physical reference, $\tau$ for the selected positive child threshold, and $A$ for its established self-adjoint current. This reference has no eigenvalue at $\tau$. On a neighborhood $J$ of $\tau$ it has a compact Mourre estimate and a local Dini current. It has continuous boundary inverses

$$
R^\pm(\lambda)=(K-\lambda\mp i0)^{-1}:
\mathcal Y_t\longrightarrow\mathcal D_{-t},\qquad t>1/2.
\tag{1}
$$

Here $\mathcal D_a=\{u:\rho^a u\in D(Q)\}$ and $\mathcal Y_a=(\mathcal D_{-a})^*$, with the usual equivalent weighted form norms. The physical charge form and the form of $K+c$ are equivalent for a fixed sufficiently large $c$.

Suppose $F\in\mathcal Y_a$ for some $a\ge2$. Then

$$
\boxed{
\operatorname{Im}\langle F,R^+(\tau)F\rangle=0
\quad\Longrightarrow\quad
v:=R^+(\tau)F=R^-(\tau)F\in D(Q).
}
\tag{2}
$$

In particular $(K-\tau)v=F$ as a physical form identity. For this same source one obtains the previously missing vertical estimate

$$
\boxed{
\left|\langle F,((K-\tau-i\eta)^{-1}-R^+(\tau))F\rangle\right|
\le\eta\|v\|^2,
\qquad\eta>0.
}
\tag{3}
$$

The bound is qualitative in $F$: the argument does not give an upper bound for $\|v\|$ in terms of the source norm that is uniform over an energy window. It does not provide differentiability of the full reference inverse.

## Regularized source domain

Choose a real $\chi\in C_c^\infty(J)$ equal to one near $\tau$, with support strictly inside a larger current plateau. Put

$$
f=\chi(K)F.
\tag{4}
$$

The spatial functional calculus of the penalty-reference note extends to weighted form sources:

$$
\chi(K):\mathcal Y_a\longrightarrow L^2_a.
\tag{5}
$$

One direct justification is to represent a weighted form source as a sum of a weighted $L^2$ vector and a charge applied to such a vector. The operators $\chi(K)$ and $\chi(K)Q$ are bounded by the form comparison $K\ge Q^2$. Their fixed iterated spatial commutators follow from the same resolvent form identity used for equation (22) of the penalty-reference note. Each charge in that identity has an adjacent resolvent form factor. The bounded penalty has every required fixed spatial commutator, and the finite reference correction has the prescribed arbitrarily high moments. Almost analytic functional calculus then gives (5), first for integer weights and then for intermediate weights. No differentiability in $A$ is inferred from this spatial statement alone.

The separate actual current estimates provide that differentiability:

$$
D(\rho)\subset D(A),\qquad
A:D(\rho^2)\longrightarrow D(\rho).
\tag{6}
$$

The second assertion is equation (36) of the penalty-reference note. It is the raw annular current bound with one extra physical weight; its nonlocal child factors retain their input and output tube cutoffs. Smooth parent factors preserve these weights. Thus (5)--(6) give

$$
f\in D(A^2).
\tag{7}
$$

The same holds for $p(K)f$ for every fixed polynomial $p$, since $p\chi$ is another smooth compact spectral factor. The use of (6) requires no bound for a second commutator of $K$ with $A$.

The part of the response separated from $\tau$ is already in the charge form domain:

$$
v_{\mathrm{off}}
=\frac{1-\chi(K)}{K-\tau}F\in D(Q).
\tag{8}
$$

Indeed the displayed multiplier is smooth across $\tau$ and has order $\lambda^{-1}$ at large positive energy. It therefore maps the unweighted form dual to the form domain. Its contribution to the boundary quadratic form is real. The same observation with $1-\chi^2$ shows that the hypothesis of (2) implies

$$
m(\tau):=\langle f,R^+(\tau)f\rangle\in\mathbb R.
\tag{9}
$$

It remains to prove $R^+(\tau)f\in L^2$.

## Finite rank stability

Let $g$ have spectral support in the same strict plateau and belong to $D(A^2)$. For any real $\alpha$ set

$$
K_\alpha=K+\alpha|g\rangle\langle g|.
\tag{10}
$$

This is self-adjoint on $D(K)$. The perturbation is of class $C^2(A)$: its first and second commutators are finite sums of rank-one operators made from $g$, $Ag$, and $A^2g$. In particular its first current is compact and has a norm-Lipschitz orbit under $A$.

The compact Mourre estimate passes to (10). The resolvent difference is finite rank, so smooth spectral factors for $K_\alpha$ and $K$ differ by compact operators. Their commutators differ by the compact first current just described. The actual first current of $K$ is bounded; consequently the localized Mourre inequality transfers modulo a compact self-adjoint remainder.

Local Dini regularity also passes, with a concrete plateau argument. Choose a real smooth $b$ equal to one on the spectral support of $g$ and near $\tau$, and supported in the established Dini interval. The subspace containing that spectral support reduces (10), and its orthogonal complement is unchanged. Therefore, for a sufficiently narrow smooth factor $\eta$ around $\tau$,

$$
b(K)\eta(K_\alpha)=\eta(K_\alpha).
\tag{11}
$$

Since $K_\alpha\in C^1(A)$, $\eta(K_\alpha)$ has a bounded first $A$ commutator. Use (11) to write its localized old current through $b(K)i[K,A]b(K)$, whose orbit is Dini by hypothesis. Multiplication by the $C^1(A)$ spectral factors preserves that modulus. The new finite rank current is Lipschitz. This proves the needed local Dini assertion for $K_\alpha$ without invoking a global filtered-current inheritance rule.

If $\tau$ is not an eigenvalue of $K_\alpha$, shrinking its spectral interval around $\tau$ absorbs the compact remainder. The local Dini theorem then supplies a strict local limiting absorption estimate. In particular, for $g\in D(A)$,

$$
\sup_{0<\eta<1}
\left|\langle g,(K_\alpha-\tau-i\eta)^{-1}g\rangle\right|<\infty.
\tag{12}
$$

No domain or spatial regularity of a possible $K_\alpha$ eigenvector was assumed. The estimate (12) is used only under the supposition that there is no such eigenvector at $\tau$.

## Division by a rank-one pole

First suppose $m(\tau)\ne0$. Take $g=f$ and $\alpha=-m(\tau)^{-1}$. For nonreal $z$, the exact rank-one resolvent formula gives

$$
\langle f,(K_\alpha-z)^{-1}f\rangle
=\frac{m(z)}{1+\alpha m(z)},
\qquad m(z)=\langle f,(K-z)^{-1}f\rangle.
\tag{13}
$$

As $z=\tau+i\eta\to\tau+i0$, the numerator tends to the nonzero number $m(\tau)$ and the denominator tends to zero. Thus the absolute value in (13) is unbounded. Equation (12) would contradict this if $\tau$ were not an eigenvalue of $K_\alpha$. It follows that a nonzero $\psi\in D(K)$ satisfies

$$
(K-\tau)\psi=-\alpha f\langle f,\psi\rangle.
\tag{14}
$$

The scalar $\langle f,\psi\rangle$ cannot vanish, because $K$ has no eigenvector at $\tau$. Consequently $f$ belongs to the range of $K-\tau$ acting on $D(K)$.

The case $m(\tau)=0$ is removed inside the same spectral plateau. If $f=0$, there is nothing left after (8). Otherwise set, for real $\varepsilon$,

$$
f_\varepsilon=[1+\varepsilon(K-\tau)]f.
\tag{15}
$$

Its imaginary boundary pairing is still zero. Its real pairing is

$$
m_\varepsilon(\tau)
=m(\tau)+2\varepsilon\|f\|^2
+\varepsilon^2\langle f,(K-\tau)f\rangle.
\tag{16}
$$

The coefficient of $\varepsilon$ is nonzero. Choose a real $\varepsilon$ for which (16) is nonzero. The source $f_\varepsilon$ is still in $D(A^2)$ and has the same spectral support, so (13)--(14) apply to it. If $(K-\tau)w=f_\varepsilon$, then

$$
(K-\tau)(w-\varepsilon f)=f.
\tag{17}
$$

This proves the required range statement also when the original real pairing vanishes.

If $f=(K-\tau)v_0$ with $v_0\in D(K)$, the spectral theorem gives

$$
(K-\tau\mp i\eta)^{-1}f\longrightarrow v_0
\quad\hbox{strongly in }L^2,
\tag{18}
$$

because $K$ has no atom at $\tau$. This agrees with the already unique weighted boundary limit. Adding (8) proves (2), including its charge form domain and equality of the two boundary responses.

## Vertical bound and application

Now write $F=(K-\tau)v$ as a form identity, with $v\in D(Q)$. The spectral theorem gives

$$
\langle F,((K-\tau-i\eta)^{-1}-R^+(\tau))F\rangle
=i\eta\int\frac{\lambda-\tau}{\lambda-\tau-i\eta}\,d\mu_v(\lambda).
\tag{19}
$$

The fraction has modulus at most one. This proves (3); it also gives $\|(K-\tau-i\eta)^{-1}F\|\le\|v\|$. For a form source, (19) follows first after bounded spectral truncation and then by the form norm limit. No derivative theorem for the operator-valued boundary resolvent enters.

The exact symmetric opening return produces a regular source $F_{\mathrm{reg}}\in\mathcal Y_{3+q}$ after its opening bootstrap, for some $q>0$, and its optical identity gives

$$
\operatorname{Im}\langle F_{\mathrm{reg}},R^+(\tau)F_{\mathrm{reg}}\rangle=0.
\tag{20}
$$

Thus (2) applies to that actual source, including the finite reference coordinates and the collar contribution. This closes the regular square-integrability step isolated in the mixed-reference note. Combined with an exact return construction, it identifies the reconstructed homogeneous field with a physical square-integrable state. A bounded pole-subtracted inverse at the threshold still requires the corresponding analysis of the full Fredholm inverse near its kernel; kernel identification alone is not such a bound.

The perturbation (10) is an auxiliary proof device and may have either sign. It is never substituted for the original Hamiltonian or omitted from a reconstruction. The argument proves a source-specific division statement and retains all physical channels and angular types.
