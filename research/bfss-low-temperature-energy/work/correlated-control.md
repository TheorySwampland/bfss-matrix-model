# Correlated control

This note gives rank-uniform control of the normalization, all radial moments, and the Yukawa contribution for the full nine-matrix exponential trial state in [Gibbs trial](gibbs-trial.md#correlated-fermion-gaussian), and imports the kinetic estimate from [Gram entropy](gram-entropy.md#kinetic-estimate). It also gives an explicit \(SU(2)\) counterexample to a global spatial-Hessian bound for that normalization. The cumulant bound, explicit Yukawa interval, and Hessian counterexample passed an [independent review](correlated-review.md). The subsequent [normalized quartic theorem](normalized-quartic-control.md) supplies the previously missing quartic increment and proves a uniform decrease of the full trial's total energy at a sufficiently small fixed positive tilt.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), and repository instruction were read. No ensemble or Hamiltonian convention is changed. Write \(d=N^2-1\), \(D=9d\), \(r^2=\sum_I\operatorname{Tr}X_I^2\), and

\[
F(x)=V_F(x)=\frac i2\psi^{\mathsf T}A(x)\psi,
\qquad h(x)=iA(x),
\qquad \operatorname{Tr}h^2=32Nr^2.
\tag{1}
\]

Let \(\mu_\omega(dx)=|\phi_\omega(x)|^2dx\), so its real coordinates have variance \(1/(2N\omega)\). For the vacuum defined by \(J=\Gamma^1\Gamma^2\), put

\[
\begin{aligned}
w_\tau(x)&=\langle0_J,e^{-\tau F(x)}0_J\rangle,
&f_\tau(x)&=\log w_\tau(x),\\
Z_\tau&=\int w_\tau\,d\mu_\omega,
&L(\tau)&=\log Z_\tau,\\
d\nu_\tau&=Z_\tau^{-1}w_\tau\,d\mu_\omega.
\end{aligned}
\tag{2}
\]

The normalized full state is \(Z_\tau^{-1/2}\phi_\omega e^{-\tau F/2}|0_J\rangle\). Its position marginal is \(\nu_\tau\).

## Gaussian variance

For any normalized pure fermion Gaussian state with real covariance complex structure \(K\), Wick contraction gives

\[
\operatorname{Var}(F)
=\frac18\operatorname{Tr}(A^{\mathsf T}A)
-\frac18\operatorname{Tr}(AKAK)
\le\frac14\operatorname{Tr}(A^{\mathsf T}A).
\tag{3}
\]

The inequality uses \(K^{\mathsf T}K=1\) and Hilbert–Schmidt Cauchy–Schwarz. Imaginary evolution by a quadratic fermion operator preserves pure Gaussian states. Consequently the normalized vector \(w_\tau^{-1/2}e^{-\tau F/2}|0_J\rangle\) satisfies (3), at every fixed \(x,\tau\). Differentiation in the scalar parameter gives

\[
\partial_\tau f_\tau=-\langle F\rangle_{x,\tau},
\qquad
0\le\partial_\tau^2 f_\tau
=\operatorname{Var}_{x,\tau}(F)
\le8Nr^2.
\tag{4}
\]

The initial expectation \(\langle0_J,F(x)0_J\rangle\) vanishes for every \(x\), by the traceless adjoint-color blocks. Hence \(f_0=\partial_\tau f_0=0\). Integrating (4) proves the pointwise estimate

\[
\boxed{\quad 0\le f_\tau(x)\le4\tau^2Nr^2.\quad}
\tag{5}
\]

In particular, for \(4\tau^2<\omega\),

\[
\boxed{\quad
0\le L(\tau)
\le-\frac{9d}{2}\log\left(1-\frac{4\tau^2}{\omega}\right).
\quad}
\tag{6}
\]

This is a bound of order \(d\tau^2\) for the logarithm. It has no parameter-independent exponential prefactor in \(d\). The state exists outside this interval as well; the restriction belongs to this particular estimate.

## Radial moment

Homogeneity of \(F\) gives the exact identity

\[
x\cdot\nabla_x f_\tau=\tau\partial_\tau f_\tau.
\tag{7}
\]

Convexity in (4) and its zero initial derivative imply

\[
0\le \tau\partial_\tau f_\tau\le8\tau^2Nr^2
\tag{8}
\]

for either sign of \(\tau\). Integrate the divergence of \(x r^{2k-2}w_\tau e^{-N\omega r^2}\). The boundary term vanishes, since at fixed \(N,\tau\) the original matrix exponential and its derivatives grow at most exponentially in \(r\). Thus

\[
2N\omega\,\mathbb E_{\nu_\tau}r^{2k}
=(D+2k-2)\mathbb E_{\nu_\tau}r^{2k-2}
+\mathbb E_{\nu_\tau}\!\left[r^{2k-2}\tau\partial_\tau f_\tau\right].
\tag{9}
\]

Combining (8) and (9) gives, for \(4\tau^2<\omega\) and every integer \(k\ge1\),

\[
\boxed{\quad
\frac{\prod_{j=0}^{k-1}(D+2j)}{(2N\omega)^k}
\le\mathbb E_{\nu_\tau}r^{2k}
\le
\frac{\prod_{j=0}^{k-1}(D+2j)}{[2N(\omega-4\tau^2)]^k}.
\quad}
\tag{10}
\]

The lower inequality also follows recursively from (9). In particular,

\[
2N\omega\,\mathbb E_{\nu_\tau}r^2=9d+\tau L'(\tau),
\qquad
0\le L'(\tau)\le\frac{36\tau d}{\omega-4\tau^2}
\quad(\tau>0).
\tag{11}
\]

The scalar regulator cost therefore changes by at most

\[
0\le
\left\langle\frac{Nm^2}{2}r^2\right\rangle_\tau
-\frac{9dm^2}{4\omega}
\le\frac{9dm^2\tau^2}{\omega(\omega-4\tau^2)}.
\tag{12}
\]

## Uniform Yukawa gain

The argument can also give a finite-parameter lower bound on \(L\), hence a negative Yukawa energy proportional to \(d\tau\). The constants below are deliberately loose and explicit.

The pure-state version of the fermionic determinant formula is

\[
\langle e^{-sF}\rangle_P^2
=\det(1-P+Pe^{-sh}),
\tag{13}
\]

where \(P\) is the generalized one-particle covariance projector of rank \(8d\). The square root is chosen continuously from \(1\). For real \(s\), the left side is positive; equivalently the determinant is that of the positive compression \(Pe^{-sh}P\big|_{\operatorname{ran}P}\). Formula (13) is the zero-temperature specialization of equations (38)–(39) in Klich, [A note on the Full Counting Statistics of paired fermions](https://arxiv.org/html/1403.7824v2#S4). The normalization in (13) uses Majoranas \(c=\sqrt2\psi\), so \(F=(i/4)c^{\mathsf T}Ac\).

For a definite projector convention, set \(K_{ab}=(i/2)\langle[c_a,c_b]\rangle\). Then \(P=(1+iK)/2\), or \(P_{ab}=\delta_{ab}-\tfrac12\langle c_ac_b\rangle\). The initial vacuum convention is chosen with \(K=J\otimes1_d\).

Expanding the logarithm in (13) to third order bounds the third cumulant, in any pure Gaussian state, by

\[
\begin{aligned}
|\kappa_3(F)|
&\le\frac12\left(
|\operatorname{Tr}Ph^3|
+3|\operatorname{Tr}PhPh^2|
+2|\operatorname{Tr}PhPhPh|
\right)\\
&\le3\operatorname{Tr}|h|^3
\le3\|A\|_{\rm op}\operatorname{Tr}(A^{\mathsf T}A).
\end{aligned}
\tag{14}
\]

The second line follows by Schatten Hölder and \(\|P\|_{\rm op}\le1\). Applying it to the normalized state at time \(\tau\) bounds \(|\partial_\tau^3f_\tau(x)|\) by the same right side, independently of \(\tau\).

Here is an elementary bound on its unweighted bosonic expectation. For one traceless Gaussian matrix \(X\), each \(u^*Xu\), \(\|u\|=1\), is centered Gaussian with variance at most \(1/(2N\omega)\). A \(1/4\)-net of the complex unit sphere has at most \(9^{2N}\) elements, and

\[
\|X\|_{\rm op}\le2\max_{u\text{ in the net}}|u^*Xu|.
\]

A union bound therefore gives

\[
\Pr(\|X\|_{\rm op}\ge s)
\le2\exp(2N\log9-N\omega s^2/4).
\]

For \(s^2\ge40/\omega\) this is at most \(2e^{-N\omega s^2/8}\). Integration of the tail, using \(N\ge2\), gives

\[
\mathbb E\|X\|_{\rm op}^2\le\frac{41}{\omega}.
\tag{15}
\]

Because the adjoint action of \(X\) has norm at most \(2\|X\|_{\rm op}\),

\[
\mathbb E\|A\|_{\rm op}^2
\le4\,\mathbb E\left(\sum_{I=1}^9\|X_I\|_{\rm op}\right)^2
\le\frac{13284}{\omega}.
\tag{16}
\]

Also \(\mathbb E r^4=D(D+2)/(4N^2\omega^2)\), and \(\sqrt{D(D+2)}\le10d\) for \(d\ge3\). Equations (1), (14), and Cauchy–Schwarz now imply

\[
\mathbb E_{\mu_\omega}|\partial_\tau^3f_\tau|
\le\frac{480\sqrt{13284}\,d}{\omega^{3/2}}
<\frac{60000d}{\omega^{3/2}}.
\tag{17}
\]

The known initial variance is \(\mathbb E\partial_\tau^2f_0=8d/\omega\). Taylor's theorem followed by Jensen's inequality therefore proves

\[
L(\tau)=\log\mathbb E e^{f_\tau}
\ge\mathbb E f_\tau
\ge\frac{4d\tau^2}{\omega}
-\frac{10000d|\tau|^3}{\omega^{3/2}}.
\tag{18}
\]

The global function \(L\) is a logarithmic moment-generating function: integrate the positive spectral measure of \(F(x)\) in \(|0_J\rangle\) against \(\mu_\omega\). Hence it is convex and \(L(0)=0\). For \(\tau>0\), \(L'(\tau)\ge L(\tau)/\tau\). The full trial state consequently obeys the explicit, rank-uniform inequality

\[
\boxed{\quad
\langle V_F\rangle_\tau=-L'(\tau)
\le-\frac{2d\tau}{\omega},
\qquad 0<\tau\le\frac{\sqrt\omega}{5000}.
\quad}
\tag{19}
\]

This proves a finite-parameter Yukawa gain for the full nine-matrix tilt. It does not assert a Taylor expansion of the total energy on that interval.

## Endpoint energy curvature

There is also an exact second-order check on the full energy. Pointwise Wick contraction gives

\[
v_0(x):=\langle0_J,F(x)^2 0_J\rangle
=8N\left(\operatorname{Tr}X_1^2+\operatorname{Tr}X_2^2\right).
\tag{19a}
\]

Thus the coefficient of \(\tau^2\) in the expectation of any multiplication observable \(G(x)\) is \(\tfrac12\operatorname{Cov}_{\mu_\omega}(G,v_0)\). Gaussian integration by parts gives

\[
\operatorname{Cov}_{\mu_\omega}
\left(G,\operatorname{Tr}X_I^2\right)
=\frac1{2N\omega}\mathbb E_{\mu_\omega}
\left[x_I\cdot\nabla_{x_I}G\right].
\tag{19b}
\]

Using the degree-four homogeneity and spatial symmetry of \(V_B\), and its uncorrelated expectation \(9d/\omega^2\), this yields

\[
\operatorname{Cov}(V_B,v_0)=\frac{32d}{\omega^3},
\qquad
\operatorname{Cov}\left(\frac{Nm^2}{2}r^2,v_0\right)
=\frac{4dm^2}{\omega^2}.
\tag{19c}
\]

The kinetic contribution has zero coefficient at order \(\tau^2\). Indeed, (11) and \(L''(0)=8d/\omega\) make the radial term in (24) contribute \(-2d\tau^2\). Meanwhile

\[
\sum_{I,a}\|\partial_{x_I^a}\chi_\tau\|^2
=\frac{\tau^2}{4}
\sum_{I,a}\langle0_J,(\partial_{x_I^a}F)^2 0_J\rangle
+O_x(\tau^3),
\]

and (19a) gives the sum on the right as \(16Nd\), producing \(+2d\tau^2\) after division by \(2N\). Bosonic parity makes \(L\) even, so the Yukawa expectation has no quadratic coefficient. Consequently, at every fixed \(N,m,\omega\),

\[
\langle H_{N,m}\rangle_\tau
=d\left[\frac94\left(\omega+\frac{m^2}{\omega}\right)
+\frac9{\omega^2}\right]
-\frac{8d}{\omega}\tau
+d\left(\frac{16}{\omega^3}+\frac{2m^2}{\omega^2}\right)\tau^2
+O_{N,m,\omega}(\tau^3).
\tag{19d}
\]

The displayed first and second derivatives are both of order \(d\). The remainder in (19d) is explicitly not a rank-uniform statement.

## Spatial-Hessian obstruction

Scalar-parameter variance control in (4) must not be substituted for a uniform spatial-Hessian bound. Such a bound is false already at \(N=2\).

Take

\[
T=\frac1{\sqrt2}\operatorname{diag}(1,-1),
\qquad X_1=bT,\qquad X_3=cT,
\qquad X_I=0\ (I\ne1,3).
\tag{20}
\]

The Cartan color mode contributes \(1\) to \(w_\tau\). On the real root plane, the Hermitian adjoint generator has eigenvalues \(\pm q\), \(q=\sqrt2\). Put \(R=\sqrt{b^2+c^2}\). Since \(\Gamma^1\) anticommutes with \(J\), whereas \(\Gamma^3\) commutes with \(J\), compression of the one-particle exponential to \(P=(1+iJ)/2\otimes1\) eliminates its term proportional to \(b\Gamma^1\). On each root eigenspace this compression has eigenvalues

\[
\cosh(\tau qR)\pm\frac cR\sinh(\tau qR),
\]

each with multiplicity four. Including both root eigenspaces and taking the square root in (13) gives the exact formula

\[
w_\tau(b,c)
=\left[
1+\frac{b^2}{b^2+c^2}
\sinh^2\!\left(\tau\sqrt2\sqrt{b^2+c^2}\right)
\right]^4.
\tag{21}
\]

At \(c=0\), this reduces to \(\cosh^8(\tau\sqrt2 b)\), whose initial scalar-parameter variance is \(16b^2=8N\operatorname{Tr}X_1^2\), checking the normalization independently.

For \(c\ne0\),

\[
\left.\partial_b^2\log w_\tau(b,c)\right|_{b=0}
=\frac8{c^2}\sinh^2(\tau\sqrt2 c).
\tag{22}
\]

At every fixed \(\tau>0\), (22) diverges as \(c\to\infty\). Therefore no finite \(C(\tau,\omega)\), even at fixed \(N=2\), can satisfy

\[
\nabla_x^2\log w_\tau(x)\le C(\tau,\omega)N\,1
\quad\text{for all }x.
\tag{23}
\]

In particular, the full position density \(w_\tau e^{-N\omega r^2}\) is not globally log-concave for any \(\tau>0\). Gaussian concentration cannot be imported by claiming global convexity of its effective potential. This counterexample does not rule out an integrated concentration inequality or the desired energy estimate.

## Remaining energy estimate

Write \(\chi_\tau(x)=e^{-\tau F(x)/2}|0_J\rangle\). Integration by parts gives the exact kinetic identity

\[
\langle T\rangle_\tau
=\frac{9d\omega}{2}
-\frac{N\omega^2}{2}\mathbb E_{\nu_\tau}r^2
+\frac1{2NZ_\tau}
\int\sum_{I,a}\|\partial_{x_I^a}\chi_\tau\|^2\,d\mu_\omega.
\tag{24}
\]

The first two terms are at most their uncorrelated sum \(9d\omega/4\), by (10). The Gaussian-chaos proof in [Gram entropy](gram-entropy.md#kinetic-estimate) applies to any initial unit fermion vector, so it also applies to this pure trial state. Specifically, its full fermion-space Casimir bound is

\[
\sum_{I,a}(\partial_{x_I^a}F)^2\preceq240Nd\,1.
\]

If \(\mathcal N\) is the Gaussian Hermite-chaos number operator and \(\sigma^2\le120d/\omega\), the proof bounds the degree-\(k\) component of \(\chi_\tau\) by

\[
e^{\tau^2\sigma^2/8}
\frac{(|\tau|\sigma/2)^k}{\sqrt{k!}}.
\]

Therefore its normalized expectation of \(e^{\mathcal N}\) is at most \(\exp[\tau^2\sigma^2(1+e)/4]\), using \(Z_\tau\ge1\). Jensen and the Gaussian Dirichlet identity yield, for every real \(\tau\),

\[
\frac1{2NZ_\tau}
\int\sum_{I,a}\|\partial_{x_I^a}\chi_\tau\|^2\,d\mu_\omega
=\omega\langle\mathcal N\rangle_{\chi_\tau}
\le30(1+e)d\tau^2.
\tag{25}
\]

The operator, Casimir, and kinetic estimates have passed an [independent review](correlated-review.md), and the application above also directly verifies that the proof covers a pure initial vector. Thus

\[
\langle T\rangle_\tau\le\frac{9d\omega}{4}+30(1+e)d\tau^2.
\tag{26}
\]

In view of (12), (19), and (26), the additional estimate needed for a total energy bound \(E_\tau\le E_0-cd\tau+Cd\tau^2\) for the full nine-matrix family is

\[
\mathbb E_{\nu_\tau}V_B-\mathbb E_{\mu_\omega}V_B
\le C_\omega d\tau^2
\tag{27}
\]

on a common interval. It does not follow from (6) or (10). The elementary commutator bound controls \(V_B\) by a constant times \(Nr^4\), and (10) then gives only order \(N^3\), losing a power of \(N\). The counterexample (22) prevents a global spatial-convexity shortcut. The separate transport and Gaussian Poisson argument described below supplies (27).

The [quartic insertion theorem](quartic-tilt-bound.md), which passed an [independent review](quartic-tilt-review.md), gives a sharper reduction. Wick ordering and (11) yield

\[
\begin{aligned}
:V_B:&=V_B-\frac{4N}{\omega}r^2+\frac{9d}{\omega^2},\\
\mathbb E_{\nu_\tau}V_B
&=\frac{9d}{\omega^2}
+\frac{2\tau}{\omega^2}L'(\tau)
+\mathbb E_{\nu_\tau}:V_B:.
\end{aligned}
\]

The middle correction is already \(O(d\tau^2)\). For every bounded fermion operator \(M\), the theorem bounds \(C_c(M)=\sum_{a,b}f^{abc}B_{Ia}MB_{Jb}\) by

\[
\left\|\sum_c C_c(M)^*C_c(M)\right\|
\le4N[10(N-1)]^4\|M\|^2.
\]

This has the required planar scaling after the four Gaussian integrations by parts in the Wick remainder. The insertion estimate alone leaves a relative normalization issue, because the initial vacuum projection need not commute with the interleaved exponentials. The new proof avoids that fourfold expansion.

[Quartic transport](quartic-transport-bound.md) first proves normalized operator-norm tails on \(|\tau|\le\sqrt\omega/144\). A local determinant score bound, which retains its exponential dependence on the matrix norm and is compatible with (22), can then be integrated in the exact Gaussian Poisson identity. The result is

\[
\left|\langle V_B\rangle_\tau-\frac{9d}{\omega^2}\right|
\le\frac{2\cdot10^8}{\omega^3}d\tau^2.
\]

The full derivation and [independent review](quartic-transport-review.md) establish all normalizations and constants. Writing
\(C_{m,\omega}=30(1+e)+18m^2/\omega^2+2\cdot10^8/\omega^3\), the [total-energy consequence](normalized-quartic-control.md#strict-pure-state-improvement) is

\[
\langle H_{N,m}\rangle_\tau
\le d\,c_m(\omega)-\frac{2d\tau}{\omega}
+C_{m,\omega}d\tau^2
\le d\,c_m(\omega)-\frac{d\tau}{\omega}
\]

whenever \(0<\tau\le\min\{\sqrt\omega/5000,1/(\omega C_{m,\omega})\}\). Thus the full nine-matrix tilt has a proved finite-parameter energy improvement, uniformly in rank. This particular bound is numerically weak and does not improve the separate vanishing-vacuum theorem or establish a thermal limit.
