# Fermion weighted-gap comparison

This note proves an all-state Yukawa comparison around any fixed regular commuting background. It uses the actual positive fermion excitation energy to replace a global minimum-gap scalar cost by a sum of inverse squared root-vector gaps, under an explicit weighted-row condition. In particular, an ordered collinear arrangement of separated pairs can satisfy the condition with constants independent of rank.

The result concerns the linear Yukawa term in the frozen normal fiber of [normal-fiber completion](normal-fiber-completion.md). It does not replace the separate bosonic quartic comparison, whose present bound still uses the global minimum gap. No improved complete-fiber or physical heat estimate is inferred here. The full [entry](../ENTRY.md) and the stated Hamiltonian conventions were read.

## Statement

Simultaneously diagonalize the commuting background and write

\[
D_I=\operatorname{diag}(\lambda_{I,1},\ldots,\lambda_{I,N}),
\qquad
\Delta_{ab}=(\lambda_{I,b}-\lambda_{I,a})_{I=1}^9,
\qquad
\omega_{ab}=|\Delta_{ab}|>0\quad(a\ne b).
\tag{1}
\]

Each matrix is traceless. The normal bosons are off-diagonal Hermitian tuples satisfying \(\Delta_{ab}\cdot Y_{ab}=0\). There are sixteen orthonormal real bosonic coordinates per positive root. Retain the ordinary bosonic excitation \(N_{\rm b}\) and the complete fermion excitation \(F_{\rm exc}\) from the normal-fiber note. More explicitly, let \(n_{ab}\) count the sixteen complex positive-energy fermion modes at the unordered root \(\{a,b\}\). Then

\[
F_{\rm exc}=\sum_{a<b}\omega_{ab}n_{ab}.
\tag{2}
\]

The \(16(N-1)\) Cartan Majoranas remain present as a zero-energy fermion factor. No occupation, Cartan-state, residual-torus, or gauge-charge restriction is imposed.

Define

\[
S_2(D)=\sum_{a<b}\frac1{\omega_{ab}^2},
\qquad
R_{pq}(D)=\sum_{c\ne p,q}
\left(\frac1{\omega_{pc}^2}+\frac1{\omega_{qc}^2}\right),
\qquad
\kappa(D)=\max_{p<q}\frac{R_{pq}(D)}{\omega_{pq}}.
\tag{3}
\]

For \(N=2\), the empty row sum gives \(\kappa(D)=0\). Let \(F_1(Y)=\sum_jY_jB_j\) be the exact linear Yukawa term in the normal coordinates. For every \(\delta>0\), the following quadratic-form inequality holds on the full oscillator–fermion space:

\[
\boxed{
-F_1\le
\delta N_{\rm b}
+\frac{4096\kappa(D)}{\delta}F_{\rm exc}
+\frac{4096}{\delta}S_2(D)\,1.
}
\tag{4}
\]

Consequently, if \(\kappa(D)\le\delta^2/4096\), then

\[
\boxed{
-F_1\le\delta(N_{\rm b}+F_{\rm exc})
+\frac{4096}{\delta}S_2(D)\,1.
}
\tag{5}
\]

The constants are deliberately conservative. All inequalities also hold on every Dirichlet subdomain of the normal space. The background is fixed in this statement; no bound on its largest root frequency is needed.

## Root coefficient

For a positive root \(a<b\), use the orthonormal Hermitian matrices

\[
t_{ab}^{\rm R}=\frac{E_{ab}+E_{ba}}{\sqrt2},
\qquad
t_{ab}^{\rm I}=\frac{-i(E_{ab}-E_{ba})}{\sqrt2},
\qquad
h_{ab}=\frac{E_{aa}-E_{bb}}{\sqrt2}.
\tag{6}
\]

Choose a real orthonormal basis \(u_{ab,1},\ldots,u_{ab,8}\) of \(\Delta_{ab}^{\perp}\). For this root use the product normal-coordinate basis

\[
u_{ab,k}\otimes t_{ab}^{\rm R},
\qquad
u_{ab,k}\otimes t_{ab}^{\rm I},
\qquad k=1,\ldots,8.
\]

For either choice of \(t\), and \(u=u_{ab,k}\), the coefficient is

\[
B_j=\frac i2\psi^{\mathsf T}
(\Gamma(u)\otimes C_t)\psi,
\qquad \Gamma(u)=\sum_Iu_I\Gamma^I,
\qquad C_t(Z)=i[t,Z].
\tag{7}
\]

The Clifford relations give \(\Gamma(u)^2=1\) and \(\|\Gamma(u)\|=1\). This uses \(\{\psi_u,\psi_v\}=\delta_{uv}\). In particular, a real skew block with entry \(\sigma\) contributes \(i\sigma\psi_1\psi_2=\sigma(c^\dagger c-1/2)\), where \(c=(\psi_1+i\psi_2)/\sqrt2\). Its excitation frequency and its one-particle Bogoliubov matrix norm are both \(|\sigma|\), with no extra factor of two.

A general real orthonormal basis within this sixteen-dimensional root-normal space need not have the product form above. The choice loses no generality: \(\sum_{j\in ab}B_j^2\), \(\sum_{j\in ab}a_j^*a_j\), and \(\sum_{j\in ab}Y_jB_j\) are invariant under a simultaneous real orthogonal change of its coordinates and coefficients. All sixteen coordinates have the same frequency \(\omega_{ab}\). The argument is at fixed \(D\), so choosing these frames introduces no slow-coordinate derivative.

There is an orthogonal invariant color decomposition for \(C_t\). One block is

\[
\mathcal L_{ab}
=\operatorname{span}_{\mathbb R}
\{t_{ab}^{\rm R},t_{ab}^{\rm I},h_{ab}\}.
\]

The second block is the sum of the real root planes \(ac\) and \(bc\), for \(c\ne a,b\). Denote it by \(\mathcal V_{ab}\); its dimension is \(4(N-2)\). All remaining color directions commute with \(t\). In particular, no Cartan direction occurs in \(\mathcal V_{ab}\). The decomposition follows directly from \([E_{ij},E_{kl}]=\delta_{jk}E_{il}-\delta_{li}E_{kj}\).

Thus

\[
B_j=B_j^{\rm tri}+B_j^{\rm loc},
\tag{8}
\]

where the first term uses \(\mathcal V_{ab}\) and the second uses \(\mathcal L_{ab}\). Both are self-adjoint. The notation “local” includes the Cartan direction \(h_{ab}\) and the root \(ab\); it does not discard either.

On \(\mathcal L_{ab}\), \(C_t\) has skew singular values \(\sqrt2,\sqrt2,0\). Therefore \(\Gamma(u)\otimes C_t\) has sixteen nonzero real skew blocks of size \(\sqrt2\). The preceding Majorana normalization gives

\[
\|B_j^{\rm loc}\|\le8\sqrt2,
\qquad (B_j^{\rm loc})^2\le128\,1.
\tag{9}
\]

This bound holds on the complete local fermion factor, including every Cartan state. The sixteen additional zero Majoranas in this block do not change its norm.

## Positive-energy triangle support

The triangle term acts on the roots

\[
\mathcal S_{ab}=\{\{a,c\},\{b,c\}:c\ne a,b\},
\qquad
n_{\mathcal S_{ab}}=\sum_{c\ne a,b}(n_{ac}+n_{bc}).
\tag{10}
\]

All these frequencies are strictly positive by (1). There are

\[
M=16\,|\mathcal S_{ab}|=32(N-2)
\tag{11}
\]

complex excitation modes. This support contains neither a Cartan zero mode nor the root \(ab\). A particle–hole choice made separately in each root diagonalizes \(F_0(D)\) and preserves this support. The spin polarization may vary with the direction \(\Delta_{ac}/\omega_{ac}\) of each root; a common spatial polarization is not assumed.

Normal ordering with respect to its fast vacuum gives

\[
B_j^{\rm tri}=d\Gamma(A)+P+P^\dagger,
\qquad
P=\frac12\sum_{u,v}K_{uv}c_vc_u,
\qquad A=A^\dagger,
\quad K^{\mathsf T}=-K.
\tag{12}
\]

There is no scalar term, by color off-diagonality. To see this without assuming a common spin polarization, let \(\Pi_{pq}\) project onto the spin space tensored with the real color plane of an unordered root \(pq\). Set \(K_0=\sum_I\Gamma^I\otimes iC_{D_I}\), the Hermitian one-particle matrix of \(F_0(D)\), and define the fast-vacuum covariance \(Q_0=-\operatorname{sgn}(K_0)\) on the nonzero-root space. This is the covariance convention \((Q_0)_{uv}=-\langle[\psi_u,\psi_v]\rangle\), not the negative spectral projector. Since \(K_0\) preserves each root space, \(Q_0\) is block diagonal:

\[
Q_0=\sum_{p<q}\Pi_{pq}Q_0\Pi_{pq}
\quad\text{on the nonzero-root space}.
\]

In contrast, \(C_t\) on \(\mathcal V_{ab}\) maps each root plane \(ac\) to the distinct plane \(bc\), and conversely. Thus the Hermitian one-particle coefficient \(K_j^{\rm tri}=\Gamma(u)\otimes iC_t|_{\mathcal V_{ab}}\) satisfies

\[
\Pi_{pq}K_j^{\rm tri}\Pi_{pq}=0
\quad\text{for every }p<q.
\]

The fast-vacuum expectation of \(B_j^{\rm tri}\) is \(\tfrac14\operatorname{Tr}(K_j^{\rm tri}Q_0)=0\). This proves the absence of a normal-order scalar for arbitrary root-vector directions. No Cartan covariance is involved because \(\mathcal V_{ab}\) contains no Cartan mode.

The particle–hole transform is orthogonal in Majorana coordinates. The one-particle matrix before that transform has norm at most

\[
\|\Gamma(u)\otimes iC_t\|
=\|C_t\|=\sqrt2.
\]

The matrices \(A\) and \(K\) in (12) are blocks of its transformed Bogoliubov matrix. Consequently

\[
\|A\|\le\sqrt2,
\qquad \|K\|\le\sqrt2,
\qquad \operatorname{Tr}K^\dagger K\le2M.
\tag{13}
\]

One can use the smaller triangle-block norm \(1/\sqrt2\), but the global bound in (13) suffices for (4).

## Finite-CAR estimate

Here is an all-state estimate for (12); it uses neither Wick factorization nor a fermion vacuum restriction. Write \(n=\sum_{u=1}^M c_u^\dagger c_u\). Diagonalizing \(A\), and using \(0\le n\le M\), gives

\[
d\Gamma(A)^2\le\|A\|^2 n^2\le2Mn.
\tag{14}
\]

A unitary change of annihilators puts the complex skew matrix \(K\) into two-dimensional skew blocks. It preserves \(n\), and gives

\[
P=\sum_\ell\lambda_\ell c_{2\ell}c_{2\ell-1},
\qquad
\operatorname{Tr}K^\dagger K=2\sum_\ell|\lambda_\ell|^2.
\tag{15}
\]

For every Fock vector \(\xi\), Cauchy–Schwarz and
\(n_{2\ell-1}n_{2\ell}\le(n_{2\ell-1}+n_{2\ell})/2\) imply

\[
\|P\xi\|^2
\le\left(\sum_\ell|\lambda_\ell|^2\right)
\sum_\ell\|c_{2\ell}c_{2\ell-1}\xi\|^2
\le\frac14\operatorname{Tr}(K^\dagger K)
\langle\xi,n\xi\rangle.
\tag{16}
\]

The even pair operators on distinct blocks commute, so CAR also gives

\[
[P,P^\dagger]
=\sum_\ell|\lambda_\ell|^2
(1-n_{2\ell-1}-n_{2\ell})
\le\frac12\operatorname{Tr}(K^\dagger K)\,1.
\tag{17}
\]

Therefore

\[
\begin{aligned}
(P+P^\dagger)^2
&\le2P^\dagger P+2PP^\dagger\\
&=4P^\dagger P+2[P,P^\dagger]\\
&\le\operatorname{Tr}(K^\dagger K)(n+1)
\le2M(n+1).
\end{aligned}
\tag{18}
\]

Applying \((A_1+A_2)^2\le2A_1^2+2A_2^2\) to the two self-adjoint terms in (12) proves

\[
(B_j^{\rm tri})^2
\le8Mn+4M
\le8M(n+1).
\tag{19}
\]

The same squared-norm inequality, (9), and (11) now give

\[
\begin{aligned}
B_j^2
&\le512(N-2)(1+n_{\mathcal S_{ab}})+256\,1\\
&\le512N(1+n_{\mathcal S_{ab}}).
\end{aligned}
\tag{20}
\]

For \(N=2\), the triangle term is absent and (9) directly implies this bound. Tensoring with all fermion modes outside the displayed support preserves every inequality above.

## Bosonic square and weighted row

For an orthonormal bosonic coordinate at root \(ab\), write

\[
a_j=\partial_{Y_j}+N\omega_{ab}Y_j,
\qquad
N_{\rm b}=\frac1{2N}\sum_ja_j^*a_j.
\]

Bosonic operators commute with the fermion matrices. Completing their ordinary annihilation squares gives the exact identity

\[
\begin{aligned}
&\delta N_{\rm b}+F_1
+\frac1{2N\delta}\sum_j\frac{B_j^2}{\omega_j^2}\\
&\qquad=\frac1{2N}\sum_j
\left(\sqrt\delta\,a_j+\frac{B_j}{\sqrt\delta\,\omega_j}\right)^*
\left(\sqrt\delta\,a_j+\frac{B_j}{\sqrt\delta\,\omega_j}\right)
\ge0.
\end{aligned}
\tag{21}
\]

There are sixteen values of \(j\) at each positive root. Thus (20) implies

\[
\frac1{2N\delta}\sum_j\frac{B_j^2}{\omega_j^2}
\le\frac{4096}{\delta}
\left[S_2(D)+\sum_{a<b}\frac{n_{\mathcal S_{ab}}}{\omega_{ab}^2}\right].
\tag{22}
\]

The occupation sum has an exact reindexing:

\[
\sum_{a<b}\frac{n_{\mathcal S_{ab}}}{\omega_{ab}^2}
=\sum_{p<q}R_{pq}(D)n_{pq}
\le\kappa(D)F_{\rm exc}.
\tag{23}
\]

In particular, the edge \(pq\) itself is excluded from \(R_{pq}\). This exclusion is essential for isolated close pairs: their small frequency does not multiply its own inverse squared gap in (23). Equations (21)–(23) prove (4).

All calculations initially hold on compactly supported smooth normal-coordinate vectors with arbitrary fermion values. For fixed regular \(D\), there are finitely many positive frequencies and finite fermion matrices. Multiplication by each \(Y_j\) is continuous from the ordinary oscillator form domain into \(L^2\). Hence (21) and the resulting inequalities extend by approximation to that form domain, and to the closure of compactly supported vectors in every Dirichlet subdomain. There is no nonlinear-annihilator replacement and no omitted quadratic fermion term.

## Separated pair example

Suppose a matching \(\mathcal M\) of disjoint root pairs contains every potentially small gap. Assume \(\omega_{ab}\ge\rho>0\) on \(\mathcal M\), and \(\omega_{ab}\ge R\ge\rho\) on every other edge. Since \(|\mathcal M|\le N/2\),

\[
S_2(D)\le\frac{N}{2\rho^2}
+\frac{N(N-1)}{2R^2}.
\tag{24}
\]

For an edge in \(\mathcal M\), its weighted row excludes that edge and contains only large gaps. For every other edge, at most two entries in its row come from \(\mathcal M\). Consequently

\[
\kappa(D)\le
\max\left\{
\frac{2(N-2)}{\rho R^2},
\frac{2}{R\rho^2}+\frac{2(N-2)}{R^3}
\right\}.
\tag{25}
\]

These estimates already separate the number of close roots from the total number of roots. For an explicit stronger example, specialize to a collinear background \(D_1=\operatorname{diag}(\lambda_1,\ldots,\lambda_N)\), \(D_I=0\) for \(I\ne1\), with \(\lambda_1<\cdots<\lambda_N\). Partition these ordered eigenvalues into consecutive blocks of size one or two, with at least distance \(R\) between adjacent blocks, and every two-point block gap at least \(\rho\). Each block contains at most two points. For a point in block \(j\), the sum of inverse squared gaps to other blocks is at most

\[
\frac2{R^2}\sum_{\ell\ne j}\frac1{|j-\ell|^2}
\le\frac{2\pi^2}{3R^2}.
\tag{26}
\]

It follows that

\[
S_2(D)\le\frac{N}{2\rho^2}+\frac{\pi^2N}{3R^2},
\tag{27}
\]

and

\[
\kappa(D)\le
\max\left\{
\frac{4\pi^2}{3\rho R^2},
\frac{2}{R\rho^2}+\frac{4\pi^2}{3R^3}
\right\}.
\tag{28}
\]

Thus, for fixed \(\rho,\delta>0\), taking \(R\) sufficiently large independently of \(N\) makes (5) apply, with scalar cost bounded by

\[
\frac{4096N}{\delta}
\left(\frac1{2\rho^2}+\frac{\pi^2}{3R^2}\right).
\tag{29}
\]

This is an \(O(N)\) Yukawa scalar cost for these backgrounds, rather than a bound obtained by replacing every gap with \(\rho\). The condition still fails for general dense collision clusters; the note makes no comparison for such a cluster without retaining its additional structure.

## Scope and verification

The proved gain is confined to the Yukawa comparison. It uses \(F_{\rm exc}\) as an operator on every fermion state and costs the weighted sum \(S_2\) when \(\kappa\) is small. It does not assume that an adjacent-root Yukawa coefficient annihilates the vacuum: remote triangle terms can create two positive-energy fermions. The scalar term in (19) retains their vacuum fluctuation.

The proof covers every fixed regular commuting background (1), including unequal and nonparallel root-vector frequencies. It does not differentiate the root-dependent normal frames or fermion polarizations. The bosonic nonlinear completion is unchanged; its current excitation comparison still has a global minimum-gap error. The present note therefore supplies neither an improved full-fiber heat trace nor a full-singlet thermal estimate, and it does not address the required planar or mass-removal limits.

A separate finite-CAR calculation checked the positive-energy support, particle–hole scalar, Majorana normalization, local-block norm, occupation reindexing, and conservative coefficient \(4096\). A further independent combinatorial review checked the weighted reindexing and separated-pair estimates. The fermion specialist independently checked the product normal basis and color-off-diagonal scalar cancellation for arbitrary regular commuting backgrounds. The [complete independent review](fermion-weighted-gap-review.md) then reread the extended source and verified the signed covariance normalization, all-state bounds, fixed-background domain, and scope; it passed. No numerical test or external asymptotic input is used.
