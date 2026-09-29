# Uniform correlated variational bound

This note turns the negative initial Yukawa slope into a finite-parameter, rank-uniform energy improvement. It uses a single-matrix specialization of the correlated state in [gibbs-trial.md](gibbs-trial.md). The exact fermion geometry and kinetic estimate are derived in [single-matrix-algebra.md](single-matrix-algebra.md) and independently checked in [correlated-review.md](correlated-review.md). The result is a ground-energy upper bound, not a thermal-energy upper bound or a proof of any requested limit.

## State

Write \(d=N^2-1\), \(X=X_1\), and \(R^2=\operatorname{Tr}X^2\). With the same real fermion complex structure \(J=\Gamma^1\Gamma^2\), let

\[
\Psi_{\tau,\omega}(x)
=Z_{\tau,\omega}^{-1/2}
 e^{-\tau F_1(X)/2}\phi_\omega(x)|0_J\rangle,
\qquad
\phi_\omega(x)\propto e^{-N\omega r^2/2}.
\tag{1}
\]

Here \(F_1\) is the \(I=1\) summand of the original Yukawa operator, \(\omega>0\), and \(\tau\geq0\). This is a gauge singlet because the vacuum and the oscillator are singlets and the exponent is gauge covariant. At every finite rank it is in the Hamiltonian form domain for all finite \(\tau\). No modification of the Hamiltonian or trace is made.

For the eigenvalues \(\lambda_i\) of \(X\), the exact squared fermion norm is

\[
W_\tau(X)
=\prod_{i<j}\cosh\bigl(\tau(\lambda_i-\lambda_j)\bigr)^8,
\qquad
L_\tau(X)=\log W_\tau(X).
\tag{2}
\]

Let \(\gamma_\omega\) be the centered Gaussian measure on traceless Hermitian matrices with density proportional to \(e^{-N\omega\operatorname{Tr}X^2}\), and set

\[
Z_{\tau,\omega}=\mathbb E_{\gamma_\omega}W_\tau,
\qquad
d\rho_\tau=Z_{\tau,\omega}^{-1}W_\tau\,d\gamma_\omega.
\tag{3}
\]

The other eight matrices retain their independent Gaussian distributions. Unless stated otherwise, expectations below are in (1).

## Radius

The identity \(\sum_{i<j}(\lambda_i-\lambda_j)^2=N\operatorname{Tr}X^2\) gives

\[
0\leq L_\tau(X)\leq4\tau^2NR^2,
\qquad
0\leq X\cdot\nabla L_\tau(X)
=8\sum_{i<j}\tau(\lambda_i-\lambda_j)
\tanh\bigl(\tau(\lambda_i-\lambda_j)\bigr)
\leq8\tau^2NR^2.
\tag{4}
\]

Consequently, for \(4\tau^2<\omega\),

\[
1\leq Z_{\tau,\omega}
\leq(1-4\tau^2/\omega)^{-d/2}.
\tag{5}
\]

Integration by parts under \(\rho_\tau\) yields

\[
d=2N\omega\mathbb E_{\rho_\tau}R^2
-\mathbb E_{\rho_\tau}(X\cdot\nabla L_\tau),
\]

and therefore

\[
\frac{d}{2N\omega}
\leq\mathbb E_{\rho_\tau}R^2
\leq\frac{d}{2N(\omega-4\tau^2)}.
\tag{6}
\]

These are normalized moment estimates. They do not obtain a numerator bound and then divide only by \(Z\geq1\), which would introduce an exponential loss in \(d\).

## Yukawa gain

For all real \(z\),

\[
\log\cosh z\geq z^2/2-z^4/12.
\tag{7}
\]

One proof differentiates the difference: for \(z\geq0\), the derivative of \(\tanh z-z+z^3/3\) is \(z^2-\tanh^2z\geq0\), and both functions vanish at zero. Evenness handles negative \(z\).

Writing \(v=(2N\omega)^{-1}\), direct Gaussian contraction gives

\[
\begin{aligned}
\mathbb E_\gamma R^2&=dv,\\
\mathbb E_\gamma(R^2)^2&=d(d+2)v^2,\\
\mathbb E_\gamma\operatorname{Tr}X^4
&=(2N^3-5N+3/N)v^2.
\end{aligned}
\tag{8}
\]

Since \(\operatorname{Tr}X=0\),

\[
\sum_{i<j}(\lambda_i-\lambda_j)^4
=N\operatorname{Tr}X^4+3(\operatorname{Tr}X^2)^2,
\quad
\mathbb E_\gamma\sum_{i<j}(\lambda_i-\lambda_j)^4
=\frac{5d}{4\omega^2}.
\tag{9}
\]

Jensen's inequality and (7) now imply

\[
\log Z_{\tau,\omega}
\geq\mathbb E_\gamma L_\tau
\geq\frac{2d\tau^2}{\omega}
-\frac{5d\tau^4}{6\omega^2}.
\tag{10}
\]

The function \(\ell(\tau)=\log Z_{\tau,\omega}\) is even and convex: \(Z\) is the moment-generating function of the spectral measure of \(-F_1(X)\), also averaged over \(\gamma_\omega\). As \(\ell(0)=0\), \(\ell'(\tau)\geq\ell(\tau)/\tau\) for \(\tau>0\). The other Yukawa summands have zero expectation by oddness in their independent Gaussian matrix. Thus

\[
\langle F\rangle=-\ell'(\tau)
\leq-\frac{2d\tau}{\omega}
+\frac{5d\tau^3}{6\omega^2}.
\tag{11}
\]

The exact initial derivative is \(-4d/\omega\). Inequality (11) deliberately sacrifices a factor of two to obtain a simple bound on a rank-independent interval.

## Kinetic and bosonic cost

For clarity, the essential geometric input from [single-matrix-algebra.md](single-matrix-algebra.md) is

\[
\langle T\rangle
=\frac{9d\omega}{4}
-\frac{1}{8N}\mathbb E_{\rho_\tau}\Delta L_\tau
+\frac{1}{2N}\mathbb E_{\rho_\tau}\sum_a
\|\partial_a u_\tau\|^2
\leq\frac{9d\omega}{4},
\tag{12}
\]

where \(u_\tau=W_\tau^{-1/2}e^{-\tau F_1/2}|0_J\rangle\). The normalized fermion vector can be chosen globally real, so its Berry connection vanishes. Its derivative metric obeys \(\|\partial_Yu_\tau\|^2\leq\frac14\operatorname{Hess}L_\tau(Y,Y)\); this cancels the negative term in (12). This is an exact inequality, not a small-\(\tau\) expansion.

The quartic potential has 56 ordered pairs involving only the other eight matrices, and 16 ordered pairs involving \(X\). The Gaussian identity

\[
\mathbb E_Y[-\operatorname{Tr}[X,Y]^2]=\frac{\operatorname{Tr}X^2}{\omega}
\]

therefore gives

\[
\langle V\rangle
=\frac{7d}{\omega^2}
+\frac{4N}{\omega}\mathbb E_{\rho_\tau}R^2,
\qquad
\langle M\rangle
=\frac{2dm^2}{\omega}
+\frac{Nm^2}{2}\mathbb E_{\rho_\tau}R^2.
\tag{13}
\]

Combine (6), (11), (12), and (13). With

\[
c_m(\omega)=\frac94\left(\omega+\frac{m^2}{\omega}\right)
+\frac9{\omega^2},
\]

the result is

\[
\boxed{
\frac{\langle\Psi_{\tau,\omega},H_{N,m}\Psi_{\tau,\omega}\rangle}{d}
\leq c_m(\omega)
-\frac{2\tau}{\omega}
+\frac{5\tau^3}{6\omega^2}
+\frac{\tau^2}{\omega-4\tau^2}
\left(\frac8{\omega^2}+\frac{m^2}{\omega}\right)
}
\quad(0<\tau<\sqrt\omega/2).
\tag{14}
\]

Every constant is independent of rank. For any fixed \(m\) and \(\omega\), the negative linear term beats the quadratic cost on a rank-independent interval.

There is a sharper combination that keeps the shared radius response in the positive and negative terms. The exact radial identity is

\[
\mathbb E_{\rho_\tau}R^2
=\frac{d+\tau\ell'(\tau)}{2N\omega}.
\tag{14a}
\]

Unlike its upper estimate (6), (14a) holds for every finite \(\tau\): the original product of coshes grows at most exponentially in \(R\), so the Gaussian integration by parts remains valid. Substitution in (13), followed by (12), gives

\[
\frac{\langle H_{N,m}\rangle}{d}
\leq c_m(\omega)
-\left[1-\tau\left(\frac2{\omega^2}+\frac{m^2}{4\omega}\right)\right]
\frac{\ell'(\tau)}d.
\tag{14b}
\]

Whenever the bracket is nonnegative, (11) implies the all-rank bound

\[
\boxed{
\frac{\langle H_{N,m}\rangle}{d}
\leq c_m(\omega)
-\left[1-\tau\left(\frac2{\omega^2}+\frac{m^2}{4\omega}\right)\right]
\left(\frac{2\tau}{\omega}-\frac{5\tau^3}{6\omega^2}\right).
}
\tag{14c}
\]

No restriction \(4\tau^2<\omega\) is needed for (14c). The Yukawa secant argument and the kinetic inequality hold for all finite parameters.

## Explicit consequence

At \(\omega=2\) and \(\tau=2/3\), (14c) gives, for \(0\leq m\leq\sqrt8\),

\[
\boxed{
\frac{\inf\sigma(H_{N,m}|_{\mathrm{singlet}})}{N^2}
\leq\left(1-\frac1{N^2}\right)
\left(\frac{6169}{972}+\frac{2285}{1944}m^2\right).
}
\tag{15}
\]

The constant term is \(6.34670781893\ldots\). Relative to the earlier \(\omega=2\) Gaussian bound \(27/4+9m^2/8\), the improvement per \(d\) is

\[
\frac{98}{243}-\frac{49m^2}{972},
\]

which is at least \(343/972=0.35288065844\ldots\) for \(0<m\leq1\). The variational principle also yields the original singlet pressure lower bound

\[
\frac1{N^2}\log\operatorname{Tr}_{\rm singlet}e^{-\beta H_{N,m}}
\geq-\beta\left(1-\frac1{N^2}\right)
\left(\frac{6169}{972}+\frac{2285}{1944}m^2\right).
\tag{16}
\]

There is only one trial vector here, so (16) includes no positive entropy-density term. The threshold in (15) stays positive as \(m\downarrow0\). Neither this result nor its combination with the existing vacuum floor proves a vanishing planar vacuum energy, low-energy exponential multiplicity, finite regulator removal, or the required low-temperature law. The improvement nevertheless closes the finite-parameter uniformity gap for an explicit correlated specialization.
