# Gaussian residual moment

Date: 2026-10-20. Batch: 065. Status: exact new SU(3) full-image residual matrices and an explicit angular leakage identity. The complete two-channel radial ansatz contains no actual eigenvector at any energy. A new finite numerical residual search and an exact rational trial are recorded, but neither is a physical point-spectrum certificate.

The unit [ENTRY](../ENTRY.md) was read fully. The inputs are the [specified Hamiltonian](../input/69-bfss-higher-rank-excited-states.md), the [physical extremal seed](extremal-fermion-seed.md), and the [subcritical residual-moment criterion](point-penalty-subcritical-trial.md). The older [two-channel form calculation](finite-quantum-trial.md) supplied energies and ruled out subthreshold binding by its ansatz. The present calculation retains the full Hamiltonian image and gives a different, stronger obstruction for the smallest label. No old numerical run or independent audit was repeated.

## Actual two-state input

Write

$$
H=-\tfrac12\Delta+V+B,\qquad
\rho^2=1+|X|^2,\qquad
X\in\mathbb R^{72}.
\tag{1}
$$

Use the unit gauge-singlet fermion vector \(s=s_3\) of highest ordinary Spin(9) weight \((8,8,8,0)\), with covariance \(C=(I+iJ)/2\) and

$$
J=\tfrac12(\Gamma^{12}+\Gamma^{34}+\Gamma^{56}+\Gamma^{123456}).
\tag{2}
$$

For \(\omega>0\), put

$$
f_\omega=(\omega/\pi)^{18}e^{-\omega|X|^2/2}s,\qquad
g_\omega=\sqrt{\omega/288}\,Bf_\omega.
\tag{3}
$$

These are orthonormal actual physical Schwartz vectors. Both are highest vectors of the same exact ordinary type. The previously derived first moments are

$$
\langle B^2\rangle=\frac{288}{\omega},\qquad
\langle V\rangle=\frac{216}{\omega^2},\qquad
\frac{\langle VB^2\rangle}{\langle B^2\rangle}
=\frac{228}{\omega^2}.
\tag{4}
$$

Brackets without a subscript mean expectation in \(f_\omega\). Two new full-image inputs are

$$
\boxed{\langle V^2\rangle=\frac{52326}{\omega^4},
\qquad
\langle B^4\rangle=\frac{254880}{\omega^2}.}
\tag{5}
$$

They are derived below without constructing a \(2^{64}\)-dimensional Fock vector.

## Quartic square

The derivation can be made at general rank \(N\), with \(d=N^2-1\), and independent real coordinate variance \(\sigma^2\). For a spatial pair define

$$
W_{IJ}=\tfrac12\sum_a
\left(\sum_{b,c}f_{bca}x_I^b x_J^c\right)^2,
\qquad V=\sum_{I<J}W_{IJ}.
\tag{6}
$$

Let \(F_a\) be the real skew adjoint color matrix. In the stated normalization,

$$
\sum_aF_a^2=-2N I_d,\qquad
\sum_{a,b}\operatorname{tr}(F_a^2F_b^2)=4N^2d,\qquad
\sum_{a,b}\operatorname{tr}(F_aF_bF_aF_b)=2N^2d.
\tag{7}
$$

The last equality follows from
\(\sum_aF_aF_bF_a=-NF_b\), obtained by expanding the adjoint Casimir commutator. Conditional Gaussian integration in one row, followed by the three fourth-moment pairings in the other, gives

$$
\begin{aligned}
\mathbb E W_{12}^2&=N^2d(d+7)\sigma^8,\\
\mathbb E W_{12}W_{13}&=N^2d(d+2)\sigma^8,\\
\mathbb E W_{12}W_{34}&=N^2d^2\sigma^8.
\end{aligned}
\tag{8}
$$

For example, with \(A_x=-\operatorname{ad}_x^2\),
\(\mathbb E_y W(x,y)^2=\sigma^4[(\operatorname{tr}A_x)^2+2\operatorname{tr}A_x^2]/4\).
The three contractions of \(\mathbb E_x\operatorname{tr}A_x^2\) sum to \(10N^2d\sigma^4\), proving the first line.

There are \(36\) equal ordered pairs of edges of the complete graph on nine spatial rows, \(504\) ordered distinct pairs sharing one row, and \(756\) disjoint ordered pairs. Therefore

$$
\mathbb EV^2
=36N^2d(36d+35)\sigma^8.
\tag{9}
$$

Taking \(N=3,d=8,\sigma^2=(2\omega)^{-1}\) gives the first formula in (5).

## Fourth Yukawa moment

At fixed \(X\), let \(M=\sum_{a,I}x_I^a F_a\otimes\Gamma^I\), so \(B=(i/2)\theta^tM\theta\). The seed's one-point expectation of \(B\) vanishes. The vacuum overlap formula, expanded to fourth order, gives

$$
\begin{aligned}
\kappa_4(B)=\tfrac12\operatorname{tr}\big[
&CM^4-4CMC M^3-3CM^2CM^2\\
&+12CMCMCM^2-6CMCMCMCM\big].
\end{aligned}
\tag{10}
$$

Here \(C\) includes the identity on color, and \(\kappa_4=\langle B^4\rangle_s-3\langle B^2\rangle_s^2\) is the fixed-\(X\) fermionic cumulant. To obtain (10), write the vacuum overlap as the square root of the determinant of the annihilator compression of \(e^{itM}\). In the logarithm, the fourth-order coefficients are \(1,-4,-3,12,-6\). The four powers of \(i\) have positive product.

The three coordinate Wick pairings give color factors \(N^2d(4,2,4)\) from (7). The corresponding sums over the two spatial indices are finite \(16\times16\) spin traces. If a tuple lists the locations of the \(C\) factors before the four gamma factors, they are

| \(C\) position | \((I,I,J,J)\) | \((I,J,I,J)\) | \((I,J,J,I)\) |
| --- | ---: | ---: | ---: |
| \((0)\) | \(648\) | \(-504\) | \(648\) |
| \((0,1)\) | \(432\) | \(-336\) | \(432\) |
| \((0,2)\) | \(648\) | \(-264\) | \(408\) |
| \((0,1,2)\) | \(432\) | \(-216\) | \(312\) |
| \((0,1,2,3)\) | \(312\) | \(-168\) | \(312\) |

The [new calculation](gaussian_residual_moment.py) evaluates these traces by exact Clifford blade multiplication. It uses
\(4C=2I+i(\Gamma^{12}+\Gamma^{34}+\Gamma^{56}+\Gamma^{123456})\); every word has even degree, so its trace is sixteen times its scalar part. Only bounded integer arithmetic and powers-of-four denominators occur.

Combining this table with (10) yields

$$
\mathbb E_X\kappa_4(B)=-240N^2d\,\sigma^4.
\tag{11}
$$

The fixed-\(X\) second moment is \(4N\) times the squared radius in the first six spatial rows. Consequently,

$$
\begin{aligned}
\mathbb E_X\langle B^4\rangle_s
&=\left[48N^2(6d)(6d+2)-240N^2d\right]\sigma^4\\
&=48N^2d(36d+7)\sigma^4.
\end{aligned}
\tag{12}
$$

This is \(254880/\omega^2\) at rank three, proving the second formula in (5).

## Full residual matrix

Let \(\mathsf H,\mathsf J,\mathsf Y\) be the matrices of
\(\langle v_i,Hv_j\rangle\), \(\langle Hv_i,Hv_j\rangle\), and
\(\langle\rho v_i,\rho v_j\rangle\), respectively, in the orthonormal basis \((f_\omega,g_\omega)\). Then

$$
\mathsf H=
\begin{pmatrix}
18\omega+216\omega^{-2}&\sqrt{288/\omega}\\
\sqrt{288/\omega}&\frac{37}{2}\omega+228\omega^{-2}
\end{pmatrix},
\qquad
\mathsf Y=
\begin{pmatrix}
1+36/\omega&0\\0&1+37/\omega
\end{pmatrix},
\tag{13}
$$

and the new exact matrix is

$$
\boxed{
\mathsf J=
\begin{pmatrix}
333\omega^2+7632\omega^{-1}+52326\omega^{-4}
&
\sqrt{288/\omega}(36\omega+456\omega^{-2})
\\
\sqrt{288/\omega}(36\omega+456\omega^{-2})
&
\frac{703}{2}\omega^2+8865\omega^{-1}+58140\omega^{-4}
\end{pmatrix}.}
\tag{14}
$$

Indeed, with \(A=36\omega-\omega^2r^2/2\), the full vector identities are

$$
Hf_\omega=(A+V)f_\omega+Bf_\omega,\qquad
H(Bf_\omega)=(A+\omega+V)Bf_\omega+B^2f_\omega.
\tag{15}
$$

Gaussian radial insertion for a homogeneous degree-\(k\) expectation multiplies it by \((72+k)/(2\omega)\). In particular,
\(\langle V^2B^2\rangle/\langle B^2\rangle=(10/9)\langle V^2\rangle\).
The latter also follows from spatial and color invariance of the \(V^2\)-weighted second coordinate tensor. Equations (4), (5), and (15) give every entry in (14).

The true residual matrix at any real center \(e\) is

$$
\mathsf X(e)=\mathsf J-2e\mathsf H+e^2 I.
\tag{16}
$$

It is not \((\mathsf H-eI)^2\). Their difference is the positive matrix of the discarded full image,

$$
\mathsf L:=\mathsf J-\mathsf H^2=
\begin{pmatrix}
9\omega^2-432\omega^{-1}+5670\omega^{-4}
&
\sqrt{288/\omega}(-\omega/2+12\omega^{-2})
\\
\sqrt{288/\omega}(-\omega/2+12\omega^{-2})
&
\frac{37}{4}\omega^2+141\omega^{-1}+6156\omega^{-4}
\end{pmatrix}.
\tag{17}
$$

For a unit coefficient vector \(a\), the best energy center is exactly
\(e=a^*\mathsf Ha\), and the squared residual is
\(a^*\mathsf Ja-(a^*\mathsf Ha)^2\). Thus searching over energy does not add a numerical variable.

## Concrete search

The new computation minimizes

$$
\sqrt{a^*\mathsf Ja-(a^*\mathsf Ha)^2}\,
(a^*\mathsf Ya)
\tag{18}
$$

over the common width and two-state mixture. At fixed mixing magnitudes, only the cosine of the relative phase enters \(\mathsf H,\mathsf J\), while the moment is independent of it. The variance is concave in that cosine. Its minimum is therefore at a real mixture, so a real mixing angle suffices.

The numerical result is

$$
\omega\simeq3.46045998,\qquad
e\simeq73.68077894,\qquad
\eta\simeq9.02073506,\qquad
m\simeq11.45831485,\qquad
\eta m\simeq103.36242242.
\tag{19}
$$

The corresponding one-state search gives approximately \(114.08204337\), at \(\omega\simeq3.99082572\). These are new finite numerical optimization outputs, not certified global optima. The [result record](gaussian-residual-moment.json) retains the constants and search parameters. The calculation is small; it performs no 72-dimensional quadrature or full Fock expansion.

A nearby actual trial has entirely rational data:

$$
\Psi=(1-B/19)f_{7/2},\qquad
\|\Psi\|^2=\frac{3103}{2527}.
\tag{20}
$$

For its normalized version, the optimal center, residual variance, and second moment are exactly

$$
e=\frac{11264481}{152047},\qquad
\eta^2=\frac{7689067880121}{92473160836},\qquad
m=\frac{246289}{21721},
\tag{21}
$$

so

$$
(\eta m)^2=
\frac{466405567215779496334041}{43629007525513899076},
\qquad
\eta m\simeq103.39372831.
\tag{22}
$$

Consequently this explicit trial would need an independently certified interval background constant smaller than \(1/(\eta m)\simeq0.009672\) in order to pass the preceding finite parent-existence certificate. No such constant is supplied here. Its small form energy alone cannot fill that gap.

There is also a rigorous width-independent obstruction for this common-width family. Put \(t=\omega^3\). Then

$$
\omega^4 L_{00}=9(t-24)^2+486,\qquad
\omega^4 L_{11}=\tfrac{37}{4}t^2+141t+6156.
\tag{23}
$$

The second diagonal is larger than the first, and
\[
|L_{01}|^2\le\tfrac8{141}L_{00}L_{11}<\tfrac1{16}L_{00}L_{11}.
\]
Hence \(\mathsf L\ge(3/4)L_{00}I\). Since
\[
L_{00}/\omega^2=9-432/t+5670/t^2\ge27/35,
\]
every unit vector in the two-state span and every real \(e\) satisfy

$$
\boxed{\|(H-e)u\|\,\|\rho u\|^2
\ge\frac{162}{\sqrt{35}}>27.38.}
\tag{24}
$$

Here one uses \(\|\rho u\|^2\ge36/\omega\) and
\(\mathsf X(e)=(\mathsf H-eI)^2+\mathsf L\).
In particular this family cannot supply a subcritical sequence by changing its common width and coefficients.

## Exact angular leakage

The same new moments give a stronger obstruction for arbitrary radial profiles, without limiting them to Gaussians.

Normalize sphere measure on \(S^{71}\), and set

$$
Y_0(\Omega)=s,\qquad
Y_1(\Omega)=B(\Omega)s/\sqrt8.
\tag{25}
$$

They are orthonormal angular vectors of bosonic harmonic degree zero and one. Let \(\Pi_{\rm ang}\) be their angular projection, and let \(\mathcal R\) be the closed space of all
\(R_0(r)Y_0+R_1(r)Y_1\).
The kinetic operator preserves \(\mathcal R\). Write \(V(X)=r^4V(\Omega)\) and \(B(X)=rB(\Omega)\). Spherical radial conversion of the Gaussian moments gives

$$
\begin{aligned}
\langle Y_i,V(\Omega)Y_i\rangle&=\frac6{37},\\
\langle Y_i,V(\Omega)^2Y_i\rangle&=\frac{51}{1924},
\qquad i=0,1,\\
B(\Omega)Y_0&=\sqrt8\,Y_1.
\end{aligned}
\tag{26}
$$

Thus both potential leakage vectors
\(Z_i=(V(\Omega)-6/37)Y_i\) have squared norm

$$
\|Z_i\|^2=\frac{15}{71188}.
\tag{27}
$$

The Yukawa leakage from the second channel is
\(Z_B=B(\Omega)Y_1-\sqrt8\,Y_0\), with

$$
\|Z_B\|^2
=\frac{254880}{36\cdot37\cdot8}-8
=\frac{589}{37}.
\tag{28}
$$

The vector \(Z_1\) has odd spatial parity, while \(Z_0,Z_B\) have even parity. The remaining even cross term vanishes exactly:

$$
\langle Z_0,Z_B\rangle
=\frac{\langle s,V(\Omega)B(\Omega)^2s\rangle}{\sqrt8}
-\frac6{37}\sqrt8=0,
\tag{29}
$$

because the numerator is \(48/37\), as follows from (4) and the degree-six radial moment. Consequently, for every actual-domain vector \(u=R_0Y_0+R_1Y_1\),

$$
\boxed{
\begin{aligned}
\|(1-\Pi_{\rm ang})Hu\|^2
=\int_0^\infty\bigg[
&\frac{15}{71188}r^8\bigl(|R_0|^2+|R_1|^2\bigr)\\
&+\frac{589}{37}r^2|R_1|^2
\bigg]r^{71}\,dr .
\end{aligned}}
\tag{30}
$$

The normalization of radial measure is absorbed in \(R_i\). For vectors where only the left-hand side is initially given, local radial cutoffs prove the identity on bounded annuli; monotone convergence then gives the displayed integral and its finiteness.

Both coefficients are strictly positive. Therefore

$$
\boxed{\mathcal R\cap\ker(H-e)=\{0\}
\quad\text{for every real }e.}
\tag{31}
$$

This conclusion also holds for the full rotational orbit of these two radial channels: the angular operators are equivariant, so the same scalar inner-product identities tensor with the identity on the ordinary irreducible representation.

Equation (31) excludes an exact embedded eigenvector in this entire ansatz, not only an eigenvector below its breakup threshold. At any fixed positive \(e\), the accepted subcritical criterion also rules out a normalized sequence in \(\mathcal R\) with residual-moment product tending to zero: such a sequence would have a strongly convergent subsequence to a parent vector, and \(\mathcal R\) is closed. This is a concrete reason to leave this complete two-channel ansatz rather than enlarge only its radial basis.

The calculation does not exclude parent states outside \(\mathcal R\), does not certify a background constant, and does not decide the BFSS question. Its positive output is a fully evaluated physical residual input and an explicit, all-radial leakage obstruction identifying which additional angular channels a successful trial must capture.
