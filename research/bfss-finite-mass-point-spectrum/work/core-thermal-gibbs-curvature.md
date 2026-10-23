# Scalar Gibbs curvature and the conditional replica obstruction

## Result

The actual scalar free energy has a globally sharp Euclidean Hessian bound, with every soft fermion mode retained. The quartic potential has a rank-uniform Hessian bound on the row cap, including a sharp lower constant. Together they give an explicit comparison of the difference of two actual scalar-Gibbs half bridges with harmonic Gaussian bridges. The linear scalar drift cancels in this replica representation; the scalar Gibbs weight is not replaced by an unweighted probability.

The comparison retains a symmetric killed-path constraint. That constraint cannot have a uniform positive conditional survival bound over the actual center paths. More strongly, on every bounded connected actual domain, the conditional replica innovation variance has essential infimum zero near the outer boundary. Thus bulk curvature alone cannot justify a uniform conditional innovation floor, even at short time. A weighted estimate on the center path remains necessary.

This is a batch-84 forward derivation. It supplies scalar input for the [exact midpoint Gram identity](core-thermal-gibbs-midpoint.md); it does not itself bound the full-Fock operator overlap or its phase.

## Quartic Hessian

Use the original Cartesian Hilbert–Schmidt coordinates and write

$$
d=N^2-1,\qquad
U(y)=c\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,\qquad
c=\frac d{2N},\qquad
\tau(y)^2=\left\|\sum_i y_i^2\right\|.
\tag{1}
$$

For a direction $z=(z_i)$, set $A_{ij}=[y_i,y_j]$, $B_{ij}=[z_i,y_j]+[y_i,z_j]$ and $C_{ij}=[z_i,z_j]$. Direct expansion gives

$$
D^2U_y[z,z]
=2c\sum_{i<j}\|B_{ij}\|_{\rm HS}^2
+4c\sum_{i<j}\operatorname{Re}
\langle A_{ij},C_{ij}\rangle_{\rm HS}.
\tag{2}
$$

The cross term has the useful exact expression

$$
\begin{aligned}
\sum_{i<j}\operatorname{Re}\langle A_{ij},C_{ij}\rangle_{\rm HS}
&=\left\|\sum_i y_i z_i\right\|_{\rm HS}^2
-\operatorname{Re}\sum_{i,j}\langle y_i z_j,y_j z_i\rangle_{\rm HS},\\
-\tau(y)^2|z|^2
&\le
\sum_{i<j}\operatorname{Re}\langle A_{ij},C_{ij}\rangle_{\rm HS}
\le2\tau(y)^2|z|^2.
\end{aligned}
\tag{3}
$$

For the bounds, the row operator $[y_1,\ldots,y_9]$ has norm $\tau(y)$, so the first squared norm is at most $\tau(y)^2|z|^2$. Cauchy–Schwarz after exchanging $i,j$ bounds the absolute value of the second term by $\sum_{i,j}\|y_i z_j\|_{\rm HS}^2 =\sum_j\operatorname{Tr}(z_j(\sum_i y_i^2)z_j) \le\tau(y)^2|z|^2$.

Also $\sum_j\|\,[z_i,y_j]\,\|_{\rm HS}^2\le4\tau(y)^2\|z_i\|_{\rm HS}^2$, by bounding left and right multiplication. Hence $\sum_{i<j}\|B_{ij}\|_{\rm HS}^2\le8\tau(y)^2|z|^2$. Equations (2)–(3) prove

$$
\boxed{
-\frac{2d}{N}\tau(y)^2I
\le D^2U_y
\le\frac{12d}{N}\tau(y)^2I.
}
\tag{4}
$$

The lower constant is sharp as a pointwise cap bound. Embed two Pauli matrices into any $N\ge2$ and take $y_1=a\sigma_1$, $y_2=a\sigma_2$, $z_1=b\sigma_2$, $z_2=b\sigma_1$, with all remaining components zero. Then every $B_{ij}$ vanishes and the lower equality in (3) holds. This sharpness statement does not assert that this embedded configuration lies in the scalar well annulus.

## Complete free-energy Hessian

At $\beta=td$, let $G_y=2\beta\delta A_y$ be the full $16d$-dimensional one-particle thermal generator. The accepted complete Clifford normalization and Gaussian character give

$$
F_\beta(y)
=\frac12\operatorname{Tr}\log\!\left(2\cosh\frac{G_y}{2}\right),
\qquad
\|G_z\|_{\rm HS}^2
=128\frac{\beta^2}{d}|z|^2.
\tag{5}
$$

In an eigenbasis of $G_y$ with eigenvalues $g_i$,

$$
D^2F_\beta(y)[z,z]
=\frac14\sum_{i,j}
\frac{\tanh(g_i/2)-\tanh(g_j/2)}{g_i-g_j}
|(G_z)_{ij}|^2.
\tag{6}
$$

Coincident eigenvalues use the derivative of $\tanh(g/2)$. Every divided difference lies in $[0,1/2]$. Thus

$$
\boxed{
0\le D^2(F_\beta/\beta)\le16tI.
}
\tag{7}
$$

The upper constant is attained at $y=0$ in every direction. Formula (6) is the exact finite-Fock thermal covariance Hessian expressed on the one-particle space. It includes zero and arbitrarily small frequencies; no hard spectral projection or fermion gap enters.

Set $V_\beta=2U-F_\beta/\beta$, $\nu_N=d/N^2\le1$, and suppose $\tau(y)\le M/\sqrt N$. Equations (4) and (7) give

$$
\boxed{
-aI\le D^2V_\beta(y)\le bI,\qquad
a=4\nu_NM^2+16t,\qquad
b=24\nu_NM^2.
}
\tag{8}
$$

For reference, the same normalization also gives $\|\nabla(F_\beta/\beta)\|\le8\sqrt2$. Euler's identity $D^2U_y\,y=3\nabla U(y)$ and (4) imply, on the additional radius cap $|y|\le R$,

$$
\|\nabla V_\beta(y)\|
\le8\nu_NM^2R+8\sqrt2.
\tag{9}
$$

These are bulk estimates on the convex row-norm cap. They do not assert any regularity of a killed bridge drift near the boundary of the actual domain.

## Curvature of the bridge action

For a native bridge of duration $\ell$ and diffusion coefficient $2/d$, the formal smooth-path action is $\frac d4\int_0^\ell|\dot y|^2\,ds+d\int_0^\ell V_\beta(y_s)\,ds$. Its second variation along a zero-endpoint Cameron–Martin direction $v$ obeys, as long as the intervening segment remains in the row cap,

$$
\delta^2\mathcal I_y[v,v]
\ge d\left[
\frac12\int_0^\ell|\dot v|^2\,ds
-a\int_0^\ell|v|^2\,ds
\right]
\ge d\left(\frac{\pi^2}{2\ell^2}-a\right)
\int_0^\ell|v|^2\,ds.
\tag{10}
$$

This proves positive bulk curvature when $2a\ell^2<\pi^2$. It does not prove that the actual killed path measure is log-concave. The annulus, quartic cell and negative-offset gate impose additional nonconvex support restrictions. Even a convex killed domain can have the conditional boundary effect proved below.

## Exact weighted replica difference

Fix two common endpoints in a bounded actual domain $D\subset\{\tau<M/\sqrt N\}$ and two conditionally independent scalar-Gibbs bridges $Y_1,Y_2$ of native duration $\ell$, with potential $dV_\beta$ and their original killing indicators. The midpoint application has $\ell=t/2$; the following calculation allows any $\ell>0$ with the thermal parameter $\beta=td$ frozen.

Define

$$
Z=\frac{Y_1+Y_2}{2},\qquad
\xi=\frac{Y_1-Y_2}{2},\qquad
\mathcal K_Z=\{\xi:Z+\xi\subset D,\ Z-\xi\subset D\}.
\tag{11}
$$

Under the product free bridge law, $Z$ and $\xi$ are independent. Each has covariance $d^{-1}$ times the standard bridge covariance; $\xi$ has zero endpoints. Conditional on $Z$ under the actual weighted pair law, the exact density of $\xi$ relative to that centered Gaussian bridge $\mathbb G_0$ is

$$
\boxed{
d\mathbb P_Z(\xi)=
\frac{\mathbf1_{\mathcal K_Z}(\xi)
\exp[-d\int_0^\ell R_\beta(Z_s,\xi_s)\,ds]}
{\mathbb E_{\mathbb G_0}
[\mathbf1_{\mathcal K_Z}
\exp(-d\int_0^\ell R_\beta(Z_s,\xi_s)\,ds)]}
\,d\mathbb G_0(\xi),
}
\tag{12}
$$

where $R_\beta(z,\xi)=V_\beta(z+\xi)+V_\beta(z-\xi)-2V_\beta(z)$. The center-only weight cancels in this conditional law. The formula holds for almost every actual center, where its normalizer is positive.

The row cap is convex because it is the unit ball of a row-operator norm. Consequently, on every surviving pair, all $Z_s+u\xi_s$ with $-1\le u\le1$ stay in that cap, even if $Z_s$ itself is outside the annulus. The symmetric second-difference formula and (8) give

$$
\boxed{
-a|\xi|^2\le R_\beta(z,\xi)\le b|\xi|^2
\quad\text{on }\mathcal K_Z.
}
\tag{13}
$$

This is the cancellation that avoids a bound on the first scalar drift. The actual killed-path set remains in (12).

## Harmonic comparison with its survival cost

Let $n=9d$. For any $c>-\pi^2/(2\ell^2)$ define the centered harmonic bridge by

$$
d\mathbb G_c=
\frac{\exp[-dc\int_0^\ell|\xi_s|^2\,ds]}{\mathcal Z_c}
\,d\mathbb G_0,\qquad
\mathcal Z_c
=\prod_{k=1}^\infty
\left(1+\frac{2c\ell^2}{\pi^2k^2}\right)^{-n/2}.
\tag{14}
$$

The formula follows by expanding the bridge in the orthonormal Dirichlet sine basis; its covariance eigenvalues are $\ell^2/(d\pi^2k^2)$. For $c=b\ge0$ and $c=-a$ with $u_a=\sqrt{2a}\ell<\pi$, the equivalent product forms are

$$
\mathcal Z_b=
\left(\frac{u_b}{\sinh u_b}\right)^{n/2},
\qquad
\mathcal Z_{-a}=
\left(\frac{u_a}{\sin u_a}\right)^{n/2},
\qquad u_b=\sqrt{2b}\ell.
\tag{15}
$$

The zero-parameter values are defined continuously. Put $p_b(Z)=\mathbb G_b(\mathcal K_Z)$. For every nonnegative measurable functional $F$, (12)–(15) imply

$$
\boxed{
\frac{\mathcal Z_b}{\mathcal Z_{-a}}\,
\mathbb E_{\mathbb G_b}[\mathbf1_{\mathcal K_Z}F]
\le\mathbb E_{\mathbb P_Z}F
\le
\frac{\mathcal Z_{-a}}{\mathcal Z_b\,p_b(Z)}
\mathbb E_{\mathbb G_{-a}}F.
}
\tag{16}
$$

The first inequality bounds the actual denominator by $\mathcal Z_{-a}$; the second bounds it below by $\mathcal Z_b p_b(Z)$. This is a direct scalar-Gibbs comparison, with the exact conditional support cost visible. If $2a\ell^2\ge\pi^2$, the unrestricted attractive Gaussian normalizer diverges; the actual killed normalizer remains finite, and this particular unrestricted comparison is unavailable.

For example, let $\xi_1$ be the first orthonormal sine coefficient. Under $\mathbb G_{-a}$ it is an $n$-dimensional centered Gaussian with scalar variance $s_a^2=[d((\pi/\ell)^2-2a)]^{-1}$. For $0<\theta<1$, its elementary chi-square lower-tail bound gives the actual conditional estimate

$$
\boxed{
\mathbb P_Z\{|\xi_1|^2\le\theta n s_a^2\}
\le
\frac1{p_b(Z)}
\exp\left[-\frac n2
\left(\theta-1-\log\theta-\mathfrak c(a,b,\ell)\right)\right],
}
\tag{17}
$$

where $\mathfrak c(a,b,\ell)= \log[(u_a/\sin u_a)(\sinh u_b/u_b)]$. Its small-duration expansion is $\mathfrak c=(a+b)\ell^2/3+O((a^2+b^2)\ell^4)$. Thus the curvature cost is explicitly extensive in rank, and can be compared with a Gaussian innovation exponent. No estimate on $p_b(Z)$ or on the weighted mass of favorable centers has been inserted.

## No uniform conditional innovation floor

The survival factor in (16) cannot be bounded below uniformly over actual centers using the bulk curvature bounds. This failure already follows from the outer radius, without using the nonconvex inner annulus.

Let $D$ be bounded, connected and open, with $R_D=\sup_{y\in D}|y|$. At any fixed interior time $s_0$, every surviving pair obeys

$$
|Z_{s_0}|^2+|\xi_{s_0}|^2
=\frac12\left(|Y_{1,s_0}|^2+|Y_{2,s_0}|^2\right)
<R_D^2.
\tag{18}
$$

The conditional law (12) is symmetric in $\xi$, so its mean is zero. It follows that

$$
\boxed{
\operatorname{Tr}\operatorname{Cov}_{\mathbb P_Z}(\xi_{s_0})
\le R_D^2-|Z_{s_0}|^2,\qquad
\operatorname*{ess\,inf}_{Z}
\operatorname{Tr}\operatorname{Cov}_{\mathbb P_Z}(\xi_{s_0})=0.
}
\tag{19}
$$

To justify the essential infimum under the actual center law, choose interior points with radii approaching $R_D$. Connectedness gives controlled paths between the fixed endpoints that pass through any such point at $s_0$ and remain inside $D$. Each path has a uniform neighborhood inside $D$. Both original Brownian bridges have positive probability in that neighborhood, and the bounded scalar Gibbs weights preserve positivity. Therefore the center law gives positive mass to neighborhoods where the right side of (19) is arbitrarily small.

The same argument gives $\operatorname*{ess\,inf}_Z p_b(Z)=0$: equation (18) forces $\xi_{s_0}$ into a ball whose radius tends to zero, whereas its marginal under $\mathbb G_b$ is a nondegenerate Gaussian. This is an actual support obstruction, not a replacement of the well by a thin artificial domain.

There is no contradiction with the unchanged local Brownian quadratic variation. Finite-time conditional variance and local quadratic variation are different quantities; the boundary and endpoint drifts can confine the former. A useful integrated midpoint estimate must therefore control the actual weighted center mass on which the survival or innovation cost is acceptable, or avoid a uniform-in-center argument. Neither a bulk Hessian bound nor a positive unconditioned noise floor proves that control.

## Provenance

The own-unit ENTRY was read in full. Accepted inputs are the original quartic normalization, complete one-particle trace normalization, bounded-domain scalar Gibbs bridge and published midpoint identity. The quartic and free-energy Hessian constants, exact conditional replica representation, harmonic comparison with explicit determinant cost, and actual conditional boundary obstruction are derived here. No external premise, numerical certificate, independent review, other research unit, forum, partner material, AGENTS2.md, old-file edit, shared metadata edit or commit was used. The full-Fock weighted overlap and increasing-rank heat rate remain unresolved.
