# Free angular clustering

The actual free singlet holonomy law is exponentially likely to fit in an open semicircle, uniformly for \(0\le q\le1/32\). After centering inside that event, its angular and Hermitian-matrix realizations satisfy a Brascamp–Lieb variance bound with constant \(1/(\kappa N)\), where

\[
\kappa=\frac{420}{121}>3.47.
\]

The [entry](../ENTRY.md) was read in full. The exact free law and its partition insertion bound are established in [free holonomy antipodal moment](free-holonomy-antipodal-moment.md); the bad-triple geometry is proved in [fermion angular clustering](fermion-angular-clustering.md). These deductions have not undergone independent review.

## Actual law

Use normalized circle measure \(\lambda(d\theta)=d\theta/(2\pi)\), and define

\[
\begin{aligned}
\phi_q(\delta)
&=\frac{\sin^2(\delta/2)\cos^{16}(\delta/2)}
{|1-qe^{i\delta}|^{18}},\\
W_{n,q}&=\prod_{i<j}\phi_q(\theta_i-\theta_j),
\qquad
Z_n(q)=\int W_{n,q}\,d\lambda^{\otimes n}.
\end{aligned}
\tag{1}
\]

The normalized law \(W_{N,q}/Z_N(q)\) is the actual free BFSS singlet holonomy law \(\mu_{N,q}\) for every observable depending only on differences. The integrals are labeled, with no factorial. Let \(L\) be the length of the shortest circular arc containing all angles, and put

\[
\mathcal G_N=\{L<\pi\}.
\tag{2}
\]

Its boundary has probability zero.

The preceding free insertion proof supplies, uniformly for \(0\le q\le1/4\),

\[
\frac{Z_{n+1}(q)}{Z_n(q)}
\ge K_{\mathrm f}(n+1)^{-3}e^{(n-1)e_1},
\qquad n\ge1,
\tag{3}
\]

where

\[
\begin{aligned}
a_1&=\arcsin\sqrt{\frac37},
&
e_1&=\log\frac37+\frac43\log\frac47-3,\\
K_1&=\left(\frac{a_1}{\pi}\right)^2
\frac{(3/2)^{15}}{2^{18}}e^{-9},
&
K_{\mathrm f}&=e^{-6}K_1.
\end{aligned}
\tag{4}
\]

Multiplying three consecutive ratios yields

\[
\frac{Z_{n+3}(q)}{Z_n(q)}
\ge K_{\mathrm f}^{\,3}
[(n+1)(n+2)(n+3)]^{-3}e^{3ne_1}.
\tag{5}
\]

## Bad triple deletion

For a triple not contained in an open semicircle and any fourth angle \(\eta\), the zero-occupation geometry gives

\[
\prod_{j=1}^3\phi_0(\theta_j-\eta)\le c_3,
\qquad
c_3=2^{-18}\frac19\left(\frac89\right)^8.
\tag{6}
\]

This is the compact-domain maximum argument from the fermion clustering note: a positive interior critical triple has all three angles at \(\pm2\arcsin(1/3)\) relative to \(\eta\), so is clustered; a boundary bad triple contains an antipodal pair.

For \(0\le q\le1/32\), set

\[
D_*=\left(\frac{32}{31}\right)^{54}.
\tag{7}
\]

Since each boson denominator satisfies \(|1-qe^{i\delta}|\ge1-q\ge31/32\), (6) implies

\[
\prod_{j=1}^3\phi_q(\theta_j-\eta)\le c_3D_*.
\tag{8}
\]

The product of the three internal pair factors of the selected triple is also at most \(D_*\), using \(\phi_0\le1\). Thus, for \(n=N-3\),

\[
\int_{\{\text{selected triple bad}\}}W_{N,q}\,d\lambda^{\otimes N}
\le D_*(c_3D_*)^n Z_n(q).
\tag{9}
\]

The strict uniform gap is

\[
\rho_{\mathrm f}
=c_3D_*e^{-3e_1}
=\frac{e^9\,7^7}{4\,3^{21}}
\left(\frac{32}{31}\right)^{54}
<1.
\tag{10}
\]

For an exact certificate, \(e<11/4\) gives

\[
\rho_{\mathrm f}
<
\frac{2^{250}7^7 11^9}{3^{21}31^{54}}<1,
\tag{11}
\]

where the last inequality is the integer comparison \(2^{250}7^7 11^9<3^{21}31^{54}\). The rational upper bound is approximately \(0.98320\), while \(\rho_{\mathrm f}\) itself is approximately \(0.88572\); the proof uses (11).

Divide (9) by (5). If the full configuration is not clustered, the origin lies in the convex hull of its circle points; the planar Carathéodory theorem supplies a bad triple, with an antipodal pair enlarged to a triple if needed. A union bound therefore gives

\[
\boxed{
\begin{aligned}
\mathbb P_{\mu_{N,q}}(\mathcal G_N^c)
&\le E_N,\\
E_N&=
\binom N3D_*K_{\mathrm f}^{-3}
[(N-2)(N-1)N]^3\rho_{\mathrm f}^{\,N-3},
\qquad N\ge4.
\end{aligned}
}
\tag{12}
\]

In particular, the exceptional probability is \(O(N^{12}\rho_{\mathrm f}^{\,N})=O(e^{-cN})\), with constants uniform in the stated \(q\)-interval. Small ranks can be absorbed into the constants.

## Uniform cluster convexity

Inside \(\mathcal G_N\), cut at the unique gap larger than \(\pi\), center the real lifts, and order them. Their exact conditional density on

\[
\mathcal D_N=
\left\{x_1<\cdots<x_N,\quad
\sum_i x_i=0,\quad x_N-x_1<\pi\right\}
\tag{13}
\]

is proportional to \(\prod_{i<j}\phi_q(x_i-x_j)\). The common rotation and permutation factors cancel after normalization.

Write

\[
d_q(u)=1-2q\cos u+q^2,
\qquad
V_q(u)=-\log\phi_q(u).
\]

The boson contribution to its pair Hessian is

\[
\frac{d^2}{du^2}\bigl[9\log d_q(u)\bigr]
=18q\,
\frac{(1+q^2)\cos u-2q}
{(1-2q\cos u+q^2)^2}.
\tag{14}
\]

For \(0<q\le1/4\), this expression is increasing as a function of \(c=\cos u\). Indeed, writing \(A=1+q^2\), the derivative has the sign of

\[
A^2+2qAc-8q^2
\ge(A+2q)(A-4q)>0.
\]

Its minimum is therefore attained at \(c=-1\), and equals \(-18q/(1+q)^2\). The same bound holds trivially at \(q=0\). Consequently, for \(0<|u|<\pi\),

\[
\begin{aligned}
V_q''(u)-\frac2{u^2}
&=
\frac12\csc^2(u/2)+4\sec^2(u/2)
-\frac2{u^2}
+\frac{d^2}{du^2}[9\log d_q(u)]\\
&\ge4-\frac{18q}{(1+q)^2}
\ge4-\frac{64}{121}
=\kappa.
\end{aligned}
\tag{15}
\]

Here \(\kappa=420/121\) works uniformly for \(q\le1/32\). Since \(\sum_{i<j}(e_i-e_j)(e_i-e_j)^{\mathsf T}=N\,1\) on the trace-zero space, the full angular potential has Hessian at least \(\kappa N\,1\). Brascamp–Lieb therefore gives

\[
\boxed{
\operatorname{Var}_{\mu_{N,q}(\,\cdot\,\mid\mathcal G_N)}(f)
\le\frac1{\kappa N}\,
\mathbb E_{\mu_{N,q}(\,\cdot\,\mid\mathcal G_N)}
|\nabla_{\sum x_i=0}f|^2.
}
\tag{16}
\]

This applies to the centered lift of a symmetric, common-rotation-invariant observable whenever the displayed gradient is square integrable. Collision and antipodal boundaries have vanishing density; equivalently, one can use convex approximation of the logarithmic barriers.

For a matrix version, define the even convex function

\[
\begin{aligned}
J_q(u)={}&
-2\log\frac{\sin(u/2)}{u/2}
-16\log\cos(u/2)
+9\log\frac{d_q(u)}{(1-q)^2}
-\frac{\kappa}{2}u^2,
\qquad |u|<\pi,
\end{aligned}
\tag{17}
\]

with \(J_q(0)=0\) and \(J_q=+\infty\) outside this interval. Convexity follows from (15). The conditional centered eigenvalue law is exactly that of the traceless Hermitian measure

\[
d\mathbb Q_{N,q}(X)\propto
\exp\left[
-\frac{\kappa N}{2}\operatorname{Tr}X^2
-F_q(X)
\right]dX,
\qquad
F_q(X)=\sum_{i<j}J_q(\lambda_i(X)-\lambda_j(X)).
\tag{18}
\]

The function \(F_q\) is convex because it is a symmetric convex spectral function. The eigenvalue Jacobian verifies (18): its density equals

\[
4^{\binom N2}(1-q)^{18\binom N2}
\prod_{i<j}\phi_q(x_i-x_j),
\]

up to normalization. Thus the matrix potential is also \(\kappa N\)-strongly convex, and

\[
\operatorname{Var}_{\mathbb Q_{N,q}}(F)
\le\frac1{\kappa N}
\mathbb E_{\mathbb Q_{N,q}}\|\nabla F\|_{\mathrm{HS}}^2.
\tag{19}
\]

## Transfer to the full law

For a real bounded observable \(f\), put \(M_N=\|f\|_\infty\) and let \(m_{\mathcal G}\) be its conditional mean on \(\mathcal G_N\). Since the variance minimizes squared distance to a constant,

\[
\begin{aligned}
\operatorname{Var}_{\mu_{N,q}}(f)
&\le\mathbb E_{\mu_{N,q}}(f-m_{\mathcal G})^2\\
&\le
\operatorname{Var}_{\mu_{N,q}(\,\cdot\,\mid\mathcal G_N)}(f)
+4M_N^2\,\mathbb P_{\mu_{N,q}}(\mathcal G_N^c).
\end{aligned}
\]

Combining (12) and (16) gives the actual-law bound

\[
\boxed{
\operatorname{Var}_{\mu_{N,q}}(f)
\le
\frac1{\kappa N}
\mathbb E_{\mu_{N,q}(\,\cdot\,\mid\mathcal G_N)}
|\nabla f|^2
+4M_N^2 E_N,
\qquad N\ge4.
}
\tag{20}
\]

In particular, polynomial growth of \(M_N\) leaves an exponentially small exceptional contribution. The relevant observable's gradient estimate is a separate input; (20) supplies the uniform geometric variance inequality for the actual free law.
