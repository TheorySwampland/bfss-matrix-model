# Quartic vacuum form bound

The full commutator quartic retains its bosonic vacuum constant in a rank-independent form estimate. Put \(d=N^2-1\), and let \(N_{\mathrm B}\) be total bosonic occupation. For every \(N\ge2\) and \(\varepsilon>0\),

\[
\boxed{
V\succeq(9-\varepsilon)d\,1
-\frac{17280}{\varepsilon}N_{\mathrm B}.
}
\tag{1}
\]

The inequality is between quadratic forms on the full bosonic Hilbert space. It remains valid after tensoring with the complete fermion space and restricting to simultaneous gauge singlets. In particular, every normalized state with finite occupation expectation satisfies

\[
\boxed{
\langle V\rangle
\ge9d-48\sqrt{30}\,
\sqrt{d\,\langle N_{\mathrm B}\rangle}.
}
\tag{2}
\]

Equation (2) is an expectation bound, not an asserted operator inequality involving \(\sqrt{N_{\mathrm B}}\). No fermion trace or pathwise fermion sign enters the proof.

The [entry](../ENTRY.md) was read in full. The normalization and exact vacuum second moment are those of [second physical interaction coefficient](free-physical-second-coefficient.md#vacuum-coefficient). The proof below uses a scalar Gaussian tilt only to establish the bosonic operator inequality (1). The constants are explicit and deliberately nonoptimal. These deductions await independent review.

## Normalization

Choose a Hermitian traceless color basis with \(\operatorname{Tr}(t_at_b)=\delta_{ab}\), and use canonical oscillator coordinates

\[
y_I=\sum_{a=1}^d y_I^a t_a,
\qquad
y_I^a=\frac{a_{Ia}+a_{Ia}^\dagger}{\sqrt2},
\qquad I=1,\ldots,9.
\]

On \(\mathbb R^{9d}\), write \(|y|^2=\sum_I\operatorname{Tr}y_I^2\). Then

\[
\begin{aligned}
N_{\mathrm B}
&=\frac12(-\Delta+|y|^2)-\frac{9d}{2},\\
V(y)
&=-\frac1{4N}\sum_{I,J}\operatorname{Tr}[y_I,y_J]^2
=\frac1{4N}\sum_{I,J}\|[y_I,y_J]\|_{\mathrm{HS}}^2
\ge0.
\end{aligned}
\tag{3}
\]

The oscillator vacuum probability measure is

\[
d\gamma(y)=\pi^{-9d/2}e^{-|y|^2}\,dy.
\tag{4}
\]

Its real coordinates have variance \(1/2\). The exact vacuum moments are

\[
\mathbb E_\gamma V=9d,
\qquad
\mathbb E_\gamma V^2
=81d^2+\frac{315}{4}d
\le\frac{429}{4}d^2,
\qquad N\ge2.
\tag{5}
\]

For the second identity, the normal-order decomposition is
\(V=9d+4\sum_A:y_A^2:+V^{(4)}\). Its two nonconstant vacuum excitation vectors are orthogonal, with squared norms \(72d\) and \(27d/4\), respectively, as computed in the cited vacuum calculation. Their sum is \(315d/4\). The last inequality in (5) uses \(d\ge3\).

## Conditional Gaussian estimate

For every \(\lambda\ge0\), define the scalar probability measure

\[
d\mu_\lambda(y)
=Z(\lambda)^{-1}e^{-\lambda V(y)}d\gamma(y),
\qquad
Z(\lambda)=\mathbb E_\gamma e^{-\lambda V}.
\tag{6}
\]

Fix a spatial index \(I\), and condition on the other eight matrices. The terms of \(V\) involving \(y_I\) are sums of squares of linear maps \(y_I\mapsto[y_I,y_J]\). Consequently the conditional density in the (d) real coordinates of \(y_I\) has the form

\[
\text{constant}\times
\exp[-|y_I|^2-\lambda\langle y_I,\mathsf A_I y_I\rangle],
\qquad \mathsf A_I\succeq0.
\tag{7}
\]

It is a centered Gaussian whose covariance is \([2(1+\lambda\mathsf A_I)]^{-1}\preceq\tfrac12 1\). This holds for every conditioning configuration, every \(\lambda\ge0\), and every rank.

If \(z\in\mathbb C^N\) is a unit vector, the conditional variance of the real linear functional \(z^*y_Iz\) is therefore at most

\[
\frac12\operatorname{Tr}(zz^*-1/N)^2
=\frac12(1-1/N)\le\frac12.
\]

Choose a \(1/4\)-net of the complex unit sphere with at most \(9^{2N}\) points. For a Hermitian matrix, the maximum absolute quadratic form on this net is at least half its operator norm. The Gaussian tail and union bound give, conditionally and hence unconditionally,

\[
\mathbb P_{\mu_\lambda}(\|y_I\|_{\mathrm{op}}>2t)
\le2\,9^{2N}e^{-t^2},
\qquad t\ge0.
\tag{8}
\]

For explicit fourth-moment control, set \(L_N=2N\log9+\log2\le5N\), and write \(X=\|y_I\|_{\mathrm{op}}^2\). Equation (8) yields

\[
\begin{aligned}
\mathbb E_{\mu_\lambda}X^2
&\le(4L_N)^2
+2\int_{4L_N}^\infty u e^{L_N-u/4}\,du\\
&=16L_N^2+32L_N+32\\
&\le488N^2\le512N^2,
\qquad N\ge2.
\end{aligned}
\tag{9}
\]

Introduce the nonnegative quantity

\[
R(y)^2=\frac1N\sum_{I=1}^9\|y_I\|_{\mathrm{op}}^2.
\tag{10}
\]

Cauchy–Schwarz over the nine spatial indices and (9) imply

\[
\boxed{
\sup_{N\ge2,\,\lambda\ge0}
\mathbb E_{\mu_\lambda}R(y)^4
\le9^2\cdot512=41472.
}
\tag{11}
\]

Joint independence of the nine matrices is not needed; only their separate conditional Gaussian distributions were used.

## Gradient estimate

Differentiating (3) in the Hilbert–Schmidt metric gives

\[
\nabla_I V
=\frac1N\sum_J[y_J,[y_J,y_I]].
\]

The matrix inequality \(\|[A,B]\|_{\mathrm{HS}}\le2\|A\|_{\mathrm{op}}\|B\|_{\mathrm{HS}}\), followed by Cauchy–Schwarz over \(J\), proves

\[
\begin{aligned}
|\nabla V|^2
&\le\frac4{N^2}
\left(\sum_J\|y_J\|_{\mathrm{op}}^2\right)
\left(\sum_{I,J}\|[y_I,y_J]\|_{\mathrm{HS}}^2\right)\\
&=16R(y)^2V(y).
\end{aligned}
\tag{12}
\]

Negative tilting decreases the expectation of every increasing function of \(V\). In particular,

\[
\mathbb E_{\mu_\lambda}V^2\le\mathbb E_\gamma V^2.
\tag{13}
\]

For a direct proof, \(V^2\) is increasing in the scalar variable \(V\), while \(e^{-\lambda V}\) is decreasing. Their covariance under \(\gamma\) is nonpositive, as follows by introducing two independent copies of \(V\). Divide that covariance inequality by \(Z(\lambda)>0\).

Combining (5), (11)–(13), and Cauchy–Schwarz yields

\[
\begin{aligned}
\mathbb E_{\mu_\lambda}|\nabla V|^2
&\le16
\left(\mathbb E_{\mu_\lambda}R^4\right)^{1/2}
\left(\mathbb E_{\mu_\lambda}V^2\right)^{1/2}\\
&\le1152\sqrt{858}\,d
\le34560d.
\end{aligned}
\tag{14}
\]

This gradient estimate is uniform on the whole half-line \(\lambda\ge0\).

## Gaussian entropy estimate

For the variance-\(1/2\) Gaussian (4), the logarithmic Sobolev inequality is

\[
\operatorname{Ent}_\gamma(f^2)
\le\int|\nabla f|^2\,d\gamma.
\tag{15}
\]

Its normalization can be checked directly with the Ornstein–Uhlenbeck semigroup having generator \(\tfrac12\Delta-y\cdot\nabla\). For a positive density \(r\) of integral one, entropy dissipation and the gradient relation \(\nabla P_t=e^{-t}P_t\nabla\) give

\[
\begin{aligned}
\operatorname{Ent}_\gamma(r)
&=\frac12\int_0^\infty
\int\frac{|\nabla P_t r|^2}{P_t r}\,d\gamma\,dt\\
&\le\frac12\int_0^\infty e^{-2t}dt
\int\frac{|\nabla r|^2}{r}\,d\gamma
=\frac14\int\frac{|\nabla r|^2}{r}\,d\gamma.
\end{aligned}
\]

Putting \(r=f^2/\int f^2d\gamma\) proves (15), with the usual approximation for zeros or finite Sobolev regularity.

Apply (15) to \(f=e^{-\lambda V/2}/\sqrt{Z(\lambda)}\). If \(F(\lambda)=\log Z(\lambda)\), its entropy is

\[
\operatorname{Ent}_\gamma(f^2)
=\lambda F'(\lambda)-F(\lambda).
\]

Equation (14) therefore gives

\[
0\le\lambda F'(\lambda)-F(\lambda)
\le\frac{\lambda^2}{4}
\mathbb E_{\mu_\lambda}|\nabla V|^2
\le8640\lambda^2d.
\tag{16}
\]

Since \(F(0)=0\) and \(F'(0)=-9d\), integrate
\((F(\lambda)/\lambda)'\le8640d\) to obtain

\[
\boxed{
\log\mathbb E_\gamma e^{-\lambda V}
\le-9\lambda d+8640\lambda^2d,
\qquad \lambda\ge0.
}
\tag{17}
\]

All differentiations are justified by the Gaussian polynomial moments and \(V\ge0\). Thus no radius of convergence of a perturbation series is used.

## Ground-state transform

Let \(\psi_0(y)=\pi^{-9d/4}e^{-|y|^2/2}\), and write a normalized bosonic wavefunction as \(\psi=\psi_0 f\). The exact oscillator ground-state transform is

\[
\langle\psi,N_{\mathrm B}\psi\rangle
=\frac12\int|\nabla f|^2\,d\gamma,
\qquad
\int|f|^2d\gamma=1.
\tag{18}
\]

The entropy variational inequality applied to \(|f|^2d\gamma\) gives, for every \(\lambda>0\),

\[
-\lambda\langle V\rangle_\psi
-\operatorname{Ent}_\gamma(|f|^2)
\le\log\mathbb E_\gamma e^{-\lambda V}.
\]

Use (15), the inequality \(|\nabla|f||\le|\nabla f|\), and (17)–(18). The result is

\[
\boxed{
\langle V\rangle_\psi
\ge(9-8640\lambda)d
-\frac2\lambda\langle N_{\mathrm B}\rangle_\psi.
}
\tag{19}
\]

It first holds on the oscillator form core and extends to the common form domain. If the quartic expectation is infinite, the lower bound is automatic.

Set \(\lambda=\varepsilon/8640\) in (19). This proves the operator form inequality (1). Tensoring that inequality with any internal Hilbert space and restricting it to an invariant subspace preserves it, so the complete fermion space and the physical singlet space are included without changing any constant. Optimizing the scalar parameter \(\varepsilon>0\) in expectations gives (2); the zero-occupation case follows by letting \(\varepsilon\downarrow0\).

The estimate supplies a uniform lower bound retaining the vacuum quartic contribution. It does not by itself control the full interacting pressure remainder: the Yukawa term and any comparison with an effective fermionic Hamiltonian still require their own estimates.
