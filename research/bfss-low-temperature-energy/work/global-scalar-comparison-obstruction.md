# Global scalar comparison obstruction

The direct extension of the bounded-transverse Mehler comparison to all transverse amplitudes has an artificial inverse-square mass divergence. Retaining every positive scalar mass and evaluating its oscillator heat kernel exactly cannot remove that divergence. This note identifies the specific comparison operator and proves its leading pressure coefficient, uniformly in rank. It makes no negative-energy or inverse-square pressure claim about BFSS itself.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [bounded transverse comparison](bridge-trace-control.md) were read. The latter supplies the exact one-matrix spectral isometry, collision-core argument, and the finite-fiber heat-trace method used below. The normalization, form-domain, trace, and asymptotic arguments are checked in the [independent review](global-scalar-comparison-review.md).

## Scalar operator

Let \(d=N^2-1\), let \(\mathcal W_N\) be the ordered trace-zero eigenvalue chamber, and put \(D=\operatorname{diag}(\lambda_1,\ldots,\lambda_N)\). Write \(Y=(Y_2,\ldots,Y_9)\in\operatorname{Herm}_0(N)^8\), with its flat Hilbert–Schmidt norm. Define

\[
a_N=\sqrt{32Nd},\qquad
E_B(D)=8\sum_{a<b}(\lambda_b-\lambda_a),
\tag{1}
\]

and the scalar Friedrichs operator on \(L^2(\mathcal W_N\times\mathbb R^{8d})\), with chamber Dirichlet boundary conditions,

\[
\begin{aligned}
L_{N,m}={}&
-\frac{\Delta_\lambda+\Delta_Y}{2N}
+\frac N2\sum_{I=2}^9\|[D,Y_I]\|_{\rm HS}^2
-E_B(D)-a_N|Y|\\
&+\frac{Nm^2}{2}(|\lambda|^2+|Y|^2).
\end{aligned}
\tag{2}
\]

This is the particular global comparison obtained by taking the exact fermion minimum in the distinguished direction, bounding the remaining Yukawa term by \(-a_N|Y|\), and dropping the transverse quartic and complete nonnegative orbit form. All scalar regulators are retained. The physical comparison, after the exact spectral isometry and residual-torus enlargement, is

\[
Z_{N,m}(\beta)\le2^{8d}\operatorname{Tr}e^{-\beta L_{N,m}}.
\tag{3}
\]

It follows first on the collision-free compact physical core exactly as in the bounded-transverse argument. Compact exhaustion and closed-form extension apply because the positive-mass scalar operator is bounded below. No global bound on \(|Y|\) is used in (2)–(3).

For clarity, define

\[
A_m=-\frac{\Delta_\lambda}{2N}+\frac{Nm^2}{2}|\lambda|^2,
\qquad
Q_D=-\frac{\Delta_Y}{2N}
+\frac N2\sum_{I=2}^9\|[D,Y_I]\|_{\rm HS}^2-E_B(D).
\tag{4}
\]

Every \(Q_D\) is nonnegative: it is a product of transverse oscillators with their exact zero points subtracted, together with free Cartan coordinates. Consequently

\[
L_{N,m}=A_m+Q_D+\frac{Nm^2}{2}|Y|^2-a_N|Y|
\ge-\frac{a_N^2}{2Nm^2}=-\frac{16d}{m^2}.
\tag{5}
\]

At fixed positive mass, the operator has compact resolvent and finite heat trace. One direct verification bounds the two negative linear potentials in (2) by half the positive scalar mass, then compares with a full massive oscillator. The positive commutator potential can be dropped for this verification only. This coarse argument establishes trace class; the sharper upper estimate below determines the relevant mass scale.

## Explicit trial

Use the normalized chamber oscillator ground state of frequency one,

\[
\Phi_N(\lambda)=C_N\Delta(\lambda)e^{-N|\lambda|^2/2},
\qquad
\Delta(\lambda)=\prod_{a<b}(\lambda_b-\lambda_a).
\tag{6}
\]

The Vandermonde is harmonic and homogeneous of degree \(N(N-1)/2\) on the \((N-1)\)-dimensional trace-zero hyperplane. Thus the chamber oscillator ground energy is \(d/2\), and

\[
\left\langle-\frac{\Delta_\lambda}{2N}\right\rangle=\frac d4,
\qquad
\langle|\lambda|^2\rangle=\frac d{2N}.
\tag{7}
\]

The state vanishes at every collision wall, so it lies in the chamber Friedrichs form domain. It is not a product of \(N-1\) unconstrained oscillator ground states.

Choose an arbitrary fixed traceless diagonal matrix \(h\) with \(\|h\|_{\rm HS}=t\). In the transverse space use eight frequency-one Gaussian factors, centered at \(Y_2=h\), \(Y_3=\cdots=Y_9=0\):

\[
G_h(Y)=\left(\frac N\pi\right)^{2d}
\exp\!\left[-\frac N2\left(\|Y_2-h\|_{\rm HS}^2+
\sum_{I=3}^9\|Y_I\|_{\rm HS}^2\right)\right].
\tag{8}
\]

Each real fluctuation coordinate has variance \(1/(2N)\). Therefore

\[
\langle T_Y\rangle=2d,
\qquad
\langle|Y|^2\rangle=t^2+\frac{4d}{N},
\qquad
\langle|Y|\rangle\ge|\langle Y\rangle|=t.
\tag{9}
\]

The center \(h\) commutes with every diagonal \(D\). For an orthonormal traceless Hermitian basis, the adjoint Casimir identity gives

\[
\sum_a\|[D,t^a]\|_{\rm HS}^2=2N|\lambda|^2.
\]

At frozen \(D\), each Gaussian transverse matrix therefore has expected commutator norm squared \(|\lambda|^2\), with no contribution from the center. Averaging the potential in (2) over the product state gives

\[
\left\langle\frac N2\sum_{I=2}^9\|[D,Y_I]\|_{\rm HS}^2\right\rangle
=4N\langle|\lambda|^2\rangle=2d.
\tag{10}
\]

Discarding the nonpositive term \(-E_B(D)\) raises the trial energy. Equations (7)–(10) imply

\[
\langle L_{N,m}\rangle
\le\frac{17+9m^2}{4}d+\frac{Nm^2}{2}t^2-a_Nt.
\tag{11}
\]

Choose \(t=a_N/(Nm^2)\). Together with (5), this proves

\[
\boxed{
-\frac{16d}{m^2}
\le\inf\sigma(L_{N,m})
\le-\frac{16d}{m^2}+\frac{17+9m^2}{4}d.
}
\tag{12}
\]

Min–max or spectral Jensen consequently gives the actual comparison-trace lower bound

\[
\log\operatorname{Tr}e^{-\beta L_{N,m}}
\ge\frac{16\beta d}{m^2}-\frac{\beta(17+9m^2)}4d.
\tag{13}
\]

The artificial negative state has a large commuting transverse center. Its center costs no distinguished-direction commutator potential. The scalar replacement \(-a_N|Y|\) then creates the inverse-square well against the retained transverse regulator.

## Matching trace upper bound

Fix \(0<\delta<1\). Complete the square using only the fraction \(1-\delta\) of the transverse mass:

\[
L_{N,m}\ge
A_m+Q_D+\frac{\delta Nm^2}{2}|Y|^2
-\frac{16d}{(1-\delta)m^2}.
\tag{14}
\]

The remaining fiber operator is nonnegative. A real coordinate with original frequency \(\omega\ge0\) now has frequency \(\Omega=\sqrt{\omega^2+\delta m^2}\), while its negative constant remains \(-\omega/2\). Its exact heat trace is

\[
\frac{e^{-\beta(\Omega-\omega)/2}}{1-e^{-\beta\Omega}}
\le\frac1{1-e^{-\beta\sqrt\delta\,m}}.
\tag{15}
\]

There are exactly \(8d\) real transverse coordinates, including \(8(N-1)\) Cartan zero-frequency coordinates. Hence the whole fiber trace is uniformly bounded by \((1-e^{-\beta\sqrt\delta\,m})^{-8d}\), independently of \(D\).

Use fixed Hermite Galerkin compression in the transverse space. Fiber min–max, the finite-bundle symmetric Trotter and Schatten Hölder argument, and the form-core limit give the ordinary trace inequality

\[
\boxed{
\operatorname{Tr}e^{-\beta L_{N,m}}
\le
\exp\!\left[\frac{16\beta d}{(1-\delta)m^2}\right]
(1-e^{-\beta\sqrt\delta\,m})^{-8d}
\operatorname{Tr}e^{-\beta A_m}.
}
\tag{16}
\]

The scalar chamber factor is exactly

\[
\operatorname{Tr}e^{-\beta A_m}
=\frac{e^{-\beta m d/2}}
{\prod_{j=2}^N(1-e^{-j\beta m})}
\le[2\sinh(\beta m/2)]^{-(N-1)}.
\tag{17}
\]

The argument uses an ordinary complete trace, rather than an operator-valued partial-trace inequality. On compact base sets the quadratic fiber coefficients are bounded, so finite Hermite tensors with compact base support form a common form core. There is no differentiation of a fiber eigenbasis.

## Uniform mass asymptotic

Take \(\delta=m^2\) for \(0<m<1/2\). Combining (13), (16), and (17) gives, at every fixed \(\beta>0\),

\[
\boxed{
\frac{m^2}{N^2}\log\operatorname{Tr}e^{-\beta L_{N,m}}
=16\beta\left(1-\frac1{N^2}\right)
+O_\beta\!\left(m^2\log\frac1m\right),
}
\tag{18}
\]

where the error is uniform over \(N\ge2\). Indeed, the excess square-completion term is \(O_\beta(m^2)\) after multiplication by \(m^2/N^2\); the transverse factor contributes at most \(O_\beta(m^2\log(1/m))\); and \((N-1)/N^2\le1/4\) controls the enlarged center factor uniformly.

Thus both rank pressure envelopes of this particular scalar comparison have the same artificial leading divergence:

\[
\lim_{m\downarrow0}m^2
\limsup_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}e^{-\beta L_{N,m}}
=
\lim_{m\downarrow0}m^2
\liminf_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}e^{-\beta L_{N,m}}
=16\beta.
\tag{19}
\]

No full rank limit is assumed in this statement. The finite fermion factor in (3) does not change (18)–(19).

## Exact fermion variant

The scalar replacement of the transverse Yukawa term is not the sole cause of this failure. On the same chamber and unrestricted transverse coordinates, retain the complete original fermion operator and define

\[
\begin{aligned}
\widehat L_{N,m}={}&
-\frac{\Delta_\lambda+\Delta_Y}{2N}
+\frac N2\sum_{I=2}^9\|[D,Y_I]\|_{\rm HS}^2
+F_1(D)+\sum_{I=2}^9F_I(Y_I)\\
&+\frac{Nm^2}{2}(|\lambda|^2+|Y|^2)
\end{aligned}
\tag{20}
\]

on \(L^2(\mathcal W_N\times\mathbb R^{8d})\otimes\mathcal F_N\), where \(\dim\mathcal F_N=2^{8d}\). Both the full transverse quartic and the complete nonnegative orbit kinetic square are still omitted. The same physical form comparison and residual-torus enlargement bound the BFSS trace above by \(\operatorname{Tr}e^{-\beta\widehat L_{N,m}}\), with the fermion dimension already inside this trace. Positive mass makes this operator bounded below and trace class by the full Yukawa norm bound and oscillator comparison.

Keep the bosonic product trial (6) and (8), and tensor it with a fixed balanced fermion ground state \(\Omega_h\) of \(F_2(h)\). Take \(h\) diagonal with distinct increasing entries. The exact root decomposition gives

\[
\inf\sigma(F_2(h))
=-8\sum_{a<b}(h_b-h_a)
=-8\sum_{a=1}^N v_a h_a,
\qquad v_a=2a-N-1,
\qquad\sum_a v_a^2=\frac{Nd}{3}.
\tag{21}
\]

On every positive root, the balanced ground covariance has spin factor \(\Gamma^2\). The expectation of \(F_1(D)\) consequently contains \(\operatorname{tr}_{16}(\Gamma^1\Gamma^2)=0\), and the Cartan fermions contribute nothing. The transverse fluctuations are centered, and the fermion vector is independent of all bosonic coordinates. Since the Yukawa term is linear in those coordinates,

\[
\langle F_1(D)\rangle=0,
\qquad
\left\langle\sum_{I=2}^9F_I(Y_I)\right\rangle
=-8\sum_a v_a h_a.
\tag{22}
\]

All bosonic terms have exactly the previously computed values. Thus

\[
\langle\widehat L_{N,m}\rangle
\le\frac{17+9m^2}{4}d
+\frac{Nm^2}{2}\sum_a h_a^2
-8\sum_a v_a h_a.
\tag{23}
\]

The admissible traceless ordered choice \(h_a=8v_a/(Nm^2)\) minimizes the displayed center contribution. Equation (21) therefore proves

\[
\boxed{
\inf\sigma(\widehat L_{N,m})
\le-\frac{32d}{3m^2}+\frac{17+9m^2}{4}d.
}
\tag{24}
\]

In particular,

\[
\log\operatorname{Tr}e^{-\beta\widehat L_{N,m}}
\ge\frac{32\beta d}{3m^2}
-\frac{\beta(17+9m^2)}4d.
\tag{25}
\]

This is only a lower bound on the heat trace of the specified comparison operator; no matching leading coefficient is asserted for \(\widehat L_{N,m}\). It shows that keeping the exact fermion operator alone does not cure the artificial inverse-square well while both omitted bosonic terms remain absent.

## Scope

Equation (3) is an upper bound on BFSS, so a lower bound or divergence of its right-hand side gives no BFSS trace lower bound. In fact the previously proved [bosonic comparison](bosonic-heat-bound.md) already has only logarithmic mass deterioration, and is stronger than (3) globally. The present result rules out obtaining a mass-uniform global estimate by evaluating this unmodified scalar comparison more accurately. The exact-fermion variant further excludes repairing this particular omission merely by retaining the fermion operator. Neither result rules out retaining the transverse quartic or orbit form, combining different directional comparisons, or another global localization.
