# Free holonomy antipodal moment

The actual free BFSS singlet holonomy law has rank-uniform pair inverse moments throughout the fixed interval \(0\le q\le1/4\):

\[
\boxed{
\sup_{N\ge2}\sup_{0\le q\le1/4}
\mathbb E_{\mu_{N,q}}
\left|\sec\frac{\theta_1-\theta_2}{2}\right|^p
<\infty,
\qquad 0\le p<17.
}
\tag{1}
\]

Here \(q=e^{-\tau}\), so the temperature range is \(\tau\ge\log4\), with \(q=0\) denoting the boson vacuum limit. The threshold \(17\) is sharp separately at every fixed rank and every \(q\) in this interval. Negative powers are bounded by one, so finiteness also holds for every real \(p<0\).

The [entry](../ENTRY.md) was read in full. This extends the [global antipodal bound](fermion-global-antipodal-bound.md) by using the stronger arc trial in [fermion angular clustering](fermion-angular-clustering.md). The exact free reference state is the one in [large-mass expansion](large-mass-expansion.md) and [free fermion Casimir](free-fermion-casimir.md). These deductions have not undergone independent review.

## Exact positive law

Put \(d=N^2-1\), and let \(R=\operatorname{Ad}U\) act on the complexified traceless adjoint space. The nine adjoint boson oscillator Fock spaces have twisted occupation trace

\[
\operatorname{Tr}_{\mathcal H_{\mathrm B}}
\bigl(q^{\mathcal N_{\mathrm B}}U_{\mathrm B}\bigr)
=\det(1-qR)^{-9}.
\]

Choosing eight complex adjoint flavors for the sixteen real fermions gives the full fermion character \(\det(1+R)^8\). The free Hamiltonian has zero fermion energy. Haar averaging is the physical singlet projector, and hence, after dropping the scalar boson zero-point factor,

\[
\begin{aligned}
\mathcal D_N(q)
&=\operatorname{Tr}\bigl(P_{\mathrm{phys}}q^{\mathcal N_{\mathrm B}}\bigr)
=\int_{SU(N)}\det(1+R)^8\det(1-qR)^{-9}\,dU,\\
d\mu_{N,q}(U)
&=\mathcal D_N(q)^{-1}
\det(1+R)^8\det(1-qR)^{-9}\,dU.
\end{aligned}
\tag{2}
\]

At \(q=0\), \(q^{\mathcal N_{\mathrm B}}\) means the boson vacuum projection. The eigenvalues of \(R\) consist of \(N-1\) neutral eigenvalues and the conjugate pairs \(e^{\pm i(\theta_i-\theta_j)}\). Therefore the numerator in (2) is nonnegative, the denominator is strictly positive for \(q<1\), and \(\mathcal D_N(q)>0\). No selected fermion vacuum replaces the full trace.

Let \(\lambda(d\theta)=d\theta/(2\pi)\), and define the labeled circle integrals

\[
\begin{aligned}
\phi_q(\delta)
&=\frac{\sin^2(\delta/2)\cos^{16}(\delta/2)}
{|1-qe^{i\delta}|^{18}},\\
W_{n,q}(\theta)
&=\prod_{i<j}\phi_q(\theta_i-\theta_j),
\qquad
Z_n(q)=\int W_{n,q}\,d\lambda^{\otimes n},
\qquad Z_1(q)=1.
\end{aligned}
\tag{3}
\]

Weyl integration supplies the squared sine factors; the fermion and boson root pairs supply the powers \(16\) and \(-18\). The neutral factors and all constant powers of two cancel upon normalization. Adjoining a common rotation to the determinant-one angular law consequently identifies (2), for every observable depending only on differences, with \(W_{N,q}/Z_N(q)\). The partition integrals (3) contain no factorial.

## Arc trial

Use the constants

\[
a_1=\arcsin\sqrt{\frac37},
\qquad
e_1=\log\frac37+\frac43\log\frac47-3.
\tag{4}
\]

For two independent angles uniform on \([-a_1,a_1]\), their difference \(D\) satisfies

\[
\mathbb E\log|D|=\log(2a_1)-\frac32,
\qquad
\mathbb E(D/2)^2=\frac{a_1^2}{6}.
\]

The inequalities

\[
\sin(|D|/2)\ge\frac{\sin a_1}{a_1}\frac{|D|}{2},
\qquad
\log\cos(D/2)\ge
\frac{(D/2)^2}{a_1^2}\log\cos a_1
\]

give \(\mathbb E\log\phi_0(D)\ge e_1\). The second inequality follows from the monotonicity of \(-\log\cos x/x^2\) on \((0,\pi/2)\), as proved in the angular clustering note.

On this arc, \(\cos D\ge\cos(2a_1)=1/7\). For \(0\le q\le1/4<2/7\),

\[
|1-qe^{iD}|^2
=1-2q\cos D+q^2
\le1-\frac{2q}{7}+q^2\le1.
\]

Thus \(\phi_q(D)\ge\phi_0(D)\) on the trial arc. Restriction to the product arc followed by Jensen proves the uniform lower bound

\[
\boxed{
Z_n(q)\ge
\left(\frac{a_1}{\pi}\right)^n
\exp\left[\frac{n(n-1)}2e_1\right].
}
\tag{5}
\]

## Poisson insertion

For \(0<r<1\), let

\[
P_r(t)=\frac{1-r^2}{1-2r\cos t+r^2},
\qquad
\eta_r(\theta)=\frac1n\sum_{i=1}^nP_r(\theta-\theta_i).
\]

The density \(\eta_r\) is normalized relative to \(\lambda\) and is at most \((1+r)/(1-r)\). For a fixed configuration define

\[
I_{n,q}=\int\prod_{j=1}^n\phi_q(\theta-\theta_j)\,\lambda(d\theta).
\]

Jensen with respect to \(\eta_r\lambda\) gives

\[
\log I_{n,q}\ge
\frac1n\sum_{i,j=1}^n
(P_r*\log\phi_q)(\theta_i-\theta_j)
-\log\frac{1+r}{1-r}.
\tag{6}
\]

The Poisson convolution of the boson term is exactly

\[
P_r*\log|1-qe^{i\delta}|
=\log|1-qre^{i\delta}|.
\]

Moreover,

\[
\frac{|1-qre^{i\delta}|}{|1-qe^{i\delta}|}
\le1+\frac{q(1-r)}{1-q}.
\]

Combining this estimate, \(\log(1+x)\le x\), and the sine-cosine convolution bound from the global antipodal proof gives

\[
(P_r*\log\phi_q)(\delta)
\ge\log\phi_q(\delta)+9\log r
-\frac{18q(1-r)}{1-q}.
\tag{7}
\]

For the diagonal contribution retain

\[
\begin{aligned}
(P_r*\log\phi_q)(0)
&=2\log(1-r)+16\log(1+r)-18\log2
-18\log(1-qr)\\
&\ge2\log(1-r)+16\log(1+r)-18\log2.
\end{aligned}
\tag{8}
\]

Each edge is counted twice in the off-diagonal sum in (6). Consequently,

\[
I_{n,q}\ge
\frac{(1-r)^3(1+r)^{15}}{2^{18}}
r^{9(n-1)}
\exp\left[-\frac{18q(n-1)(1-r)}{1-q}\right]
W_{n,q}^{2/n}.
\tag{9}
\]

The logarithmic singularities are integrable, and configurations with \(W_{n,q}=0\) satisfy (9) trivially. Multiplication by \(W_{n,q}\), integration, and convexity of the power \(1+2/n\) convert the last factor into \(Z_n(q)^{2/n}\) in the lower bound for \(Z_{n+1}(q)/Z_n(q)\).

Set \(r=n/(n+1)\). Then \(r^{n-1}\ge e^{-1}\), \(1+r\ge3/2\), and the extra exponential in (9) is at least \(e^{-6}\), uniformly over the stated range of \(q\). Define

\[
K_1=
\left(\frac{a_1}{\pi}\right)^2
\frac{(3/2)^{15}}{2^{18}}e^{-9},
\qquad K_{\mathrm f}=e^{-6}K_1.
\tag{10}
\]

Equation (5) now yields

\[
\frac{Z_{n+1}(q)}{Z_n(q)}
\ge K_{\mathrm f}(n+1)^{-3}e^{(n-1)e_1},
\qquad n\ge1.
\]

In particular,

\[
\boxed{
\frac{Z_{n+2}(q)}{Z_n(q)}
\ge K_{\mathrm f}^{\,2}[(n+1)(n+2)]^{-3}
e^{(2n-1)e_1}.
}
\tag{11}
\]

## Antipodal defect

Fix \(\epsilon=1/200\) and

\[
\mathcal B_\epsilon
=\left\{\left|\cos\frac{\theta_1-\theta_2}{2}\right|\le\epsilon\right\}.
\]

For each remaining angle \(\theta_k\), put \(a=\theta_1-\theta_k\), \(b=\theta_2-\theta_k\). The sine-cosine product identity gives, on this event,

\[
\phi_0(a)\phi_0(b)
\le\left(\frac{1+\epsilon}{2}\right)^{18}.
\]

The boson denominator has the simultaneous lower bound

\[
\begin{aligned}
|(1-qe^{ia})(1-qe^{ib})|
&\ge1-q^2-q|e^{ia}+e^{ib}|\\
&\ge1-q^2-2q\epsilon
\ge\frac{187}{200}.
\end{aligned}
\]

It follows that

\[
\boxed{
\phi_q(a)\phi_q(b)\le c_{\mathrm f},
\qquad
c_{\mathrm f}=\left(\frac{201}{374}\right)^{18}.
}
\tag{12}
\]

For \(0\le p<17\), define the finite scalar integral

\[
J_p=\int\sin^2(\delta/2)|\cos(\delta/2)|^{16-p}\,\lambda(d\delta)
=\frac1\pi B\left(\frac32,\frac{17-p}{2}\right).
\tag{13}
\]

Since \(|1-qe^{i\delta}|\ge1-q\ge3/4\), the integral of the distinguished pair factor \(\phi_q(\delta)|\sec(\delta/2)|^p\) is at most \((4/3)^{18}J_p\). Apply (12) separately to all \(n=N-2\) remaining angles and then integrate out the selected pair. This proves

\[
\int_{\mathcal B_\epsilon}W_{N,q}
\left|\sec\frac{\theta_1-\theta_2}{2}\right|^p
\,d\lambda^{\otimes N}
\le\left(\frac43\right)^{18}J_p\,c_{\mathrm f}^{\,n}Z_n(q).
\tag{14}
\]

The comparison with (11) has a strict rank-independent gap:

\[
\rho=c_{\mathrm f}e^{-2e_1}<1.
\tag{15}
\]

For an elementary certificate, \(\log(3/7)>-1\) and \(\log(4/7)>-3/4\), so \(e_1>-5\). Using \(201/374<5/9\) and \(e<11/4\),

\[
\rho<
\left[\frac{5^9\,11^5}{9^9\,4^5}\right]^2
=\left[\frac{314552734375}{396718580736}\right]^2<1.
\tag{16}
\]

## Uniform moment and sharp threshold

Outside \(\mathcal B_\epsilon\), the observable in (1) is at most \(\epsilon^{-p}\). For \(N\ge3\), write \(n=N-2\ge1\). Combining (11) and (14) gives

\[
\boxed{
\mathbb E_{\mu_{N,q}}
\left|\sec\frac{\theta_1-\theta_2}{2}\right|^p
\le\epsilon^{-p}
+\left(\frac43\right)^{18}J_pK_{\mathrm f}^{-2}e^{e_1}
[(n+1)(n+2)]^3\rho^n.
}
\tag{17}
\]

This is uniform in \(q\). For completeness, at rank two the bounds \(3/4\le|1-qe^{i\delta}|\le5/4\) give

\[
\mathbb E_{\mu_{2,q}}|\sec(\delta/2)|^p
\le\left(\frac53\right)^{18}\frac{J_p}{J_0}.
\tag{18}
\]

An explicit constant in (1), with \(b=-\log\rho>0\), is therefore

\[
C_p=\max\left\{
\left(\frac53\right)^{18}\frac{J_p}{J_0},\;
\epsilon^{-p}
+216\left(\frac43\right)^{18}J_pK_{\mathrm f}^{-2}e^{e_1}
\left(\frac6{eb}\right)^6
\right\}.
\tag{19}
\]

Indeed, \([(n+1)(n+2)]^3\le216n^6\) and \(\sup_{x>0}x^6e^{-bx}=(6/(eb))^6\). This proves (1).

For sharpness, fix \(N\ge2\) and \(q\in[0,1/4]\). Choose a regular angular patch with exactly the selected pair antipodal, no eigenvalue collision, and no other antipodal pair. Such a patch exists at every rank; a common rotation enforces determinant one without changing any differences. In a transverse coordinate \(t=\theta_1-\theta_2-\pi\), all factors except the selected cosine are bounded above and below by positive constants. The weighted local density is comparable to \(|t|^{16-p}\,dt\) times a nonsingular tangential volume. Its integral diverges exactly when \(p\ge17\), logarithmically at equality.

The result concerns fixed-pair inverse moments under the exact positive free holonomy law. It supplies neither a bound for connected interaction coefficients nor a uniform interacting remainder or a fixed-mass planar pressure limit.
