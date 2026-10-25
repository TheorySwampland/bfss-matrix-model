# Extensive global heat

The actual original BFSS physical heat has an extensive \(Cn^2\) bound on the entire configuration ball, with radius power \(9(n-1)\). The full massive operator consequently has upper bound \(e^{C_\beta n^2}m^{-9(n-1)}\) for \(0<m\le1\). The proof covers sublevels of the retained affine Mehler penalty through actual trace-curvature repair, then sums the center weights.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The new inputs [exact commuting extension cover](exact-commuting-extension-cover.md), [approximate centralizer entropy](approximate-centralizer-entropy.md), and [Mehler trace curvature repair](mehler-trace-curvature-repair.md) were read in full. The analytic transfers are [directional curvature weighted cover](directional-curvature-weighted-cover.md) and the countable radial argument in [global massive heat](global-massive-heat.md). This is a composition of the accepted inputs, not an independent audit. Earlier frozen notes remain separate. These new deductions have not undergone independent review.

## Physical theorem

Let \(n\ge2\), \(\beta\ge\beta_0>0\), and \(q=9(n-1)\). Retain the original Hamiltonian \(H_{n,0}\), its complete fermion module \(\mathscr F_n\), kinetic coefficient \(1/(2n)\), and full \(SU(n)\) physical constraint.

Let \(\mathscr V\) be any unitary auxiliary \(SU(n)\)-module, and let \(\mathsf A\ge0\) have spectral projections commuting with that representation and finite thermal trace. For any invariant open Dirichlet region
\[
\Omega\subset\{X:|X|<\sqrt nD\},\qquad D\ge1,
\qquad |X|^2=\sum_{I=1}^9\|X_I\|_{\rm HS}^2,
\]
and any original nonnegative scalar mass potential \(V_s\) with source floor \(M_\Omega\), one has

\[
\boxed{
Z_{{\rm phys},\Omega}(\beta;\mathsf A)
\le
\exp\!\left[C_{\beta_0}n^2+q\log(\mathrm e+D)-\beta M_\Omega\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A}.
}
\tag{1}
\]

Here \(Z_{{\rm phys},\Omega}\) is the trace of
\(e^{-\beta((H_{n,0}+V_s)^{\Omega,\mathrm{Dir}}\otimes I+I\otimes\mathsf A)}\)
on the joint invariant subspace. In particular, (1) applies to the entire Dirichlet ball without another geometric restriction.

For the original full-space regulator
\[
H_{n,m}=H_{n,0}+\frac{nm^2}{2}|X|^2,
\]
the corresponding theorem is

\[
\boxed{
\begin{aligned}
Z_{n,m,\mathrm{phys}}(\beta;\mathsf A)
&\le e^{C_{\beta_0}n^2}(1+m^{-1})^q
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A},
&&m>0,\\
Z_{n,m,\mathrm{phys}}(\beta;\mathsf A)
&\le e^{C_{\beta_0}n^2}m^{-q}
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A},
&&0<m\le1.
\end{aligned}
}
\tag{2}
\]

The constants are independent of rank, radius, mass, \(\beta\ge\beta_0\), and auxiliary representation. Both the auxiliary factor and the source mass floor stay at the original inverse temperature.

## Penalty and geometric repair

Fix the inner orbit mesh \(1\), outer width \(L=3\), and \(\tau=\beta_0/2\). For an arbitrary traceless Hermitian center \(B\), define

\[
\begin{aligned}
(\mathcal L_BY)_{IJ}
&=[B_I,Y_J]_R+[Y_I,B_J]_R,\qquad [A,B]_R=-i[A,B],\\
\Omega_B&=(\mathcal L_B^*\mathcal L_B)^{1/2},\\
P(B)&=\min_{\|Y\|_{\max}\le L}
\langle B/2+Y,\Omega_B\tanh(\tau\Omega_B/2)(B/2+Y)\rangle.
\end{aligned}
\tag{3}
\]

The minimum is over traceless Hermitian nine-tuples, and
\(\|Y\|_{\max}=\max_I\|Y_I\|_{\rm op}\). The penalty is nonnegative and invariant under color conjugation.

Choose once and for all \(h\ge\max\{1,2/\tau\}\), and let \(Y\) be a minimizing fluctuation. The trace-curvature repair constructs

\[
\delta=-\mathbf1_{[h,\infty)}(\Omega_B)(B/2+Y),
\qquad X=B+Y+\delta,\qquad T=B-X,
\tag{4}
\]

with all nine matrices retained and with constants depending only on \(\beta_0\):

\[
\boxed{
\begin{aligned}
S(X):=\sum_{I<J}\|[X_I,X_J]\|_1&\le C_{\beta_0}(n+P(B)),\\
|T|^2&\le C_{\beta_0}(n+P(B)),\\
|X|&\le |B|+3\sqrt n\,L.
\end{aligned}
}
\tag{5}
\]

The final bound has no dependence on \(P(B)\). It follows directly from
\[
X=B/2+\mathbf1_{[0,h)}(\Omega_B)(B/2+Y)
\]
and orthogonal projection contraction. The first line of (5) bounds the actual nonlinear commutators of \(X\), including the quadratic correction \([\delta,\delta]\). The repair is a pointwise geometric construction; no spectral projection or minimizing fluctuation is differentiated.

## Penalty-sublevel cover

For \(p\ge0\), let \(\mathscr S\) be any prescribed subset of

\[
\{B:|B|\le\sqrt nD,\quad P(B)\le pn\}.
\tag{6}
\]

It may include exact penalty-shell restrictions. We claim that \(\mathscr S\) has a unit-width orbit cover by actual points of \(\mathscr S\), with

\[
\boxed{
\log M\le C_{\beta_0}n^2[1+\log(1+p)]
+q\log(\mathrm e+D).
}
\tag{7}
\]

To prove this, choose one repair (4) for each \(B\in\mathscr S\). Equation (5) gives
\[
S(X)\le C_{\beta_0}n(1+p),\qquad
\|X\|_{\max}\le\sqrt n(D+3L).
\]
Apply the trace-norm theorem of approximate centralizer entropy at the fixed fine mesh \(\varepsilon=1/8\). Its fixed-mesh form follows also by scaling \(X\) in the unit-mesh theorem; the trace curvature scales quadratically. The repaired tuples have an orbit cover \(\{A_j\}\) with

\[
\log M_X\le
C_{\beta_0}n^2[1+\log(1+p)]
+q\log\!\left(\mathrm e+\sqrt n(D+3L)\right).
\tag{8}
\]

The repaired operator radius enters only the last term. Since \(D\ge1\), \(L=3\), and \(q\le9n\),
\[
q\log\!\left(\mathrm e+\sqrt n(D+3L)\right)
\le q\log(\mathrm e+D)+\frac q2\log n+Cq
\le q\log(\mathrm e+D)+Cn^2.
\]
Thus no \(n^2\log n\) cost is introduced.

For each source choose a gauge \(g\) with
\(\|gXg^*-A_j\|_{\max}\le\varepsilon\). In that selected gauge the residual still obeys
\[
|gTg^*|^2\le C_{\beta_0}n(1+p).
\]
Use an ordinary spectral-residual net at maximum-operator mesh \(\varepsilon\), after this gauge is chosen. The Hilbert–Schmidt consequence of [spectral residual operator cover](spectral-residual-operator-cover.md) gives

\[
\log M_T
\le C_{\beta_0}n^2
\log\!\left(1+C_{\beta_0}\sqrt{1+p}\right)
\le C_{\beta_0}n^2[1+\log(1+p)].
\tag{9}
\]

This is an ordinary residual net, not another orbit quotient. It covers all rotated residuals in the same Hilbert–Schmidt ball and therefore pays for the change of gauge. If \(F_\ell\) is its selected center, then
\[
\|gBg^*-(A_j+F_\ell)\|_{\max}\le2\varepsilon.
\]

Retain the original \(B\) as a tag and choose one actual tagged point from each occupied \((j,\ell)\) cell. Two source points in the same cell differ after their selected conjugations by at most \(4\varepsilon=1/2<1\). Composing those conjugations proves an internal unit-width orbit cover. All actual centers retain (6) and every additional shell restriction. Adding (8) and (9) proves (7).

## Weighted penalty shell

The local complete-supercharge and Mehler theorem, followed by the isometric orbit partition, retains the actual center weights:

\[
Z_{{\rm phys},\Omega}(\beta;\mathsf A)
\le
e^{C_{\beta_0}n^2-\beta M_\Omega}
\left(\sum_j e^{-nP(B_j)/2}\right)
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A}.
\tag{10}
\]

Only the original nonnegative massless Hamiltonian is warmed to \(\beta_0\) before localization. All fermions, momenta, nonlinear interactions, and the joint physical constraint remain in this comparison.

Let \(C_0\) be a constant for (7), and choose a fixed \(p_*>0\), depending only on \(\beta_0\), such that
\[
p_*/2\ge C_0\log2+1.
\]
Cover the inner class \(P\le p_*n\) and each outer class

\[
p_*n2^{k-1}<P\le p_*n2^k,\qquad k\ge1,
\tag{11}
\]

using actual centers from that class. For fixed \(n,D\), only finitely many outer classes are nonempty. Indeed, evaluating (3) at \(Y=0\) gives
\[
P(B)\le\frac14\|\Omega_B\||B|^2\le C|B|^3
\le Cn^{3/2}D^3.
\]
Thus this is a finite orbit cover of the entire closed ball.

Put
\[
\mathcal A=C_0n^2[1+\log(1+p_*)]+q\log(\mathrm e+D).
\]
The inner covering count is at most \(e^{\mathcal A}\). The \(k\)-th outer count is at most \(e^{\mathcal A+C_0n^2k\log2}\), while every actual center there has weight at most
\(\exp[-(p_*/2)n^2 2^{k-1}]\). Since \(k\le2^{k-1}\),

\[
\boxed{
\sum_j e^{-nP(B_j)/2}
\le e^{\mathcal A}
\left(1+\sum_{k\ge1}e^{-n^2 2^{k-1}}\right)
\le2e^{\mathcal A}
\le e^{C_{\beta_0}n^2+q\log(\mathrm e+D)}.
}
\tag{12}
\]

No factor depending on the number of shells survives. Equations (10) and (12) prove the full-ball theorem (1).

## Actual full-space transfer

Use the countable radial IMS construction proved in [global massive heat](global-massive-heat.md), with \(\rho=|X|/\sqrt n\). Its invariant partition is supported in the central ball \(\rho<2\) and annuli \(2^{j-1}<\rho<2^{j+1}\). The isometry and closed-domain comparison apply to
\[
\beta_0H_{n,0}+\beta V_m+\beta\mathsf A
\preceq\beta(H_{n,m}+\mathsf A).
\]
The physical IMS error is at most \(C\beta_0/n^2\), and the annular mass floor is \(\beta n^2m^2 4^j/8\).

Insert the stronger ball estimate (1) into that unchanged isometric comparison. It gives

\[
\begin{aligned}
Z_{n,m,\mathrm{phys}}(\beta;\mathsf A)
&\le e^{C_{\beta_0}n^2}C_1^q
\left[1+\sum_{j\ge1}2^{qj}
e^{-\beta n^2m^2 4^j/8}\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A}.
\end{aligned}
\tag{13}
\]

The previously proved unimodal Gaussian sum obeys
\[
\sum_{j\ge1}2^{qj}e^{-a4^j}
\le(Cq/a)^{q/2},
\qquad
a=\beta n^2m^2/8.
\]
Since \(q\le9n\), this is at most \((C_{\beta_0}/m)^q\). Factors of the form \(C_{\beta_0}^q\) cost only \(C_{\beta_0}n\) in the exponent and are absorbed in \(C_{\beta_0}n^2\). This proves (2).

The cited radial proof establishes the countable form-domain passage, finiteness of the target direct-sum trace, and the variational counting comparison to the original full-space operator. None of these steps changes when its ball prefactor is improved from \(e^{Cn^2\log n}\) to \(e^{Cn^2}\). No inserted-cutoff trace is substituted for the full-space trace.

## Rank-first pressure and energy bound

Here take no auxiliary module. There is a physical trial with energy at most \((27/2)(n^2-1)\) uniformly for \(0<m\le1\). Namely, take the invariant frequency-one bosonic Gaussian times the invariant vacuum in the eight complex adjoint fermion species. With \(d=n^2-1\), the Gaussian has coordinate variance \(1/(2n)\), and

\[
\langle T\rangle=\frac{9d}{4},\qquad
\langle V_m\rangle=\frac{9dm^2}{4},\qquad
\langle V_4\rangle=9d,\qquad
\langle F\rangle=0.
\tag{14}
\]

The quartic expectation follows by Wick contraction and
\(\sum_{a,b,c}(f^{abc})^2=2nd\); the Yukawa expectation vanishes by oddness of the Gaussian. This is the same invariant Gaussian trial used in the earlier scalar-mass comparison, with its frequency fixed to one. Spectral Jensen therefore gives
\[
Z_{n,m,\mathrm{phys}}(\beta)\ge e^{-27\beta d/2}.
\]

Combining this lower bound with (2) yields

\[
\boxed{
-\frac{27\beta}{2}
\le\frac1{n^2}\log Z_{n,m,\mathrm{phys}}(\beta)
\le C_\beta+\frac{9(n-1)}{n^2}\log(1/m),
\qquad 0<m\le1.
}
\tag{15}
\]

Thus the rank-limsup pressure upper bound is independent of every fixed positive \(m\le1\), and remains finite when that mass is subsequently removed.

The actual Gibbs energy density
\(\mathcal E_{n,m}(\beta)=n^{-2}\langle H_{n,m}\rangle_\beta\)
satisfies the temperature secant inequality

\[
\begin{aligned}
0\le\mathcal E_{n,m}(\beta)
&\le\frac2{\beta n^2}
\left[\log Z_{n,m}(\beta/2)-\log Z_{n,m}(\beta)\right]\\
&\le C_\beta+
\frac{18(n-1)}{\beta n^2}\log(1/m).
\end{aligned}
\tag{16}
\]

Consequently,
\[
\sup_{0<m\le1}\limsup_{n\to\infty}
\mathcal E_{n,m}(\beta)\le C_\beta.
\]
The fixed positive mass is held constant while taking the rank limsup; no supremum over masses is moved inside that limit.

There is a conditional pressure consequence. If the full fixed-mass planar pressure \(p_m(\beta)=\lim_{n\to\infty}n^{-2}\log Z_{n,m}(\beta)\) exists for every sufficiently small positive \(m\) and every \(\beta>0\), then form monotonicity makes \(p_m(\beta)\) increase as \(m\downarrow0\). Equation (15) bounds this monotone family above and below, so its mass-removal limit \(p_0(\beta)\) exists and is finite. It is convex in \(\beta\). At points where the relevant \(p_m\) and \(p_0\) are differentiable, the standard derivative theorem for pointwise-convergent convex functions gives first the rank-limit energy and then its mass-removal limit, \(-p_0'(\beta)\). This conditional statement does not supply fixed-mass pressure existence or differentiability at every temperature.

Under the same pressure-existence hypothesis, the regulator energy density vanishes in the ordered limit without any differentiability assumption on the pressure. Write \(s=m^2\), \(W=n|X|^2/2\), and \(V_s=sW\). Convexity of \(f_n(s)=\log Z_{n,\sqrt s}(\beta)\), together with \(f_n'(s)=-\beta\langle W\rangle_{\beta,s}\), gives \(\beta\langle V_s\rangle_{\beta,s}\le2[f_n(s/2)-f_n(s)]\). Taking the rank limsup and then using the finite common limit \(p_0(\beta)\) proves

\[
\boxed{
\begin{aligned}
0\le\beta\limsup_{n\to\infty}
\frac{\langle V_s\rangle_{\beta,s}}{n^2}
&\le2\left[p_{\sqrt{s/2}}(\beta)-p_{\sqrt s}(\beta)\right],\\
\lim_{s\downarrow0}\limsup_{n\to\infty}
\frac{\langle V_s\rangle_{\beta,s}}{n^2}&=0.
\end{aligned}
}
\tag{17}
\]

This conclusion requires neither a fixed-mass energy limit nor pressure differentiability at the chosen temperature.

## Scope

The new theorem removes the earlier \(n^2\log n\) loss for both the entire Dirichlet ball and the actual full-space massive heat. It also gives finite pressure and energy-density bounds in the prescribed rank-first order, uniformly as the remaining mass is removed.

These are upper and lower bounds, not full-sequence thermodynamic limits. They do not establish rank-limit existence, uniqueness, a limiting energy, or the requested low-temperature coefficient. The auxiliary upper theorem retains the full joint \(SU(n)\) projection throughout.
