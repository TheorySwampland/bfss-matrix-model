# Angular heat trace reduction

The [global radial form bound](global-radial-source-transport.md#global-radial-form) can be strengthened to retain a positive angular supercharge square. This gives an unconditional comparison of the original BFSS heat trace with a one-dimensional radial integral of compact angular heat traces. It also shows that the entropy of the actual radial reduced state is subplanar at every fixed positive mass. A precise remaining angular growth bound would reduce the infrared factor to rank order \(N\) and give a mass-uniform bound on the rank-first thermal energy. That angular bound is not established here.

The [entry](../ENTRY.md) was read in full. The algebraic input is [polar supercharge form](polar-supercharge-form.md), with the original gauge-singlet Hilbert space and scalar mass term retained throughout.

## Positive angular comparison

Put

\[
d=N^2-1,\qquad n=9d,\qquad
c=(2N)^{-1/2},\qquad f_N=\sqrt{32Nd}.
\]

After the radial half-density transformation, the physical Hilbert space is

\[
L^2((0,\infty),dr)\otimes\mathcal H_{\mathrm{ang},N},
\qquad
\mathcal H_{\mathrm{ang},N}
=\left[L^2(S^{n-1})\otimes\mathcal F_N\right]^{SU(N)}.
\]

On the punctured physical core write

\[
Q_\alpha=cU_\alpha p_r+A_\alpha(r),\qquad
M_N(r)=\frac1{16}\sum_\alpha A_\alpha(r)^2,
\qquad
H_0=T_{\mathrm{rad}}+B_N(r).
\tag{1}
\]

Here \(T_{\mathrm{rad}}=-c^2\partial_r^2\) in half-density variables, \(M_N(r)\) is nonnegative, and both angular operators act on the fixed angular Hilbert space. At each \(r>0\), \(M_N(r)\) is an elliptic second-order angular operator with smooth coefficients on the sphere, restricted to its invariant subspace; its positive form has compact resolvent. Compactness at a fixed radius does not give a bound uniform in radius or rank.

The following global comparison is new:

\[
\boxed{
H_s\succeq T_{\mathrm{rad}}+\frac15M_N(r)+sW-C_0d^{1/3},
\qquad C_0=17\,2^{4/3}.
}
\tag{2}
\]

For its interior part, define

\[
K_N(r)=T-T_{\mathrm{rad}}
=\frac{c^2}{r^2}\left[-\Delta_{S^{n-1}}
+\frac{(n-1)(n-3)}4\right].
\]

For a normalized physical angular vector, let \(k=\langle K_N(r)\rangle\) and \(a_{\mathrm{kin}}=16^{-1}\sum_\alpha\|A_{\mathrm{kin},\alpha}\phi\|^2\). The pure kinetic polar identity gives

\[
a_{\mathrm{kin}}\le k+\frac c r\sqrt{a_{\mathrm{kin}}}
\le k+\frac12a_{\mathrm{kin}}+\frac{c^2}{2r^2},
\]

so \(a_{\mathrm{kin}}\le2k+c^2/r^2\). Since \((n-1)(n-3)/4\ge156\), and the quadratic supercharge potential has averaged square \(V\),

\[
\langle M_N(r)\rangle
\le2a_{\mathrm{kin}}+2\langle V\rangle
\le5\bigl(k+\langle V\rangle\bigr).
\]

Using \(B_N=K_N+V+\mathcal F\) and \(\|\mathcal F\|\le f_Nr\), this proves the pointwise angular form inequality

\[
B_N(r)\succeq\frac15M_N(r)-f_Nr.
\tag{3}
\]

The fiberwise version of the polar square completion gives the complementary inequality

\[
B_N(r)\succeq\frac12M_N(r)
-\frac{14c^2}{r^2}-\frac{3c\sqrt{f_N}}{\sqrt r}.
\tag{4}
\]

For example, its scalar step is \(\langle B_N(r)\rangle\ge a-4c\sqrt a/r-6c^2/r^2-3c\sqrt{f_N}/\sqrt r\), followed by \(4c\sqrt a/r\le a/2+8c^2/r^2\). Apply (3) for \(r\le r_0\) and (4) for \(r\ge r_0\), where \(r_0=(c^2/f_N)^{1/3}\). Each remainder is at most \(17(cf_N)^{2/3}=C_0d^{1/3}\), proving (2). Since the choice is made on angular fibers, no derivative of a partition function is introduced.

There is also a useful upper form comparison. The exact charge square and the triangle inequality give

\[
\langle H_0\rangle=\frac1{16}\sum_\alpha\|Q_\alpha\Psi\|^2
\le2\langle T_{\mathrm{rad}}\rangle+2\langle M_N(r)\rangle.
\tag{5}
\]

Define the positive comparison operator by its closed form,

\[
\mathscr L_{N,s}=T_{\mathrm{rad}}+\frac15M_N(r)+sW.
\]

Then

\[
\boxed{
\mathscr L_{N,s}-C_0d^{1/3}\preceq H_s\preceq10\mathscr L_{N,s}.
}
\tag{6}
\]

The comparison forms and \(H_s\) have equivalent form norms after adding a constant. The origin can be removed on the original smooth core as in the global radial argument, since \(n\ge27\). At positive mass, compactness of the known physical \(H_s\) and the right inequality in (6) imply compactness of \(\mathscr L_{N,s}\). Min-max therefore gives the actual spectral bracket

\[
\boxed{
\operatorname{Tr}e^{-10\beta\mathscr L_{N,s}}
\le Z_{N,\sqrt s}(\beta)
\le e^{\beta C_0d^{1/3}}
\operatorname{Tr}e^{-\beta\mathscr L_{N,s}}.
}
\tag{7}
\]

These are trace comparisons; no operator monotonicity of the exponential is asserted.

## Sliced heat trace

Use the normalized radial variable \(y=r/\sqrt{2N}=\sqrt w\), and define the compact angular trace

\[
\Theta_N(\beta,y)
=\operatorname{Tr}_{\mathrm{ang}}
\exp\left[-\frac\beta5M_N(\sqrt{2N}\,y)\right].
\tag{8}
\]

In this coordinate, \(T_{\mathrm{rad}}=-(4N^2)^{-1}\partial_y^2\) with the Dirichlet half-line form, and \(sW=sN^2y^2\). Sliced Golden–Thompson, applied to the radial kinetic operator and the operator-valued multiplication potential, gives

\[
\boxed{
Z_{N,\sqrt s}(\beta)
\le e^{\beta C_0d^{1/3}}\frac N{\sqrt{\pi\beta}}
\int_0^\infty
\left(1-e^{-4N^2y^2/\beta}\right)
e^{-\beta sN^2y^2}\Theta_N(\beta,y)\,dy.
}
\tag{9}
\]

The scalar prefactor and the parenthesis are the exact diagonal heat kernel of the Dirichlet radial kinetic operator. The partial Golden–Thompson method is described in Carlen, Frank and Larson, [*A Jensen inequality for partial traces and applications to partially semiclassical limits*, §4](https://link.springer.com/article/10.1007/s11005-025-01938-9). Here it is used as an upper bound, without a semiclassical limit or an asymptotic separation assumption.

One justification of (9) is to first use finite radial intervals away from zero and finite angular Galerkin subspaces in the physical angular Hilbert space. Ordinary Golden–Thompson gives the finite compression bound. The compressed angular trace is at most \(\Theta_N\) by min-max. Removing the angular and radial cutoffs along form cores recovers (9); the right side may be infinite unless additional angular control is supplied. Thus (9) does not by itself prove the desired infrared heat estimate.

## Unconditional angular polynomial bound

The same angular square identities do give an explicit polynomial bound, but with an extensive exponent. The second polar square and the Yukawa norm estimate imply

\[
M_N(r)\succeq\overline{A_{\mathrm{kin},\alpha}^2}
-f_Nr-\frac{c^2}{r^2},
\]

because \(V-2c\sqrt V/r\ge-c^2/r^2\). Also \(k\le a_{\mathrm{kin}}+(c/r)\sqrt{a_{\mathrm{kin}}}\le2a_{\mathrm{kin}}+c^2/(4r^2)\), so the large centrifugal coefficient gives

\[
M_N(r)\succeq\frac13K_N(r)-f_Nr,
\qquad M_N(r)\succeq0.
\tag{9a}
\]

Let \(\kappa_n=(n-1)(n-3)/4\), and let \(h_{n,l}\) be the dimension of scalar spherical harmonics of degree \(l\) on \(S^{n-1}\). Min-max, followed by enlargement from the physical angular space to the full sphere and fermion space, yields

\[
\Theta_N\left(\beta,\frac r{\sqrt{2N}}\right)
\le2^{8d}\sum_{l=0}^\infty h_{n,l}
\exp\left[-\frac\beta5\max\left\{0,
\frac{c^2}{3r^2}\bigl(l(l+n-2)+\kappa_n\bigr)-f_Nr
\right\}\right].
\tag{9b}
\]

This sum is finite. Splitting it at \(l\) of order \(1+r^{3/2}\), the low part is bounded by the cumulative harmonic multiplicity, and the high part by a Gaussian sum in \(l/r\). Since \(h_{n,l}=O_n((1+l)^{n-2})\), this proves

\[
\Theta_N\left(\beta,\frac r{\sqrt{2N}}\right)
\le C_{N,\beta}(1+r)^{3(n-1)/2}.
\tag{9c}
\]

The constant is finite at every fixed \(N,\beta\), but no useful rank dependence is claimed. In particular, (9c) makes the integral in (9) finite at every positive mass. The exponent \(3(n-1)/2\) is of order \(N^2\), so this elementary estimate does not supply the rank-order-\(N\) infrared factor needed below. The gain missing from (10) is specifically an angular channel estimate beyond ordinary elliptic counting and the absolute Yukawa bound.

## Angular condition with a Cartan sized infrared factor

Here is a concrete sufficient condition on the family in (8), rather than on the unknown full counting function. On an expanded compact positive inverse-temperature interval \(I'\), suppose

\[
\boxed{
\Theta_N(\beta,y)\le e^{C_{I'}N^2}(1+y)^{q_N},
\qquad 0\le q_N\le C_{I'}N,
\qquad \beta\in I',\ y>0.
}
\tag{10}
\]

This is the missing angular channel estimate. In particular, it includes the normalization and the entire positive angular spectrum, rather than only an angular ground subspace.

Dropping the parenthesis in (9), and using \((1+y)^q\le2^q(1+y^q)\), gives

\[
\begin{aligned}
Z_{N,\sqrt s}(\beta)
\le{}&e^{\beta C_0d^{1/3}+C_{I'}N^2}\frac{2^{q_N-1}N}{\sqrt{\pi\beta}}\\
&\times\left[
\sqrt\pi(\beta sN^2)^{-1/2}
+\Gamma\left(\frac{q_N+1}2\right)
(\beta sN^2)^{-(q_N+1)/2}
\right].
\end{aligned}
\tag{11}
\]

Consequently, for \(0<s\le1\),

\[
\log Z_{N,\sqrt s}(\beta)
\le C_{I'}N^2+C_{I'}(q_N+1)\log(q_N+2)
+\frac{q_N+1}2\log(1/s).
\tag{12}
\]

The distinguished choice \(q_N=9(N-1)-1\) leaves the infrared factor \(s^{-9(N-1)/2}=m^{-9(N-1)}\), matching the number of relative Cartan oscillator coordinates. This exponent is a proposed angular bound, not a conclusion from the finite-rank threshold state or from the radial comparison.

A lower trace bound needs no additional hypothesis. The normalized Gaussian singlet \(\phi(X)\propto e^{-N|X|^2/2}\), tensored with an invariant fermion vacuum, has

\[
\langle H_s\rangle_\phi
=d\left[\frac94(1+s)+9\right]\le\frac{27}2N^2
\qquad(0<s\le1).
\]

Jensen's inequality therefore gives \(Z_{N,\sqrt s}(\beta)\ge e^{-(27/2)\beta N^2}\). Combining this with (12), for any compact interval \(I\) such that \(\beta/2,\beta\in I'\) whenever \(\beta\in I\), yields the conditional doubling estimate

\[
\boxed{
0\le\log\frac{Z_{N,\sqrt s}(\beta/2)}{Z_{N,\sqrt s}(\beta)}
\le C_I N^2+C_I(q_N+1)\log(q_N+2)
+\frac{q_N+1}2\log(1/s).
}
\tag{13}
\]

Since the thermal energy decreases with inverse temperature,

\[
\frac\beta2\langle H_s\rangle_\beta
\le\log\frac{Z(\beta/2)}{Z(\beta)}.
\]

Thus (10) would imply

\[
u_N(\beta,s)
\le C_I+C_I\frac{\log(N+1)}N
+C_I\frac{\log(1/s)}N,
\tag{14}
\]

and hence

\[
\sup_{0<s\le1}\limsup_{N\to\infty}
\sup_{\beta\in I}u_N(\beta,s)<\infty.
\tag{15}
\]

No full-sequence planar limit, convergence as mass vanishes, or low-temperature exponent follows from this upper bound alone. The utility of (10) is that it would replace an extensive logarithmic infrared budget by a Cartan-sized one in an actual heat-ratio estimate.

## Actual radial entropy

There is an unconditional entropy consequence that identifies where any extensive entropy remains. Let \(\rho_r\) and \(\rho_{\mathrm{ang}}\) be the partial traces of the actual positive-mass Gibbs density in the exact tensor decomposition above, and set

\[
k=\operatorname{Tr}(\rho_rT_{\mathrm{rad}}),\qquad
v=\operatorname{Tr}(\rho_rW),\qquad U=\langle H_s\rangle.
\]

The established global radial bound and \(H_0\ge0\) imply

\[
k\le U+Cd^{1/3},\qquad v\le U/s.
\tag{16}
\]

Compare \(\rho_r\) with a Dirichlet half-line harmonic oscillator \(T_{\mathrm{rad}}+\omega^2W\). Its eigenvalues are \(\omega(2j+3/2)\), \(j\ge0\). In the Gibbs variational inequality choose \(\omega=\sqrt{k/v}\) and inverse temperature \(t=1/(2k)\). Since \((1-e^{-x})^{-1}\le1+x^{-1}\),

\[
\begin{aligned}
S(\rho_r)
&\le t(k+\omega^2v)
+\log\frac{e^{-3t\omega/2}}{1-e^{-2t\omega}}\\
&\le1+\log\bigl(1+\sqrt{kv}\bigr)\\
&\le1+\log\left(1+
\sqrt{\frac{U(U+Cd^{1/3})}{s}}\right).
\end{aligned}
\tag{17}
\]

The actual Gibbs energy is positive, and all displayed moments are finite; the estimate also follows by a limit if one of the optimization parameters approaches an endpoint. With the established \(u=U/N^2\le C_I\ell(s)\), this gives

\[
\boxed{
S(\rho_r)\le2\log N+\frac12\log(1/s)
+\log\ell(s)+C_I,
\qquad 0<s\le1.
}
\tag{18}
\]

The joint Gibbs entropy is finite. Entropy subadditivity and the triangle inequality then imply that the angular reduced entropy is finite and

\[
\boxed{
\left|S(\rho)-S(\rho_{\mathrm{ang}})\right|
\le S(\rho_r).
}
\tag{19}
\]

Therefore the full and angular entropy densities have the same rank limsup and liminf at each fixed positive \(s,\beta\); their difference divided by \(N^2\) vanishes. This does not make the angular state independent of mass: the radial distribution can populate different angular channels as the mass decreases. Equations (9)–(10) locate that remaining issue in a compact angular spectral family.

The radial-weighted exclusion estimates control fractions of weak inertia directions in the actual state. They do not yet control the number or entropy of angular eigenstates in (8), including those concentrated near singular commuting strata. Establishing (10), or a weaker averaged angular estimate sufficient for (9), is the concrete open step in this route.
