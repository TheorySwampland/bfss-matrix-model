# Fermion angular clustering

For the actual singlet angular law, all eigenangles lie in some arc of length \(5/2<\pi\) with probability \(1-O(e^{-cN})\), for a rank-independent \(c>0\). The position of that arc is free to rotate. The proof first suppresses triples that surround the circle, then applies a convex matrix comparison inside the properly defined clustered chamber.

The [entry](../ENTRY.md) was read in full. The partition normalization and insertion estimate are those of the [global antipodal bound](fermion-global-antipodal-bound.md). This note uses the actual angular law throughout. These deductions have not undergone independent review.

## Definition

Write

\[
\phi(\delta)=\sin^2(\delta/2)\cos^{16}(\delta/2),
\qquad
W_n=\prod_{i<j}\phi(\theta_i-\theta_j),
\qquad
Z_n=\int W_n\,d\lambda^{\otimes n},
\tag{1}
\]

where \(\lambda(d\theta)=d\theta/(2\pi)\). These are labeled circle integrals, with no factorial. The normalized law \(W_N/Z_N\) agrees with the \(SU(N)\) singlet angular law for every observable depending only on differences.

Let \(L(\theta)\) be the length of the shortest closed circular arc containing all \(N\) angles. Equivalently, \(L\) is \(2\pi\) minus the largest gap between consecutive angles. Define the clustered event

\[
\mathcal G_N=\{L<\pi\}.
\tag{2}
\]

The boundary \(L=\pi\) has probability zero. A triple is called bad if its three points are not contained in an open semicircle.

## Stronger arc trial

The function \(-\log(\cos x)/x^2\) is increasing on \(0<x<\pi/2\). Indeed, the sign of its derivative is the sign of

\[
h(x)=x\tan x+2\log\cos x,
\qquad
h'(x)=\frac{x-\sin x\cos x}{\cos^2x}\ge0,
\qquad h(0)=0.
\]

Consequently, for \(|x|\le a<\pi/2\),

\[
\log\cos x\ge\frac{x^2}{a^2}\log\cos a.
\tag{3}
\]

Take two independent angles uniform on \([-a,a]\), with difference \(D\). Then

\[
\mathbb E\log|D|=\log(2a)-\frac32,
\qquad
\mathbb E(D/2)^2=\frac{a^2}{6}.
\]

The sine chord bound and (3) give

\[
\mathbb E\log\phi(D)
\ge 2\log\sin a+\frac83\log\cos a-3.
\]

Choose

\[
a_1=\arcsin\sqrt{\frac37},
\qquad
e_1=\log\frac37+\frac43\log\frac47-3.
\tag{4}
\]

Restricting (1) to the product arc and applying Jensen therefore proves

\[
Z_n\ge
\left(\frac{a_1}{\pi}\right)^n
\exp\left[\frac{n(n-1)}2e_1\right].
\tag{5}
\]

The Poisson insertion inequality already proved in the global antipodal note is

\[
\frac{Z_{n+1}}{Z_n}
\ge
\frac{(1-r)^3(1+r)^{15}}{2^{18}}\,
r^{9(n-1)}Z_n^{2/n}.
\tag{6}
\]

Set \(r=n/(n+1)\), and define

\[
K_1=
\left(\frac{a_1}{\pi}\right)^2
\frac{(3/2)^{15}}{2^{18}}e^{-9}.
\tag{7}
\]

Equations (5)–(6) imply, for every \(n\ge1\),

\[
\frac{Z_{n+1}}{Z_n}
\ge K_1(n+1)^{-3}e^{(n-1)e_1}.
\]

Multiplying three consecutive ratios gives

\[
\boxed{
\frac{Z_{n+3}}{Z_n}
\ge K_1^3[(n+1)(n+2)(n+3)]^{-3}e^{3ne_1}.
}
\tag{8}
\]

## Bad triple bound

Put

\[
m=\max_\delta\phi(\delta)
=\frac19\left(\frac89\right)^8,
\qquad
c_3=2^{-18}m.
\tag{9}
\]

For every bad triple \((\theta_1,\theta_2,\theta_3)\) and every fourth angle \(\eta\),

\[
\boxed{
\prod_{j=1}^3\phi(\theta_j-\eta)\le c_3.
}
\tag{10}
\]

Here is a direct proof. By rotation, take \(\eta=0\), and maximize the continuous product over the compact set of bad triples. A positive maximum in the interior of that set would satisfy \(\phi'(\theta_j)=0\) for each \(j\). The only positive critical points of \(\phi\) are

\[
\theta_j=\pm\delta_* \pmod{2\pi},
\qquad
\delta_*=2\arcsin\frac13.
\]

All such points fit in an arc of length \(2\delta_*<\pi\), contradicting badness. Thus the positive maximum lies on the boundary of the bad-triple set.

Every boundary bad triple contains an antipodal pair. One way to see this is to identify badness with the origin belonging to the convex hull of the three unit-circle points: an interior origin is stable under perturbation, while a boundary origin lies on an edge joining an antipodal pair. For such a pair,

\[
\phi(\theta)\phi(\theta+\pi)
=\sin^{18}(\theta/2)\cos^{18}(\theta/2)
\le2^{-18}.
\]

The remaining factor is at most \(m\), proving (10).

## Exponential cluster probability

Fix a selected triple, and write \(n=N-3\). On its bad event, apply (10) separately to each of the \(n\) remaining angles. The three internal pair factors of the selected triple are at most one. Deleting those three angles therefore gives

\[
\int_{\{\text{selected triple bad}\}}W_N\,d\lambda^{\otimes N}
\le c_3^n Z_n.
\tag{11}
\]

The ratio to (8) has a strict exponential gap:

\[
q_3:=c_3e^{-3e_1}
=\frac{e^9\,7^7}{4\,3^{21}}<1.
\tag{12}
\]

The inequality is elementary: \(e<3\) implies

\[
q_3<\frac{7^7}{4\,3^{12}}
=\frac{823543}{2125764}<1.
\]

Combining (8) and (11), for \(N\ge4\),

\[
\mathbb P(\text{selected triple bad})
\le
K_1^{-3}[(N-2)(N-1)N]^3q_3^{\,N-3}.
\tag{13}
\]

If a finite set of circle points is not contained in an open semicircle, its convex hull contains the origin. The planar Carathéodory theorem then supplies a bad subset of at most three points. An antipodal pair can be enlarged to a bad triple when \(N\ge3\). Hence a union bound proves

\[
\boxed{
\mathbb P_{\nu_N}(\mathcal G_N^c)
\le
\binom N3 K_1^{-3}[(N-2)(N-1)N]^3q_3^{\,N-3},
\qquad N\ge4.
}
\tag{14}
\]

In particular, \(\mathbb P_{\nu_N}(\mathcal G_N^c)=O(N^{12}q_3^N)=O(e^{-c_1N})\) for some \(c_1>0\). The finitely many smaller ranks can be absorbed into the constant. This is a bound for the full angular law, with no assumed chamber restriction.

## Convex matrix comparison

Condition on \(\mathcal G_N\), cut the circle at its unique gap larger than \(\pi\), and center the resulting real lifts by subtracting their mean. After ordering, their domain is

\[
\mathcal D_N=
\left\{x_1<\cdots<x_N,\quad
\sum_i x_i=0,\quad x_N-x_1<\pi\right\}.
\tag{15}
\]

The common rotation and permutation factors are constant and cancel after normalization. Thus the centered conditional density on \(\mathcal D_N\) is proportional to \(\prod_{i<j}\phi(x_i-x_j)\).

For \(|u|<\pi\), define the even function

\[
J(u)=
-2\log\frac{\sin(u/2)}{u/2}
-16\log\cos(u/2)-2u^2,
\qquad J(0)=0,
\tag{16}
\]

and extend it by \(+\infty\) for \(|u|\ge\pi\). On the interior,

\[
J''(u)=
\frac12\csc^2(u/2)+4\sec^2(u/2)
-\frac2{u^2}-4\ge0.
\tag{17}
\]

The last inequality follows from \(|\sin(u/2)|\le|u|/2\) and \(\sec^2(u/2)\ge1\), with the removable value at zero understood. Since \(J\) tends to \(+\infty\) at the endpoints, its extended version is convex.

On the real vector space of traceless Hermitian matrices, with norm \(\|X\|_{\mathrm{HS}}^2=\operatorname{Tr}X^2\), consider

\[
d\mathbb Q_N(X)\propto
\exp\left[-2N\operatorname{Tr}X^2-F(X)\right]\,dX,
\qquad
F(X)=\sum_{i<j}J(\lambda_i(X)-\lambda_j(X)).
\tag{18}
\]

The eigenvalue function defining \(F\) is convex and permutation invariant, so \(F\) is a convex spectral function. This follows, for example, by eigenvalue majorization for a convex combination of Hermitian matrices and the Schur convexity of a symmetric convex function. The law is invariant under unitary conjugation and \(X\mapsto-X\).

Using \(\sum_{i<j}(x_i-x_j)^2=N\sum_i x_i^2\) on the trace-zero hyperplane, its eigenvalue density is

\[
\begin{aligned}
&\prod_{i<j}(x_i-x_j)^2
\exp\left[-2N\sum_i x_i^2-\sum_{i<j}J(x_i-x_j)\right]\\
&\hspace{4em}=4^{\binom N2}\prod_{i<j}\phi(x_i-x_j).
\end{aligned}
\tag{19}
\]

Thus (18) represents exactly the centered law conditioned on \(\mathcal G_N\).

The potential in (18) is \(4N\)-strongly convex. Under every linear tilt, the Brascamp–Lieb variance inequality gives

\[
\operatorname{Var}_t(\operatorname{Tr}HX)
\le\frac{\operatorname{Tr}H^2}{4N}
\]

for traceless Hermitian \(H\). Integrating the second derivative of the log moment-generating function, and using the zero mean from evenness, gives

\[
\mathbb E_{\mathbb Q_N}e^{t\operatorname{Tr}HX}
\le
\exp\left[\frac{t^2\operatorname{Tr}H^2}{8N}\right].
\tag{20}
\]

These inequalities extend to the convex barrier in (16) by convex approximation. Taking \(H=vv^*-I/N\), for a unit vector \(v\), yields

\[
\mathbb E_{\mathbb Q_N}e^{sN v^*Xv}
\le e^{s^2N/8}.
\tag{21}
\]

To convert (21) into an operator-norm tail without a large net constant, average over a uniform complex unit vector \(v\). For fixed \(X\), let \(p\) be its squared overlap with a top eigenvector. Then \(p\) has the beta law \(\mathrm{Beta}(1,N-1)\), and conditional Jensen gives

\[
\mathbb E_v[e^{sN v^*Xv}\mid p]
\ge
\exp\left[
sN\lambda_{\max}(X)\frac{Np-1}{N-1}
\right].
\]

Since \(\mathbb P_v(p\ge2/3)=3^{-(N-1)}\), (21) implies, for \(s,L_0>0\),

\[
\mathbb Q_N(\lambda_{\max}\ge L_0)
\le
\exp\left[
\frac{s^2N}{8}
+(N-1)\log3
-sNL_0\frac{2N-3}{3(N-1)}
\right].
\tag{22}
\]

Take \(s=3\) and \(L_0=5/4\), and put

\[
a_0=\frac{11}{8}-\log3>0.
\]

The exponent in (22) is at most \(-a_0N+5/2-\log3\). By the symmetry \(X\mapsto-X\), a union bound therefore proves

\[
\boxed{
\mathbb P_{\nu_N}\left(L>\frac52\mid\mathcal G_N\right)
\le\frac{2e^{5/2}}3e^{-a_0N}.
}
\tag{23}
\]

Combining (14) and (23), for \(N\ge4\),

\[
\boxed{
\mathbb P_{\nu_N}\left(L>\frac52\right)
\le
\binom N3 K_1^{-3}[(N-2)(N-1)N]^3q_3^{\,N-3}
+\frac{2e^{5/2}}3e^{-a_0N}.
}
\tag{24}
\]

This proves the claimed actual, rank-uniform exponential confinement to an arc strictly shorter than a semicircle.

## Weighted tail consequence

The global antipodal theorem already proves uniform pair moments of every fixed order below \(17\). For \(0\le p<p'<17\), Hölder's inequality and (24) give

\[
\begin{aligned}
&\mathbb E_{\nu_N}
\left[
\left|\sec\frac{\theta_1-\theta_2}{2}\right|^p
\mathbf 1_{\{L>5/2\}}
\right]\\
&\qquad\le
\left(
\mathbb E_{\nu_N}
\left|\sec\frac{\theta_1-\theta_2}{2}\right|^{p'}
\right)^{p/p'}
\mathbb P_{\nu_N}(L>5/2)^{1-p/p'}
=O(e^{-c_pN})
\end{aligned}
\tag{25}
\]

for some \(c_p>0\). On \(L\le5/2\), every pair secant is bounded by \(\sec(5/4)\). Thus both the exceptional probability and the contribution of each fixed integrable pair singularity are exponentially small. These estimates concern the static angular law and do not by themselves identify a fixed-source or interacting thermal pressure.
