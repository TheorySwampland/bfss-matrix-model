# Physical Gaussian moment certificate

Date: 2026-10-20. Batch: 067. Status: a finite moment certificate excluding all physical point spectrum in a prescribed positive band, with eventual success on every atom-free compact band once an exhaustive Gaussian observation has been fixed. The proof uses the nonnegative physical Hamiltonian and its complete polynomial images. It supplies neither an evaluated full-band certificate nor a bound on the required moment order. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

The physical inputs are the uniform eigenstate moment from [polynomial energy bound](fixed-rank-polynomial-energy-bound.md), the actual differential expression, and the positive supermultiplet algebra in [ordinary-type point certificate](ordinary-type-point-certificate.md). The new observation replaces the compact Dirichlet kinetic frame of [finite-time point exclusion](finite-time-point-exclusion.md) by a finite physical Hermite frame. Its spectral moments are finite Gaussian calculations, with all intermediate Hamiltonian leakage retained.

The moment-determinacy mechanism is the square-root exponential condition of [Stoyanov and Lin, *Hardy's Condition in the Moment Problem for Probability Distributions*, Theory of Probability and Its Applications 57 (2013), 699–708](https://doi.org/10.1137/S0040585X9798631X). A direct proof sufficient for the present certificate is included below. This application concerns the nonnegative full BFSS Hamiltonian. The indefinite minimum in [quartic compact moment indeterminacy](quartic-compact-moment-indeterminacy.md) is a different operator and is not assigned the same conclusion.

## Result

Fix a finite rank \(n\), let \(H=H_n\ge0\) be the full physical Hamiltonian, and fix

$$
I=[a,b]\Subset(0,M].
\tag{1}
$$

Choose a finite physical Hermite observation \(S:\mathbb C^D\to\mathcal H_n\), as constructed below, with

$$
S^*S=1,\qquad
\|S^*\psi\|^2\ge\kappa\|\psi\|^2,
\quad
H\psi=E\psi,\quad 0\le E\le M,
\qquad 0<\kappa<1.
\tag{2}
$$

Define the exact scalar moments and two finite Hankel matrices by

$$
\begin{aligned}
m_j&=\operatorname{Tr}(S^*H^jS),\qquad m_0=D,\\
A_m^{(0)}&=(m_{i+j})_{i,j=0}^{m},&
A_m^{(1)}&=(m_{i+j+1})_{i,j=0}^{m}.
\end{aligned}
\tag{3}
$$

Both matrices are positive semidefinite. The second positivity uses \(H\ge0\). Let \(\epsilon_m>0\) decrease to zero, for example \(\epsilon_m=2^{-m}\), and put

$$
\begin{gathered}
v_m(E)=(1,E,\ldots,E^m)^T,\\
K_m^{(j)}(E)
=v_m(E)^*(A_m^{(j)}+\epsilon_m1)^{-1}v_m(E),
\qquad j=0,1,\\
\mathcal P_m(E)=K_m^{(0)}(E)+E K_m^{(1)}(E),\qquad
U_m(E)=\frac{2}{\mathcal P_m(E)}.
\end{gathered}
\tag{4}
$$

The regularization handles singular moment matrices without an assumption on their rank. Each \(\mathcal P_m\) is an explicitly determined real polynomial, positive on \(E\ge0\).

For every positive \(E\), the actual observed atomic mass satisfies

$$
\boxed{
\operatorname{Tr}(S^*\mathbf1_{\{E\}}(H)S)
\le U_m(E).
}
\tag{5}
$$

Every nonzero positive eigenspace has dimension at least 256. Thus

$$
\boxed{
\inf_{E\in I}\mathcal P_m(E)>\frac{2}{256\kappa}
\quad\Longrightarrow\quad
\sigma_{\rm p}(H)\cap I=\varnothing.
}
\tag{6}
$$

This is a finite polynomial inequality using only \(m_0,\ldots,m_{2m+1}\), the verified capture fraction, and finite arithmetic. There is no physical energy filter, comparison ball, or finite-volume spectral exhaustion in (6).

Moreover, for this fixed observation,

$$
\boxed{
U_m(E)\downarrow
\operatorname{Tr}(S^*\mathbf1_{\{E\}}(H)S),
\qquad E>0.
}
\tag{7}
$$

If \(I\) contains no physical point energy, the convergence to zero is uniform on \(I\). Consequently some finite moment order satisfies (6). This existence statement gives no upper bound on that order. A failed test gives no eigenvalue.

## Exhaustive physical Hermite observation

Write \(d=9(n^2-1)\) and

$$
H=-\frac12\Delta+V_4+V_F,\qquad
V_4\ge0,\qquad
\|V_F(X)\|\le c_n|X|.
\tag{8}
$$

Let \(A=A_n(M)\) be an admitted uniform first-moment bound:

$$
\||X|\psi\|\le A\|\psi\|,
\qquad H\psi=E\psi,\quad 0\le E\le M.
\tag{9}
$$

It follows from the available stronger eigenstate moments. For a numerical certificate, a certified numerical upper value of \(A\), not just its existence, must be supplied.

For a normalized eigenvector, the scalar kinetic energy obeys

$$
\frac12\|\nabla\psi\|^2
\le E+c_n\||X|\psi\|
\le M+c_nA.
\tag{10}
$$

The quadratic-form identity is justified first with radial cutoffs. The linear Yukawa expectation is integrable by (9); retaining the nonnegative quartic term and passing to the cutoff limit gives (10).

Choose a width \(\omega>0\), and define the auxiliary oscillator

$$
\mathcal L_\omega
=\frac12(-\Delta+\omega^2|X|^2)
=\omega(\mathcal N+d/2).
\tag{11}
$$

This is only an observation operator. No oscillator potential is added to \(H\). Equations (9)–(10) give

$$
\langle\psi,\mathcal L_\omega\psi\rangle
\le B_\omega:=M+c_nA+\frac{\omega^2A^2}{2}.
\tag{12}
$$

Let \(\Pi_L^\omega=\mathbf1_{\{\mathcal N\le L\}}\), with all Clifford components. It commutes with the gauge action and ordinary Spin(9) rotations. Its physical range is finite-dimensional, and

$$
\|(1-\Pi_L^\omega)\psi\|^2
\le\frac{B_\omega}{\omega(L+1+d/2)}.
\tag{13}
$$

Choose the integer \(L\ge0\) so that the last fraction is at most \(1-\kappa\), and let \(S\) be any orthonormal basis of

$$
\operatorname{Ran}S
=\operatorname{Ran}\Pi_L^\omega\cap\mathcal H_n.
\tag{14}
$$

Because \(\psi\) is already physical, (13) proves (2). The inequality holds on each entire eigenspace, including degenerate superpositions at that energy. It does not assume the same moment estimate for mixed-energy superpositions.

A coarse finite dimension bound is

$$
D\le 2^{8(n^2-1)}\binom{d+L}{d}.
\tag{15}
$$

Gauge and ordinary-type decomposition can substantially reduce this bound. The observation consists of polynomials of total degree at most \(L\), multiplied by \(e^{-\omega|X|^2/2}\). It is not compactly supported; no finite-wave locality assertion is made for it.

The width may be selected before building the frame. Ignoring the harmless fixed oscillator ground offset, minimizing \(B_\omega/\omega\) gives

$$
\omega=\frac{\sqrt{2(M+c_nA)}}{A},
\qquad
\frac{B_\omega}{\omega}
=A\sqrt{2(M+c_nA)}
\tag{16}
$$

when \(A>0\). A rational nearby width and an outward-rounded cutoff work as well. This optimization changes the observation size, not the physical Hamiltonian.

## Complete Gaussian moment growth

Every polynomial Gaussian physical vector lies in \(D(H^k)\) for every \(k\). Indeed \(H\) maps such a vector to another polynomial Gaussian vector. Smooth radial cutoff approximation converges in the graph norms of every fixed power, because all resulting derivatives have Gaussian decay.

In the oscillator creation and annihilation operators of width \(\omega\), write the actual differential expression as a finite sum

$$
H=\sum_w C_w\,w,
\qquad |w|\le4,
\qquad C_\omega=\sum_w\|C_w\|<\infty.
\tag{17}
$$

Here \(C_w\) are fixed finite Clifford matrices, and \(w\) is an ordered ladder-operator word. The kinetic part has length at most two, the potential part at most four, and the Yukawa part at most one. Normal ordering may create shorter words, which remain in the sum.

Each ladder factor costs at most \((L+4)^{1/2}\) on an input of total oscillator degree at most \(L\). Thus

$$
\|H\Pi_L^\omega\|\le C_\omega(L+4)^2,
\qquad
H\operatorname{Ran}\Pi_L^\omega
\subset\operatorname{Ran}\Pi_{L+4}^\omega.
\tag{18}
$$

The norm bound can be made in the ambient finite Clifford space; nonnegativity is used only after restriction to the physical space. Induction gives

$$
\begin{aligned}
\|H^kS\|
&\le C_\omega^k\prod_{j=0}^{k-1}(L+4j+4)^2\\
&\le \bigl[C_\omega(L+4)^2\bigr]^k(k!)^2.
\end{aligned}
\tag{19}
$$

Put \(B=C_\omega(L+4)^2\). The exact moments satisfy

$$
\boxed{0\le m_k\le D B^k(k!)^2.}
\tag{20}
$$

These are moments of the full operator. In general

$$
S^*H^kS\ne(S^*HS)^k.
\tag{21}
$$

Computing the right side would delete the leakage that is essential to both the certificate and the residual calculation.

At each fixed order, the left side is nevertheless finite algebra. For example,

$$
m_{2j}=\|H^jS\|_{\rm HS}^2,\qquad
m_{2j+1}=\operatorname{Tr}\bigl[(H^jS)^*H(H^jS)\bigr].
\tag{22}
$$

Each displayed image has a known finite polynomial degree. Its Gaussian integral can be evaluated by exact polynomial or Wick contraction. Gauge projection in (14) can be constructed as the joint kernel of the finite gauge-generator matrices on the oscillator cutoff. With an algebraic color and Clifford realization and algebraic \(\omega\), the finite matrices and moments can be represented algebraically. This is a finite algorithm, not a claim that the full physical frame fits the current machine.

## Symmetric square-root measure

Let

$$
\nu(B)=\operatorname{Tr}(S^*\mathbf1_B(H)S)
\tag{23}
$$

be the finite positive spectral measure on \([0,\infty)\). Define a symmetric measure on the whole real line by

$$
\int_{\mathbb R}F(t)\,d\sigma(t)
=\frac12\int_0^\infty
\bigl[F(\sqrt E)+F(-\sqrt E)\bigr]\,d\nu(E).
\tag{24}
$$

Its even moments are \(m_k\), and its odd moments vanish. For \(a^2B<1\), (20) and monotone convergence give

$$
\begin{aligned}
\int\cosh(at)\,d\sigma(t)
&=\sum_{k\ge0}\frac{a^{2k}m_k}{(2k)!}\\
&\le D\sum_{k\ge0}(a^2B)^k
=\frac{D}{1-a^2B}.
\end{aligned}
\tag{25}
$$

Hence \(\int e^{a|t|}\,d\sigma(t)<\infty\). Equivalently, the original measure has a finite square-root exponential moment.

This also proves uniqueness directly. Any other nonnegative measure with the same \(m_k\) has a symmetrization obeying (25). Its Fourier transform is analytic in a fixed strip. The derivatives at zero are the prescribed even and odd moments, so the transforms agree near zero and then throughout the real axis. Uniqueness of the Fourier transform of a finite measure gives equality of the symmetrized measures, and squaring the variable gives equality of the original measures. No assertion of determinacy is obtained for an indefinite operator by this argument.

The same exponential estimate gives the polynomial density needed below. Let

$$
d\tau(t)=(1+t^2)\,d\sigma(t).
\tag{26}
$$

If \(f\in L^2(\tau)\) is orthogonal to every polynomial, the finite complex measure \(f\,d\tau\) has an exponential moment of some smaller positive order by Cauchy–Schwarz and (25). Its analytic Fourier transform has every derivative zero at the origin. It is therefore zero, and Fourier uniqueness gives \(f=0\) \(\tau\)-almost everywhere. Thus polynomials are dense in \(L^2(\tau)\).

## Finite atomic upper bound

For a scalar polynomial of degree at most \(2m+1\), separate its even and odd parts:

$$
p(t)=a(t^2)+t\,b(t^2),
\qquad \deg a,\deg b\le m.
\tag{27}
$$

Symmetry of \(\sigma\) makes the two parts orthogonal. Their moment Gram matrices are exactly \(A_m^{(0)}\) and \(A_m^{(1)}\). Adding \(\epsilon_m\) times the squared Euclidean norm of the polynomial coefficients gives the positive definite block matrix
\(\operatorname{diag}(A_m^{(0)}+\epsilon_m1,A_m^{(1)}+\epsilon_m1)\).

For a real \(t_0\), elementary constrained quadratic minimization gives

$$
\begin{aligned}
\lambda_m(t_0)
&:=\min_{\substack{\deg p\le2m+1\\p(t_0)=1}}
\left(
\int|p(t)|^2\,d\sigma(t)
+\epsilon_m\|\operatorname{coef}p\|_2^2
\right)\\
&=\frac1{K_m^{(0)}(t_0^2)+t_0^2K_m^{(1)}(t_0^2)}.
\end{aligned}
\tag{28}
$$

The formula follows by applying Cauchy–Schwarz in that positive matrix inner product; equality is attained by its inverse applied to the evaluation vector. It remains valid when either unregularized moment matrix is singular.

Every admissible \(p\) has
\(\int|p|^2d\sigma\ge\sigma(\{t_0\})\).
For \(E>0\), symmetry gives
\(\sigma(\{\sqrt E\})=\nu(\{E\})/2\).
Equation (28) therefore proves (5).

There is also a sharper finite bound if desired:

$$
\nu(\{E\})\le
\min\left\{
\frac1{K_m^{(0)}(E)},
\frac1{E K_m^{(1)}(E)}
\right\}
\le U_m(E),\qquad E>0.
\tag{29}
$$

The two inequalities come from using an even polynomial and an odd polynomial separately. The simpler \(U_m\) has the advantage that its uniform test is a single polynomial inequality.

## Convergence at every positive energy

Fix \(t_0\in\mathbb R\). Increasing the polynomial degree and decreasing \(\epsilon_m\) shows that \(\lambda_m(t_0)\) decreases. It is bounded below by \(\sigma(\{t_0\})\).

To prove the matching upper limit, choose a continuous compactly supported bump \(f_\delta\), equal to one near \(t_0\), bounded between zero and one, and supported in a shrinking neighborhood of \(t_0\). Then

$$
\|f_\delta\|_{L^2(\sigma)}^2
\longrightarrow\sigma(\{t_0\}).
\tag{30}
$$

The function
\[
q_\delta(t)=\frac{1-f_\delta(t)}{t-t_0},
\]
defined as zero on the neighborhood where \(f_\delta=1\), lies in \(L^2(\tau)\): at infinity it is \(O(|t|^{-1})\), and near \(t_0\) it is bounded. Approximate it there by a polynomial \(q\), using (26). Then

$$
p(t)=1-(t-t_0)q(t),\qquad p(t_0)=1,
\tag{31}
$$

approximates \(f_\delta\) in \(L^2(\sigma)\), since
\[
\|(t-t_0)(q-q_\delta)\|_{L^2(\sigma)}
\le C_{t_0}\|q-q_\delta\|_{L^2(\tau)}.
\]
Fix this polynomial first. For all sufficiently large \(m\) it is admitted in (28), and its coefficient penalty tends to zero. Letting the approximation error and then \(\delta\) tend to zero proves

$$
\lambda_m(t_0)\downarrow\sigma(\{t_0\}).
\tag{32}
$$

For \(t_0=\sqrt E>0\), (32) is exactly (7).

Each \(U_m\) is continuous on a positive compact interval, and the sequence is decreasing. If that interval has no atoms, pointwise convergence to zero is uniform. Explicitly, for a prescribed positive tolerance, each point has a neighborhood on which one \(U_m\) is below that tolerance. A finite subcover and the largest of the finitely many indices work for the whole interval.

Atoms outside \(I\) do not obstruct this convergence. No transition support of an energy filter has to be removed. The proof still gives no quantitative rate: a narrowly concentrated continuous measure can require high polynomial degree.

## Physical multiplicity and exact finite check

For an actual eigenspace \(P_E\mathcal H_n\), (2) gives

$$
P_ESS^*P_E\ge\kappa P_E.
\tag{33}
$$

Its nonzero eigenvalues agree with those of \(S^*P_ES\), so

$$
\nu(\{E\})
\ge\kappa\,\dim\ker(H-E).
\tag{34}
$$

At \(E>0\), the normalized sixteen supercharges act on the complete physical eigenspace as a 256-dimensional Clifford factor. Thus a nonzero eigenspace has dimension at least 256. Equations (5) and (34) prove (6). Supersymmetry is applied to the exact eigenspace; it is not imposed on a finite oscillator compression.

For algebraic moment data, \(\mathcal P_m(E)-2/(256\kappa)\) is an explicit algebraic-coefficient polynomial. Strict positivity on a specified algebraic interval can be certified by a univariate root isolation or a polynomial positivity certificate. Testing finitely many sample energies without an intervening bound is insufficient.

Certified approximate moments also give valid bounds. If
\(\|\widetilde A_m^{(j)}-A_m^{(j)}\|\le\delta_j\),
replace \(A_m^{(j)}+\epsilon_m1\) in (4) by

$$
\widehat A_m^{(j)}
=\widetilde A_m^{(j)}+(\delta_j+\epsilon_m)1.
\tag{35}
$$

This matrix dominates \(A_m^{(j)}+\epsilon_m1\). Inverse order therefore decreases \(K_m^{(j)}\) and increases the resulting \(U_m\), preserving the atomic upper bound. All moment and finite-arithmetic errors must be included. For a fixed strictly successful exact certificate, sufficiently accurate enclosures preserve its strict margin.

## Ordinary-type version

The physical observation (14) is invariant under ordinary Spin(9). Decompose it into its finite ordinary multiplicity spaces and use the multiplicity trace in (3):

$$
m_{j,\lambda}
=\frac1{\dim V_\lambda}
\operatorname{Tr}\bigl(P_\lambda^JSS^*H^j\bigr).
\tag{36}
$$

The same polynomial-Gaussian bound, positivity, and convergence proof apply. If \(n_\lambda(E)\) counts ordinary copies in the eigenspace, its observed atom has mass at least \(\kappa n_\lambda(E)\). Thus a row is empty throughout \(I\) whenever
\[
\inf_{E\in I}\mathcal P_{m,\lambda}(E)>2/\kappa.
\]
Known positive representation multiplicities permit the corresponding stronger row thresholds.

Only finitely many ordinary labels occur. Their first coordinate is at most \(L+2(n^2-1)\), since the polynomial part has degree at most \(L\). The exact Cartan-row transfer in the ordinary-type certificate then reduces full positive-point exclusion to its finite candidate superspin list. Different rows may use different moment orders. Every row retains the full physical Hamiltonian images.

## Matrix moment refinement

Retaining the full compressed moments instead of their traces can sharpen the same finite test. Put

$$
\begin{gathered}
\mathbf M_j=S^*H^jS,\qquad
\mathbf A_m^{(r)}=(\mathbf M_{i+j+r})_{i,j=0}^{m},
\qquad r=0,1,\\
\mathbf V_m(E)=v_m(E)\otimes1_D,\\
\mathbf K_m(E)
=\mathbf V_m(E)^*
(\mathbf A_m^{(0)}+\epsilon_m1)^{-1}\mathbf V_m(E)
+E\,\mathbf V_m(E)^*
(\mathbf A_m^{(1)}+\epsilon_m1)^{-1}\mathbf V_m(E).
\end{gathered}
\tag{37}
$$

These are block moment matrices of the actual positive matrix-valued spectral measure. The finite matrix \(\mathbf K_m(E)\) is positive definite on \(E\ge0\). The matrix version of the even–odd minimization gives the Loewner bound

$$
\boxed{
G_E:=S^*P_ES\le\mathbf C_m(E):=2\mathbf K_m(E)^{-1},
\qquad E>0.
}
\tag{38}
$$

To prove it, symmetrize the positive matrix measure as in (24). For any vector \(v\), minimize the regularized quadratic integral of a vector polynomial \(p\) subject to \(p(\sqrt E)=v\). Constrained positive-matrix minimization gives \(v^*\mathbf K_m(E)^{-1}v\). The atom contributes \(v^*G_Ev/2\) to every such integral, proving (38). No simultaneous diagonalization of the moment matrices is used.

The matrices \(\mathbf C_m(E)\) decrease in Loewner order as \(m\) grows and \(\epsilon_m\) decreases. They converge in norm to \(G_E\) at every positive \(E\). Indeed the lower bound is (38); for the upper approximation use vector polynomials of the form \(p(t)v\), with the single scalar polynomial \(p\) constructed in (30)–(31) for the trace measure. Its approximation error bounds every matrix entry and every unit-vector quadratic form. Finite dimension then gives the asserted norm limit. On an atom-free positive compact band the norm convergence to zero is uniform.

By (33), every nonzero eigenvalue of \(G_E\) is at least \(\kappa\). The min–max principle therefore gives the pointwise multiplicity bound

$$
\boxed{
\dim\ker(H-E)
\le\#\{\lambda_j(\mathbf C_m(E))\ge\kappa\}
=\#\{\lambda_j(\mathbf K_m(E))\le2/\kappa\}.
}
\tag{39}
$$

In particular, fewer than 256 eigenvalues in the last set for every \(E\in I\) exclude positive point spectrum throughout \(I\). A simpler sufficient condition is

$$
\mathbf K_m(E)\succ(2/\kappa)1_D
\quad\text{for every }E\in I.
\tag{40}
$$

The entries of \(\mathbf K_m(E)\) are polynomials determined by finite block moments, so these are finite matrix-polynomial conditions on one real variable. They require rigorous control throughout the interval. Scalar-trace moments are cheaper; the block version retains correlations between observation columns. Neither version assigns a physical spectrum to a finite Galerkin Hamiltonian.

## Scope

This gives an eventually complete finite upper certificate for absence on any one positive compact band, once a certified exhaustive Gaussian frame has been fixed. Its input consists of a numerical eigenstate capture bound and finitely many full physical Gaussian moments, followed by a one-variable polynomial check. It avoids the separate finite-volume spectral-exhaustion task of the cosine-wave construction.

The full physical frame can still be very large, and its required moment order is not bounded here. A few moments of one trial vector bound only that vector's atomic overlap; they do not certify absence for all states. No successful full-band value, high-energy family of successful certificates, or positive eigenvalue is supplied. The original all-rank unbounded-point-spectrum question remains open.
