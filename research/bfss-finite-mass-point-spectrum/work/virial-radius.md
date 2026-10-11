# Virial radius bound

This note derives a finite-rank necessary condition for the eigenvectors in #70. It does not establish an energy gap or exclude the finite-mass window. The calculation is conditional on finite moments and the validity of the indicated unbounded-operator virial identities; membership in the specified operator domain alone is not being asserted to supply these premises.

The subsequent [Interior escape bound](interior-escape.md) gives a complementary radius-probability obstruction without these moment or virial premises. The conditional moment estimate in this note remains useful for its larger explicit root-mean-square radius constant.

The reference is [Henry W. Lin, *Bootstrap bounds on D0-brane quantum mechanics*, arXiv:2302.04416v2](https://arxiv.org/html/2302.04416v2), especially §2.3, equations (16)–(20), and Appendix C, equations (40)–(43). Its Hamiltonian at $g=1$ agrees with the canonical operator of #70. The paper usually suppresses the $-1$ in the SU($N$) canonical commutator. The derivation below retains it and supplies an explicit finite-rank fermion estimate. The discussion of positive finite-rank states as scattering states in §2.1 is a physical assertion, not an exclusion theorem used here.

## Premise

Write $d=N^2-1$ and $h_N=K+V+F$, where

$$
K=\frac12\sum_I\operatorname{Tr}P_I^2,
\qquad
V=-\frac14\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2,
\qquad
F=\sum_I\operatorname{Tr}O_I X_I,
\qquad
O_I=\frac12\Gamma^I_{\alpha\beta}\{\psi_\alpha,\psi_\beta\}.
$$

Let a normalized stationary state have energy $\varepsilon\geq0$. Assume that the quadratic coordinate moment, the kinetic and quartic potential expectations are finite, and that stationary commutator identities with $\sum_I\operatorname{Tr}X_I^2$, the dilation generator, and $F$ are justified, for example by a cutoff argument with vanishing boundary terms. These are substantive premises for an embedded eigenvector.

Averaging its density matrix over Spin(9) preserves its energy and the invariant radius

$$
\mathcal R^2=\left\langle\sum_I\operatorname{Tr}X_I^2\right\rangle.
$$

Thus rotational averaging imposes no restriction to a singlet eigenvector or any particular Spin(9) type. In the averaged state put $q=\langle\operatorname{Tr}X_1^2\rangle=\mathcal R^2/9$ and $v=\langle V\rangle$.

## Finite-rank fermion estimate

For one fermionic matrix $\Psi=\psi^a t^a$, the canonical anticommutators and generator completeness give the operator identities

$$
\operatorname{Tr}\Psi^2=\frac d2,
\qquad
\operatorname{Tr}\Psi^4=\frac{d(2N^2-1)}{4N}.
$$

Consequently, for $A_\alpha=\psi_\alpha^2-d\mathbf1/(2N)$,

$$
\operatorname{Tr}A_\alpha^2
=\frac{d(2N^2-1)-d^2}{4N}
=\frac{Nd}{4}\mathbf1.
$$

For any fixed $I$, an orthogonal fermion rotation diagonalizes $\Gamma^I$ with eight eigenvalues of either sign. Hence $O_I=\sum_{\alpha=1}^{16}s_\alpha A_\alpha$, with $s_\alpha=\pm1$. Cauchy–Schwarz in the state-dependent matrix Hilbert norm now yields

$$
a:=\langle\operatorname{Tr}O_1^2\rangle
\leq16\sum_{\alpha=1}^{16}\langle\operatorname{Tr}A_\alpha^2\rangle
=64Nd.
$$

This inequality is valid without large-$N$ factorization, and improves the convenient bound $64N^3$ by retaining the finite-rank factor $1-N^{-2}$.

## Gram inequality

The virial and energy equations imply

$$
-2\langle K\rangle+4v+\langle F\rangle=0,
\qquad
\langle K\rangle=v+\frac\varepsilon3,
\qquad
\langle F\rangle=2\left(\frac\varepsilon3-v\right).
$$

Stationarity of the quadratic coordinate observable gives $\langle\operatorname{Tr}X_1P_1\rangle=id/2$. Since $[h_N,F]=-i\sum_I\operatorname{Tr}O_IP_I$, stationarity of $F$ gives $\langle\operatorname{Tr}O_1P_1\rangle=0$. The Gram matrix for $O_1,X_1,P_1$ is therefore

$$
\begin{pmatrix}
a & \frac29(\varepsilon/3-v) & 0\\
\frac29(\varepsilon/3-v) & q & id/2\\
0 & -id/2 & \frac29(\varepsilon/3+v)
\end{pmatrix}\succeq0.
$$

Its Schur complement, together with $a\leq64Nd$, gives the explicit necessary inequality

$$
\boxed{\quad
q\geq
\frac{(\varepsilon-3v)^2}{11664Nd}
+\frac{27d^2}{8(\varepsilon+3v)}.
\quad}
$$

The denominator is positive for a state satisfying these premises, as otherwise the nonzero canonical commutator contradicts Gram positivity.

## Rank scaling

Set

$$
e=\frac\varepsilon{dN^{1/3}},
\qquad
w=\frac v{dN^{1/3}},
\qquad
f(e)=\min_{w\geq0}
\left\{\frac{(e-3w)^2}{11664}+\frac{27}{8(e+3w)}\right\}.
$$

Then $q\geq dN^{-1/3}f(e)$. For $e\geq0$ the unique minimizer lies above $w=e/3$ and obeys

$$
(3w-e)(3w+e)^2=3^9.
$$

At zero energy, $w=9$ and $f(0)=3/16$. Differentiating at the minimum gives $f'(0)=-1/108$. Thus

$$
\mathcal R^2
\geq\frac{27}{16}dN^{-1/3}
-\frac\varepsilon{12N^{2/3}}
+O\!\left(\frac{\varepsilon^2}{dN}\right)
\qquad(e\longrightarrow0).
$$

For any massive-window candidate $2N\varepsilon\in[a,b]$ with fixed $0<a<b<\infty$, one has $e=O(N^{-10/3})$. Consequently

$$
\liminf_{N\longrightarrow\infty}
\frac{\mathcal R}{N^{5/6}}
\geq\frac{3\sqrt3}{4}.
$$

Equivalently, the normalized mean-square matrix extent obeys $N^{-1}\mathcal R^2\gtrsim(27/16)N^{2/3}$. For comparison with the source, $\lambda=N$ at canonical $g=1$, so Lin's energy variable is $\mathcal E=\varepsilon/N^{7/3}$, also of order $N^{-10/3}$ in this window; $e=\mathcal E/(1-N^{-2})$.

## Consequence and limitation

The bound obstructs an extraction argument that produces exact eigenvectors with $\mathcal R=O(N^{1/2})$, provided its moment and virial premises are established. It does not obstruct quasimodes of that radius. Even norm approximation by a compactly supported quasimode does not transfer an upper bound on the unbounded radius observable: a small-norm tail can contribute a large second moment. A radius-based contradiction would require an upper moment estimate or suitable uniform integrability for the exact eigenvectors.

These inequalities remain compatible with every $\varepsilon\geq0$ by allowing a sufficiently large radius. The identity $\langle K\rangle-v=\varepsilon/3$ also permits cancellation between large positive bosonic contributions and the fermionic term. In particular, substituting $\langle K\rangle\sim\varepsilon$ into an uncertainty inequality is unjustified. No lower bound of the form $\varepsilon\geq cN^{-\alpha}$, and no massive-window exclusion, follows from this argument.
