# Radiation-free current bound

Date: 2026-10-16. Batch: 053. Status: the source-specific division theorem now has a uniform fixed-window estimate on its radiation-free source space. Its constant uses a strict first-current lower bound and the actual source-to-current map, rather than the norm of a boundary resolvent. The estimate does not make an arbitrary prepared source radiation-free, and it supplies no high-energy rate for the current constants. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The inputs are the actual [radiation-free source division](radiation-free-source-division.md), [positive threshold reference](positive-threshold-penalty-reference.md), [current domain](su3-low-current-domain.md), and [local Dini criterion](local-mourre-dini-criterion.md). The new step is an inhomogeneous virial identity after the unweighted response has been established. No additional commutator regularity is assumed.

## Strict current setting

Let $K$ be one of the fixed atom-free regular physical references, and let $A$ be its established self-adjoint current. Write

$$
B=i[K,A]\in\mathcal B(\mathcal H),\qquad K\in C^1(A).
\tag{1}
$$

Choose an interval $J$ on which the compact current remainder has already been absorbed, so that

$$
\mathbf1_J(K)B\mathbf1_J(K)\ge c\mathbf1_J(K),\qquad c>0.
\tag{2}
$$

The reference construction supplies such an interval around the selected energy, as well as its local Dini property. Fix a compact $I\Subset J$ and a real $\chi\in C_c^\infty(J)$ equal to one on a neighborhood of $I$. All quantities in this note use this same reference, current, interval and cutoff. In particular, neither the reference penalty nor the inner radius is varied as the energy changes in $I$.

Take $c_0$ with $K+c_0\ge1$, and use the equivalent form norms

$$
\|u\|_{\mathcal D}=\|(K+c_0)^{1/2}u\|,
\qquad
\|F\|_{\mathcal Y_0}=\|(K+c_0)^{-1/2}F\|.
\tag{3}
$$

Thus $\mathcal D=D(Q)$ for the physical reference, with equivalence constants fixed throughout $I$. The weighted source spaces $\mathcal Y_a$ are those of the division note.

## Inhomogeneous virial identity

Suppose first that $u\in D(K)$ and

$$
(K-e)u=f\in D(A),\qquad e\in\mathbb R.
\tag{4}
$$

There is no assumption that $u\in D(A)$. Define bounded self-adjoint operators

$$
A_t=\frac{e^{itA}-e^{-itA}}{2it}=\frac{\sin(tA)}t.
\tag{5}
$$

The bounded first commutator in (1) implies that $e^{itA}$ preserves $D(K)$ and that its commutator with $K$ is the integral of bounded translates of $B$. Equivalently, this identity follows first with nonreal resolvents of $K$ on both sides and then on $D(K)$. Consequently

$$
i[K,A_t]\longrightarrow B\quad\hbox{strongly},
\qquad
\sup_{0<|t|\le1}\|i[K,A_t]\|\le\|B\|.
\tag{6}
$$

The latter inequality follows by expressing each exponential commutator as an integral over an interval of length $|t|$; the two integrals in (5) have the prefactor $1/(2|t|)$. Strong convergence follows from strong continuity of $e^{itA}$ and boundedness of $B$.

Using the convention that the inner product is antilinear in its first argument, the exact bounded identity is

$$
\begin{aligned}
\langle u,i[K,A_t]u\rangle
&=i\bigl(\langle f,A_tu\rangle-\langle A_tu,f\rangle\bigr)\\
&=2\operatorname{Im}\langle u,A_tf\rangle.
\end{aligned}
\tag{7}
$$

Since $A_tf\to Af$, equations (6)--(7) prove

$$
\boxed{\langle u,Bu\rangle=2\operatorname{Im}\langle u,Af\rangle.}
\tag{8}
$$

This passage puts the unbounded current on the source, whose domain is known. It does not assume a current domain for the response. If $u=\mathbf1_J(K)u$, (2) and (8) immediately give

$$
\boxed{\|u\|\le\frac2c\|Af\|.}
\tag{9}
$$

For $u=0$ the statement is immediate; otherwise divide the quadratic inequality by $c\|u\|$.

## Actual radiation-free response

Let $F\in\mathcal Y_a$ with $a\ge2$, and let $e\in I$. Assume the actual boundary quadratic form vanishes:

$$
\operatorname{Im}\langle F,(K-e-i0)^{-1}F\rangle=0.
\tag{10}
$$

The source-division theorem supplies a unique

$$
v=(K-e-i0)^{-1}F=(K-e+i0)^{-1}F\in\mathcal D,
\qquad (K-e)v=F.
\tag{11}
$$

It applies at every $e\in I$: the same current plateau has the required local Dini property, strictness excludes atoms there, and its spatial source-domain estimates hold with the fixed cutoff. This use of division precedes the application of (8); a merely negatively weighted outgoing field cannot be inserted into the virial identity.

Set $u=\chi(K)v$ and $f=\chi(K)F$. Compact spectral support gives $u\in D(K)$, and the established weighted functional calculus and current map give

$$
f\in D(A^2),\qquad
\|Af\|\le M_1\|F\|_{\mathcal Y_1},
\qquad
M_1:=\|A\chi(K)\|_{\mathcal Y_1\to\mathcal H}<\infty.
\tag{12}
$$

Here the second assertion needs only $\chi(K):\mathcal Y_1\to D(\rho)$ and $A:D(\rho)\to\mathcal H$. The stronger hypothesis $F\in\mathcal Y_a$, $a\ge2$, remains in place to justify the preceding division theorem. No density assertion about radiation-free sources in $\mathcal Y_1$ is being made.

Put

$$
L_\chi=\sup_{\lambda\in\operatorname{supp}\chi\cap\sigma(K)}(\lambda+c_0)^{1/2},
\qquad
M_{\mathrm{off}}=
\sup_{\substack{e\in I\\\lambda\in\sigma(K)}}
\frac{(\lambda+c_0)|1-\chi(\lambda)|}{|\lambda-e|}.
\tag{13}
$$

The quotient is zero wherever its numerator vanishes near $I$. It is bounded on the remainder of the compact energy region by spectral separation, and bounded at infinity because it has order zero. Therefore $M_{\mathrm{off}}<\infty$. The spectral decomposition of (11), (9), and (13) give

$$
\boxed{
\|v\|_{\mathcal D}
\le\frac{2L_\chi}{c}\|A\chi(K)F\|
+M_{\mathrm{off}}\|F\|_{\mathcal Y_0}
\le C_{\mathrm{div}}\|F\|_{\mathcal Y_1},
\quad
C_{\mathrm{div}}=\frac{2L_\chi M_1}{c}+M_{\mathrm{off}}.
}
\tag{14}
$$

The first summand controls $\chi(K)v$. The other summand uses the exact form inverse

$$
(1-\chi(K))v=\frac{1-\chi(K)}{K-e}F.
$$

It requires no boundary resolvent estimate. All constants in (14) are uniform for $e\in I$ and for sources satisfying (10). The explicit dependence on $c$, $M_1$, and the fixed spectral margins is retained.

## Uniform vertical estimate

The spectral theorem applied to $F=(K-e)v$ gives, for either sign and every $\eta>0$,

$$
\boxed{
\|(K-e\mp i\eta)^{-1}F\|_{\mathcal D}
\le\|v\|_{\mathcal D}
\le C_{\mathrm{div}}\|F\|_{\mathcal Y_1}.
}
\tag{15}
$$

Indeed the scalar multiplier $(\lambda-e)/(\lambda-e\mp i\eta)$ has modulus at most one and commutes with the form norm in (3). The same identity and dominated convergence give strong convergence to $v$ in $\mathcal D$ for each fixed source. No rate for that strong convergence, uniform over the entire radiation-free source unit ball, is asserted.

The exact quadratic identity in the division note now yields the uniform estimate

$$
\boxed{
\left|\langle F,[(K-e-i\eta)^{-1}-(K-e-i0)^{-1}]F\rangle\right|
\le\eta C_{\mathrm{div}}^2\|F\|_{\mathcal Y_1}^2.
}
\tag{16}
$$

More precisely, for each fixed source,

$$
\lim_{\eta\downarrow0}
\frac{\langle F,[(K-e-i\eta)^{-1}-(K-e-i0)^{-1}]F\rangle}{i\eta}
=\|v\|^2.
\tag{17}
$$

The absence of an atom at $e$ is used in this limit. Formula (17) is a vertical derivative on a radiation-free source. It is not a real-energy derivative of the full boundary inverse.

## Spectral consequence

Let $P_{e,\delta}=\mathbf1_{[e-\delta,e+\delta]}(K)$. A form source has a well-defined $L^2$ restriction to this bounded spectral interval. From (11),

$$
\boxed{
\|P_{e,\delta}F\|^2
\le\delta^2\|v\|^2
\le\delta^2C_{\mathrm{div}}^2\|F\|_{\mathcal Y_1}^2.
}
\tag{18}
$$

For each fixed $e,F$, the left side is actually $o(\delta^2)$ because $P_{e,\delta}v\to0$. The upper bound in (18), unlike the little-o assertion, is uniform on the specified source unit ball and energy window. This provides a necessary spectral concentration condition for a localized source with exactly zero on-shell radiation.

If a finite family $\mathcal F:\mathbb C^m\to\mathcal Y_a$ is used in an exact return, the kernel of its nonnegative optical matrix is a closed subspace $\mathcal N_e$. Every $a\in\mathcal N_e$ satisfies (10) with $F=\mathcal F a$. Hence (14)--(18) hold in operator norm after restriction to $\mathcal N_e$, with $\|\mathcal F\|_{\mathbb C^m\to\mathcal Y_1}$ included. The complete family and all reference coordinates must remain in $\mathcal F$; deleting the collar or finite reference term would change the optical kernel.

## Finite optical test

There is a finite-matrix consequence at one prescribed real energy. Let $\mathcal F:\mathbb C^m\to\mathcal Y_a$, $a\ge2$, be a fixed complete source family and set

$$
\Gamma_e=\operatorname{Im}\mathcal F^*(K-e-i0)^{-1}\mathcal F\ge0.
\tag{19}
$$

Let $Z\subset\mathbb C^m$ be a fixed subspace. In an exact finite matching problem, $Z$ can be its conservative kernel; the following argument does not infer that kernel from an approximate matrix. Define the finite source maps and their positive bound matrix by

$$
\begin{gathered}
C_1=A\chi(K)\mathcal F,\qquad
C_0=(K+c_0)^{-1/2}\mathcal F,\\
G=\frac{8L_\chi^2}{c^2}C_1^*C_1
+2M_{\mathrm{off}}^2C_0^*C_0.
\end{gathered}
\tag{20}
$$

Choose $w\in C_c^\infty((-1,1))$, $0\le w\le1$, with $c_w=\int w(t)\,dt>0$, and put

$$
M_\delta=\mathcal F^*w\!\left(\frac{K-e}{\delta}\right)\mathcal F\ge0.
\tag{21}
$$

For every $a\in\ker\Gamma_e$, equations (14) and (18), together with $(x+y)^2\le2x^2+2y^2$, imply

$$
\langle a,M_\delta a\rangle\le\delta^2\langle a,Ga\rangle.
\tag{22}
$$

It follows that

$$
\boxed{
\left.(M_\delta-\delta^2G)\right|_Z>0
\quad\Longrightarrow\quad
Z\cap\ker\Gamma_e=\{0\}.
}
\tag{23}
$$

Restriction here means the quadratic form on $Z$. Thus a strictly positive smooth spectral-window matrix, after the explicit quadratic allowance, excludes a radiation-free matching vector at the selected energy. It does not merely certify continuous mass somewhere in the interval.

Conversely, suppose $Z$ is nonzero and $Z\cap\ker\Gamma_e=\{0\}$. Finite dimensionality then gives a positive lower bound for $\Gamma_e$ restricted to $Z$. The norm-continuous weighted boundary inverse gives a continuous matrix spectral density near $e$. Stone's formula therefore yields

$$
\frac{M_\delta}{\delta}\longrightarrow\frac{c_w}{\pi}\Gamma_e
\quad\hbox{in finite-matrix norm as }\delta\downarrow0.
\tag{24}
$$

Consequently (23)'s positivity condition holds for every sufficiently small $\delta$. The test is therefore complete for optical injectivity on the specified finite subspace, assuming its exact reference data and source family are available. If a matrix approximation $\widetilde M_\delta$ has certified error $\|\widetilde M_\delta-M_\delta\|\le\epsilon_\delta$, the sufficient condition becomes

$$
\left.(\widetilde M_\delta-\delta^2G-\epsilon_\delta I_m)\right|_Z>0.
\tag{25}
$$

No such positive BFSS matrix margin is evaluated here. Computing (21) for the nonlocal penalty reference also requires an approximation justified for that reference; finite propagation for the unperturbed physical Hamiltonian alone is not that justification. The test does not replace the actual matching subspace by a convenient trial subspace.

## Use and limitation

For the actual threshold return, its homogeneous optical source has already been proved to lie in $\mathcal Y_{3+q}$ and to satisfy (10). Equation (14) therefore gives a quantitative regular reconstruction bound directly in terms of its current graph and the strict reference margin. This strengthens the qualitative source-division conclusion without introducing a derivative of the full reference inverse or a denominator from the auxiliary rank-one perturbation.

The estimate is also available for any subsequently identified radiation-free prepared source. It cannot be applied to the present compact or binary preparation merely because its residual is small, its local detector is nonzero, or its energy lies outside an exceptional set. Establishing (10), or proving that it fails, is the relevant spectral question.

Finally, $C_{\mathrm{div}}$ is explicit in fixed-reference data, not in the high-energy scaling parameter. The available strict current margin may depend on child energy gaps and on the compact-remainder absorption, while $M_1$ depends on the actual filtered current and source maps. No polynomial high-energy rate or scaled global LAP loss follows until those quantities are controlled.
