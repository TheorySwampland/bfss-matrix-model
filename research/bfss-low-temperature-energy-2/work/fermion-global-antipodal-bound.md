# Fermion global antipodal bound

The actual singlet angular law has a rank-uniform pair fourth moment:

\[
\boxed{
\sup_{N\ge2}
\mathbb E_{\nu_N}\sec^4\frac{\theta_1-\theta_2}{2}<\infty.
}
\tag{1}
\]

Together with the exact root estimate in [fermion antipodal moment](fermion-antipodal-moment.md), this proves

\[
\boxed{
\operatorname{Var}_s(A_N)=O(N^2).
}
\tag{2}
\]

The proof compares the full partition integrals when one or two eigenvalues are inserted. It uses all angular configurations and does not assume support in a semicircle. The resulting constant is explicit and deliberately unoptimized.

The [entry](../ENTRY.md) was read in full. The [cubic-score Ward identity](fermion-cubic-score-ward.md) was also read; no restriction to its clustered chamber is used below. The normalization of \(A_N\) and of the angular law is that of [fermion Casimir character](fermion-casimir-character.md). These deductions have not undergone independent review.

## Partition normalization

Let \(\lambda(d\theta)=d\theta/(2\pi)\) be normalized circle measure, and set

\[
\phi(\delta)=\sin^2(\delta/2)\cos^{16}(\delta/2),
\qquad
W_n(\theta)=\prod_{1\le i<j\le n}\phi(\theta_i-\theta_j),
\]

\[
Z_n=\int W_n\,d\lambda^{\otimes n},
\qquad Z_1=1.
\tag{3}
\]

These are labeled angular partition integrals, with no factorial inserted. All factors of \(2\) in the sine and cosine convention cancel in the normalized measure. Adjoining an independent common rotation to the \(SU(n)\) angular law gives this \(U(n)\) law for every observable depending only on differences. In particular,

\[
\mathfrak m_{4,N}
=\frac1{Z_N}\int W_N
\sec^4\frac{\theta_1-\theta_2}{2}\,d\lambda^{\otimes N}.
\tag{4}
\]

## Uniform arc trial

Choose

\[
a=\arcsin\frac13,
\qquad
e_0=\log\left[\frac19\left(\frac89\right)^8\right]-3
=24\log2-18\log3-3.
\tag{5}
\]

Take two independent angles uniform on \([-a,a]\), and write their difference as \(D\). Direct integration of the triangular difference density gives

\[
\mathbb E\log|D|=\log(2a)-\frac32.
\]

For \(|D|\le2a\),

\[
\sin\frac{|D|}{2}
\ge\frac{\sin a}{a}\frac{|D|}{2},
\qquad
\left|\cos\frac D2\right|\ge\cos a.
\]

Consequently,

\[
\mathbb E\log\phi(D)
\ge2\log\sin a+16\log\cos a-3=e_0.
\tag{6}
\]

Restrict the integral (3) to the product arc, and apply Jensen's inequality to the product uniform probability law there. Since the normalized circle mass of the arc is \(a/\pi\),

\[
\boxed{
Z_n\ge\left(\frac a\pi\right)^n
\exp\left[\frac{n(n-1)}2e_0\right].
}
\tag{7}
\]

This is only a lower bound on the full partition integral; no conditioning is imposed on the final law.

## Poisson insertion

For \(0<r<1\), let

\[
P_r(\theta)=\frac{1-r^2}{1-2r\cos\theta+r^2}
\]

be the Poisson density relative to \(\lambda\). For a fixed configuration of \(n\) angles, introduce the probability density

\[
q_r(\theta)=\frac1n\sum_{i=1}^nP_r(\theta-\theta_i),
\qquad
q_r(\theta)\le\frac{1+r}{1-r}.
\tag{8}
\]

The one-particle insertion integral is

\[
I_n(\theta_1,\ldots,\theta_n)
=\int\prod_{j=1}^n\phi(\theta-\theta_j)\,\lambda(d\theta).
\]

Write \(f(\theta)=\prod_j\phi(\theta-\theta_j)\). Jensen's inequality with respect to \(q_r\lambda\) gives

\[
\begin{aligned}
\log I_n
&=\log\mathbb E_{q_r\lambda}\frac{f}{q_r}\\
&\ge\mathbb E_{q_r\lambda}\log f
-\mathbb E_{q_r\lambda}\log q_r\\
&\ge\mathbb E_{q_r\lambda}\log f
-\log\frac{1+r}{1-r}.
\end{aligned}
\tag{9}
\]

The Poisson convolution identities are

\[
\begin{aligned}
P_r*\log|1-e^{i\theta}|
&=\log|1-re^{i\theta}|,\\
P_r*\log|1+e^{i\theta}|
&=\log|1+re^{i\theta}|.
\end{aligned}
\tag{10}
\]

They follow directly from the absolutely convergent Fourier series after Poisson damping. For \(|z|=1\),

\[
|1\pm rz|^2=r|1\pm z|^2+(1-r)^2
\ge r|1\pm z|^2.
\]

Using \(\log\phi(\delta)=2\log|1-e^{i\delta}|+16\log|1+e^{i\delta}|-18\log2\), equations (10) give

\[
(P_r*\log\phi)(\delta)
\ge\log\phi(\delta)+9\log r.
\tag{11}
\]

For the diagonal term, retain its exact finite value:

\[
(P_r*\log\phi)(0)
=2\log(1-r)+16\log(1+r)-18\log2.
\tag{12}
\]

Average (11) over the \(n(n-1)\) off-diagonal terms in (8), and use (12) for the \(n\) diagonal terms. Each edge of \(W_n\) is counted twice. Substitution into (9) yields the pointwise insertion inequality

\[
\boxed{
I_n\ge
\frac{(1-r)^3(1+r)^{15}}{2^{18}}
r^{9(n-1)}W_n^{2/n}.
}
\tag{13}
\]

All logarithms used here are integrable; their zero sets have measure zero. The inequality extends trivially at configurations where \(W_n=0\).

Multiply (13) by \(W_n\) and integrate. Since \(\lambda^{\otimes n}\) is a probability measure, Jensen's inequality for the power \(1+2/n\) gives

\[
\int W_n^{1+2/n}\,d\lambda^{\otimes n}
\ge Z_n^{1+2/n}.
\]

Hence

\[
\frac{Z_{n+1}}{Z_n}
\ge\frac{(1-r)^3(1+r)^{15}}{2^{18}}
r^{9(n-1)}Z_n^{2/n}.
\tag{14}
\]

Now choose \(r=n/(n+1)\), valid for every \(n\ge1\). Then

\[
1-r=\frac1{n+1},
\qquad 1+r\ge\frac32,
\qquad r^{n-1}\ge e^{-1}.
\]

Combining (7) and (14), define the rank-independent positive constant

\[
K=\left(\frac a\pi\right)^2
\frac{(3/2)^{15}}{2^{18}}e^{-9}.
\tag{15}
\]

The insertion ratio obeys

\[
\boxed{
\frac{Z_{n+1}}{Z_n}
\ge K(n+1)^{-3}e^{(n-1)e_0},
\qquad n\ge1.
}
\tag{16}
\]

In particular,

\[
\boxed{
\frac{Z_{n+2}}{Z_n}
\ge K^2[(n+1)(n+2)]^{-3}e^{(2n-1)e_0}.
}
\tag{17}
\]

## Antipodal suppression

Fix \(\epsilon=1/200\), and consider the event

\[
\mathcal B_\epsilon
=\left\{\left|\cos\frac{\theta_1-\theta_2}{2}\right|\le\epsilon\right\}.
\]

For any third angle, put

\[
\alpha=\frac{\theta_1-\theta_k}{2},
\qquad
\beta=\frac{\theta_2-\theta_k}{2},
\qquad
c=\cos(\alpha-\beta),
\qquad u=\cos(\alpha+\beta).
\]

The product-to-sum formulas give the exact expression

\[
\begin{aligned}
\phi(\theta_1-\theta_k)\phi(\theta_2-\theta_k)
&=(\sin\alpha\sin\beta)^2
(\cos\alpha\cos\beta)^{16}\\
&=2^{-18}|c-u|^2|c+u|^{16}.
\end{aligned}
\tag{18}
\]

On \(\mathcal B_\epsilon\), \(|c|\le\epsilon\) and \(|u|\le1\), so

\[
\phi(\theta_1-\theta_k)\phi(\theta_2-\theta_k)
\le c_\epsilon,
\qquad
c_\epsilon=\left(\frac{1+\epsilon}{2}\right)^{18}.
\tag{19}
\]

The distinguished pair factor after insertion of the observable is

\[
\phi(\theta_1-\theta_2)
\sec^4\frac{\theta_1-\theta_2}{2}
=\sin^2\frac{\theta_1-\theta_2}{2}
\cos^{12}\frac{\theta_1-\theta_2}{2}
\le1.
\]

Consequently, writing \(n=N-2\), deleting the two selected angles gives the full integral estimate

\[
\int_{\mathcal B_\epsilon}W_N
\sec^4\frac{\theta_1-\theta_2}{2}\,d\lambda^{\otimes N}
\le c_\epsilon^n Z_n.
\tag{20}
\]

The strict gap needed to compare (20) with (17) is

\[
q:=c_\epsilon e^{-2e_0}<1.
\tag{21}
\]

It can be checked without a numerical approximation. From (5),

\[
e_0+9\log2=3\log\frac{2048}{729e},
\qquad
q=\left[\left(\frac{201}{200}\right)^3\frac{729e}{2048}\right]^6.
\]

The elementary bound \(e<11/4\) gives

\[
\left(\frac{201}{200}\right)^3\frac{729e}{2048}
<\frac{8019\cdot201^3}{8192\cdot200^3}
=\frac{65119099419}{65536000000}<1.
\tag{22}
\]

For orientation, \(e_0\approx-6.13949\) and \(q\approx0.898\); the proof uses the strict rational comparison (22).

## Uniform moment consequence

On the complement of \(\mathcal B_\epsilon\), the observable is at most \(\epsilon^{-4}\). On \(\mathcal B_\epsilon\), combine (17), (20), and (21). For \(N\ge3\), with \(n=N-2\ge1\),

\[
\boxed{
\mathfrak m_{4,N}
\le\epsilon^{-4}
+K^{-2}e^{e_0}[(n+1)(n+2)]^3q^n.
}
\tag{23}
\]

The second term is uniformly bounded because \(q<1\). One fully explicit constant follows by putting \(b=-\log q>0\), using \([(n+1)(n+2)]^3\le216n^6\), and maximizing \(x^6e^{-bx}\) over \(x>0\):

\[
C_*=
\max\left\{
\frac{96}{65},\;
\epsilon^{-4}
+216K^{-2}e^{e_0}\left(\frac6{eb}\right)^6
\right\}.
\tag{24}
\]

The remaining rank-two value is the elementary beta integral \(\mathfrak m_{4,2}=96/65\). Equations (23)–(24) prove \(\mathfrak m_{4,N}\le C_*\) for every \(N\ge2\), establishing (1).

The exact root reduction now yields

\[
\boxed{
\operatorname{Var}_s(A_N)
\le\frac{504}{5}C_*(N^2-1).
}
\tag{25}
\]

Combined with the established lower bound,

\[
\frac{2688}{25}(N^2-1)+\frac{63}{5}(N-1)
\le\operatorname{Var}_s(A_N)
\le\frac{504}{5}C_*(N^2-1).
\tag{26}
\]

Thus the actual variance has the extensive order \(\Theta(N^2)\). In the normalized singlet trace, the exact means and variance relation also improve the concentration rates to

\[
\tau_s\!\left[\left(\frac{A_N}{N^2}+\frac{51}{5}\right)^2\right]
=O(N^{-2}),
\qquad
\tau_s\!\left[\left(\frac{C_+}{N^3}-\frac{16}{15}\right)^2\right]
=O(N^{-2}).
\tag{27}
\]

The argument does not identify a limit of \(\operatorname{Var}_s(A_N)/(N^2-1)\), or provide the higher-cumulant and exponential-tail estimates needed for a fixed-source pressure limit.

## Pair integrability threshold

The same comparison gives the stronger statement

\[
\boxed{
\sup_{N\ge2}
\mathbb E_{\nu_N}
\left|\sec\frac{\theta_1-\theta_2}{2}\right|^p<\infty,
\qquad 0\le p<17.
}
\tag{28}
\]

Only the distinguished pair factor in (20) changes. Its full scalar integral is

\[
J_p
=\int\sin^2(\delta/2)|\cos(\delta/2)|^{16-p}\,\lambda(d\delta)
=\frac1\pi B\!\left(\frac32,\frac{17-p}{2}\right)<\infty.
\]

Thus the right-hand side of (20) is replaced by \(J_pc_\epsilon^nZ_n\), while the bound outside the antipodal window becomes \(\epsilon^{-p}\). The same polynomial-times-geometric estimate proves (28). The rank-two moment is the finite beta ratio

\[
\frac{B(3/2,(17-p)/2)}{B(3/2,17/2)}.
\]

The threshold is sharp for every fixed \(N\ge2\). Near a generic antipodal wall, all remaining factors are nonzero and the transverse density behaves as \(|t|^{16}\). The insertion of \(|\sec x_{12}|^p\) changes it to \(|t|^{16-p}\), whose one-dimensional integral diverges for \(p\ge17\).
