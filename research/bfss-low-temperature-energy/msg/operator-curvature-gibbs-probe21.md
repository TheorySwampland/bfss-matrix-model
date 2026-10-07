# Scalar curvature and an operator curvature counterexample

This note proves a source-dependent Gaussian bound for an oscillator with scalar quadratic curvature and an arbitrary finite internal Hamiltonian and linear source. It then disproves its direct extension based only on a lower bound for every real directional second derivative of an operator-valued potential. The counterexample uses three position coordinates and a three-dimensional internal space, with zero linear source and the full unprojected Gibbs trace. It does not disprove a BFSS tail estimate or settle the more structured case of commuting quadratic coefficient operators.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read in this exploration. The source-aware comparison below responds to the precise gap in [cubic excess and conditional Gaussian obstruction](single-trace-excess-response18.md), whose bosonic conditional calculation, retained fermion obstruction, and source norm are reused. The scalar theorem and counterexample are a shared construction of the research lead and this probe; the lead provides the focused review.

## Scalar curvature theorem

Let \(M,m,\beta>0\), let \(\mathcal E\) be a finite-dimensional complex Hilbert space, and let \(B,J_1,\ldots,J_d\) be arbitrary Hermitian operators on \(\mathcal E\). They need not commute. On \(L^2(\mathbb R^d)\otimes\mathcal E\), set

\[
H=h_{\mathrm{osc}}\otimes\mathbf1+B+\sum_{a=1}^d x_aJ_a,
\qquad
h_{\mathrm{osc}}=-\frac{\Delta}{2M}+\frac{Mm^2}{2}|x|^2,
\qquad
Z=\operatorname{Tr}e^{-\beta H}.
\tag{1}
\]

The operator is defined by its closed semibounded form. Linear growth of the source is absorbed by any fixed positive fraction of the oscillator potential, so \(Z\) is finite. For \(v\in\mathbb R^d\), put

\[
c_\beta=\frac1{2Mm}\coth\frac{\beta m}{2},
\qquad
J(v)=\sum_a v_aJ_a,
\qquad
a_v=\frac{\|J(v)\|}{Mm^2}.
\tag{2}
\]

Then the actual normalized equal-time Gibbs moment-generating function obeys

\[
\boxed{\quad
\frac{\operatorname{Tr}(e^{-\beta H}e^{s v\cdot x})}{Z}
\le
\exp\!\left(\frac{s^2c_\beta|v|^2}{2}+|s|a_v\right),
\qquad s\in\mathbb R.
\quad}
\tag{3}
\]

The trace means the finite positive trace with the position multiplication split symmetrically around \(e^{-\beta H}\). Consequently, for \(v\ne0\) and \(t>0\), the position measurement in this Gibbs state satisfies

\[
\mathbb P_H\!\left(|v\cdot x|\ge a_v+t\right)
\le 2\exp\!\left(-\frac{t^2}{2c_\beta|v|^2}\right).
\tag{4}
\]

Thus the finite internal dimension and the norm of \(B\) do not enter the bound. The source allowance depends on the particular direction through \(\|J(v)\|\).

### Proof

The normalized oscillator loop measure \(\mu_0\) is the centered periodic Gaussian measure whose coordinate covariance is

\[
C_\beta(\tau,0)
=\frac{\cosh(m(\beta/2-d_\beta(\tau,0)))}
{2Mm\sinh(\beta m/2)},
\qquad
C_\beta(0,0)=c_\beta,
\qquad
\int_0^\beta C_\beta(\tau,0)\,d\tau=\frac1{Mm^2}.
\tag{5}
\]

Here \(d_\beta\) is distance on the circle of length \(\beta\). In particular \(C_\beta(\tau,0)>0\). The oscillator Feynman–Kac formula retains the entire internal evolution:

\[
\operatorname{Tr}(e^{-\beta H}e^{s v\cdot x})
=Z_{\mathrm{osc}}\int e^{s v\cdot X(0)}
\operatorname{tr}_{\mathcal E}
\mathcal T\exp\!\left[-\int_0^\beta
\left(B+\sum_aX_a(\tau)J_a\right)d\tau\right]d\mu_0(X).
\tag{6}
\]

This follows by time slicing with the scalar oscillator kernel and matrix multiplication in their original time order. The matrix functional has norm bounded by
\(\exp(\beta\|B\|+\sum_a\|J_a\|\int_0^\beta|X_a(\tau)|\,d\tau)\), so the Gaussian integrals and the shifts used next are integrable. No pointwise positivity of the internal trace in (6) is required.

The Gaussian Cameron–Martin identity shifts
\(X(\tau)\) to \(X(\tau)+sC_\beta(\tau,0)v\). Its scalar factor is
\(\exp(s^2c_\beta|v|^2/2)\). Applying the same time-sliced formula after the shift gives the exact identity

\[
\operatorname{Tr}(e^{-\beta H}e^{s v\cdot x})
=e^{s^2c_\beta|v|^2/2}
\operatorname{Tr}\,
\mathcal T\exp\!\left[-\int_0^\beta
\bigl(H+f_s(\tau)J(v)\bigr)d\tau\right],
\qquad
f_s(\tau)=sC_\beta(\tau,0).
\tag{7}
\]

The source on the right is bounded and depends only on time and the internal space. Expand this evolution in its convergent Dyson series around \(H\). A term with \(n\) insertions has heat intervals \(t_0,\ldots,t_n\ge0\) with total \(\beta\). Generalized Schatten Hölder gives

\[
\left|\operatorname{Tr}
\left(e^{-t_0H}J(v)e^{-t_1H}\cdots J(v)e^{-t_nH}\right)\right|
\le
\prod_{i=0}^n\|e^{-t_iH}\|_{\beta/t_i}\,\|J(v)\|^n
=Z\,\|J(v)\|^n.
\tag{8}
\]

An interval of length zero contributes the operator norm of the identity. Integrating the absolute scalar factors over the ordered simplex and summing yields

\[
\left|\operatorname{Tr}\,
\mathcal T e^{-\int_0^\beta(H+f_sJ(v))\,d\tau}\right|
\le
Z\exp\!\left(\|J(v)\|\int_0^\beta|f_s(\tau)|\,d\tau\right)
=Z e^{|s|a_v}.
\tag{9}
\]

Equations (7)–(9) prove (3). Chernoff's bound for the positive equal-time position distribution proves (4). In particular, the argument keeps the original partition function as denominator; it does not replace the internal path functional by a positive probability density.

## Operator curvature counterexample

Let \(d=3\), \(\mathcal E=\mathbb C^3\), \(r=|x|\), and

\[
H_\kappa=-\frac{\Delta}{2M}+\frac{Mm^2r^2}{2}
+\kappa P(x),
\qquad
P(x)=r^2\mathbf1-xx^{\mathsf T},
\qquad
\kappa\ge0.
\tag{10}
\]

The matrix \(P(x)\) is positive semidefinite, and there is no \(B\) or linear source. For every real direction \(v\),

\[
\partial_v^2\left(\frac{Mm^2r^2}{2}\mathbf1+\kappa P(x)\right)
=Mm^2|v|^2\mathbf1+
2\kappa\bigl(|v|^2\mathbf1-vv^{\mathsf T}\bigr)
\ge Mm^2|v|^2\mathbf1.
\tag{11}
\]

This is exactly a uniform lower bound in operator order for directional curvature. Nevertheless, whenever \(\beta m>\log4\), all sufficiently large finite \(\kappa\) obey

\[
\boxed{\qquad
\langle r^2\rangle_{\beta,\kappa}
>\frac{3}{2Mm}\coth\frac{\beta m}{2}
=3c_\beta.
\qquad}
\tag{12}
\]

Parity makes the position mean zero. Joint spatial and internal rotations make its covariance a scalar matrix. Thus (12) gives
\(\langle(v\cdot x)^2\rangle_{\beta,\kappa}>c_\beta\) for every unit vector \(v\), contradicting the second-order consequence of (3) with zero source. This is a counterexample in a full Gibbs state at finite coupling.

### Constrained form and spectrum

For \(x\ne0\), write \(n=x/r\). The kernel of \(P(x)\) is the line spanned by \(n\). The increasing closed forms of \(H_\kappa\) converge to the oscillator form restricted to the closed subspace

\[
\mathcal K=\{\psi(x)=f(x)n(x):f\in L^2(\mathbb R^3)\}.
\tag{13}
\]

The limiting form domain is \(D(q_{\mathrm{osc}})\cap\mathcal K\), dense in \(\mathcal K\) but not in the full vector-valued Hilbert space. The map \(f\mapsto fn\) is unitary onto \(\mathcal K\). Since
\(n^\dagger\partial_a n=0\) and
\(\sum_a|\partial_a n|^2=2/r^2\), it identifies the limiting form with

\[
q_\infty[f]
=\int_{\mathbb R^3}\left[
\frac{|\nabla f|^2}{2M}
+\frac{|f|^2}{Mr^2}
+\frac{Mm^2r^2}{2}|f|^2
\right]dx.
\tag{14}
\]

The extra inverse-square term is the kinetic cost of following the rotating internal kernel. It is present although the extra multiplication potential vanishes on that kernel.

Separation into scalar spherical harmonics of degree \(\ell\) gives the effective angular parameter
\(\nu_\ell(\nu_\ell+1)=\ell(\ell+1)+2\). The radial oscillator spectrum of the Friedrichs form (14) is

\[
E_{n,\ell}
=m(2n+\nu_\ell+3/2),
\qquad
\nu_\ell=\frac{-1+\sqrt{(2\ell+1)^2+8}}2,
\qquad n,\ell=0,1,\ldots,
\tag{15}
\]

with angular multiplicity \(2\ell+1\). For example, substitution of
\(r^{\nu_\ell}e^{-Mm r^2/2}L_n^{\nu_\ell+1/2}(Mm r^2)\)
in the radial equation gives (15). The ground energy is \(5m/2\). Its normalized scalar eigenfunction is proportional to \(r e^{-Mm r^2/2}\), and the corresponding vector eigenfunction

\[
\psi_0(x)=C\,x e^{-Mm r^2/2}
\quad\hbox{satisfies}\quad
H_\kappa\psi_0=\frac{5m}{2}\psi_0
\quad\hbox{for every }\kappa\ge0.
\tag{16}
\]

Indeed \(P(x)x=0\), and each component is a first-excited oscillator eigenfunction. In particular \(Z_\kappa\ge e^{-5\beta m/2}\) uniformly in \(\kappa\).

The virial identity for (14), whose kinetic and inverse-square terms both have dilation degree \(-2\), gives
\(\langle r^2\rangle_E=E/(Mm^2)\) in each radial eigenstate. Equivalently, differentiate the linear dependence on \(m\) in (15). Hence

\[
\langle r^2\rangle_{\beta,\infty}
=\frac{\langle H_\infty\rangle_{\beta,\infty}}{Mm^2}
\ge\frac{5}{2Mm}.
\tag{17}
\]

### Heat and radius convergence

Monotone form convergence, including its version for a limit domain that is not dense in the ambient space, gives

\[
e^{-\beta H_\kappa}
\longrightarrow e^{-\beta H_\infty}P_{\mathcal K}
\quad\hbox{strongly}.
\tag{18}
\]

Here \(H_\infty\) acts on \(\mathcal K\), and the right side is extended by zero on its orthogonal complement. The relevant general statement is [Simon, Theorems 4.1–4.2](https://www.tu-chemnitz.de/mathematik/analysis/kalmes/DAAD_Tunesien_2014_Simon.pdf); it does not replace the limit by a densely defined operator on the full space.

For completeness, the trace upgrade uses the confining oscillator. The min–max eigenvalues \(E_j(\kappa)\), listed with multiplicity, increase to \(E_j(\infty)\). To see equality at the limit, the upper bound follows by trial spaces in \(\mathcal K\); a uniformly energy-bounded sequence of the first \(j\) eigenvectors is precompact by oscillator confinement, and its penalty expectation tends to zero, so its limit lies in \(\mathcal K\). Lower semicontinuity and min–max give the reverse bound. Also
\(E_j(\kappa)\ge E_j(\mathrm{osc}\otimes\mathbf1_3)\).
The latter eigenvalues give a summable dominating sequence for
\(e^{-\beta E_j(\kappa)}\). Therefore the traces converge. Positivity, strong convergence, and trace convergence imply convergence in trace norm; the normalized Gibbs density operators converge in trace norm as well.

The unbounded observable \(r^2\) needs an additional bound. For a normalized eigenvector \(\psi\) of \(H_\kappa\) with eigenvalue \(E\), the scalar multiplier identity with multiplier \(r\) gives

\[
q_\kappa[r\psi]
=E\langle r^2\rangle_\psi+\frac1{2M},
\qquad
\langle r^2\rangle_\psi\le\frac{2E}{Mm^2},
\qquad
\langle r^4\rangle_\psi
\le\frac{4E^2}{M^2m^4}+\frac1{M^2m^2}.
\tag{19}
\]

Bounded Lipschitz truncations of \(r\), followed by monotone convergence, justify the identity and inequality without assuming the fourth moment first. In detail, the multiplier identity and \(|\nabla(r\wedge R)|\le1\) bound the mass contribution to \(q_\kappa[(r\wedge R)\psi]\) uniformly, proving the fourth moment bound; the untruncated identity then follows.

For fixed \(\beta>0\),
\(E^2e^{-\beta E}\le C_\beta'e^{-\beta E/2}\).
Min–max comparison gives
\(\operatorname{Tr}e^{-\beta H_\kappa/2}\le
3\operatorname{Tr}e^{-\beta h_{\mathrm{osc}}/2}\), while (16) bounds the partition function below. Averaging (19) therefore bounds \(\langle r^4\rangle_{\beta,\kappa}\) uniformly in \(\kappa\). Trace-norm convergence handles \(r^2\wedge L\), and the fourth-moment bound makes its truncation error at most \(L^{-1}\langle r^4\rangle\). Consequently

\[
\lim_{\kappa\to\infty}\langle r^2\rangle_{\beta,\kappa}
=\langle r^2\rangle_{\beta,\infty}.
\tag{20}
\]

Finally, \(\beta m>\log4\) is exactly the condition
\(3\coth(\beta m/2)<5\). Equations (17) and (20) give the strict inequality (12) for every sufficiently large finite \(\kappa\). No zero-temperature or infinite-coupling ensemble is substituted for the finite-coupling conclusion.

## Curvature scope

The spin-one matrices \(S_a\) may be chosen so that
\(P(x)=(x\cdot S)^2\). The block coefficient matrix
\((S_aS_b)_{a,b}\) is positive: its quadratic form is
\(\|\sum_bS_bu_b\|^2\). This is compatible with (11). It does not say that the symmetrized Hessian block
\((S_aS_b+S_bS_a)_{a,b}\) is positive. For the explicit \(P\) in (10), taking \(u_a=e_a\in\mathbb C^3\) gives

\[
\sum_{a,b}u_a^\dagger(\partial_a\partial_bP)u_b=-6.
\tag{21}
\]

Thus the statement refuted here assumes directional operator-order curvature, not positivity of the full Hessian block sometimes called Nakano positivity. Adding the mass term makes that full-block test equal \(3Mm^2-6\kappa\), which is negative for large \(\kappa\).

The same construction with integer spin \(S\) and \(P_S(x)=(x\cdot S)^2\) shows why no bound on the radius depending only on \(M,m,\beta\) can follow from directional curvature uniformly over the internal dimension. Its kernel has a global unit vector \(\tau_S(n)\), the degree-\(S\) spherical-harmonic vector, with zero Berry connection and \(|\nabla_{\mathbb S^2}\tau_S|^2=S(S+1)\). The limiting scalar form has the term \(S(S+1)/(2Mr^2)\); its ground energy is \(m(S+3/2)\), and its Gibbs radius is at least \((S+3/2)/(Mm)\). The vector \(r^S\tau_S(n)e^{-Mm r^2/2}\) is an exact eigenvector with that energy for every \(\kappa\). For each fixed \(S\), the preceding compactness and fourth-moment proof applies with internal dimension \(2S+1\), so finite \(\kappa\) can make the radius arbitrarily close to that limiting value. This assertion permits \(\kappa\) to depend on \(S\); it asserts no uniform rate of convergence.

The quadratic coefficient operators of this counterexample do not mutually commute. In BFSS, after one matrix is selected, the bosonic quadratic coefficients acting on the other bosonic coordinates are commuting multiplication operators in their common position representation. They still interact with the other-coordinate kinetic operator and the retained fermions. The counterexample does not resolve that additional commuting-coefficient structure.

Nor does the scalar theorem transfer automatically to a gauge-singlet thermal trace. Inserting a Haar projector into the Dyson/Schatten step generally leaves an ambient partition function on the right, and a fixed directional color source need not preserve the singlet space. The theorem makes no assertion for an arbitrary projected sector. The static norm from [the earlier source calculation, equation (7)](single-trace-excess-response18.md#retained-fermion-obstruction) is compatible with an order-one source displacement for a rank-one BFSS direction, but this does not remove either the operator-curvature issue or the singlet normalization issue.

The proved result is (3) in its stated scalar-curvature, finite-internal-space, unprojected setting. The disproved inference is its direct extension from the directional curvature condition (11). No new actual BFSS operator-norm tail, single-trace fourth-moment estimate, large-rank limit, or low-temperature coefficient follows from this note.
