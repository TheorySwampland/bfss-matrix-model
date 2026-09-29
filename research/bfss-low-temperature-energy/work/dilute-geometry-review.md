# Dilute-block geometry review

This is an independent audit of the block-gauge construction. The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read before the audit. The exact local geometry, Jacobian cancellation, global equivariance criterion, and conditional angular bound below are established. They do not by themselves prove the complete dilute-block energy and entropy estimate: the main construction must still provide its cutoff, conditional Gaussian, fermion state, and uniform support bounds.

Write \(N=k+n\), \(G=SU(N)\), and \(K=S(U(k)\times U(n))\). Decompose the real space of traceless Hermitian matrices orthogonally as \(\mathfrak h=\mathfrak k\oplus\mathfrak m\), where \(\mathfrak k\) is block diagonal and \(\mathfrak m\) is cross block. Its real cross dimension is \(2kn\). All color generators have \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), hence \(\sum_{bc}(f^{abc})^2=2N\).

## Exact local metric

On the ordered spectral-cluster region use

\[
D=X_1=
\begin{pmatrix}
A-\frac nN rI_k&0\\
0&B+\frac kN rI_n
\end{pmatrix},
\qquad \operatorname{Tr}A=\operatorname{Tr}B=0,
\]

with every eigenvalue of the second block larger than every eigenvalue of the first block. The other matrices \(Y_I=X_I\), \(2\le I\le9\), remain completely arbitrary, including their cross entries. Let \(q=(D,Y_2,\ldots,Y_9)\) denote the slice variable, and let \(\theta\in\mathfrak m\) be a local quotient-gauge tangent. Define

\[
L_D\theta=i[\theta,D],
\qquad
C_Y\theta=(0,i[\theta,Y_2],\ldots,i[\theta,Y_9]).
\]

The first component of a slice tangent is block diagonal and therefore orthogonal to \(L_D\theta\). The Euclidean matrix metric is exactly

\[
\|dq+C_Y\theta\|^2+\|L_D\theta\|^2.
\tag{1}
\]

Its block matrix and determinant are

\[
g=
\begin{pmatrix}
1&C_Y\\ C_Y^*&C_Y^*C_Y+L_D^*L_D
\end{pmatrix},
\qquad
\det g=\det(L_D^*L_D).
\tag{2}
\]

Thus the measure Jacobian is independent of the transverse matrices despite their appearance in the metric. If \(\mathcal D Z=Z(B+kr/N)-(A-nr/N)Z\) on the complex cross space, define

\[
h(D)=\det_{\mathbb C}\mathcal D
=\prod_{i=1}^k\prod_{\mu=1}^n
\left(r+b_\mu-a_i\right)>0.
\]

Then

\[
dX=c_{N,k}\,h(D)^2\,dq\,d\mu_{G/K}.
\tag{3}
\]

The constant \(c_{N,k}\) only records the fixed Haar and coordinate normalization. It is removed when normalizing the embedding and has no entropy cost.

For a covector \((p,j)\), the inverse metric has the exact quadratic form

\[
\langle(p,j),g^{-1}(p,j)\rangle
=\|p\|^2+
\left\langle j-C_Y^*p,
(L_D^*L_D)^{-1}(j-C_Y^*p)\right\rangle.
\tag{4}
\]

In particular, merely retaining the gauge-orbit inertia from \(X_1\) while dropping \(C_Y^*p\) is incorrect. Equation (4) supplies the required transverse orbital generator.

Let \(Q_a\) be the self-adjoint fermion gauge generator and \(\mathcal L_a=-i(C_Yt^a)\cdot\nabla_Y\) the transverse bosonic generator, for \(t^a\in\mathfrak m\). For a gauge-equivariant slice wavefunction \(\varphi\), the additional kinetic form is

\[
\frac1{2N}\int h^2\,
\left\|(L_D^*L_D)^{-1/2}(Q-\mathcal L)\varphi\right\|^2dq.
\tag{5}
\]

The sign convention for both generators can be reversed together without changing this formula.

## Harmonic Jacobian factor

The flat slice metric in the distinguished matrix is

\[
\operatorname{Tr}(dA)^2+\operatorname{Tr}(dB)^2
+\frac{kn}{N}\,dr^2.
\]

Consequently its Laplacian is

\[
\Delta_{\mathrm{slice},1}
=\Delta_A+\Delta_B+\frac N{kn}\partial_r^2.
\tag{6}
\]

The polynomial \(h\) is harmonic for (6). To see this, let \(v_k,v_n,v_N\) denote the eigenvalue Vandermonde polynomials, with a consistent ordering. Then

\[
v_N=v_kv_nh.
\]

Every Vandermonde polynomial is harmonic in its eigenvalues. The radial part of the flat Hermitian-matrix Laplacian in each block is \(\Delta+2\nabla\log v\cdot\nabla\). Expanding \(\Delta(v_kv_nh)=0\), and using \(\Delta v_k=\Delta v_n=0\), gives \(\Delta_{\mathrm{slice},1}h=0\). Removing the total trace does not alter the identity because all three Vandermondes are invariant under a common eigenvalue translation. The relative coordinate must retain precisely the coefficient \(N/(kn)\) in (6).

For a smooth compactly supported vector-valued \(f\) inside the separated region, put \(\varphi=h^{-1}f\). Integration by parts gives

\[
\int h^2\|\nabla_1(h^{-1}f)\|^2dq
=\int\left(\|\nabla_1f\|^2
+\frac{\Delta_{\mathrm{slice},1}h}{h}\|f\|^2\right)dq
=\int\|\nabla_1f\|^2dq.
\tag{7}
\]

This is exact, including any distinguished-matrix dependence of the internal conditional vector. Since \(C_Y\) differentiates only the transverse matrices, it does not differentiate \(h\), and the factor \(h^{-1}\) cancels from (5) against the measure. An extension to the form domain follows by approximation whenever the support stays a positive distance from the gap boundary and the displayed energies are finite.

## Global singlet criterion

Let \(\Omega_k\) be the open set where the \(k\)-th and \((k+1)\)-st ordered eigenvalues of \(X_1\) differ. The spectral projector onto the first \(k\) eigenvalues is smooth on \(\Omega_k\), even when eigenvalues inside either cluster coincide. There is a global associated-bundle description

\[
\Omega_k\cong G\times_K\mathcal S_k,
\]

where \(\mathcal S_k\) is the ordered block slice including all transverse entries. A smooth slice vector therefore defines a global smooth singlet exactly when it is \(K\)-equivariant. Individual local diagonalization charts are unnecessary. Ordering the clusters also removes a block-exchange ambiguity when \(k=n\).

The fermion space splits into the graded tensor product of the Clifford modules for \(\mathfrak{su}(k)\), \(\mathfrak{su}(n)\), the relative scalar, and \(\mathfrak m\), each with 16 real spinor species. On the cross space there are 16 complex fermion species valued in \(W=\operatorname{Hom}(\mathbb C^n,\mathbb C^k)\). For a strictly ordered cluster gap, the massive fermion ground state fills the same eight \(\Gamma^1\) eigenspecies for every cross color mode; it is independent of the positive gap magnitudes and of the eigenvectors within the blocks.

The cross Clifford vacuum carries the spin-lift character \(\det(W)^{-8}\), while the eight filled species carry \(\det(W)^8\). Their product is trivial on the full group \(K\), including its relative \(U(1)\). Thus the cross sea itself has no stabilizer character or determinant-line obstruction. Tensoring it with an active singlet, a spectator equivariant state, and a fixed relative-scalar fermion vector satisfies the required equivariance. A main construction must still use a smooth cutoff supported within the cluster gap before extending the state by zero.

## Conditional angular bound

Assume all cross gaps exceed \(\delta>0\). Assume also that, at each distinguished-matrix slice point, the transverse bosonic factor is a product of eight centered real Gaussians with positive color frequency matrices, all frequencies lying between \(\omega_{\min}\) and \(\omega_{\max}\). Set \(\kappa=\omega_{\max}/\omega_{\min}\ge1\). The frequency matrices may depend on the distinguished matrix; only their transverse Gaussian form is used here. Scalar cutoffs depending solely on the distinguished matrix do not alter this calculation.

For one Gaussian \(b(y)\propto\exp(-Ny^{\mathsf T}Wy/2)\), diagonalize \(W\) orthogonally. The complete bosonic color Casimir is

\[
\sum_a\|\mathcal L_ab\|^2
=\frac18\sum_{abc}(f^{abc})^2
\frac{(\omega_b-\omega_c)^2}{\omega_b\omega_c}
\le\frac\kappa4N(N^2-1).
\tag{8}
\]

The inequality follows from \(r+r^{-1}-2\le\kappa\) for \(\kappa^{-1}\le r\le\kappa\), and \(\sum_{abc}(f^{abc})^2=2N(N^2-1)\). There are eight transverse matrices. Their individual generator expectations vanish, so cross terms between distinct Gaussian factors vanish. Restricting the positive generator sum to \(\mathfrak m\) only decreases it. Hence

\[
\sum_{a\in\mathfrak m}\|\mathcal L_ab\|^2
\le2\kappa N(N^2-1).
\tag{9}
\]

Let \(u\) be an arbitrary normalized internal fermion vector, tensored with the half-filled cross sea \(\Omega_{\mathfrak m}\). No internal covariance assumption is needed for the following compressed Casimir identity:

\[
\sum_{a\in\mathfrak m}
\langle\Omega_{\mathfrak m}|Q_a^2|\Omega_{\mathfrak m}\rangle
=8Nkn\,1_{\mathrm{internal}}.
\tag{10}
\]

Here \(\mathfrak h=\mathfrak k\oplus\mathfrak m\) is the symmetric-pair decomposition, so \(Q_a\) for \(a\in\mathfrak m\) contains one internal and one cross fermion. The scalar cross contraction in its square contributes \(16/4=4\) times \(\sum_{a\in\mathfrak m,b\in\mathfrak k,c\in\mathfrak m}(f^{abc})^2\). For each cross \(a\), this restricted sum is \(N\), since the two orders of its internal and cross indices divide the full value \(2N\) equally. With \(\dim_{\mathbb R}\mathfrak m=2kn\), the scalar contribution is \(8Nkn\).

The non-scalar cross covariance is proportional to \(\Gamma^1\otimes J_{\mathfrak m}\), where \(J_{\mathfrak m}\) is the \(K\)-invariant complex structure on the cross representation. Its color coefficient after summing \(a\) is, up to an irrelevant sign, \(\operatorname{Tr}_{\mathfrak m}(\operatorname{ad}_b\operatorname{ad}_{b'}J_{\mathfrak m})\). Only the antisymmetric part in \((b,b')\) survives. It is proportional to \(\operatorname{Tr}_{\mathfrak m}(J_{\mathfrak m}\operatorname{ad}_{[b,b']})\), which vanishes: \(J_{\mathfrak m}\) commutes with the \(K\)-action and the complex representation trace annihilates commutators. This proves (10), including arbitrary internal fermion states.

Moreover \(\langle Q_a\rangle=0\) for every cross generator, since the cross sea has zero odd-fermion expectation. For the conditional product \(b(Y)u\otimes\Omega_{\mathfrak m}\), the interference between \(Q_a\) and \(\mathcal L_a\) is therefore zero. Applying the gap bound to the positive inverse-metric form and then (9)–(10) gives

\[
\boxed{
T_{\mathrm{angular}}
\le\frac{\kappa(N^2-1)+4kn}{\delta^2}.
}
\tag{11}
\]

There is no extra factor of two in (11). The exact fermion identity and stabilizer character were also independently checked by a delegated Clifford-representation audit. If the boson and fermion conditional factors become entangled through the transverse matrices, or a cutoff depends on those matrices, the interference and generator estimates must be checked again; (11) should not be applied to such a modified trial by assumption.

## Review status

No local-metric, radial-Jacobian, stabilizer, or global-chart obstruction was found under the stated conditions. The angular estimate is derived rather than an adiabatic approximation. This review establishes only these geometric components; the complete spectral cutoff, trial normalization after that cutoff, remaining Hamiltonian expectation, entropy embedding, and parameter-limit argument belong to the main dilute-block construction and require their own verification.

## Multiple-block extension

The same geometric derivation applies to a fixed number \(\ell\) of ordered separated clusters of ranks \(n_1,\ldots,n_\ell\), with \(\sum_jn_j=N\). Put

\[
K=S\left(\prod_{j=1}^{\ell}U(n_j)\right),
\qquad
D=\operatorname{diag}(A_j+c_jI_{n_j})_{j=1}^{\ell},
\qquad
\operatorname{Tr}A_j=0,\quad \sum_jn_jc_j=0.
\]

Assume every eigenvalue in cluster \(i\) is below every eigenvalue in cluster \(j\) when \(i<j\). The ordered spectral projectors define a smooth flag, and the associated-bundle description is again \(G\times_K\mathcal S\). With \(\mathfrak p=\mathfrak k^\perp\), equations (1)–(5) hold verbatim after replacing the two-block cross space by \(\mathfrak p\). In particular the Jacobian remains independent of every transverse matrix:

\[
h(D)=
\prod_{i<j}\prod_{\alpha=1}^{n_i}\prod_{\beta=1}^{n_j}
(c_j-c_i+a_{j,\beta}-a_{i,\alpha}),
\qquad dX=c\,h^2dq\,d\mu_{G/K}.
\tag{12}
\]

The Vandermonde identity \(v_N=h\prod_jv_{n_j}\) proves that \(h\) is harmonic for the complete flat block-diagonal Laplacian. The relative-center metric must not be replaced by an unweighted Euclidean metric in the \(c_j\). It is the restriction of \(\sum_jn_jdc_j^2\) to \(\sum_jn_jdc_j=0\). More explicitly, for

\[
r_i=c_i-c_\ell\quad(1\le i<\ell),
\qquad
c_\ell=-\frac1N\sum_{i<\ell}n_ir_i,
\]

the metric and its inverse are

\[
M_{ij}=n_i\delta_{ij}-\frac{n_in_j}{N},
\qquad
(M^{-1})_{ij}=\frac{\delta_{ij}}{n_i}+\frac1{n_\ell}.
\tag{13}
\]

Consequently

\[
\Delta_{\mathrm{relative}}
=\sum_{i<\ell}\frac1{n_i}\partial_{r_i}^2
+\frac1{n_\ell}\left(\sum_{i<\ell}\partial_{r_i}\right)^2.
\tag{14}
\]

Together with \(\sum_j\Delta_{A_j}\), this is the operator that annihilates (12). It also shows that relative-center packets of fixed width in the \(r_i\), with \(n_j/N\) bounded below, have longitudinal kinetic energy \(O(N^{-2})\) for fixed \(\ell\), before division by \(N^2\).

Each pairwise cross fermion sea is \(K\)-trivial by the same determinant cancellation as in the two-block case. The Clifford decomposition into all internal color blocks, the \(\ell-1\) relative scalar colors, and all cross pairs is orthogonal. Its tensor product therefore supplies a compatible product sea with no extra flag-bundle phase. Internal singlets and the relative-scalar fermions satisfy the remaining stabilizer condition.

The two-block compressed Casimir identity (10) is not used in this extension. For \(\ell\ge3\), \([\mathfrak p,\mathfrak p]\) can have a \(\mathfrak p\) component, so its symmetric-pair proof does not extend. A uniform full-space bound suffices. In the realization with eight complex adjoint fermion species, every torus weight has coordinates \(|\lambda_i|\le8(N-1)\). Every highest weight is such a weight, and its Casimir in the present normalization is

\[
C_2(\lambda)=\sum_i\lambda_i(\lambda_i+N+1-2i)
\le72N(N-1)^2\le72N^3.
\tag{15}
\]

The first inequality follows by bounding the quadratic part by \(64N(N-1)^2\) and the absolute linear part by \(8N(N-1)^2\). Thus the sum of squared fermion generators over \(\mathfrak p\) is bounded by \(72N^3\) on the entire fermion space.

For conditional centered transverse Gaussians with frequency ratio at most \(\kappa\), the bosonic estimate (9) is unchanged. When the fermion factor is independent of the transverse coordinates, every bosonic charge has zero expectation, so the boson–fermion interference vanishes without an assumption on the fermion charge expectation. If all cross gaps are at least \(\delta\), the resulting bound is

\[
\boxed{
T_{\mathrm{angular}}
\le\frac{\kappa(N^2-1)+36N^2}{\delta^2}.
}
\tag{16}
\]

For fixed \(\ell\), fixed positive rank fractions, fixed distinct ordered center ratios \(c_j/R\), and pair frequencies proportional to \(R|c_j/R-c_i/R|\), the maximal frequency is \(O(R)\), the gap is bounded below by a positive constant times \(R\), and (16) vanishes after division by \(N^2\) as \(R\to\infty\), provided the smallest internal or relative frequency stays positive at this step. This extension verifies the geometry and angular control only; all energy, cutoff, entropy, and subsequent \(\ell\)-limit arguments remain separate.
