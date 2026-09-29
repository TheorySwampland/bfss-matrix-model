# Operator audit

This independent audit concerns exactly the Hamiltonian and ordinary gauge-singlet trace in [the problem](../input/problem.md). The root [entry](../ENTRY.md) was read in full. The calculations establish finite-N facts and identify what they do not imply about the prescribed sequence of limits. No contradiction in the normalization, domain, or scalar regulator has been found. A separate [adversarial review](operator-review.md) verifies the algebra and supplies the common-form-core justification for extending the estimates to the specified form sum.

## Convention

Write

\[
d=N^2-1,\qquad n=9d,\qquad r^2=\sum_{I,a}(x_I^a)^2,\qquad [t^a,t^b]=if^{abc}t^c.
\]

With \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), the real structure constants are totally antisymmetric and satisfy

\[
\sum_{a,c}f^{abc}f^{aec}=2N\delta_{be}.
\]

The factor is \(2N\), not \(N\): rescaling the convention \(\operatorname{Tr}(T^aT^b)=\delta_{ab}/2\) by \(t^a=\sqrt2T^a\) multiplies its structure constants by \(\sqrt2\). Equivalently, the completeness identity

\[
\sum_a(t^a)_{ij}(t^a)_{kl}=\delta_{il}\delta_{jk}-\frac1N\delta_{ij}\delta_{kl}
\]

gives \(\sum_a[t^a,[t^a,Y]]=2NY\) for traceless \(Y\).

Put \(B_{IJ}^a=f^{abc}x_I^bx_J^c\). The Hamiltonian is

\[
H_N=T+V+F,
\qquad T=\frac{1}{2N}\sum_{I,a}(p_I^a)^2,
\qquad V=\frac N4\sum_{I,J,a}(B_{IJ}^a)^2,
\]

\[
F=-\frac i2f^{abc}x_I^b\Gamma^I_{\alpha\beta}\psi_\alpha^a\psi_\beta^c
=\frac i2f^{abc}x_I^c\Gamma^I_{\alpha\beta}\psi_\alpha^a\psi_\beta^b.
\]

Thus the bosonic potential is nonnegative, and the Yukawa term is Hermitian: its real coefficient matrix in the combined fermion indices is antisymmetric, while the off-diagonal products of Hermitian Clifford generators are anti-Hermitian. There is no missing factor of \(i\) in the matrix-trace notation. No scalar normal-ordering constant arises from rewriting this quadratic Clifford expression, because the contraction of an antisymmetric coefficient with \(\delta_{uv}\) vanishes.

An independent convention check is [Lin and Zheng, arXiv:2410.14647v2, §1.1, equations (3)–(5)](https://arxiv.org/html/2410.14647v2#S1.SS1): their Hamiltonian and supercharges agree after setting \(g^2=1/N\). Their matrix-component notation should not replace the exact traceless completeness relation above.

## Positivity

Define \(\Gamma^{IJ}=\tfrac12[\Gamma^I,\Gamma^J]\) and, on the compactly supported smooth core, the Hermitian operators

\[
Q_\alpha=K_\alpha+W_\alpha,
\qquad K_\alpha=\frac1{\sqrt N}p_I^a\Gamma^I_{\alpha\beta}\psi_\beta^a,
\qquad W_\alpha=\frac{\sqrt N}{2}B_{IJ}^a\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a.
\]

The following identity can be checked without invoking a Fierz identity or restricting to singlets:

\[
\boxed{\ \sum_{\alpha=1}^{16}Q_\alpha^2=16H_N.\ }
\]

Here is the calculation, with all sums over \(I,J\) ordered as in the problem.

* The coefficients of the kinetic square commute. Symmetrizing its fermions with their canonical anticommutator and using \(\operatorname{tr}_{16}(\Gamma^I\Gamma^J)=16\delta_{IJ}\) gives \(\sum_\alpha K_\alpha^2=8p^2/N=16T\).
* The coefficients of the potential square also commute. Since
    \[
    \operatorname{tr}_{16}((\Gamma^{IJ})^T\Gamma^{KL})=16(\delta_{IK}\delta_{JL}-\delta_{IL}\delta_{JK}),
    \]
    the same fermion symmetrization gives \(\sum_\alpha W_\alpha^2=4N\sum_{I,J,a}(B_{IJ}^a)^2=16V\).
* In the mixed term, the coefficient contraction multiplying one momentum vanishes because \(\operatorname{tr}_{16}(\Gamma^K\Gamma^{IJ})=0\). The remaining coefficient commutator uses
    \[
    [p_K^a,B_{IJ}^b]=-if^{bac}(\delta_{KI}x_J^c-\delta_{KJ}x_I^c),
    \qquad \sum_I\Gamma^I\Gamma^{IJ}=8\Gamma^J.
    \]
    Consequently
    \[
    \sum_\alpha\{K_\alpha,W_\alpha\}=-8if^{bac}x_J^c\Gamma^J_{\beta\gamma}\psi_\beta^a\psi_\gamma^b=16F.
    \]

Taking the core expectation proves \(\langle u,H_Nu\rangle=\tfrac1{16}\sum_\alpha\|Q_\alpha u\|^2\ge0\). Positivity passes to the self-adjoint closure specified in the problem. In particular,

\[
H_{N,m}\ge0.
\]

For comparison, the gauge generators in these conventions are

\[
G^a=f^{abc}\left(x_I^bp_I^c-\frac i2\psi_\alpha^b\psi_\alpha^c\right),
\]

and the full supersymmetry identity is \(\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}H_N+2\Gamma^I_{\alpha\beta}x_I^aG^a\). On singlets the last term vanishes. Summing the diagonal over spinor indices also removes that term on the full space because each \(\Gamma^I\) is traceless, consistent with the direct calculation.

## Gauge action

The fermion representation and the invariant subspace are nonempty and unambiguous. Pair the sixteen real adjoint fermions into eight complex adjoint species,

\[
c_k^a=\frac{\psi_{2k-1}^a+i\psi_{2k}^a}{\sqrt2},\qquad k=1,\ldots,8.
\]

Their Fock space is \(\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N(\mathbb C))\), of dimension \(2^{8d}\). The exterior-algebra action induced by the adjoint action of \(SU(N)\) implements exactly the prescribed action on the Clifford generators. Its vacuum is invariant. The center acts trivially, so there is no projective center obstruction to the singlet condition. Multiplying that vacuum by a radial Gaussian or a radial compactly supported smooth function gives an explicit singlet state. This argument does not require the vacuum to be invariant under \(\operatorname{Spin}(9)\), which the thermal trace does not impose.

Haar averaging defines the orthogonal singlet projection. It preserves smooth compact support, since the group is compact and acts orthogonally on the coordinate space, and it commutes with the Hamiltonian. Thus passing to singlets does not introduce a configuration-space boundary or an extra choice of boundary condition.

## Domain

The self-adjoint closure required in the problem is consistent with the established operator formulation. [Douglas Lundholm's 2010 doctoral thesis, §3.4, Theorem 3.1, printed pages 37–38](https://kth.diva-portal.org/smash/get/diva2%3A319330/FULLTEXT01.pdf), states essential self-adjointness on the compact smooth core both before and after restriction to singlets; it refers to D. Hasler's 2002 thesis, Theorem 8, for a proof. Lundholm uses Clifford generators \(\theta=\sqrt2\psi\) and a Hamiltonian whose kinetic coefficient is one. A coordinate dilation and an overall positive factor take those conventions to the present ones without changing the core or essential self-adjointness. This is a checked literature theorem, not a new proof here.

The form sum with \(Nr^2m^2/2\) is particularly safe: both constituent forms are nonnegative and closed, and their domain intersection contains the dense invariant compact smooth core. Their sum is closed and densely defined, giving the stated Friedrichs operator. The scalar perturbation is gauge invariant but breaks the massless supersymmetry algebra; no supersymmetric vacuum cancellation should be inserted for \(m>0\).

## Confinement estimate

There is a useful explicit bound uniform in the matrix size after division by \(N^2\). Let \(D=16d\), and express \(F\) as \((i/2)\psi^TA(x)\psi\) for a real antisymmetric \(D\times D\) matrix. Orthogonal block diagonalization gives

\[
\|F(x)\|=\frac14\operatorname{tr}|iA(x)|\le\frac14\sqrt D\,\|A(x)\|_{\mathrm{HS}}.
\]

The gamma trace and adjoint Casimir identities above give

\[
\|A(x)\|_{\mathrm{HS}}^2=32Nr^2,
\qquad \|F(x)\|\le\sqrt{32Nd}\,r.
\]

The coefficient \(1/4\) in the trace formula matters: a single skew block of size \(\sigma\) contributes eigenvalues \(\pm\sigma/2\), since \(\{\psi_u,\psi_v\}=\delta_{uv}\).

Dropping \(V\ge0\) and completing the square gives the form inequality

\[
\boxed{\ H_{N,m}\ge\frac{p^2}{2N}+\frac{Nm^2}{4}r^2-\frac{32d}{m^2}.\ }
\]

The oscillator on the right has frequency \(m/\sqrt2\), compact resolvent, and heat trace \([2\sinh(\beta m/(2\sqrt2))]^{-9d}\). The min–max principle, followed by forgetting the singlet restriction, therefore implies

\[
0<Z_{N,m}(\beta)\le 2^{8d}\exp\left(\frac{32\beta d}{m^2}\right)\left[2\sinh\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9d}<\infty.
\]

This is an eigenvalue comparison, not an assertion that the exponential is operator monotone. The same comparison proves compact resolvent on singlets. Since \(H_{N,m}\ge0\), the scalar inequality \(xe^{-\beta x}\le2(e\beta)^{-1}e^{-\beta x/2}\) also proves the energy trace is finite; analogous inequalities control every polynomial energy moment.

For an explicit lower bound on \(Z\), take the invariant fermion vacuum and a normalized Gaussian proportional to \(\exp(-N\omega r^2/2)\). Its Yukawa expectation vanishes by the oddness in \(x\). Its independent coordinate covariance is \(\delta_{IJ}\delta_{ab}/(2N\omega)\), so

\[
\langle H_{N,m}\rangle=d\left(\frac{9\omega}{4}+\frac9{\omega^2}+\frac{9m^2}{4\omega}\right).
\]

In the quartic term there are \(9\cdot8=72\) ordered pairs \(I\ne J\), each contributing the Casimir \(2Nd\). Scalar spectral Jensen yields \(Z\ge e^{-\beta\langle H\rangle}\). These constants were derived independently and agree with the [pressure analysis](pressure-limit.md). They give fixed-positive-mass control but deteriorate as \(m\downarrow0\).

## Regulator consequence

At fixed \(N,m>0\), the ground eigenvalue is strictly positive. If a normalized zero-energy eigenvector existed, nonnegativity of the two forms would force \(r\Psi=0\). A square-integrable function supported only at \(r=0\) is zero. Compact resolvent then rules out a zero infimum without a zero eigenvector. It follows that

\[
\lim_{t\downarrow0}E_{N,m}(t)=\frac{E_0(N,m)}{N^2}>0.
\]

This finite-N limit is not the limit in the problem. In particular, it is not a counterexample to the candidate law.

Taking as input the massless spectral theorem \(\inf\sigma(H_N)=0\), one also gets \(E_0(N,m)\downarrow0\) at each fixed \(N\). Indeed, for every \(\varepsilon>0\) choose a normalized invariant core vector \(u\) with \(\langle u,H_Nu\rangle<\varepsilon\); then

\[
0\le E_0(N,m)\le\varepsilon+\frac{Nm^2}{2}\langle u,r^2u\rangle.
\]

First send \(m\downarrow0\), then \(\varepsilon\downarrow0\). The needed massless spectral theorem is recorded in Lundholm's §3.4, Theorem 3.3, citing de Wit, Lüscher and Nicolai, *The supermembrane is unstable*, Nuclear Physics B **320** (1989), 135–159. This argument requires no normalizable massless ground state, but it supplies no estimate uniform in \(N\).

Another limitation is that positive perturbation order does not order canonical internal energy. For the elementary two-level example \(H(s)=\operatorname{diag}(0,\Delta+s)\) at fixed \(\beta\),

\[
U(s)=\frac{a}{1+e^{\beta a}},\qquad a=\Delta+s,
\qquad U'(s)=\frac{1+e^{\beta a}(1-\beta a)}{(1+e^{\beta a})^2}.
\]

This derivative is negative for sufficiently large \(\beta a\), despite \(H'(s)\ge0\). Consequently, mass monotonicity of the Hamiltonian and of its partition function cannot by itself prove the \(m\downarrow0\) limit of energy. In contrast, \(\partial_tE_{N,m}(t)=\operatorname{Var}(H_{N,m})/(N^2t^2)\ge0\) is valid at fixed \(N,m\).

## Scope of result

The calculation verifies the candidate's finite-N normalization and positivity, implements its precise gauge action, and supplies explicit confinement and trace estimates. It does not prove or disprove the full-sequence large-N limit, uniform control as the scalar mass vanishes, or the power \(14/5\) and its coefficient. In particular, neither supersymmetric positivity nor fixed-N convergence of the ground energy controls the vacuum-energy density after taking \(N\to\infty\) first. A proof of the candidate requires information about interacting thermal states beyond these operator inequalities.
