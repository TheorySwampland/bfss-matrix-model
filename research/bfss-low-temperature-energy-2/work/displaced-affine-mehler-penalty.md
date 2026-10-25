# Displaced affine Mehler penalty

The local full-fermion heat bound retains a nonnegative displacement penalty that is uniform in the center. For the original unshifted BFSS operator, define

\[
\begin{aligned}
T_B&=(\mathcal L_B^\dagger\mathcal L_B)^{1/2},\\
A_{\tau,B}&=T_B\tanh(\tau T_B/2),\\
\mathcal P_{\tau,L}(B)
&=\inf_{\max_I\|Y_I\|_{\rm op}\le L}
\left\langle B/2+Y,\,
A_{\tau,B}(B/2+Y)\right\rangle.
\end{aligned}
\tag{1}
\]

The inner product is the real Hilbert–Schmidt inner product on the full traceless Hermitian nine-tuple space. Then, for \(\tau=b/2\),

\[
\boxed{
\log\operatorname{Tr}e^{-bH_B^{\Omega,D}}
\le
C(n^2-1)+72bNnL^4+\frac{9NnL^2}{\mathrm e\,b}
-\frac N2\mathcal P_{b/2,L}(B).
}
\tag{2}
\]

Here \(\Omega\) is any open fluctuation domain with \(\max_I\|Y_I\|_{\rm op}<L\), and all \(2^{8(n^2-1)}\) original fermionic states are retained. No term depending positively on \(\|B\|\) is introduced. The proof retains half of the Mehler Gaussian and uses the other half to bound the remaining integral.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new deduction from the complete affine comparison and vacuum floor in [uniform local core heat](uniform-local-core-heat.md); no old proof is being independently reviewed here.

## Operator and affine comparison

Write

\[
\begin{aligned}
[X,Y]_R&=-i[X,Y],\\
(\mathcal L_BY)_{IJ}
&=[B_I,Y_J]_R+[Y_I,B_J]_R,\qquad I<J,\\
C_B&=([B_I,B_J]_R)_{I<J}.
\end{aligned}
\tag{3}
\]

Thus \(C_B=\mathcal L_BB/2\). The actual translated nonlinear operator is

\[
H_B^{\Omega,D}
=-\frac1{2N}\Delta_\Omega^D
+\frac N2\|C_B+\mathcal L_BY+[Y,Y]_R\|^2
+F_n(B+Y).
\tag{4}
\]

The complete-supercharge comparison gives, as Dirichlet quadratic forms,

\[
H_B^{\Omega,D}
\succeq
\frac12 H_{\rm aff,B}^{\Omega,D}-72NnL^4,
\qquad
H_{\rm aff,B}
=-\frac1{2N}\Delta_Y
+\frac N2\|C_B+\mathcal L_BY\|^2+F_n(B).
\tag{5}
\]

Both the bosonic and fermionic affine terms have the coefficient \(1/2\). Translation \(Z=Y+B/2\) turns the affine operator into

\[
H_{\rm lin,B}
=-\frac1{2N}\Delta_Z+\frac N2\|T_BZ\|^2+F_n(B)
\tag{6}
\]

on \(\Omega_Z=B/2+\Omega\). The original fluctuation domain lies in the Hilbert–Schmidt ball of radius

\[
\ell=3\sqrt n\,L.
\tag{7}
\]

Let \(\omega_1,\ldots,\omega_m\ge0\), \(m=9(n^2-1)\), be the eigenvalues of \(T_B\), including its zeros. Put

\[
E_{\rm B}=\frac12\sum_j\omega_j,
\qquad
E_{\rm F}=\min\operatorname{spec}F_n(B).
\tag{8}
\]

The homogeneous complete supercharge square yields the vacuum floor \(E_{\rm B}+E_{\rm F}\ge0\), as in the uniform local theorem. Consequently

\[
\operatorname{Tr}_{\mathscr F_n}e^{-\tau F_n(B)}
\le 2^{8(n^2-1)}e^{\tau E_{\rm B}}.
\tag{9}
\]

This uses the full fermion space, without eliminating gauge or zero-frequency coordinates.

## Retained Mehler Gaussian

In a real frequency coordinate, the scalar full-line Mehler diagonal is

\[
K_{\tau,\omega}(z,z)
=
\left(\frac{N\omega}{2\pi\sinh(\tau\omega)}\right)^{1/2}
\exp\!\left[-N\omega\tanh(\tau\omega/2)z^2\right].
\tag{10}
\]

At \(\omega=0\), the expression is interpreted by its limit \((N/(2\pi\tau))^{1/2}\). The ground-removed coefficient is

\[
c_{\tau,\omega}
=e^{\tau\omega/2}
\left(\frac{N\omega}{2\pi\sinh(\tau\omega)}\right)^{1/2}
=
\left(\frac{N\omega}{\pi(1-e^{-2\tau\omega})}\right)^{1/2}.
\tag{11}
\]

The scalar Dirichlet kernel is bounded by the full-space scalar kernel, by the killed-path representation. Since \(F_n(B)\) is constant in \(Z\), it commutes with the scalar Dirichlet operator. Equation (9) therefore gives

\[
\operatorname{Tr}e^{-\tau H_{\rm lin,B}^{\Omega_Z,D}}
\le
2^{8(n^2-1)}
\left(\prod_jc_{\tau,\omega_j}\right)
\int_{\Omega_Z}
\exp[-N\langle Z,A_{\tau,B}Z\rangle]\,dZ.
\tag{12}
\]

For every \(Z\in\Omega_Z\), definition (1) gives
\(\langle Z,A_{\tau,B}Z\rangle\ge\mathcal P_{\tau,L}(B)\). Splitting the exponent into two equal parts yields

\[
\begin{aligned}
\int_{\Omega_Z}e^{-N\langle Z,A_{\tau,B}Z\rangle}\,dZ
&\le
e^{-N\mathcal P_{\tau,L}(B)/2}
\int_{\Omega_Z}e^{-N\langle Z,A_{\tau,B}Z\rangle/2}\,dZ.
\end{aligned}
\tag{13}
\]

The penalty is extracted before any domain enlargement.

Call a mode soft when \(\tau\omega_j\le1\), and let \(k\) be the number of soft modes. The projection of \(\Omega_Z\) onto those coordinates is contained in a \(k\)-ball of radius \(\ell\), with an arbitrary translated center. Enlarge the integration domain to that projected ball times the entire hard-coordinate space.

For each soft mode, (11) gives \(c_{\tau,\omega}\le C\sqrt{N/\tau}\), including \(\omega=0\). Dropping the remaining soft Gaussian and using

\[
\operatorname{vol}B_k(\ell)
\le\left(\frac{2\pi\mathrm e}{k}\right)^{k/2}\ell^k
\tag{14}
\]

bounds the soft contribution by

\[
\exp\!\left[
Ck+\frac k2\log_+\frac{N\ell^2}{\tau k}
\right].
\tag{15}
\]

When \(k=0\), this factor is \(1\).

For a hard mode, its entire residual Gaussian integral is exactly

\[
\begin{aligned}
c_{\tau,\omega}\int_{\mathbb R}
e^{-N\omega\tanh(\tau\omega/2)z^2/2}\,dz
&=\frac{\sqrt2}{1-e^{-\tau\omega}}\\
&\le\frac{\sqrt2}{1-e^{-1}}.
\end{aligned}
\tag{16}
\]

Here the identity follows from
\((1-e^{-2x})\tanh(x/2)=(1-e^{-x})^2\). Hence the extra factor from retaining half of the Gaussian costs only a universal constant per hard coordinate.

Finally,

\[
\sup_{k\ge0}
\frac k2\log_+\frac{N\ell^2}{\tau k}
=\frac{N\ell^2}{2\mathrm e\,\tau}.
\tag{17}
\]

Combining (12)–(17) proves

\[
\boxed{
\log\operatorname{Tr}e^{-\tau H_{\rm lin,B}^{\Omega_Z,D}}
\le C(n^2-1)+\frac{N\ell^2}{2\mathrm e\,\tau}
-\frac N2\mathcal P_{\tau,L}(B).
}
\tag{18}
\]

Min–max applied to (5), with \(\tau=b/2\) and \(\ell^2=9nL^2\), gives (2).

One may extract any fixed fraction \(0<\theta<1\) in (13), producing \(-\theta N\mathcal P_{\tau,L}(B)\). The hard contribution then has the additional logarithmic cost at most \(\frac m2\log(1/(1-\theta))\). Choosing \(\theta=1/2\) fixes a universal constant.

## Curvature lower bound

Set

\[
\omega_{\max}(B)=\|\mathcal L_B\|_{\rm HS\to HS}.
\tag{19}
\]

For \(x\ge0\),

\[
\tanh x\ge\frac{x}{1+x},
\tag{20}
\]

because this is equivalent to \(e^{2x}\ge1+2x\). Spectral calculus therefore gives

\[
A_{\tau,B}
\succeq
\frac{\tau}{2+\tau\omega_{\max}(B)}T_B^2.
\tag{21}
\]

Since \(T_B\) and \(\mathcal L_B\) have the same quadratic norm, (21) implies the exact residual estimate

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge
\frac{\tau}{2+\tau\omega_{\max}(B)}
\inf_{\max_I\|Y_I\|_{\rm op}\le L}
\|C_B+\mathcal L_BY\|^2.
}
\tag{22}
\]

The Hilbert–Schmidt bound (7) then gives

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge
\frac{\tau}{2+\tau\omega_{\max}(B)}
\left(
\|C_B\|-3\sqrt n\,L\,\omega_{\max}(B)
\right)_+^2.
}
\tag{23}
\]

This estimate remains valid when \(\omega_{\max}(B)=0\), in which case \(C_B=0\) and both sides vanish. In particular, whenever

\[
\|C_B\|\ge6\sqrt n\,L\,\omega_{\max}(B),
\tag{24}
\]

the favorable heat exponent obeys

\[
\frac N2\mathcal P_{\tau,L}(B)
\ge
\frac{N\tau\|C_B\|^2}
{8(2+\tau\omega_{\max}(B))}.
\tag{25}
\]

For an optional elementary upper bound on the denominator, put \(b_B^2=\sum_I\|B_I\|_{\rm op}^2\). The commutator inequality and a two-term square bound give

\[
\begin{aligned}
\|\mathcal L_BY\|^2
&\le
8\sum_{I\ne J}\|B_I\|_{\rm op}^2\|Y_J\|_{\rm HS}^2\\
&\le8b_B^2|Y|^2,
\end{aligned}
\qquad
\omega_{\max}(B)\le2\sqrt2\,b_B.
\tag{26}
\]

Equation (23), rather than this optional norm estimate, preserves the actual singular-value scale.

## Scaling and orbit covariance

For a fixed noncommuting \(B_0\), write
\(\kappa_0=\|C_{B_0}\|>0\) and \(\omega_0=\omega_{\max}(B_0)>0\). At \(B=tB_0\), \(t>0\),

\[
C_{tB_0}=t^2C_{B_0},
\qquad
\omega_{\max}(tB_0)=t\omega_0.
\tag{27}
\]

For sufficiently large \(t\), (23) yields

\[
\mathcal P_{\tau,L}(tB_0)
\ge
\frac{\tau t^4\kappa_0^2}
{4(2+\tau t\omega_0)}
\sim
\frac{\kappa_0^2}{4\omega_0}t^3.
\tag{28}
\]

Thus every fixed noncommuting ray has cubic suppression in the local heat exponent. This assertion is not uniform over varying directions \(B_0\).

For a unitary color conjugation \(g\), \(\mathcal L_{gBg^\dagger}\), its functional calculus, and the operator-width domain transform covariantly. Therefore

\[
\mathcal P_{\tau,L}(gBg^\dagger)
=\mathcal P_{\tau,L}(B).
\tag{29}
\]

The penalty is well-defined on gauge orbits. It vanishes for commuting \(B\), since then \(T_BB=0\).

## Limit

Equation (2) provides a genuine local energy penalty, constant along gauge orbits by (29). It does not establish a lower bound for \(\mathcal P_{\tau,L}(B)\) in terms of the distance from \(B\) to the commuting locus. The curvature estimate (23) can become ineffective when \(\|C_B\|\) is small compared with \(\sqrt n\,L\,\omega_{\max}(B)\), even if a proposed residual coordinate is large.

In particular, cubic decay along each fixed noncommuting ray does not supply uniform angular control near increasingly commuting directions. A global conclusion requires an additional weighted-cover argument and geometric control of the exact penalty in (1). No linear coercivity claim is used or inferred here.
