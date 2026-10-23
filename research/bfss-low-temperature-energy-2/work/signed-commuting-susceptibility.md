# Signed commuting susceptibility

The weak nearest-commuting current has an exact temperature derivative in the original physical Gibbs state. Differentiating both the KMS multiplier and its Gibbs weights produces an equal-time source term minus an energy-centered spectral term. The temperature-independent scalar contact cancels exactly. The remaining quantity is a covariance of the complete weak current with the physical energy; no rank-uniform mass-integrable bound on that covariance is proved here.

The [entry](../ENTRY.md) was read in full. The inputs are the actual [supercharge Ward identity](supercharge-mass-response.md), the [weak commuting-probe reduction](commuting-probe-reduction.md), and the [nearest commuting projection](nearest-commuting-projection.md). Every trace below is the ordinary physical singlet trace, at finite rank and positive squared mass. There is no auxiliary oscillator Hamiltonian or change of infrared prescription.

## Actual spectral identity

Fix \(N,s>0\), put \(H=H_s=Q_\alpha^2+sW\), and vary only \(\beta>0\). Write

\[
\rho_\beta=Z_\beta^{-1}e^{-\beta H},\qquad
U_\beta=\langle H\rangle_\beta,\qquad
A_\alpha=C_{X,\alpha},\qquad B_\alpha=C_{C,\alpha}.
\]

Here \(C=\nabla\Phi\) almost everywhere is the nearest commuting field, independent of temperature. Define the symmetrized thermal product and the two commuting spectral superoperators by

\[
\begin{aligned}
S_\beta(A,B)&=\frac12\operatorname{Tr}\rho_\beta(A^\dagger B+BA^\dagger),\\
\mathcal L B&=[H,B],\\
\mathcal M_\beta B&=\frac12\{H,B\}-U_\beta B.
\end{aligned}
\tag{1}
\]

For an unbounded weak probe, a formula containing \(\mathcal M_\beta B\) below means its displayed spectral pairing. It does not assert that \(HB\) is an operator on the Gibbs eigenvectors.

Set

\[
F_\beta(\omega)=\frac{2\tanh(\beta\omega/2)}{\omega},\qquad
F_\beta(0)=\beta.
\]

The exact Duhamel-to-symmetrized conversion gives

\[
\boxed{
\mathcal K_\beta(C)
=\frac{s}{16N^2}\sum_\alpha
S_\beta\bigl(A_\alpha,F_\beta(\mathcal L)B_\alpha\bigr).
}
\tag{2}
\]

In an energy basis, let \(p_n=e^{-\beta E_n}/Z_\beta\), \(\omega_{nm}=E_n-E_m\), and \(w_{nm}=(p_n+p_m)/2\). The coefficient \(w_{nm}F_\beta(\omega_{nm})\) equals

\[
\frac{p_n-p_m}{E_m-E_n},
\tag{3}
\]

with its continuous equal-energy value. The Ward relation \([H,Q_\alpha]=isA_\alpha\) makes \(A_\alpha\) vanish within each equal-energy subspace. Thus (2) includes no hidden zero-frequency inverse. It also makes no positive-gap assertion for the nonzero frequencies.

## Temperature derivative

The two derivatives that must be kept together are

\[
\begin{aligned}
\partial_\beta F_\beta(\omega)
&=\operatorname{sech}^2(\beta\omega/2),\\
\partial_\beta w_{nm}
&=w_{nm}\left[-\left(\frac{E_n+E_m}{2}-U_\beta\right)
+\frac{\omega_{nm}}2\tanh\frac{\beta\omega_{nm}}2\right].
\end{aligned}
\tag{4}
\]

Their frequency terms combine as \(\operatorname{sech}^2+\tanh^2=1\). Consequently

\[
\boxed{
\partial_\beta\mathcal K_\beta(C)
=\frac{s}{16N^2}\sum_\alpha
S_\beta\left(A_\alpha,
\left[1-F_\beta(\mathcal L)\mathcal M_\beta\right]B_\alpha\right).
}
\tag{5}
\]

Keeping only the derivative of \(F_\beta\) would omit the response of the actual Gibbs state and would not give (5).

The nearest-point cone identity is \(X\cdot C=|C|^2\). The CAR therefore imply, for every spinor index,

\[
\frac12\{A_\alpha,B_\alpha\}
=\frac N2X\cdot C=W_C.
\]

Thus (5) also reads

\[
\boxed{
\frac{\partial_\beta\mathcal K_\beta(C)}s
=\frac{\langle W_C\rangle_\beta}{N^2}
-\frac1{16N^2}\sum_\alpha
S_\beta\left(A_\alpha,
F_\beta(\mathcal L)\mathcal M_\beta B_\alpha\right).
}
\tag{6}
\]

The first term in (6) is an equal-time source moment. It is not a temperature-independent scalar contact. An estimate of the signed response must retain its cancellation with the second term.

## Weak covariance and positive-mass justification

For each normalized energy eigenvector, define the real quadratic-form diagonal

\[
j_n(C)=\frac{i}{16N^2}\sum_\alpha
\left(\langle Q_\alpha n,B_\alpha n\rangle
-\langle B_\alpha n,Q_\alpha n\rangle\right).
\tag{7}
\]

This needs \(Q_\alpha|n\rangle\) and \(B_\alpha|n\rangle\) in \(L^2\), not a domain for the separate products \(Q_\alpha B_\alpha\) and \(HB_\alpha\). Since \(Q_\alpha^2\le H\), \(B_\alpha^2=W_C\le W\), and \(sW\le H\) as forms,

\[
\boxed{|j_n(C)|\le\frac{2E_n}{N^2\sqrt s}.}
\tag{8}
\]

Let \(\mathfrak j_C\) be the function of \(H\) whose value on each energy eigenspace is the average of (7) over an orthonormal basis of that eigenspace. This removes any basis dependence inside degeneracies. The full Ward identity and absolute convergence of the quadratic-form sums give

\[
\mathcal K_\beta(C)=\langle\mathfrak j_C\rangle_\beta,
\qquad
\boxed{
\partial_\beta\mathcal K_\beta(C)
=-\operatorname{Cov}_\beta(H,\mathfrak j_C).
}
\tag{9}
\]

The observable \(\mathfrak j_C\) is independent of temperature. Equation (8) and finite positive-mass heat traces with energy moments justify differentiation of the spectral sum on every compact positive temperature interval. In particular,

\[
\boxed{
\frac{\mathcal K_\beta(C)-\mathcal K_{\beta_*}(C)}s
=-\frac1s\int_{\beta_*}^{\beta}
\operatorname{Cov}_b(H,\mathfrak j_C)\,db.
}
\tag{10}
\]

There is also direct thermal domination for the multiplier in (5). Put

\[
G_{nm}=1-F_\beta(\omega_{nm})
\left(\frac{E_n+E_m}{2}-U_\beta\right),\qquad
f_n=1+\beta|E_n-U_\beta|.
\]

Then

\[
(p_n+p_m)|G_{nm}|\le p_nf_n+p_mf_m.
\tag{11}
\]

To see this, order the two energies as \(e,e+d\), and put \(z=\beta d\), \(q=e^{-z}\), \(a=\beta(e-U_\beta)\), \(h=(1-q)/z\). The left side, after division by the lower-energy probability, is \(|2q-2ah|\). Use \(2h\le1+q\), \(|a+z|\ge|a|-z\), and \(q(1+z)\le1\); the case \(d=0\) follows by continuity. Weighted Cauchy–Schwarz now proves

\[
\begin{aligned}
\frac{|\partial_\beta\mathcal K_\beta(C)|}{s}
&\le\frac1{N^2}
\sqrt{\langle[1+\beta|H-U_\beta|]W\rangle_\beta
\langle[1+\beta|H-U_\beta|]W_C\rangle_\beta}\\
&\le\frac{\langle W\rangle_\beta
+\beta\sqrt{\operatorname{Var}_\beta(H)\langle W^2\rangle_\beta}}{N^2}.
\end{aligned}
\tag{12}
\]

These are finite positive-mass bounds. The recorded radius and energy estimates do not make their right sides mass-integrable or uniformly bounded in rank.

For completeness, let \(C_\delta=\nabla(\eta_\delta*\Phi)\). The bounds \(|C_\delta|\le|X|+\delta\), almost-everywhere convergence, and the established positive-mass polynomial moments imply \(B_{\delta,\alpha}|n\rangle\to B_\alpha|n\rangle\) in \(L^2\). Equation (8), with an additional fixed \(O(\sqrt{NE_n}\,\delta/N^2)\) term and a harmless constant factor, dominates the corresponding form diagonals. Hence both (9) and its temperature derivative pass to the limit by heat-moment domination, locally uniformly in \(\beta>0\) at fixed \(N,s\). Equivalently, \(0\le F_\beta\le\beta\) gives weak-current continuity, and (11) controls its derivative. No uniform derivative bound on the nearest projection is needed.

## Scalar contact cancellation

For a smooth convolved probe, the established complete-current decomposition is

\[
\overline J_\delta
=\frac12\Delta\Phi_\delta+\mathcal A_\delta+\mathcal P_\delta
=\frac{d_c}{2}+\mathcal R_\delta,
\qquad d_c=N^2+8N-9,
\]

where

\[
\mathcal R_\delta
=\frac12(\Delta\Phi_\delta-d_c)
+\mathcal A_\delta+\mathcal P_\delta.
\tag{13}
\]

It follows exactly that

\[
\boxed{
\partial_\beta\mathcal K_\beta(C_\delta)
=-\frac1{N^2}\operatorname{Cov}_\beta(H,\mathcal R_\delta).
}
\tag{14}
\]

The scalar \(d_c/2\) cancels because \(\operatorname{Cov}(H,1)=0\), equivalently because the derivative of the total Gibbs probability is zero. The curvature excess \(\Delta\Phi_\delta-d_c\) is not constant and does not cancel by this argument. Its energy covariance remains coupled to the angular and Yukawa covariances.

Equations (8)–(12) justify the limit of the combined covariance in (14). They do not, by themselves, justify differentiating the three separate nonsmooth remainders or discarding a singular Hessian contribution. The companion [nearest-contact susceptibility](nearest-contact-susceptibility.md) treats the contact geometry separately. No subtraction from the Hamiltonian or energy is involved in (13)–(14).

## Ordered criterion

Let \(I\) be a compact positive inverse-temperature interval containing \(\beta_*\). A concrete sufficient condition is

\[
\boxed{
\sup_{b\in I}\frac{
|\operatorname{Cov}_{N,b,s}(H_s,\mathfrak j_C)|}{s}
\le F_I(s)+\frac{a_{N,I}}s,
\qquad
F_I\in L^1((0,s_*)),\quad a_{N,I}\longrightarrow0.
}
\tag{15}
\]

Equation (10) then bounds the signed weak-current difference by \(|\beta-\beta_*|[F_I(s)+a_{N,I}/s]\). The existing commuting-probe approximation error and equal-time correction are already uniformly mass-integrable, so (15) would imply the [signed mass-response criterion](temperature-ratio.md#signed-mass-response). Integrating between two fixed positive masses and taking rank to infinity first removes the \(a_{N,I}\log(s_2/s_1)\) term, provided the required fixed-mass rank limits exist.

It would also suffice to bound the signed integral in (10) directly; (15) is stronger because it takes an absolute value before the temperature integral. Neither estimate follows from (12), positivity of the nearest-projection Hessian, or cancellation of the scalar contact. The unresolved bound is the energy covariance of the complete current, including its curvature, angular, and Yukawa contributions. The rank limit and exact low-temperature coefficient remain separate unproved requirements.
