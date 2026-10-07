# Supercharge curvature probe

The complete supercharge-square coupling interpolation has no universal thermal curvature sign. This is verified in the actual rank-two full-singlet trace, retaining every bosonic occupation and all fermions. For its unnormalized logarithmic partition function, the curvature at zero coupling is negative at small \(\beta m\) and positive at large \(\beta m\), with explicit coefficients below. At each fixed sufficiently small \(\beta m\), concavity also fails somewhere along the full positive coupling axis. This does not locate that failure before the physical coupling, establish a large-rank statement, or exclude a comparison restricted to a small-mass physical interval.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) remain the research target. This bounded test follows the exact [supercharge identity](../work/operator-audit.md#positivity), the [rank continuity](../work/singlet-rank-continuity.md#actual-gibbs-modulus), the [charged deletion identity](../work/interacting-rank-control.md#charge-accounting), and the previous [affine corner interpolation](../work/gibbs-corner-interpolation.md). The latter already has a relative-entropy term with the wrong sign for the desired upper estimate and an unstable negative bracket-quartic direction. The present test instead keeps the complete quartic and Yukawa interaction in the stable square family and checks whether their actual thermal responses cancel with a useful sign. No rank recovery map or auxiliary gauge frame is constructed.

## Actual coupling curve

On the unchanged rank-\(N\) full-singlet Hilbert space define, for real \(g\),

\[
H(g)=T+M+gF+g^2V,
\qquad
f_N(g;\beta,m)=\log\operatorname{Tr}_{s}e^{-\beta H(g)}.
\tag{1}
\]

The supercharge identity with the interaction part multiplied by \(g\) gives \(T+gF+g^2V\ge0\). The positive mass and the existing full-fiber linear fermion bound give confinement and finite heat trace at every fixed real \(g\). Bosonic inversion sends \(g\) to \(-g\), so \(f_N\) is even.

For \(g>0\), coordinate dilation gives the exact identity

\[
H(g)\simeq g^{2/3}H_{N,m g^{-2/3}},
\qquad
f_N(g;\beta,m)
=f_N(1;\beta g^{2/3},m g^{-2/3}).
\tag{2}
\]

Thus the product \(\beta m\) is fixed along this scaling description. The interpolation does not create an independent rank parameter.

At zero coupling put \(H_0=T+M\), \(\rho_0=e^{-\beta H_0}/Z_0\) on the full physical space, and use the centered Duhamel covariance

\[
(A;A)_0
=\int_0^1\operatorname{Tr}_{s}
\bigl(\rho_0^s(A-\langle A\rangle_0)
\rho_0^{1-s}(A-\langle A\rangle_0)\bigr)\,ds.
\]

The exact real second derivative is

\[
f_N'(0)=0,
\qquad
f_N''(0)
=\beta^2(F;F)_0-2\beta\langle V\rangle_0.
\tag{3}
\]

Only real twice differentiability is asserted at zero. The quartic perturbation is not relatively form bounded by the harmonic oscillator, and complex analyticity at zero is neither used nor claimed. A direct justification uses the oscillator matrix Feynman–Kac formula with the final singlet Haar average. For real \(g\), its scalar factor is \(\exp[-g^2\int V]\le1\), while the fermion Dyson product and its first two derivatives are bounded by a polynomial in \(\int |X|\) times \(\exp[C|g|\int |X|]\). Differentiating the scalar factor through order two adds only moments of \(\int V\) and its square on a bounded real \(g\)-interval. The positive-mass oscillator bridge has all these Gaussian polynomial and linear-exponential moments, uniformly over the compact holonomy group at fixed \(N,m,\beta\); the fermion holonomy insertion has norm one. Dominated differentiation proves (3). No positivity of the interacting fermion path trace is required.

Write \(b=\beta m\). In the oscillator creation variables, \(F=F_++F_-\), with \([H_0,F_\pm]=\pm mF_\pm\) and \(F_- =F_+^*\). Each complete contraction \(F_\pm\) preserves singlets. Its spectral transitions therefore have only energy differences \(\pm m\) within the actual physical trace. The spectral expression for Duhamel covariance yields

\[
(F;F)_0
=\frac{2\tanh(b/2)}{b}\langle F^2\rangle_0,
\qquad
0\le(F;F)_0\le\langle F^2\rangle_0.
\tag{4}
\]

The current does not need to commute with other current components for this identity. It uses the oscillator energy difference and physical KMS relation, rather than charged componentwise KMS.

## Complete rank-two oscillator trace

Take \(N=2\), so \(d=3\). Parameterize an \(SU(2)\) conjugacy class by its adjoint rotation angle \(\theta\in[0,2\pi]\). Its adjoint eigenvalues are \(1,e^{i\theta},e^{-i\theta}\), and normalized Haar class measure is \(\pi^{-1}\sin^2(\theta/2)d\theta\). Pairing the sixteen Majoranas gives eight complex adjoint fermion species, whose complete character is

\[
\chi_F(\theta)
=\det(1+\operatorname{Ad}g)^8
=2^{24}\cos^{16}(\theta/2).
\tag{5}
\]

Consequently, with \(q=e^{-b}\), the exact full-singlet free trace is

\[
Z_0
=\frac{2^{24}e^{-27b/2}}{\pi(1-q)^9}
\int_0^{2\pi}
\frac{\sin^2(\theta/2)\cos^{16}(\theta/2)}
{[(1-q)^2+4q\sin^2(\theta/2)]^9}\,d\theta.
\tag{6}
\]

There is no occupation cutoff in (6). Define \(\mathbb E_b\) by normalizing its displayed nonnegative integrand. This positivity is a property of this uncoupled oscillator reference and its exact fermion character, not of the interacting BFSS Euclidean weight.

The twisted Mehler kernel gives, conditional on the rotation axis, independent centered Gaussian color coordinates for the nine spatial matrices, with covariance \(\operatorname{diag}(u,u,v)\), where

\[
u=\frac{\sinh b}{2Nm(\cosh b-\cos\theta)},
\qquad
v=\frac{\coth(b/2)}{2Nm},
\qquad N=2.
\tag{7}
\]

In the basis \(t^a=\sigma^a/\sqrt2\), the original quartic is \(V=N\sum_{I<J}|x_I\mathbin\times x_J|^2\). For two independent vectors with the displayed covariance, its cross-product square has expectation \(2u^2+4uv\). There are thirty-six spatial pairs, giving the exact insertion formulas

\[
\langle V\rangle_0
=\mathbb E_b[72N u^2+144N uv],
\qquad
\langle R^2\rangle_0=9\mathbb E_b[2u+v].
\tag{8}
\]

## Small oscillator temperature parameter

As \(b\downarrow0\), the holonomy integral is concentrated near \(\theta=0,2\pi\). Rescale distance to either endpoint by \(\theta=br\). The normalized limiting density is proportional to \(r^2(1+r^2)^{-9}dr\) on \([0,\infty)\), and

\[
Nm b\,u\longrightarrow\frac1{1+r^2},
\qquad Nm b\,v\longrightarrow1,
\]

\[
\frac{\int_0^\infty r^2(1+r^2)^{-10}dr}
{\int_0^\infty r^2(1+r^2)^{-9}dr}
=\frac{B(3/2,17/2)}{B(3/2,15/2)}=\frac56,
\]

\[
\frac{\int_0^\infty r^2(1+r^2)^{-11}dr}
{\int_0^\infty r^2(1+r^2)^{-9}dr}
=\frac{B(3/2,19/2)}{B(3/2,15/2)}=\frac{17}{24}.
\tag{9}
\]

For domination, near either endpoint the denominator is comparable to \(b^2+\theta^2\), the numerator is bounded by a constant times \(\theta^2\), and the rescaled integrand is bounded by a constant times \(r^2(1+r^2)^{-9}\). The normalized scaled covariances \(Nm b\,u\) and \(Nm b\,v\) are uniformly bounded. Away from both endpoints, the integral is negligible compared with the endpoint contribution of order \(b^{-15}\). These bounds justify the two moment limits in (9), not merely a formal saddle calculation.

Substitution into (8) proves

\[
\beta^2m^4\langle V\rangle_0\longrightarrow\frac{171}{2},
\qquad
\beta m^2\langle R^2\rangle_0\longrightarrow12.
\tag{10}
\]

The original complete fermion norm bound gives \(F^2\le32NdR^2=192R^2\). By (4), the positive contribution \(\beta^2(F;F)_0\), after multiplication by \(m^2/\beta\), remains bounded as \(b\downarrow0\). The negative quartic term has order \(b^{-2}\) in those units. Therefore

\[
\boxed{
\frac{m^2}{\beta}f_2''(0;\beta,m)
=-\frac{171+o(1)}{b^2},
\qquad b\downarrow0.
}
\tag{11}
\]

Oscillator dilation shows that the dimensionless quantity on the left depends only on \(b\): \(\langle V\rangle_0=m^{-2}\mathcal V(b)\) and \(\langle F^2\rangle_0=m^{-1}\mathcal F(b)\). Thus (11) covers either high temperature at fixed mass or small mass at fixed temperature in this zero-coupling reference. It says nothing by itself about the sign throughout the physical interval \(0<g\le1\).

## Large oscillator temperature parameter

For \(b\to\infty\), the bosonic ground state remains tensored with the entire fermion singlet space. No preferred fermion vacuum is substituted for this thermal ground manifold. Choose \(\Gamma^9\) diagonal with eight positive and eight negative eigenvalues. Pair Majoranas within each eigenspace, giving two Fock factors

\[
\mathcal F_+=\Lambda(\mathbb C^4\otimes V_1),
\qquad
\mathcal F_-=\Lambda(\mathbb C^4\otimes V_1),
\qquad
\chi_{\mathcal F_\pm}=16(\chi_0+\chi_1)^4.
\tag{12}
\]

Here \(V_j\) is the spin-\(j\) representation of \(SU(2)\). One species has exterior character \(2(\chi_0+\chi_1)\). Repeated Clebsch–Gordan multiplication gives the following complete multiplicities:

| Spin \(j\) | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Multiplicity divided by 16 | 14 | 28 | 20 | 7 | 1 |

The full fermion singlet multiplicity is \(\sum_j m_j^2=366080\). With the prescribed Lie-algebra normalization, the Casimir is \(C_2(j)=2j(j+1)\), so its mean on the first factor under the complete paired-singlet trace is

\[
\overline C_2
=\frac{\sum_jm_j^2\,2j(j+1)}{\sum_jm_j^2}
=\frac{32}{5}.
\tag{13}
\]

Write \(F=\sum_{I,a}x_I^aJ_I^a\). Up to a harmless overall sign, the ninth current is \(J_9^a=G_+^a-G_-^a\), while the full fermion singlet condition is \((G_+^a+G_-^a)v=0\). Hence its squared norm on this space is four times the first-factor Casimir. Spin(9) symmetry of the full fermion-singlet trace equates the nine spatial contributions. Thus

\[
\sum_{I,a}\langle(J_I^a)^2\rangle_{F,s}
=9\cdot4\overline C_2=\frac{1152}{5},
\qquad
\langle F^2\rangle_0
=\frac{288}{5m}+O(m^{-1}e^{-b}),
\]

\[
\langle V\rangle_0
=\frac{27}{m^2}+O(m^{-2}e^{-b}).
\tag{14}
\]

The first factor \(1/(2Nm)\) in the bosonic vacuum covariance gives the stated \(F^2\) coefficient. The quartic value is the already established Gaussian expectation \(9d/m^2\). The errors follow from the oscillator gap \(m\), finite fermion dimension, and polynomial occupation bounds for these two insertions; the complete excited trace is retained before the limit.

Equations (3), (4), and (14) give

\[
\boxed{
\frac{m^2}{\beta}f_2''(0;\beta,m)
=\frac{306}{5}+O(e^{-b}),
\qquad b\to\infty.
}
\tag{15}
\]

This is a statement about \(f_2=\log Z_2\). For the normalized pressure \(\log Z_2/4\), both curvature coefficients (11) and (15) are divided by four. The representation arithmetic and beta-integral ratios were also checked with exact rational arithmetic, without constructing a truncated Hamiltonian.

## Full coupling-axis consequence

At every fixed sufficiently small \(b\), (11) and evenness imply \(f_2'(g)<0\) for some small positive \(g\). On the other hand, the physical invariant Gaussian trial with oscillator width \(\omega\), tensored with a fermion singlet vacuum, has zero Yukawa mean and gives

\[
f_N(g;\beta,m)
\ge-\beta d\left[
\frac{9\omega}{4}+
\frac{9g^2}{\omega^2}+
\frac{9m^2}{4\omega}\right].
\tag{16}
\]

For \(g\ge1\), take \(\omega=g^{2/3}\). The lower bound is sublinear in \(g\). If \(f_2\) were concave on the entire positive coupling axis, its negative derivative at that small point would force a negative linear upper bound as \(g\to\infty\), contradicting (16). Thus a universal nonpositive curvature fails even on an entire fixed-small-\(b\) coupling ray. This argument does not place the loss of concavity inside \([0,1]\).

## Research consequence

The complete-square path is stable, stays on the original physical space, and permits an exact mixed-interaction response. That response does not have a universal sign: ordinary thermal susceptibility and the explicit quartic second derivative compete already in the complete rank-two singlet trace. Supercharge positivity alone therefore supplies no global convexity or concavity principle for this proposed rank-comparison mechanism.

The probe adds no full-sequence pressure or energy limit. It does not rule out a large-rank-specific cancellation or a signed comparison restricted to the small-mass physical interval; those would require additional actual Gibbs information. Since the path also obeys the exact scaling identity (2), no further rank comparison follows merely by rewriting its derivatives. This bounded mechanism test is complete, with no new abstract sufficient criterion or reference-construction task attached.
