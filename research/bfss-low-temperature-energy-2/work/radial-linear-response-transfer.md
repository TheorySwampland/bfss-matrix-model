# Buffered radial linear-response transfer

The full and exterior Dirichlet linear responses of the buffered odd current agree after retaining their reference partition weights and dividing by the original physical partition function. Their difference is exponentially small in the squared boundary distance, with a mass-integrable error after division by the squared mass. This extends the real-parameter heat comparison by a complex-source argument; differentiation is justified rather than inferred from the size of a pressure or heat error.

The proof uses the global relative form bound for the radial curvature, a second source for the unbounded current, and an elementary analytic interpolation estimate. It applies for all sufficiently large ranks. It does not estimate the remaining full-reference linear response or establish the infrared thermal proposition.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. Inputs are [global angular-square pressure](global-angular-square-pressure.md), [buffered radial heat transfer](radial-heat-boundary-transfer.md), [radial reference current response](radial-reference-current-response.md), and the numerator expansion in [exterior radial current Dyson](exterior-radial-current-dyson.md). These notes are unchanged. The new deduction has not undergone independent review.

## Family and statement

Fix one original supercharge index and put

\[
\begin{aligned}
H_0&=H_{\rm ref}=T_{\rm rad}+S(y)^2+sN^2y^2,
&S(y)&=iUA(y),\\
V&=-\frac1{2N}S'(y),
&H_t&=H_0+tV,\\
O&=O_f=-\frac{2yf(y)}N S(y),
&b&=\frac1{N^2\sqrt s}.
\end{aligned}
\tag{1}
\]

Here \(0<s\le1\), \(R\ge1\), and \(0\le f\le1\) vanishes on \(y\le2R\). The cutoff is independent of \(t\). A superscript \(R\) denotes the exterior Dirichlet realization on \(y>R\). Every operator and form is on the original physical singlet space, or its exterior restriction. The actual full Hamiltonian is \(H_1=H_s\), and

\[
Z(\beta,s)=\operatorname{Tr}e^{-\beta H_s},\qquad
Z_0(\beta)=\operatorname{Tr}e^{-\beta H_0},\qquad
Z_0^R(\beta)=\operatorname{Tr}e^{-\beta H_0^R}.
\tag{2}
\]

An insertion written as a form trace below is defined by sandwiching its bounded form representative between heat operators. This definition accommodates \(O\) without assuming that an unsandwiched product is trace class.

Define the real-parameter boundary difference

\[
D(t)=\frac{
\operatorname{Tr}_{\rm form}(Oe^{-\beta H_t})
-\operatorname{Tr}_{\rm form}(Oe^{-\beta H_t^R})
}{Z(\beta,s)}.
\tag{3}
\]

The denominator is fixed as \(t\) varies. For a compact positive inverse-temperature interval \(I\), there are constants \(C_I,N_0\), independent of \(s,R,f\), such that for \(N\ge N_0\)

\[
\boxed{
|D'(0)|\le
C_I b\left(N^{2/3}+1+\frac1{N^2R^2}\right)
\exp\left[-\frac{N^2R^2}{12\beta}+C_I N^2\ell(s)\right],
\qquad \ell(s)=\log(e/s).
}
\tag{4}
\]

In particular, let \(\mathcal L_f\) and \(\mathcal L_f^R\) denote the derivatives at zero of the normalized expectations of \(O\) in the full and exterior families. The exact meaning of (4) is

\[
\boxed{
\left|
\frac{Z_0}{Z}\mathcal L_f
-\frac{Z_0^R}{Z}\mathcal L_f^R
\right|\le\operatorname{Err}_{\rm lin},
}
\tag{5}
\]

where \(\operatorname{Err}_{\rm lin}\) is the right side of (4). Both partition weights in (5) are retained.

## Complex source

The two form estimates needed for the extension are

\[
|v[\psi]|\le\frac{C_0}{N^2}h_0[\psi]+C_0\|\psi\|^2,
\qquad
|o[\psi]|\le b\,h_0[\psi].
\tag{6}
\]

The first is the global curvature estimate. The second follows from the commuting fiber operators \(y\) and \(|S|\):

\[
|O|\preceq\frac{S^2+sN^2y^2}{N^2\sqrt s}\preceq bH_0.
\]

They hold on the common form domain \(\mathcal V=D((H_0+1)^{1/2})\), and after exterior Dirichlet restriction. Choose \(N_0\) so that \(C_0/N^2\le1/4\). For

\[
|z|<1,\qquad |u|<u_0:=\frac1{4b},
\]

consider the closed sectorial form

\[
h(z,u)=h_0+zv+uo,
\qquad H(z,u)\text{ its associated operator}.
\tag{7}
\]

Indeed, (6) gives

\[
\operatorname{Re}h(z,u)\ge\frac12h_0-C_0\|\cdot\|^2,
\qquad
|\operatorname{Im}h(z,u)|\le\frac12h_0+C_0\|\cdot\|^2.
\tag{8}
\]

Thus the real-part form norm is equivalent to the fixed norm on \(\mathcal V\), with a common sector and lower vertex after adding a fixed scalar. The same assertions hold on the fixed exterior form domain. The forms are jointly holomorphic in \((z,u)\). The associated resolvents and positive-time semigroups are holomorphic; the common-domain form theorem and semigroup consequence are given in [Vogt and Voigt, Theorems 0.1 and 3.1](https://user.math.uni-bremen.de/hvogt/papers/vovo17.pdf). Applying those results in each variable, with local boundedness from (8), gives the joint statement.

No equality between the form domain and the domain of a non-self-adjoint square root is used.

## Trace bound and limit

Let \(K\) be any operator associated with one of the sectorial forms in (7), full or exterior, and let \(A\) denote the self-adjoint operator associated with its real-part form. Then

\[
\boxed{
\|e^{-\beta K}\|_1\le\operatorname{Tr}e^{-\beta A}.
}
\tag{9}
\]

Here is a form-domain justification. For finite matrices \(K=A+iB\), with \(A,B\) Hermitian, Lie--Trotter and Schatten Hölder give

\[
\left\|
\left(e^{-\beta A/m}e^{-i\beta B/m}\right)^m
\right\|_1
\le\left\|e^{-\beta A/m}\right\|_m^m
=\operatorname{Tr}e^{-\beta A}.
\tag{10}
\]

Taking the matrix product limit proves (9) in finite dimension.

In the form setting, fix \((z,u)\) and compress to the first eigenspaces of \(A\). They exhaust its form domain, which is also the form domain of \(K\). Coercivity after a common shift and the Galerkin variational estimate imply strong resolvent convergence: the error in the form norm is bounded by a constant times the best approximation error in that norm. The common sector bound then gives strong positive-time semigroup convergence, for example by the resolvent contour formula. The trace norm is lower semicontinuous under this convergence, as follows by testing against finite-rank contractions. The finite-dimensional right sides in (10) increase to \(\operatorname{Tr}e^{-\beta A}\), proving (9). This passage does not assume trace-norm convergence from a uniform trace-norm bound alone.

By (8), min--max, and Dirichlet compression,

\[
\boxed{
\|e^{-\beta H(z,u)}\|_1,
\quad\|e^{-\beta H^R(z,u)}\|_1
\le e^{\beta C_0}Z_0(\beta/2).
}
\tag{11}
\]

In particular, these trace norms are locally uniformly bounded on the complex polydisc. To obtain holomorphic traces, take fixed finite-rank projections \(P_j\to1\). The functions
\(\operatorname{Tr}(P_je^{-\beta H(z,u)})\) are holomorphic, bounded by (11), and converge pointwise to the full trace because the semigroup is trace class. The locally bounded analytic convergence theorem gives locally uniform convergence and holomorphy of the limit. The same argument with a bounded operator inserted proves trace-class holomorphy if needed. It applies separately to the exterior Hilbert space. Thus

\[
F(z,u)=\operatorname{Tr}e^{-\beta H(z,u)},
\qquad
F^R(z,u)=\operatorname{Tr}e^{-\beta H^R(z,u)}
\tag{12}
\]

are actual jointly holomorphic heat traces.

## Form insertion

For clarity, the derivative in the second source gives the actual current insertion, including its domain limit. Put \(K_0=H_0+1\) and write

\[
o[\psi,\varphi]
=\langle K_0^{1/2}\psi,B_oK_0^{1/2}\varphi\rangle,
\qquad \|B_o\|\le b.
\tag{13}
\]

Uniform sectorial semigroup estimates and (8) imply, on compact parameter subsets,

\[
\|K_0^{1/2}e^{-aH(z,u)}\|
+\|e^{-aH(z,u)}K_0^{1/2}\|
\le C(1+a^{-1/2})e^{Ca},\qquad a>0.
\tag{14}
\]

For the first term, apply coercivity to \(w=e^{-aH}\psi\), use \(\operatorname{Re}h[w]=\operatorname{Re}\langle w,Hw\rangle\), and use the analytic-semigroup bound on \(He^{-aH}\). Apply the same argument to the adjoint for the second term. These estimates use the original form domain directly.

The form-Duhamel derivative is

\[
\partial_u e^{-\beta H(z,u)}
=-\int_0^\beta
e^{-(\beta-a)H(z,u)}K_0^{1/2}B_oK_0^{1/2}
e^{-aH(z,u)}\,da.
\tag{15}
\]

One obtains (15) first in weak form by differentiating the product of two semigroups with nearby source values and integrating in \(a\). The coercive resolvent representation also gives continuity from the Hilbert space into the common form domain at each positive heat time; apply its adjoint for the opposite form factor. Estimates (14) dominate the endpoint factors by \(a^{-1/2}(\beta-a)^{-1/2}\), so the source difference quotient passes to the limit. The integral also converges in trace norm. For \(a\le\beta/2\), split the longer left heat factor into two parts, use (11) for one trace-class part, and (14) for the adjacent form factor. The resulting trace-norm bound is \(C_\beta b(1+a^{-1/2})\). For \(a\ge\beta/2\), use the right heat factor instead. This supplies an integrable bound at both endpoints.

The form trace is explicitly

\[
\mathcal J(z,u)
:=\operatorname{Tr}\!\left(
B_oK_0^{1/2}e^{-\beta H(z,u)}K_0^{1/2}
\right).
\tag{16}
\]

The sandwiched operator is trace class: split the heat into three positive times, apply (14) to the outer factors, and (11) to the middle factor. Cyclicity in (15), justified by these bounded and trace-class factorizations, gives

\[
\boxed{\partial_u F(z,u)=-\beta\mathcal J(z,u).}
\tag{17}
\]

For real parameters this is the usual energy-form Gibbs expectation. In particular, at \(u=0\) it is precisely the insertion in the real heat-boundary estimate. The same proof holds for the exterior restriction.

Cauchy's estimate on the circle \(|u|=1/(8b)\), strictly inside the source disc, now gives

\[
|\mathcal J(z,0)|+|\mathcal J^R(z,0)|
\le\frac{16b}{\beta}e^{\beta C_0}Z_0(\beta/2),
\qquad |z|<1.
\tag{18}
\]

## Analytic interpolation

Extend \(D\) in (3) holomorphically using the difference of the current functions in (18). The symmetry

\[
UH_0U=H_0,\qquad UVU=-V,\qquad UOU=-O
\]

preserves both full and exterior form domains. Hence \(F(-z,-u)=F(z,u)\), and likewise for \(F^R\). Consequently

\[
D(-z)=-D(z).
\tag{19}
\]

Trace convexity and the actual logarithmic energy bound give

\[
Z_0(\beta/2)\le Z(\beta/2,s),\qquad
\frac{Z(\beta/2,s)}{Z(\beta,s)}
\le e^{C_I N^2\ell(s)}.
\]

Thus (18), with the actual full denominator unchanged, yields

\[
\sup_{|z|<1}|D(z)|\le C_I b\,e^{C_I N^2\ell(s)}.
\tag{20}
\]

For real \(|t|\le1\), the frozen heat-boundary theorem gives

\[
|D(t)|\le C_I bP_N(R)
\exp\left[-\frac{N^2R^2}{8\beta}+C_I N^2\ell(s)\right],
\qquad
P_N(R)=N^{2/3}+1+\frac1{N^2R^2}.
\tag{21}
\]

Increase \(C_I\) once and set

\[
M=C_I bP_N(R)e^{C_I N^2\ell(s)},\qquad
\delta=M e^{-N^2R^2/(8\beta)}.
\tag{22}
\]

Equations (20)--(21) are then the simultaneous bounds \(|D(z)|\le M\) on the unit disc and \(|D(t)|\le\delta\) on its real segment, with \(0<\delta\le M\).

For an odd holomorphic function with these bounds, Cauchy's estimate controls its third derivative on \([-1/4,1/4]\) by \(CM\). Taylor's integral remainder therefore gives, for \(0<\varepsilon\le1/4\),

\[
|D'(0)|\le\frac{\delta}{\varepsilon}+CM\varepsilon^2.
\]

Taking \(\varepsilon\) proportional to \((\delta/M)^{1/3}\) when this is at most \(1/4\) proves

\[
\boxed{|D'(0)|\le C\delta^{2/3}M^{1/3}.}
\tag{23}
\]

In the complementary case, the first-derivative Cauchy bound \(|D'(0)|\le CM\) implies the same estimate after changing the numerical constant. Substituting (22) proves (4). The loss from \(1/(8\beta)\) to \(1/(12\beta)\) is the cost of the elementary analytic interpolation; no derivative bound is inferred from real smallness alone.

## Partition weight and exterior expansion

At \(t=0\), the odd-current numerator vanishes in each family. Therefore differentiation of the normalized expectations gives exactly

\[
D'(0)=\frac{Z_0}{Z}\mathcal L_f
-\frac{Z_0^R}{Z}\mathcal L_f^R,
\]

which proves (5). Equivalently, these are the full radial Duhamel coefficients with their original partition weights. They can be defined by the source derivative above or by the convergent form-Duhamel limit; an equal-time substitution is not made.

To compose this transfer with the exterior theorem, use its numerator expansion. Write

\[
n_R(t)=\frac{\operatorname{Tr}_{\rm form}(Oe^{-\beta H_t^R})}{Z_0^R},
\qquad
n_R'(0)=\mathcal L_f^R.
\]

The already-proved odd numerator remainder in that theorem yields

\[
|n_R(1)-\mathcal L_f^R|\le\mathcal R_R,
\tag{24}
\]

where, when \(sR^2\le C_*\), one may take

\[
\mathcal R_R\le
C_I\frac{\ell(s)}{\sqrt s}
\left(\frac{\sqrt{\ell(s)}}R+\frac1{\sqrt R}\right)^3
\exp\left[C_I\left(\frac{\ell(s)}{R^2}+\frac1R\right)\right].
\tag{25}
\]

The constant may depend on the fixed \(C_*\). Since \(Z_0^R/Z\le1\), combine (24), (5), and the physical-endpoint heat comparison to obtain

\[
\boxed{
\left|
\langle O\rangle_{H_s}
-\frac{Z_0}{Z}\mathcal L_f
\right|
\le\mathcal R_R+\operatorname{Err}_{\rm lin}
+\operatorname{Err}_{\rm heat}.
}
\tag{26}
\]

Here \(\operatorname{Err}_{\rm heat}\) is (21) at \(t=1\). Using the numerator expansion keeps exactly the weight \(Z_0^R/Z\) transferred by (5). A normalized exterior quotient expansion would instead initially attach \(Z_1^R/Z\) to its linear term, and that factor must not silently be replaced by \(Z_0^R/Z\).

The reference weight \(Z_0/Z\) in (26) remains. Both that weight and the exterior weights are at most one; no assertion that they tend to one is used.

## Mass-integrable boundary error

Choose

\[
R(s)^2=R_0^2s^{-\theta},\qquad 0<\theta<1.
\tag{27}
\]

Since \(\sup_{0<s\le1}s^\theta\ell(s)<\infty\), one can take \(R_0\) sufficiently large, depending only on \(I,\theta\), that the exponential in (4) is bounded by \(e^{-cN^2s^{-\theta}}\). As \(P_N(R)\le CN^{2/3}\) for \(N\ge2\) and \(R\ge1\),

\[
\boxed{
\frac{\operatorname{Err}_{\rm lin}}s
\le C_{I,\theta}N^{-4/3}s^{-3/2}
e^{-c_{I,\theta}N^2s^{-\theta}}.
}
\tag{28}
\]

This is integrable on \((0,1]\). Splitting off half the exponential gives

\[
\boxed{
\int_0^1\sup_{\beta\in I}
\frac{\operatorname{Err}_{\rm lin}+\operatorname{Err}_{\rm heat}}s\,ds
\le C_{I,\theta}N^{-4/3}e^{-c_{I,\theta}N^2/2}
\longrightarrow0.
}
\tag{29}
\]

For the composition with the cubic exterior remainder, choose \(2/3<\theta<1\). Then \(sR(s)^2\le R_0^2\), and the existing cubic estimate divided by \(s\) is also mass-integrable. Equation (29) concerns the boundary errors; (25) retains its separate cubic estimate. The size and signed thermal behavior of the full-reference coefficient in (26) remain to be established by the subsequent argument.
