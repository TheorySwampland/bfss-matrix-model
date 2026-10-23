# Exterior radial current Dyson estimate

The exact physical radial Gibbs problem outside a Dirichlet radius admits a cubic current expansion with a rank-uniform remainder, uniformly after multiplication by any real radial cutoff between zero and one. The current is an unbounded product of radius and angular supercharge. Its control comes from a product graph identity and a symmetric form bound, followed by fractional-power factorization inside the ordered Dyson trace. The radial kinetic term, gauge constraint, and complete angular interaction remain present.

For the exterior cutoff \(R=s^{-\delta/2}\), with \(2/3<\delta<1\), the cubic remainder divided by \(s\) is integrable at zero squared mass. This controls the nonlinear perturbation error. It does not evaluate the remaining linear response or transfer the exterior Dirichlet state to the unrestricted Gibbs state.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. The inputs are [angular square counting transfer](angular-square-counting-transfer.md), the individual-square graph estimate in [angular reflection entropy](angular-reflection-entropy.md), the [uniform angular ground trial](uniform-angular-ground-trial.md), and the established [full thermal heat bound](../../bfss-low-temperature-energy/work/thermal-scaling.md#logarithmic-bound). The ordered-trace method extends [angular current Dyson remainder](angular-current-dyson-remainder.md), with a different factorization needed for the full radial current. The new deduction below has not undergone independent review.

## Physical exterior family

Fix \(N\ge2\), \(s>0\), one spinor index \(\alpha\), and \(R\ge1\). Work on

\[
\mathscr H_R=L^2((R,\infty),dy)\otimes
\left[L^2(S^{9(N^2-1)-1})\otimes\mathcal F_N\right]^{SU(N)}
\tag{1}
\]

with the Dirichlet radial form at \(R\). Suppress \(\alpha\), and write

\[
\eta=\frac1{2N},\qquad
S(y)=iUA(y),\qquad
M(y)=A(y)^2=S(y)^2,\qquad
V(y)=-\eta S'(y).
\tag{2}
\]

Here \(V\) denotes the angular reflection perturbation, not the quartic potential. Define

\[
H=T_{\mathrm{rad}}+M(y)+sN^2y^2,
\qquad
T_{\mathrm{rad}}=-\eta^2\partial_y^2,
\qquad
H_t=H+tV.
\tag{3}
\]

At \(t=1\), \(H_t\) is the original physical Hamiltonian with the exterior Dirichlet condition. The unitary \(U\) is independent of \(y\), preserves the boundary condition, and satisfies

\[
UHU=H,\qquad UVU=-V,\qquad UH_tU=H_{-t}.
\tag{4}
\]

Let \(f(y)\) be a real measurable multiplier with \(0\le f\le1\), independent of the perturbation parameter \(t\). Define the normalized current after subtracting its scalar contact by

\[
O=O_f=f(y)\frac{J-\tfrac12}{N^2}
=-\frac{2yf(y)}{N}S(y),
\qquad UOU=-O.
\tag{5}
\]

The choice \(f\equiv1\) gives the uncut current. Every estimate below is uniform in \(f\), and no derivative of \(f\) enters. All Gibbs traces are full radial traces on \(\mathscr H_R\). The same algebra and finite-parameter estimates hold on a finite Dirichlet interval contained in \([R,\infty)\), with its own thermal-energy parameter \(K\). The uniform exterior energy estimate proved below is not asserted for arbitrarily thin intervals.

## Product graph and symmetric form

The radius commutes with \(S(y)\) and \(M(y)\). On smooth Dirichlet vectors with compact radial support, integration by parts gives the exact identity

\[
\operatorname{Re}\langle H\psi,y^2\psi\rangle
=\eta^2\|y\partial_y\psi\|^2-\eta^2\|\psi\|^2
+\|yS\psi\|^2+sN^2\|y^2\psi\|^2.
\tag{6}
\]

The boundary value of \(\psi\) is zero, so the integration has no boundary contribution. Apply Cauchy–Schwarz to the left side and maximize the resulting scalar quadratic in \(\|y^2\psi\|\). This proves

\[
\boxed{
\|yS\psi\|^2
\le\frac{\|H\psi\|^2}{4sN^2}+\eta^2\|\psi\|^2,
\qquad
\|O\psi\|^2
\le\frac{\|H\psi\|^2}{sN^4}+\frac{\|\psi\|^2}{N^4}.
}
\tag{7}
\]

The estimate for \(O_f\) follows from the estimate for \(yS\) and \(\|f\|\le1\). It extends along the Dirichlet operator core in the graph norm of \(H\). In particular, it controls the product \(yS\) directly; no product of separate thermal moments appears.

For the Dyson trace, an additional symmetric form estimate is more efficient. Since \(y\) and \(|S|\) commute,

\[
\boxed{
|O|=\frac{2yf|S|}{N}
\preceq
\frac{M+sN^2y^2}{N^2\sqrt s}
\preceq\frac{H}{N^2\sqrt s}.
}
\tag{8}
\]

The first inequality follows from \(0\le f\le1\) and the nonnegative square
\((|S|-N\sqrt s\,y)^2\ge0\). It requires no commutation of \(f\) with the radial kinetic operator.

The actual pointwise graph estimate for the reflection perturbation, integrated over \(y\ge R\), gives

\[
\boxed{
\|V\psi\|
\le\gamma_R\|H^{1/2}\psi\|+\delta_R\|\psi\|,
\qquad
\gamma_R=\frac2{NR},
}
\tag{9}
\]

where one may take

\[
\delta_R=
3\sqrt2\left(\frac{N^2-1}{N^2}\right)^{1/4}R^{-1/2}
+\frac3{2N^2R^2}.
\tag{10}
\]

Thus \(V\) has relative \(H\)-bound zero. The family \(H_t\) is self-adjoint and semibounded for real \(t\), with the common operator domain of \(H\), and it has finite heat traces at positive mass. The Dirichlet restriction and every operator in (2)–(10) preserve the physical gauge space.

## Exterior energy parameter

The angular trial and the individual-square comparison provide, for each \(y_0\ge1\), a normalized physical angular vector \(\phi_0\) with

\[
\|A(y_0)\phi_0\|\le CN.
\tag{11}
\]

The second polar square also gives
\(\|L(y_0)\phi_0\|\le CN\sqrt{y_0}\), where \(L\) is the quadratic multiplication part of \(A\). Take \(y_0=R+2\). Exact homogeneity gives

\[
A(y)=\frac{y_0}{y}A(y_0)
+\left[\left(\frac y{y_0}\right)^2-\frac{y_0}{y}\right]L(y_0).
\tag{12}
\]

For \(|y-y_0|\le1\), the bracket is bounded by \(C/y_0\). Consequently,
\(\|A(y)\phi_0\|\le CN\) throughout this unit-width neighborhood.

Multiply this fixed angular vector by a normalized smooth radial bump supported in \((R+1,R+3)\), with bounded radial derivative. Its radial kinetic cost is \(O(N^{-2})\), its angular-square expectation is at most \(CN^2\), and its mass cost is at most \(CN^2s(R+3)^2\). Therefore

\[
\inf\sigma H\le C N^2
\qquad\text{if }R\ge1\text{ and }sR^2\le C_0,
\tag{13}
\]

with the constant allowed to depend on the fixed \(C_0\). The fixed angular vector is used only to obtain this variational lower bound on the heat trace; the Gibbs state itself is not replaced by a fixed-radius ensemble.

By (4), \(H=(H_1+UH_1U)/2\). Convexity of the logarithmic heat trace, followed by Dirichlet min–max, gives

\[
Z_H(\beta)\le Z_{H_1}(\beta)
\le Z_{\mathrm{full}}(\beta,s).
\tag{14}
\]

The established full heat upper bound and the trial lower bound from (13) imply

\[
-C_I N^2\le\log Z_H(\beta)
\le C_I N^2\ell(s),
\qquad \ell(s)=\log(e/s),
\qquad 0<s\le1.
\tag{15}
\]

Expanding the compact positive inverse-temperature interval as needed, the usual heat secant yields

\[
\boxed{
K:=\langle H\rangle_{\beta/2,H}
\le C_I N^2\ell(s),
\qquad R\ge1,\quad sR^2\le C_0.
}
\tag{16}
\]

For example, integrate the decreasing thermal energy from \(\beta/4\) to \(\beta/2\) and use (15). The finite-parameter theorem below only requires a finite number \(K\) dominating this mean; (16) supplies its rank-uniform exterior value.

## Fractional factorization

Fix \(\beta>0\), choose \(K\ge\langle H\rangle_{\beta/2,H}\), and set

\[
h=K+\beta^{-1},\qquad
\mathcal A=H+h,\qquad
D=K+h+4\beta^{-1}\le5h,
\qquad
c_s=\frac1{N^2\sqrt s}.
\tag{17}
\]

Equation (8) implies

\[
C=\mathcal A^{-1/2}O\mathcal A^{-1/2},
\qquad \|C\|\le c_s.
\tag{18}
\]

From (9) and Cauchy–Schwarz,

\[
\|V\mathcal A^{-1/2}\|
\le v,\qquad
v=\sqrt{\gamma_R^2+\frac{\delta_R^2}{h}}.
\tag{19}
\]

Self-adjointness gives the same norm for its adjoint. Interpolating the two endpoints of
\(\mathcal A^{-z/2}V\mathcal A^{-(1-z)/2}\) on \(0\le\operatorname{Re}z\le1\) gives

\[
B=\mathcal A^{-1/4}V\mathcal A^{-1/4},
\qquad \|B\|\le v.
\tag{20}
\]

One may first perform this three-lines argument in a finite spectral subspace of \(H\) and then pass to the bounded limit. Thus, as forms,

\[
O=\mathcal A^{1/2}C\mathcal A^{1/2},
\qquad
V=\mathcal A^{1/4}B\mathcal A^{1/4}.
\tag{21}
\]

This balanced factorization is essential. A direct one-sided graph estimate for the current would produce a nonintegrable \(u^{-1}\) endpoint in a naive application of Schatten Hölder.

## Thermal Schatten control

Let \(Z_0=Z_H(\beta)\), and let \(\mathbb E_\beta\) denote the spectral Gibbs expectation of \(H\). Exactly as for the angular square,

\[
\mathbb P_\beta(H\ge K+r)\le e^{-\beta r/2},
\qquad r\ge0.
\tag{22}
\]

For \(q\ge1\), this gives
\((\mathbb E_\beta\mathcal A^q)^{1/q}
\le K+h+4q/\beta\).
For \(0<q<1\), Jensen gives the bound \(K+h\).
Consequently, for \(0<u\le\beta\), \(p=\beta/u\), and \(a\in\{1/2,3/4\}\),

\[
\boxed{
\frac{\|\mathcal A^a e^{-uH}\|_p}{Z_0^{1/p}}
\le\left(\frac{\beta D}{u}\right)^a.
}
\tag{23}
\]

This uses the full radial energy distribution and its moments. No angular or radial factorization of that distribution is assumed.

Define the normalized numerator and partition series by

\[
n(t)=\frac{\operatorname{Tr}(Oe^{-\beta H_t})}{Z_0}
=\sum_{m\ge0}a_mt^m,
\qquad
z(t)=\frac{Z_{H_t}(\beta)}{Z_0}
=\sum_{m\ge0}b_mt^m,
\qquad
x=\beta v\sqrt D.
\tag{24}
\]

For \(m\ge1\), the numerator coefficient is an integral over the simplex
\(u_i\ge0\), \(\sum_{i=0}^m u_i=\beta\), of

\[
\frac{(-1)^m}{Z_0}
\operatorname{Tr}
\left(Oe^{-u_0H}Ve^{-u_1H}\cdots Ve^{-u_mH}\right).
\]

Insert (21) and cycle the initial half power of \(\mathcal A\) to the end. The two heat gaps adjacent to the current then carry powers \(3/4\), and the remaining \(m-1\) gaps carry powers \(1/2\). Schatten Hölder with exponents \(p_i=\beta/u_i\) and (23) bounds the complete ordered product. The Dirichlet simplex integral is finite and gives

\[
\boxed{
|a_m|
\le c_sD\,x^m
\frac{\Gamma(1/4)^2\pi^{(m-1)/2}}{\Gamma(m/2)},
\qquad m\ge1.
}
\tag{25}
\]

For the partition coefficient, the one-sided estimate
\(\|Ve^{-uH}\|_{\beta/u}/Z_0^{u/\beta}
\le v\sqrt{\beta D/u}\)
is sufficient. It yields

\[
\boxed{
|b_m|
\le x^m\frac{\pi^{m/2}}{\Gamma(1+m/2)}.
}
\tag{26}
\]

Every zero-time face is covered by an integrable power strictly smaller than one in (25). The gamma denominators give convergent series for all bounded real \(t\).

For completeness, spectral Galerkin projections of \(H\) commute with \(U\) and \(\mathcal A\), and preserve all sandwich bounds above. In finite dimension the Dyson formulas are ordinary matrix identities. Their Schatten bounds provide integrable domination and uniform convergence of the coefficient series. Galerkin min–max and the relative graph bound (9) identify the limiting heat traces with those of \(H_t\).

The current insertion also passes to this limit. From relative graph bound zero,
\(\|H\psi\|\le C_t(\|H_t\psi\|+\|\psi\|)\); hence the Galerkin heat expectations of \((H+h)^2\) are uniformly finite at fixed \(N,s,R,\beta,t\). In the representation (18), cutting both sides of \(C\) at \(H\le L\) changes its heat expectation by at most a constant times
\[
\bigl[\operatorname{Tr}(\mathcal A e^{-\beta H_t})\bigr]^{1/2}
\bigl[L^{-1}\operatorname{Tr}(\mathcal A^2 e^{-\beta H_t})\bigr]^{1/2}.
\]
This tends to zero uniformly in the Galerkin cutoff. Thus (24) contains the actual unbounded-current trace.

## Cubic quotient estimate

The unitary symmetry makes \(n(t)\) odd and \(z(t)\) even. Convexity of \(\log Z_{H_t}\) gives \(z(t)\ge1\) for real \(t\). Put
\[
G=\frac{\Gamma(1/4)^2}{\sqrt\pi}.
\]
Equation (25) gives \(|a_1|\le Gc_sD x\). For odd \(m=2k+1\ge3\), use
\(\Gamma(k+1/2)\ge\Gamma(3/2)(k-1)!\) to sum the numerator remainder:

\[
\begin{aligned}
|n(t)-ta_1|
&\le2\pi Gc_sD\,|xt|^3e^{\pi x^2t^2},\\
|z(t)-1|
&\le e^{\pi x^2t^2}-1.
\end{aligned}
\tag{27}
\]

Divide by \(z(t)\ge1\), and retain the normalization correction. For
\(F(t)=\operatorname{Tr}(\rho_tO)=n(t)/z(t)\), the result is

\[
\boxed{
|F(t)-tF'(0)|
\le
3\sqrt\pi\,\Gamma(1/4)^2\,
c_sD\,|xt|^3e^{\pi x^2t^2}.
}
\tag{28}
\]

The leading term is the genuine full radial Duhamel pairing

\[
\begin{aligned}
F'(0)={}&
-\frac1{Z_0}\int_0^\beta
\operatorname{Tr}\left(
Oe^{-(\beta-u)H}Ve^{-uH}
\right)\,du\\
={}&-\frac{\beta}{N^2}\,
\mathscr D_{\beta,H}(S',yfS).
\end{aligned}
\tag{29}
\]

Here \(\mathscr D_{\beta,H}\) is the ordinary Duhamel two-point pairing, normalized by \(1/(\beta Z_0)\); its symmetry permits the displayed order of the two Hermitian insertions. Both one-point functions vanish at \(t=0\). The current generally does not commute with \(H\), so (29) has not been replaced by an equal-time product or by an angular heat derivative.

## Rank-uniform exterior consequence

Under \(R\ge1\), \(0<s\le1\), and \(sR^2\le C_0\), the energy estimate (16) and definitions (17)–(19) give

\[
c_sD\le C_I\frac{\ell(s)}{\sqrt s},
\qquad
v\sqrt D
\le C_I\left(\frac{\sqrt{\ell(s)}}R+\frac1{\sqrt R}\right).
\tag{30}
\]

In particular, for \(|t|\le1\), (28) supplies the actual exterior estimate

\[
\boxed{
|F(t)-tF'(0)|
\le
C_I|t|^3\frac{\ell(s)}{\sqrt s}
\left(\frac{\sqrt{\ell(s)}}R+\frac1{\sqrt R}\right)^3
\exp\left[
C_I\left(\frac{\ell(s)}{R^2}+\frac1R\right)
\right].
}
\tag{31}
\]

Now take \(R(s)=s^{-\delta/2}\), with \(2/3<\delta<1\). The condition \(sR(s)^2\le1\) holds. Also \(\ell(s)/R(s)\to0\), so the exponential factor in (31) is bounded and the term \(R^{-1/2}\) dominates for sufficiently small \(s\). Therefore

\[
\boxed{
\frac{|F(1)-F'(0)|}{s}
\le
C_{I,\delta}\,
s^{-3/2+3\delta/4}\log(e/s).
}
\tag{32}
\]

The exponent is greater than \(-1\), so the right side is integrable at zero, uniformly in rank and in \(0\le f\le1\). In particular, one may use a smooth \(f\) supported in \(y\ge2R\) without changing the Dyson constants. Then the later radial multiplier \(yf\) vanishes near the Dirichlet boundary; no boundary-pressure term is generated there by that multiplier. The signed temperature dependence of the full radial linear response (29), the boundary contribution in the uncut case, and the transfer from the exterior Dirichlet ensemble remain separate steps.
