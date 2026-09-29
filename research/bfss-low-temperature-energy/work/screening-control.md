# Screening control

This note strengthens the actual Gibbs-state estimates in [interacting-rank-control.md](interacting-rank-control.md). For deletion of \(k\) colors, it proves a boundary oscillator second moment \(O_{m,I}(k^2N^2)\), and corresponding first and second moments for the tensor length of the corner charge. These estimates quantify how large a conjugate representation a screening construction must accommodate.

An exact angular-channel calculation then tests a natural physical replacement for the auxiliary rotor. One additional color, carrying a complex-vector screen coupled to the corner charge, can incur a cost of order \(N^{3/2}\) even after optimizing its radius. The calculation concerns a specified screening channel and the actual BFSS mixed quartic and cross kinetic terms. It is not a counterexample involving the true Gibbs measure, nor an exclusion of other recovery maps. No physical neutralization map with the required energy and multiplicity control, integrated-character estimate, or full-sequence planar limit is proved.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) fix the Hamiltonian, scalar regulator, and ordinary full-singlet trace. The previous rank-control note is left unchanged.

## Boundary moment

Let \(n=N-k\ge N/2\), \(n\ge2\), and let \(A=\mathfrak{su}(n)\) be the embedded corner color space. Its orthogonal complement \(B\) has dimension \(b=N^2-n^2\). Use the same frequency-one, mass-\(N\) bosonic occupation operators \(Q_N\) and \(Q_B\) as in [interacting-rank-control.md](interacting-rank-control.md). There are nine bosonic species. The fermion space is unrestricted.

**Theorem.** As an inequality of nonnegative quadratic forms,

\[
\boxed{\quad
\int_{SU(N)}U(g)^*Q_B^2U(g)\,dg
\le \frac{4k(k+1)}{N^2}Q_N^2+\frac{4k}{N}Q_N.
\quad}
\tag{1}
\]

Consequently the actual full-singlet Gibbs state at fixed \(m>0\), uniformly for \(\beta\in I\Subset(0,\infty)\), satisfies

\[
\langle Q_B^2\rangle
\le \frac{4k(k+1)}{N^2}\langle Q_N^2\rangle
+\frac{4k}{N}\langle Q_N\rangle
\le C_{m,I}k(k+1)N^2.
\tag{2}
\]

Only the already proved \(\langle Q_N^2\rangle=O_{m,I}(N^4)\), \(\langle Q_N\rangle=O_{m,I}(N^2)\), and gauge invariance are needed for this consequence. In particular, (1) is a genuine operator estimate, rather than a classical estimate applied to noncommuting occupation operators.

### One-particle compression

Write \(F=\mathbb C^N\), identify the complexified adjoint with the traceless subspace of \(F\otimes\bar F=\operatorname{End}(F)\), and let \(\Pi_{\mathrm{ad}}\) be its orthogonal projector. Let \(P\) be the rank-\(k\) fundamental projector onto the last \(k\) coordinates. On matrices, let \(L_PZ=PZ\) and \(R_PZ=ZP\). Define

\[
K=\Pi_{\mathrm{ad}}(L_P+R_P)\Pi_{\mathrm{ad}}.
\]

The orthogonal decomposition into the internal traceless block, cross blocks, boundary traceless block, and relative center diagonalizes both \(K\) and the boundary color projector \(P_B\). The eigenvalues of \(K\) on those spaces are respectively

\[
0,\qquad1,\qquad2,\qquad\frac{2n}{N}.
\tag{3}
\]

For the last value, use the normalized relative center
\(\operatorname{diag}(\sqrt{k/(nN)}\,1_n,-\sqrt{n/(kN)}\,1_k)\).
Thus \(P_B\le K\le2P_B\), and the two operators commute. Their bosonic second quantizations therefore obey

\[
Q_B^2\le(d\Gamma K)^2.
\tag{4}
\]

On the total occupation-\(q\) sector, embed each color factor into \(F\otimes\bar F\), retaining the nine flavor labels and then the symmetric subspace. Before that restriction, put

\[
A(P)=\sum_{i=1}^q(P_{L_i}+\bar P_{R_i}).
\]

If \(\Pi\) projects each matrix factor onto the traceless subspace, then

\[
d\Gamma K=\Pi A(P)\Pi,\qquad
(\Pi A(P)\Pi)^2\le\Pi A(P)^2\Pi.
\tag{5}
\]

The second inequality follows from
\(\Pi A^2\Pi-(\Pi A\Pi)^2=\Pi A(1-\Pi)A\Pi\ge0\).
It is this compression step that retains the needed quantum correction.

### Haar contraction

For a Haar-rotated rank-\(k\) projector, \(\mathbb EP=(k/N)1\). On two fundamental factors, the largest eigenvalue of \(\mathbb E(P\otimes P)\) is

\[
s=\frac{k(k+1)}{N(N+1)}.
\tag{6}
\]

This follows by taking the traces on the symmetric and alternating squares. On a fundamental and an antifundamental factor,

\[
\mathbb E(P\otimes\bar P)
=a1+\left(\frac{k}{N}-a\right)P_s,\qquad
a=\frac{k^2-k/N}{N^2-1},
\tag{7}
\]

where \(P_s\) projects onto the normalized maximally entangled vector. The eigenvalue \(k/N\) on that vector follows by direct contraction, and the total trace \(k^2\) determines the remaining eigenvalue \(a\).

The mixed contractions require the operator bound

\[
\sum_{j=1}^qP_s^{L_i,R_j}
\le\left(1+\frac{q-1}{N}\right)1
\quad\hbox{for each fixed }i.
\tag{8}
\]

For a proof, let \(V_j\) be the isometry from the remaining tensor factors into the subspace with the \(L_i,R_j\) pair maximally entangled. For \(j\ne l\), direct contraction of the two normalized entangled vectors gives \(\|V_j^*V_l\|=1/N\), while \(V_j^*V_j=1\). The block Gram operator \((V_j^*V_l)_{j,l}\) has norm at most \(1+(q-1)/N\), by the scalar Cauchy–Schwarz inequality on its block norms. Its nonzero spectrum agrees with that of \(\sum_jV_jV_j^*\), proving (8). Spectator factors do not change this bound.

Expanding \(A(P)^2\), there are \(2q\) diagonal terms, \(2q(q-1)\) ordered pairs of the same orientation, and \(2q^2\) mixed pairs. Equations (6)–(8) give

\[
\begin{aligned}
\mathbb EA(P)^2
\le\bigg[
&\frac{2qk}{N}
+2q(q-1)s+2q^2a\\
&+2\left(\frac{k}{N}-a\right)
q\left(1+\frac{q-1}{N}\right)
\bigg]1.
\end{aligned}
\tag{9}
\]

Use \(s\le k(k+1)/N^2\), \(a\le k^2/N^2\), and \(0\le k/N-a\le k/N\). The right side is at most

\[
\left[\frac{4k(k+1)}{N^2}q^2+\frac{4k}{N}q\right]1.
\]

Combine this with (4)–(5). Restriction to the traceless, flavor, and bosonic symmetric subspaces preserves the inequality. This proves (1) on every occupation sector. Finite \(Q_N\) cutoffs followed by monotone convergence prove the quadratic-form statement and the thermal consequence (2); \(Q_B\) commutes with \(Q_N\). The fermions are spectators in this operator estimate.

## Charge length

For an \(SU(n)\) highest weight, use its usual \(n\) real components with zero sum and define

\[
\ell(\lambda)=\frac12\sum_{i=1}^n|\lambda_i|.
\tag{10}
\]

This function is invariant under conjugation of the representation. Restricted to \(SU(n)\), the boundary color representation consists of trivial, fundamental, and antifundamental constituents. Each fundamental or antifundamental weight has length \((n-1)/n\le1\). Thus any highest weight occurring with boundary bosonic occupation \(q\) and boundary complex-fermion occupation \(f\) obeys

\[
\ell(\lambda)\le q+f\le q+8b.
\tag{11}
\]

Indeed, a highest weight of a constituent is a weight of the tensor or exterior product, and the triangle inequality bounds its length by the sum of the lengths of its one-particle weights. The number operators and representation projectors commute, so (11) is a sectorwise operator inequality. The global singlet pairs the corner and boundary charges as conjugates, preserving their length.

If \(p_\lambda\) is the actual corner charge distribution, (2), (11), and the previously proved \(\langle Q_B\rangle=O_{m,I}(b)\) give

\[
\boxed{\quad
\sum_\lambda p_\lambda\ell(\lambda)\le C_{m,I}kN,\qquad
\sum_\lambda p_\lambda\ell(\lambda)^2\le C_{m,I}k^2N^2
\quad(k\ge1).
\quad}
\tag{12}
\]

For example, the second estimate follows from
\(\ell(\lambda)^2\le2Q_B^2+128b^2\), \(b\le2kN\), and \(k(k+1)\le2k^2\). The case \(k=0\) is trivial.

For the corner adjoint Fock space, \(\lambda\) lies in the root lattice, so \(\ell(\lambda)\) is an integer. Abstractly, its conjugate can be realized inside at most \(\ell(\lambda)\) distinguishable adjoint tensor factors. To see this, split the positive and negative components into partitions \(\alpha,\beta\) of \(p=\ell(\lambda)\). The Cartan component of \(S_\alpha F\otimes S_\beta F^*\) has highest weight \(\lambda\), and this tensor product embeds into

\[
(F\otimes F^*)^{\otimes p}=(1\oplus\mathrm{ad})^{\otimes p}.
\tag{13}
\]

The bound (12) therefore improves the number of abstract screening factors needed at small \(k\). Equation (13) supplies neither a realization in BFSS's fixed bosonic species nor a bound on its interacting energy. Bose symmetry, multiplicity, and cross interactions must still be controlled.

## Physical vector screen

Here is an exactly calculable limitation on one candidate realization. Set \(N=n+1\), \(n\ge3\), and consider the matrix coordinates

\[
X=\begin{pmatrix}A(u)&0\\0&0\end{pmatrix},\qquad
A(u)=\sqrt n\left(uu^*-\frac1n1_n\right),\qquad
Y=\begin{pmatrix}0&z\\z^*&0\end{pmatrix},
\quad z=rv,
\tag{14}
\]

with \(u,v\) unit vectors, understood projectively when the common phase is removed. \(X\) and \(Y\) are two distinct BFSS spatial matrices. This specifies a corner orbit and an actual off-diagonal complex-vector coordinate. The calculation below is for the indicated angular channel over this orbit; it does not declare the lower-dimensional orbit itself to be a normalizable state of the full matrix-coordinate Hilbert space.

Since
\[
A(u)^2=n\left[\left(1-\frac2n\right)uu^*+\frac1{n^2}1_n\right],
\]
the actual BFSS interaction between these two matrices is exactly

\[
V_{\mathrm{mix}}
=-\frac N2\operatorname{Tr}[X,Y]^2
=Nz^*A(u)^2z
=Nnr^2\left[\left(1-\frac2n\right)|u^*v|^2+\frac1{n^2}\right].
\tag{15}
\]

The factor \(N/2\) includes the two ordered spatial pairs in the Hamiltonian. Also
\(\operatorname{Tr}A(u)^2=n-1\), so the corner radial fourth moment on this orbit is \((n-1)^2\).

### Singlet angular coupling

The complex projective harmonics of bidegree \((h,h)\) carry the irreducible representation

\[
\lambda_h=h(\omega_1+\omega_{n-1}),\qquad
C_2(\lambda_h)=2h(h+n-1).
\tag{16}
\]

This representation is self-conjugate and center-neutral. Couple the two copies, on the \(u\) and \(v\) factors, to their normalized invariant vector. Each angular marginal is maximally mixed on that representation and has uniform spatial density. The wavefunction is its reproducing kernel, hence a scalar multiple of

\[
P_h^{(n-2,0)}(2x-1),\qquad x=|u^*v|^2.
\tag{17}
\]

One can obtain (17) without a normalization convention for projective harmonics: invariance makes the kernel a degree-\(h\) polynomial in \(x\), orthogonal to all lower degrees; independent uniform projective vectors give the weight \((n-1)(1-x)^{n-2}\,dx\). These properties characterize the displayed Jacobi polynomial up to its irrelevant scalar factor.

Under the squared singlet kernel, orthogonality and the central coefficient of the [Jacobi three-term recurrence, DLMF 18.9.2_2](https://dlmf.nist.gov/18.9#E2_2), give

\[
\mu_{n,h}:=\langle x\rangle
=\frac12\left[
1-\frac{(n-2)^2}{(2h+n-2)(2h+n)}
\right].
\tag{18}
\]

Indeed, the coefficient of \(P_h^{(\alpha,\beta)}\) in multiplication by its argument is \((\beta^2-\alpha^2)/[(2h+\alpha+\beta)(2h+\alpha+\beta+2)]\); put \(\alpha=n-2,\beta=0\) and \(x=(1+\text{argument})/2\). If \(h/n\to c>0\), then

\[
\mu_{n,h}\longrightarrow
\frac12\left[1-(2c+1)^{-2}\right]>0.
\tag{19}
\]

The uniform marginals therefore do not justify replacing \(\langle|u^*v|^2\rangle\) by the independent-marginal value \(1/n\).

### Energy cost

The actual metric of the cross coordinate is \(\operatorname{Tr}(dY)^2=2|dz|^2\). Its kinetic operator is therefore \(-\Delta_z/(4N)\). A phase-neutral harmonic of bidegree \((h,h)\) has spherical degree \(2h\), with eigenvalue \(4h(h+n-1)\), so its angular kinetic energy at radius \(r\) is

\[
T_{\mathrm{angular}}=\frac{h(h+n-1)}{Nr^2}.
\tag{20}
\]

Phase neutrality also gives zero charge under the relative block \(U(1)\); the screen is not relying on an inadmissible charged baryon. For this fixed singlet angular channel, define

\[
\kappa_{n,h}
=\left(1-\frac2n\right)\mu_{n,h}+\frac1{n^2}.
\]

At fixed \(r>0\), (15) gives \(\langle V_{\mathrm{mix}}\rangle=Nn\kappa_{n,h}r^2\). For any normalized radial state in this channel, radial kinetic energy is nonnegative, and

\[
\begin{aligned}
\langle T_{\mathrm{screen}}+V_{\mathrm{mix}}\rangle
&\ge\frac{h(h+n-1)}N\langle r^{-2}\rangle
+Nn\kappa_{n,h}\langle r^2\rangle\\
&\ge
\boxed{\,2\sqrt{h(h+n-1)n\kappa_{n,h}}\,}.
\end{aligned}
\tag{21}
\]

The last inequality uses \(\langle r^{-2}\rangle\langle r^2\rangle\ge1\) and the arithmetic-geometric mean inequality. Infinite inverse-radius moment only strengthens the bound.

For \(h/n\to c>0\), the lower bound (21) is of order \(n^{3/2}\), whereas the auxiliary rotor energy \(C_2(\lambda_h)/n\) is only of order \(n\). A fixed screen radius incurs a mixed quartic cost of order \(n^2\). The charge and marginal entropy nevertheless have the scales already controlled for a one-color deletion:

\[
C_2(\lambda_h)=O(n^2),\qquad
\ell(\lambda_h)=h=O(n),\qquad
\log\dim\lambda_h=O(n),\qquad
(\operatorname{Tr}A^2)^2=O(n^2).
\tag{22}
\]

For the entropy claim,
\[
\dim\lambda_h
=\binom{n+h-1}{h}^2-\binom{n+h-2}{h-1}^2
\]
is enough. The invariant fermion vacuum has zero Yukawa expectation, so it supplies no negative Yukawa cancellation in this specified bosonic screening channel. Positive scalar mass terms only add energy.

This calculation rules out an \(O(N)\) screen cost for the displayed angular channel, including optimization of its radial wavefunction. It does not prove that the channel has substantial weight in the actual Gibbs state, that every physical screen costs \(N^{3/2}\), or that such a cost would preclude a planar limit. A construction using other representations, other matrix directions, or correlated fermions remains possible. Promoting the orbit calculation to a uniform comparison of full BFSS Gibbs spaces would itself require additional work.

## Audit

An independent agent rederived the operator compression (3)–(5), the same- and opposite-orientation Haar coefficients (6)–(7), the entangled-projector inequality (8), the occupation-cutoff domain passage, and the representation-length bound (11). All constants in (1) passed.

The screening-channel calculation was independently checked by contracting the displayed block commutator and using the actual cross-coordinate metric. The angular expectation (18) was checked against the primary DLMF recurrence and also by a separate exact rational integration, without using that recurrence. In the second calculation, expand

\[
P_h^{(n-2,0)}(2x-1)
=\sum_{j=0}^h
\binom{h+n-2}{j}\binom hj(x-1)^{h-j}x^j,
\]

square it, and integrate each monomial with
\[
\int_0^1x^a(1-x)^{n-2}\,dx
=\frac{a!(n-2)!}{(a+n-1)!}.
\]

The exact ratios for \((n,h)=(3,1),(4,2),(5,3),(8,4),(12,7)\) were respectively \(7/15,11/24,5/11,47/112,131/312\), agreeing with (18). This finite arithmetic check supplements the all-degree recurrence proof.

## Remaining estimate

The new charge-length and boundary-occupation moments quantify the size of a possible physical screening system. The natural vector screen shows why separate isotropic marginals and marginal charge bounds do not control its interaction: forming the singlet correlates the screen orientation with the corner matrix. A valid BFSS recovery needs an estimate for such terms as \(\langle Z^*A_I^2Z\rangle\), or a different construction that controls the mixed quartic and Yukawa terms together while preserving the required multiplicities.

Neither this note nor the prior corner comparison supplies the rank relation needed for full-sequence uniqueness. In particular, an adjacent-rank pressure increment of order \(1/N\), even if obtained, is not a convergence theorem.
