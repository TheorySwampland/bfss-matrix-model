# Cluster trace upper route

This note proves two ingredients for an upper estimate on the actual full-singlet BFSS trace: a spectral-gap IMS decomposition with subplanar overhead, and arbitrary-state estimates for every Yukawa term that connects separated blocks. The latter preserve the exact fast oscillator zero-point cancellation. They do not assume that the thermal state is in a fast vacuum.

The transverse quartic potential is nonnegative on the complete matrix space, but it does not dominate the sum of the internal block quartics. An explicit example below rules out that direct factorization. The subsequent [local trace theorem](cluster-local-trace.md) controls the full Dirichlet trace when internal matrix amplitudes are bounded; its result and the remaining high-amplitude coverage gap are recorded at the end of this note. No finite thermal mass-removal limit or required full-sequence limit in [the problem](../input/problem.md) is proved.

The complete [entry](../ENTRY.md) and problem were read. The exact spectral-block geometry is from [multi-block entropy](multi-block-entropy.md#block-coordinate), and the fermionic Casimir estimate is from [Gram entropy](gram-entropy.md#color-casimir-bound). The IMS geometry and both Yukawa estimates were independently checked by separate collaborators. The geometric proof is recorded in [the IMS review](cluster-ims-review.md), and equations (6)–(24), including their scopes and remaining gap, passed the [Yukawa and quartic audit](cluster-yukawa-review.md).

## Spectral localization

Write \(d=N^2-1\), and let

\[
\lambda_1(X_1)\le\cdots\le\lambda_N(X_1),\qquad
g_j=\lambda_{j+1}-\lambda_j.
\]

Fix \(R>0\). Choose a smooth nondecreasing function \(\theta:[0,\infty)\to[0,\pi/2]\) that is zero on \([0,1]\), equals \(\pi/2\) on \([2,\infty)\), and has \(\|\theta'\|_\infty=C_\theta\). For each subset \(S\subset\{1,\ldots,N-1\}\), set

\[
\chi_S(X_1)=
\prod_{j\in S}\sin\theta(g_j/R)
\prod_{j\notin S}\cos\theta(g_j/R).
\tag{1}
\]

These are gauge-invariant bounded Lipschitz multipliers and \(\sum_S\chi_S^2=1\). The label \(S\) cuts the ordered eigenvalue list into consecutive blocks. On the support of \(\chi_S\), every cut gap is at least \(R\), and each uncut adjacent gap is at most \(2R\). Thus a block of rank \(n_i\) has spectral diameter at most \(2(n_i-1)R\). The latter is not a rank-independent diameter bound.

At a simple spectrum, \(\nabla\lambda_j=P_j-N^{-1}1\) in the tracefree Hilbert–Schmidt metric, so

\[
\nabla g_j=P_{j+1}-P_j,\qquad |\nabla g_j|^2=2.
\]

Differentiating the tensor product of sine/cosine vectors gives

\[
\sum_S|\nabla\chi_S|^2
=\frac2{R^2}\sum_{j=1}^{N-1}\theta'(g_j/R)^2
\le\frac{2(N-1)C_\theta^2}{R^2}.
\tag{2}
\]

The equality does not require distinct gap gradients to be orthogonal: cross terms vanish because the derivative of each unit sine/cosine vector is orthogonal to that vector. Ordered eigenvalues are globally Lipschitz, the simple-spectrum set has full measure, and (2) therefore holds almost everywhere. At collisions the cutoff is locally constant in the vanishing gap, so no singular eigenvector derivative enters this calculation.

For the original singlet quadratic form \(q_{N,m}\), the IMS identity is consequently

\[
\sum_Sq_{N,m}[\chi_S\Psi]
=q_{N,m}[\Psi]+\frac1{2N}
\int\sum_S|\nabla\chi_S|^2|\Psi|^2
\le q_{N,m}[\Psi]+\frac{C_\theta^2}{R^2}\|\Psi\|^2.
\tag{3}
\]

All potential and fermionic terms commute with these scalar multipliers. Gauge invariance ensures that every localized vector remains in the same singlet Hilbert space.

For a precise trace consequence use the enlarged open spectral region

\[
U_S=\{g_j>R/2\ (j\in S),\quad g_j<3R\ (j\notin S)\}.
\]

The multiplier \(\chi_S\) vanishes in a neighborhood of every boundary component of \(U_S\). Let \(H_S^D\) be the singlet Dirichlet realization of the original regulated Hamiltonian on this region. It is the closed form restriction, not a Born–Oppenheimer Hamiltonian. Since the full regulated singlet operator has compact resolvent and is nonnegative, its Dirichlet restriction has these properties as well.

The map \(W\Psi=(\chi_S\Psi)_S\) is an isometry into the direct sum of the local form domains. Applying the variational principle to (3) gives

\[
\boxed{\quad
Z_{N,m}(\beta)
\le e^{\beta C_\theta^2/R^2}
\sum_{S\subset\{1,\ldots,N-1\}}
\operatorname{Tr}e^{-\beta H_S^D}.
\quad}
\tag{4}
\]

One proof first compares counting functions: any spectral subspace of the full Hamiltonian below energy \(E\) maps isometrically to a subspace with direct-sum Rayleigh quotient at most \(E+C_\theta^2/R^2\). Integration of that counting inequality gives (4). It does not use operator monotonicity of the exponential.

There are only \(2^{N-1}\) labels. Thus replacing the sum by its largest term changes normalized pressure by at most

\[
\frac{\beta C_\theta^2}{N^2R^2}
+\frac{(N-1)\log2}{N^2},
\tag{5}
\]

which vanishes when \(N\to\infty\) at fixed \(R\). The same remains true if \(R\) depends on a fixed positive mass, because the rank limit is first. This part of the cluster strategy has neither an extensive localization cost nor an extensive channel-count entropy.

## Fast fiber

Work in an ordered spectral-block chart with cross gaps at least \(r>0\). In the application to (4), the larger Dirichlet region has \(r=R/2\). The number of blocks may be arbitrary. Write

\[
X_1=D,\qquad X_I=A_I+Z_I\quad(2\le I\le9),
\]

where \(A_I\) is block diagonal and \(Z_I\) is off block. Relative scalar centers are included in \(A_I\). The exact partial-Vandermonde isometry puts the longitudinal radial kinetic form in flat block coordinates and leaves a nonnegative gauge-orbit kinetic form. In the estimates below only transverse coordinates are differentiated, so no derivative of a \(D\)-dependent diagonalization is taken.

Freeze \(D\). Diagonalizing it within each block identifies positive cross gaps \(\delta_{ab}\ge r\). Let

\[
\Omega_{ab}=\sqrt{\delta_{ab}^2+m^2}.
\]

The fast Hamiltonian includes the kinetic energy of the eight cross matrices, their commutator potential with \(D\), their scalar mass, and the cross-fermion part of the Yukawa term linear in \(D\). For each cross pair there are sixteen real oscillators of frequency \(\Omega_{ab}\) and sixteen complex fermion modes of excitation energy \(\delta_{ab}\). Consequently

\[
H_{\rm fast}=N_b+F_{\rm exc}+c_m(D),\qquad
N_b=\sum_j\Omega_j a_j^\dagger a_j,\qquad
F_{\rm exc}\ge r\,\mathcal N_f,\qquad
c_m(D)=8\sum_{a<b\ {\rm cross}}(\Omega_{ab}-\delta_{ab})\ge0.
\tag{6}
\]

Here \(j\) runs over orthonormal real cross coordinates and the eight transverse indices. \(F_{\rm exc}\) counts excitations above the balanced cross-fermion ground state. The internal block Yukawa terms are excluded from \(H_{\rm fast}\).

Its cross-sector trace is exactly

\[
\operatorname{Tr}_{\rm cross}e^{-\beta H_{\rm fast}}
=\prod_{a<b\ {\rm cross}}
\left[
\frac{\cosh(\beta\delta_{ab}/2)}
{\sinh(\beta\Omega_{ab}/2)}
\right]^{16}
\le\coth(\beta r/2)^{16p_c},
\tag{7}
\]

where \(p_c=\sum_{i<j}n_in_j\le N^2/2\). In particular,

\[
\log\operatorname{Tr}_{\rm cross}e^{-\beta H_{\rm fast}}
\le16N^2\frac{e^{-\beta r}}{1-e^{-\beta r}}.
\tag{8}
\]

Unlike the full unseparated frozen expression in [thermal infrared bound](thermal-infrared-bound.md#exact-frozen-transverse-trace), (7) has no small-gap singularity: those gaps are inside blocks and have not been assigned to this fast sector.

## Cross-coordinate Yukawa estimate

Write the complete Yukawa potential as \(F(X)=\sum_{I,a}x_I^aB_{Ia}\). Each \(B_{Ia}\) is self-adjoint on the complete fermion space. The reviewed Casimir estimate gives

\[
\sum_aB_{Ia}^2\le\frac{80}{3}Nd\,1.
\tag{9}
\]

Let \(F_Z\) be all Yukawa terms whose bosonic coordinate is off block and transverse. In a frozen orthonormal oscillator basis,

\[
F_Z=\sum_jq_jB_j,\qquad
q_j=\frac{a_j+a_j^\dagger}{\sqrt{2N\Omega_j}}.
\]

For every \(\varepsilon>0\), completion of an annihilation square gives

\[
\begin{aligned}
&\varepsilon\Omega_j a_j^\dagger a_j+q_jB_j
+\frac{B_j^2}{2\varepsilon N\Omega_j^2}\\
&\quad=
\left(\sqrt{\varepsilon\Omega_j}\,a_j+
\frac{B_j}{\sqrt{2\varepsilon N\Omega_j^2}}\right)^\dagger
\left(\sqrt{\varepsilon\Omega_j}\,a_j+
\frac{B_j}{\sqrt{2\varepsilon N\Omega_j^2}}\right)\ge0.
\end{aligned}
\tag{10}
\]

The \(B_j\) commute with bosonic operators; distinct \(B_j\) need not commute with one another. Orthogonal changes of color coordinates preserve their summed square. Restricting (9) to cross coordinates and summing the eight transverse indices therefore gives

\[
\boxed{\quad
F_Z\ge-\varepsilon N_b-
\frac{320d}{3\varepsilon r^2}.
\quad}
\tag{11}
\]

This is an operator form bound on all bosonic and fermionic states. It applies to any number of blocks; no special two-block commutator algebra is used. A fiberwise proof followed by integration proves it for variable \(D\). Its scale is \(N^2/r^2\), rather than an artificial extensive negative energy proportional to the separation.

## Block-diagonal Yukawa on cross fermions

The remaining connecting Yukawa term is \(F_{A,c}\): its boson is block diagonal and transverse, but its two fermions are cross fermions. This term also admits an arbitrary-state bound.

Let \(\mathfrak p\) be the real off-block Hermitian space. On each ordered block pair, its identification with complex rectangular matrices supplies an orthogonal complex structure \(J_{\rm or}\). A block-diagonal matrix acts complex-linearly on that rectangular space, so its real adjoint generator \(C_A=i[A,\cdot]\) commutes with \(J_{\rm or}\). The balanced cross-fermion vacuum has complex structure

\[
Q=\pm\Gamma^1\otimes J_{\rm or}.
\]

Only the sign of each cross gap enters this expression. Its constancy on an ordered block pair does not require \(D\) to commute with \(A_I\).

In real Majorana coordinates write

\[
F_{A,c}=\frac i2\psi^T\mathsf A\psi,
\qquad
\mathsf A=\pm\sum_{I=2}^9\Gamma^I\otimes C_{A_I}|_{\mathfrak p}.
\]

The gamma anticommutator implies \(\{Q,\mathsf A\}=0\). Hence this operator is pure pairing relative to the balanced vacuum: it has neither a number-conserving term nor a scalar term. Unitary Takagi reduction puts it in the form

\[
F_{A,c}=\sum_\ell\lambda_\ell
(c_{2\ell-1}^\dagger c_{2\ell}^\dagger+c_{2\ell}c_{2\ell-1}).
\]

For one pair and \(s>0\), direct diagonalization gives

\[
s(n_1+n_2)+\lambda(c_1^\dagger c_2^\dagger+c_2c_1)
\ge s-\sqrt{s^2+\lambda^2}
\ge-\frac{\lambda^2}{2s}.
\tag{12}
\]

With the problem's CAR normalization \(\{\psi_a,\psi_b\}=\delta_{ab}\), one pair contributes \(4\lambda^2\) to \(\|\mathsf A\|_{\rm HS}^2\). Gamma orthogonality and the adjoint Casimir identity give

\[
\sum_\ell\lambda_\ell^2
=\frac14\|\mathsf A\|_{\rm HS}^2
\le8N\sum_{I=2}^9\operatorname{Tr}A_I^2.
\tag{13}
\]

The restriction to cross fermions can only decrease the Hilbert–Schmidt norm. Taking \(s=\varepsilon r\), summing (12), and using (6), we obtain

\[
\boxed{\quad
F_{A,c}\ge-\varepsilon F_{\rm exc}
-\frac{4N}{\varepsilon r}
\sum_{I=2}^9\operatorname{Tr}A_I^2.
\quad}
\tag{14}
\]

Combining (11) and (14) retains a single \(\varepsilon\) loss, because they use the bosonic and fermionic excitation energies separately:

\[
\boxed{\quad
H_{\rm fast}+F_Z+F_{A,c}
\ge(1-\varepsilon)H_{\rm fast}
-\frac{320d}{3\varepsilon r^2}
-\frac{4N}{\varepsilon r}\|A_\perp\|_{\rm HS}^2,
\qquad0<\varepsilon<1.
\quad}
\tag{15}
\]

The nonnegative regulated residual \(c_m(D)\) in (6) only improves this inequality.

## Actual localized Hamiltonian comparison

Define

\[
\begin{aligned}
V_{D,A}&=\frac N2\sum_{I=2}^9\|[D,A_I]\|_{\rm HS}^2,\\
V_\perp(A,Z)&=\frac N2\sum_{2\le I<J\le9}
\|[A_I+Z_I,A_J+Z_J]\|_{\rm HS}^2,\\
M_D&=\frac{Nm^2}{2}\operatorname{Tr}D^2,
\qquad M_A=\frac{Nm^2}{2}\|A_\perp\|_{\rm HS}^2.
\end{aligned}
\]

Let \(F_{\rm int}\) be the Yukawa term with both fermions in the block-diagonal color algebra. The relative scalar centers act trivially there. In the partial-Vandermonde coordinates the exact Hamiltonian is the sum of the terms in (15), \(T_D+T_A+V_{D,A}+V_\perp+F_{\rm int}+M_D+M_A\), and the nonnegative gauge-orbit kinetic form. Thus (15) is a comparison for the actual localized full-singlet Hamiltonian, not just for an auxiliary frozen model.

If

\[
r\ge\frac{16}{\varepsilon m^2},
\tag{16}
\]

half of \(M_A\) absorbs the last term of (15). Dropping only the nonnegative orbit form gives

\[
\boxed{\quad
H_{N,m}^{\rm chart}\ge
T_D+T_A+V_{D,A}+V_\perp(A,Z)+F_{\rm int}
+M_D+\frac12M_A+(1-\varepsilon)H_{\rm fast}
-\frac{320d}{3\varepsilon r^2}.
\quad}
\tag{17}
\]

This eliminates every Yukawa term coupling different blocks, for arbitrary states, with an error that is at most \(320/(3\varepsilon r^2)\) in energy density. The separation may depend on mass without violating the prescribed order of limits. Equation (17) preserves the full transverse quartic interaction; it is not an independent-block Hamiltonian.

At frozen \(D,A\), (15) also bounds the trace of the connecting operator on cross bosons and the complete fermion space. If \(d_0=\sum_i n_i^2-1\) is the real dimension of the block-diagonal tracefree algebra, min–max and (7) give

\[
\begin{aligned}
\operatorname{Tr}_{Z,\mathcal F}
e^{-\beta(H_{\rm fast}+F_Z+F_{A,c})}
\le{}&2^{8d_0}
\exp\left[\frac{320\beta d}{3\varepsilon r^2}
+\frac{4\beta N}{\varepsilon r}\|A_\perp\|_{\rm HS}^2\right]\\
&\times\coth((1-\varepsilon)\beta r/2)^{16p_c}.
\end{aligned}
\tag{18}
\]

This is an ordinary full trace, not an operator-valued partial-trace inequality. The factor \(2^{8d_0}\) counts the internal and relative fermions on which the comparison fast operator acts as the identity. Adding the nonnegative \(V_\perp(A,Z)\) preserves this upper bound, but doing so does not recover the internal quartic needed for a block trace.

## Quartic obstruction

The inequality \(V_\perp(A,Z)\ge V_\perp(A,0)\) is false. A concrete three-dimensional color example suffices. Set

\[
u=\frac1{\sqrt3}(1,1,1)^T,
\qquad v=\frac1{\sqrt2}(1,0,-1)^T,
\qquad P=uu^T,\quad Q=vv^T.
\]

Since \(u^Tv=0\), the projectors commute. The tracefree Hermitian matrices

\[
X=P-\frac13 1_3,
\qquad Y=Q-\frac13 1_3
\]

therefore satisfy \([X,Y]=0\). For the \(2+1\) block decomposition, however, their upper-left block compressions have

\[
[X_{11},Y_{11}]
=\begin{pmatrix}0&-1/6\\1/6&0\end{pmatrix},
\qquad
\|[X_{11},Y_{11}]\|_{\rm HS}^2=\frac1{18}>0.
\tag{19}
\]

Subtracting the scalar trace inside either block does not change this commutator. The block-diagonal commutator \([Z_X,Z_Y]\) of the cross matrices cancels the internal commutator in the complete matrix calculation. Multiplying both \(X,Y\) by \(L\) scales this discrepancy as \(L^4\), while their quadratic fast potential against a fixed separated \(D=\operatorname{diag}(-r/3,-r/3,2r/3)\) scales only as \(r^2L^2\). Thus a fixed separation in \(X_1\) alone does not justify absorbing the discrepancy by a fixed fraction of the fast quadratic potential plus a constant.

The IMS channels do not impose bounds on transverse block amplitudes, and their internal \(X_1\) diameters can grow as \(n_iR\). Consequently (4), (7), and (17) cannot presently be iterated into a product of regulated BFSS block traces. A weaker internal potential can nevertheless be recovered without a transverse cutoff, as follows.

## Capped internal commutator bound

Put

\[
s=\sum_{I=2}^9\|Z_I\|_{\rm HS}^2,\qquad
C(A)^2=\sum_{2\le I<J\le9}\|[A_I,A_J]\|_{\rm HS}^2.
\]

Projection to block-diagonal color matrices gives

\[
P_{\rm diag}[A_I+Z_I,A_J+Z_J]
=[A_I,A_J]+P_{\rm diag}[Z_I,Z_J].
\]

For Hermitian \(U,V\), diagonalizing \(U\) proves

\[
\|[U,V]\|_{\rm HS}^2
\le2\|U\|_{\rm HS}^2\|V\|_{\rm HS}^2,
\]

because the largest squared eigenvalue gap of \(U\) is at most \(2\operatorname{Tr}U^2\). Summing over pairs and using contractivity of the block-diagonal projection gives

\[
\sum_{I<J}\|P_{\rm diag}[Z_I,Z_J]\|_{\rm HS}^2\le s^2.
\]

The triangle inequality in the direct sum of commutator spaces therefore yields the pointwise bound

\[
V_\perp(A,Z)\ge\frac N2(C(A)-s)_+^2.
\tag{20}
\]

A fixed amount of quadratic cross confinement can be reserved from the fast Hamiltonian at a small zero-point cost. For \(0<\kappa^2<r^2\), subtract \(N\kappa^2s/2\) from \(H_{\rm fast}\). Its oscillator frequencies become \(\sqrt{\delta_{ab}^2+m^2-\kappa^2}\), while its fermionic minimum stays \(-8\sum\delta_{ab}\). Hence

\[
H_{\rm fast}\ge\frac{N\kappa^2s}{2}
-\frac{8p_c\kappa^2}
{r(1+\sqrt{1-\kappa^2/r^2})}.
\tag{21}
\]

The estimate follows by rationalizing each difference \(\delta-\sqrt{\delta^2-\kappa^2}\); it also holds at positive mass because the mass increases the reduced oscillator frequency.

For \(0<\sigma<\gamma\), set \(q=\sigma\kappa^2\). Combining a fraction \(\sigma\) of (21) with (20), and minimizing over \(s\ge0\), gives

\[
\boxed{
\begin{aligned}
\gamma H_{\rm fast}+V_\perp(A,Z)\ge{}&
(\gamma-\sigma)H_{\rm fast}+\frac N2h_q(C(A))\\
&-\frac{8p_cq}
{r(1+\sqrt{1-\kappa^2/r^2})},
\end{aligned}}
\tag{22}
\]

where

\[
h_q(C)=\min_{s\ge0}\{(C-s)_+^2+qs\}
=
\begin{cases}
C^2,&0\le C\le q/2,\\
qC-q^2/4,&C\ge q/2.
\end{cases}
\tag{23}
\]

The error in (22) is at most \(4N^2q/r\), and

\[
h_q(C)\ge\frac34\min\{C^2,qC\}.
\tag{24}
\]

Taking \(\gamma=1-\varepsilon\) and \(\sigma=\gamma/2\) applies this directly to the actual localized comparison (17). It retains half of the available fast Hamiltonian and a definite internal commutator potential, while adding at most \(4q/r\) to the energy-density error. The derivation was independently checked, including the Hermitian commutator constant, reduced frequency, and scalar minimization.

This improvement has a precise limitation. The recovered potential is linear in the global commutator norm once \(C>q/2\), and thus only quadratic in the overall matrix amplitude at large amplitude. For fixed \(q\), it does not retain the original \(N C^2/2\) scale when the aggregate commutator norm grows with rank. It does not reproduce the internal BFSS Hamiltonians or their own valley cancellations, and the connecting fast variables still depend on \(D\). Neither regulator-uniform stability of the resulting comparison operator nor a product bound for independent block traces has been proved.

## Bounded internal trace

The subsequent [local cluster theorem](cluster-local-trace.md#region-and-bound) proves an actual full-singlet Dirichlet trace upper bound. For an ordered partition into \(K\) blocks, let \(\Omega_{M,r}\) require every internal traceless block matrix, in all nine directions, to have operator norm below \(M\), and every cross gap of \(X_1\) to exceed \(r\). Relative scalar centers and all cross excitations remain unrestricted. If \(0<\varepsilon<1\) and \(r\ge16/(\varepsilon m^2)\), then

\[
\boxed{
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega_{M,r}}}
\le e^{C_{\beta,M,r,\varepsilon}N^2}
\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)}.
}
\tag{25}
\]

The explicit constant is uniform in rank and partition and stays bounded as \(m\downarrow0\) with \(r=16/(\varepsilon m^2)\), at fixed \(\beta,M,\varepsilon\). Since \(K\le N\), the center factor has vanishing normalized logarithm in the first, rank limit. The proof uses (17), bounded internal Yukawa, an infinite-fiber heat-trace inequality, and a block-volume estimate that cancels apparent \(N^2\log N\) growth. Its [independent review](cluster-compact-trace-review.md) keeps the Dirichlet domain, gauge reduction, and mass-dependent separation explicit.

Two additional operator estimates support this region. A gauge-invariant cutoff of the internal amplitude, with relative centers left unrestricted, has an IMS error absorbable into a small fast fraction with scalar cost \(O((NM^2)^{-1}+M^{-2}r^{-3})\). On bounded internal amplitude, signed oscillator curvature also restores the complete internal quartic with error \(O(N^2M^4/r^3)\), retaining its original coefficient and a positive fast fraction. The latter requires \(28M^2<\sigma r^2\), where \(\sigma\) is the reserved fast fraction. Both estimates and their finite-matrix checks are in the [amplitude review](cluster-amplitude-review.md).

The unresolved step is a trace upper bound on the high-internal-amplitude complement, or a controlled complete cover that treats it. The one-matrix gap partition alone does not impose the amplitude hypothesis in (25), and the separation \(r\ge16/(\varepsilon m^2)\) does not cover generic infrared configurations. Moreover, residual gauge equivariance allows non-singlet internal block representations to couple to fast excitations. Recovering the internal Hamiltonian coefficients therefore does not justify a product of internal singlet traces. The local theorem uses an explicit enlargement and bounded internal potential instead; it supplies no full configuration-space thermal upper bound or limit.
