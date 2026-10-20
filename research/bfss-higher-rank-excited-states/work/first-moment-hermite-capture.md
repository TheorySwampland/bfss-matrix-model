# First moment Hermite capture

Date: 2026-10-20. Batch: 069. Status: an explicit conversion from the first physical position moment to an exhaustive finite Hermite observation. It reduces the required quantitative eigenstate bootstrap to its first half-step. It does not evaluate that physical moment constant.

The unit [entry](../ENTRY.md) was read fully. The accepted input is the first half-step of [fixed-rank inherited threshold moment](fixed-rank-inherited-threshold-moment.md), with the actual weighted source in [fixed-rank weighted current source](fixed-rank-weighted-current-source.md). The observation and moment certificate are those of [physical Gaussian moment certificate](physical-gaussian-moment-certificate.md). The proof below supplies explicit new oscillator and Yukawa constants; no numerical spectrum or old certificate was rerun.

## Result

Write \(d=9(n^2-1)\), \(r=|X|\), and

$$
H=-\tfrac12\Delta+V_4+V_F,\qquad
V_4\ge0,\qquad
\|V_F(X)\|\le c_n r.
\tag{1}
$$

Suppose the one number \(B\) satisfies

$$
\langle\psi,r\psi\rangle\le B,\qquad
H\psi=E\psi,\quad 0\le E\le M,\quad\|\psi\|=1.
\tag{2}
$$

A bound for \(\langle\psi,\langle X\rangle\psi\rangle\) is sufficient. In particular, the exponent-\(1/2\) eigenstate moment theorem supplies the required kind of input. The stronger bound on \(\|r\psi\|\) used by the earlier oscillator-energy argument is unnecessary for this conversion.

Let

$$
\mathcal L_\omega=\tfrac12(-\Delta+\omega^2r^2)
=\omega(\mathcal N+d/2),\qquad
\Pi_L^\omega=\mathbf1_{\{\mathcal N\le L\}},
\qquad
a_d=\frac{2\sqrt2}{3\sqrt\pi}d^{1/4}.
\tag{3}
$$

Then every vector in (2) obeys the explicit bound

$$
\boxed{
\|(1-\Pi_L^\omega)\psi\|^2
\le
\frac{
\sqrt{(M+c_nB)/\omega}
+B\sqrt{\omega/2}+a_d
}{
\sqrt{L+1+d/2}
}.
}
\tag{4}
$$

The projection commutes with gauge transformations and ordinary rotations. Since \(\psi\) is physical, its projection onto the physical part of \(\operatorname{Ran}\Pi_L^\omega\) is exactly \(\Pi_L^\omega\psi\).

Thus, for \(0<\kappa<1\), any integer \(L\ge0\) satisfying

$$
L+1+d/2\ge
\frac{
\bigl[\sqrt{(M+c_nB)/\omega}
+B\sqrt{\omega/2}+a_d\bigr]^2
}{(1-\kappa)^2}
\tag{5}
$$

gives the exhaustive capture inequality
\(\|\Pi_L^\omega\psi\|^2\ge\kappa\).
It holds for every normalized vector in each entire eigenspace in the band, including degenerate superpositions at the same energy. No mixed-energy moment bound is presumed.

For \(B>0\), the optimal width in this explicit estimate is

$$
\omega_*=\frac{\sqrt{2(M+c_nB)}}{B},
\qquad
L+1+d/2\ge
\frac{
\bigl[2^{3/4}B^{1/2}(M+c_nB)^{1/4}+a_d\bigr]^2
}{(1-\kappa)^2}.
\tag{6}
$$

A rational nearby width can instead be inserted directly in (5). The resulting observation is the same full polynomial-Gaussian frame to which the exact scalar and matrix moment certificates already apply.

## Explicit Yukawa bound

In the stated BFSS normalization, let \(g=n^2-1\) and write

$$
V_F=\frac i2\theta^t A_X\theta,\qquad
A_X=\sum_{a,I}X_I^a F_a\otimes\Gamma^I,\qquad
\{\theta_\mu,\theta_\nu\}=\delta_{\mu\nu}.
\tag{7}
$$

Here \(A_X\) is a real skew matrix of size \(16g\). The color and spin traces are
\(\operatorname{tr}(F_a^tF_b)=2n\delta_{ab}\) and
\(\operatorname{tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}\), so

$$
\|A_X\|_{\mathrm{HS}}^2=32n r^2.
\tag{8}
$$

If the positive skew singular values are \(\lambda_1,\ldots,\lambda_{8g}\), the quadratic Majorana operator has norm
\(\frac12\sum_j\lambda_j=\frac14\operatorname{tr}|A_X|\).
The finite matrix trace inequality therefore gives the explicit ambient bound

$$
\boxed{
\|V_F(X)\|
\le\frac14\sqrt{16g}\,\|A_X\|_{\mathrm{HS}}
=4\sqrt{2n(n^2-1)}\,r.
}
\tag{9}
$$

Restriction to the physical space does not increase this norm. Hence one can take
\(c_3=16\sqrt3\) at rank three. This is a coarse bound for the entire fermion fiber, not a value measured in a chosen Gaussian seed.

## Fractional oscillator inequality

The needed operator estimate is the quadratic-form inequality

$$
\boxed{
\mathcal L_\omega^{1/2}
\le
\left(-\tfrac12\Delta\right)^{1/2}
+\frac{\omega r}{\sqrt2}
+a_d\sqrt\omega.
}
\tag{10}
$$

It is valid componentwise with an arbitrary Hilbert fiber. A direct heat-kernel proof gives all constants.

Let \(K_t^\omega(x,y)\) be the positive Mehler kernel of \(e^{-t\mathcal L_\omega}\), and let \(K_t^0\) be the free heat kernel. Its explicit formula gives

$$
0<K_t^\omega(x,y)\le K_t^0(x,y),\qquad
\int K_t^\omega(x,y)\,dy
=[\cosh(\omega t)]^{-d/2}
\exp\!\left[-\tfrac\omega2\tanh(\omega t)\,r^2\right].
\tag{11}
$$

For completeness, the pointwise domination also follows immediately by rewriting the Mehler exponent in \(x-y\) and \(x+y\): its coefficient of \(|x-y|^2\) is \(\omega\coth(\omega t/2)/4\ge1/(2t)\), its other coefficient is nonnegative, and its prefactor is no larger than the free prefactor.

For a compactly supported smooth vector \(u\), the exact symmetric-kernel decomposition is

$$
\begin{aligned}
\langle u,(1-e^{-t\mathcal L_\omega})u\rangle
={}&\frac12\iint K_t^\omega(x,y)\|u(x)-u(y)\|^2\,dx\,dy\\
&+\int
\left[1-\int K_t^\omega(x,y)\,dy\right]\|u(x)\|^2\,dx.
\end{aligned}
\tag{12}
$$

The first term is at most
\(\langle u,(1-e^{t\Delta/2})u\rangle\).
Using \(\tanh(\omega t)\le\omega t\), the multiplier in the second term is at most

$$
\left[1-e^{-t\omega^2r^2/2}\right]
+\left[1-\cosh(\omega t)^{-d/2}\right].
\tag{13}
$$

Integrate (12) against \(t^{-3/2}/(2\sqrt\pi)\). The identity
\(\sqrt a=(2\sqrt\pi)^{-1}\int_0^\infty(1-e^{-ta})t^{-3/2}\,dt\)
handles the first two terms in (13). For the remaining scalar term use

$$
1-\cosh(s)^{-d/2}
\le\min\{1,ds^2/4\},
\qquad
\frac1{2\sqrt\pi}\int_0^\infty
\min\{1,ds^2/4\}\frac{ds}{s^{3/2}}
=a_d.
\tag{14}
$$

The inequality follows from
\(\log\cosh s\le s^2/2\) and \(1-e^{-v}\le v\).
The integral is split at \(s=2/\sqrt d\).
This proves (10) on the compact core. Approximation and the closed positive forms extend it to any vector for which the right side is finite.

## Eigenstate conversion

The physical eigenvalue identity with radial cutoffs, the integrable linear Yukawa bound, and \(V_4\ge0\) imply

$$
\left\langle\psi,-\tfrac12\Delta\psi\right\rangle
\le M+c_nB.
\tag{15}
$$

In this passage one first retains the nonnegative quartic integral; the cutoff gradient errors vanish. This also proves that the kinetic quadratic form is finite. Scalar Jensen for the spectral measure of the kinetic operator now gives

$$
\left\langle\psi,
\left(-\tfrac12\Delta\right)^{1/2}\psi
\right\rangle
\le\sqrt{M+c_nB}.
\tag{16}
$$

Insert (2) and (16) in (10). On the complement of \(\Pi_L^\omega\),
\(\mathcal L_\omega^{1/2}\ge
\sqrt{\omega(L+1+d/2)}\).
This proves (4), and the elementary width minimization proves (6).

At rank three the completely explicit conversion is therefore

$$
\boxed{
L+37\ge
\frac{
\left[
2^{3/4}B^{1/2}(M+16\sqrt3\,B)^{1/4}
+\frac{2\sqrt2}{3\sqrt\pi}72^{1/4}
\right]^2
}{(1-\kappa)^2}.
}
\tag{17}
$$

For example one may set \(M=1\) and \(\kappa=1/2\) in this formula once a certified physical first-moment value \(B\) on that band is available. The formula does not supply that value.

## Quantitative target

The earlier capture construction used an upper bound for \(\|r\psi\|\), corresponding to exponent \(1\) in the eigenstate moment theorem. Equations (4)–(17) need only exponent \(1/2\). Thus only the first application of the degree-five cluster current and its physical source budget needs to be made numerical for this route. The second weighted bootstrap and its additional cutoff and source constants can be omitted.

The remaining input is a certified numerical \(B\) from that first physical current step. The complete-child division constants and the ordinary-character moment computations do not by themselves supply it. This note provides an explicit exhaustive-frame conversion and a smaller analytic target, but no evaluated full BFSS capture fraction or positive-point exclusion.
