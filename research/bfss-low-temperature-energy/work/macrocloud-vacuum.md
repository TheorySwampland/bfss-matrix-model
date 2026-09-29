# Macrocloud vacuum bound

A finite nine-dimensional grid of interacting matrix blocks gives an \(O(m)\) upper bound on the planar upper envelope of the regulated vacuum energy. The block count is fixed at each positive mass before rank tends to infinity. The construction uses an exact globally injective normal chart and retains the vertical, horizontal, Jacobian, fermion, quartic, and regulator energies of the prescribed Hamiltonian. It does not assert an \(O(m)\) bound uniform over every finite rank, existence of the fixed-mass planar limit, or a thermal equation of state.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The companion inputs are the [fixed-orbit normal tube](fixed-orbit-tube.md), [normal-cloud vertical energy](normal-cloud-energy.md), and [weighted normal-cloud geometry](normal-cloud-geometry.md). The assembled proof and its full geometric estimate passed an [independent review](macrocloud-review.md); the vertical calculation has a separate [independent review](normal-cloud-energy-review.md).

## Statement

For the original unshifted singlet Hamiltonian, write

\[
g_N(m)=N^{-2}\inf\sigma(H_{N,m}|_{\mathrm{singlet}}),
\qquad
g_+(m)=\limsup_{N\to\infty}g_N(m),
\qquad
g_-(m)=\liminf_{N\to\infty}g_N(m).
\tag{1}
\]

**Theorem.** There are numerical constants \(C,m_0>0\) such that

\[
\boxed{0\le g_+(m)\le Cm,\qquad 0<m<m_0.}
\tag{2}
\]

More precisely, there are numerical \(C_0,C_1\) such that every integer \(M\ge M_0=7\) gives

\[
g_+(m)\le C_0M^{-12}+C_1m^2M^{12}.
\tag{3}
\]

All constants are independent of \(N\), \(M\), and \(m\). The existing [vacuum floor](vacuum-floor.md) consequently combines with (2) to give

\[
c_*m^2\le g_-(m)\le g_+(m)\le Cm,
\qquad
c_*=16\sqrt{30}-\frac{173}{2}.
\tag{4}
\]

This strengthens the previous [\(O(m\log(1/m))\) planar upper envelope](smooth-frequency-bound.md#sharper-planar-envelope). The previous all-rank uniform vacuum estimate remains a separate statement.

## Grid and weighted distance

Fix \(M\ge2\), put \(K=M^9\), and label the blocks by \(j\in\{1,\ldots,M\}^9\). Their preliminary centers are

\[
q_j^{\,0}=M^5\left(j-\frac{M+1}{2}\mathbf1\right).
\tag{5}
\]

For every sufficiently large \(N\), choose positive block ranks \(n_j\) summing to \(N\), each equal to \(\lfloor N/K\rfloor\) or \(\lceil N/K\rceil\). Write \(f_{j,N}=n_j/N\) and subtract the weighted mean:

\[
q_{j,N}=q_j^{\,0}-\sum_i f_{i,N}q_i^{\,0}.
\tag{6}
\]

Then \(\sum_jn_jq_{j,N}=0\), so the center tuple is traceless. Translation changes no pairwise distance:

\[
r_{ij}=|q_{i,N}-q_{j,N}|=M^5|i-j|,
\qquad
\rho=\min_{i\ne j}r_{ij}=M^5.
\tag{7}
\]

For fixed \(M\), all fractions tend to \(f=M^{-9}\). Define their limiting weighted rows

\[
A_M=\max_i\sum_{j\ne i}\frac{f}{r_{ij}},
\qquad
B_M=\max_i\sum_{j\ne i}\frac{f}{r_{ij}^2}.
\tag{8}
\]

There are numerical constants \(a_9,b_9\) such that

\[
A_M\le a_9M^{-6},
\qquad
B_M\le b_9M^{-12}.
\tag{9}
\]

Indeed, for \(p=1,2\), partition nonzero lattice differences into shells \(\ell=|i-j|_\infty\). The \(\ell\)-th shell contains at most

\[
(2\ell+1)^9-(2\ell-1)^9
\le18\cdot3^8\ell^8
\]

points, and \(|i-j|\ge\ell\). Hence

\[
\sum_{j\ne i}|i-j|^{-p}
\le\frac{18\cdot3^8}{9-p}M^{9-p}.
\tag{10}
\]

Multiplication by \(M^{-9-5p}\) proves (9). For example, one may take \(a_9=18\cdot3^8/8\) and \(b_9=18\cdot3^8/7\). The limiting mean square center radius is exactly

\[
Q_M:=\sum_i f|q_i^{\,0}|^2
=\frac34M^{10}(M^2-1)\le\frac34M^{12}.
\tag{11}
\]

These estimates use full nine-dimensional distances. They require no lower bound on a one-coordinate projection of the grid.

## Actual singlet vector

At each fixed \(M,N\), let \(q\) be the commuting block-center tuple (6). The normal fiber to its gauge orbit consists of block-diagonal nine-tuples and cross-block tuples obeying

\[
(q_i-q_j)\cdot Y_{ij}=0.
\tag{12}
\]

Put \(w=2M^{-3}\). Use the centered real Gaussian with kinetic mass \(N\), precision \(Nw\) on the complete block-diagonal traceless space in each spatial direction, and precision \(Nr_{ij}\) on each of the eight complex transverse directions of every cross entry. Relative-center displacements are included in the block-diagonal space.

For the fermions, use an invariant internal and relative-center vacuum, together with the exact ground state of the full center Yukawa operator in each cross block. The latter fills the eight negative eigendirections of \(\Gamma\cdot(q_i-q_j)\). Its balanced occupation has trivial stabilizer character. The complete fermion vector is a pure Gaussian vector invariant under \(S(\prod_iU(n_i))\). The companion vertical-energy note verifies this construction in the prescribed fermion representation.

Multiply the bosonic Gaussian by an even stabilizer-invariant cutoff \(\eta\), equal to one when

\[
\max_I\|Y_I\|_{\mathrm{op}}\le\rho/128
\]

and supported where \(\max_I\|Y_I\|_{\mathrm{op}}\le\rho/64\), and normalize in flat normal-fiber measure. Smooth invariant approximations to a Lipschitz cutoff give the same form estimates.

The fixed-orbit theorem proves that this support lies inside the globally injective normal tube \(\max_I\|Y_I\|_{\mathrm{op}}<\rho/32\). If \(J=\det(1-S_Y)\) is its exact normal Jacobian and \(v_q\) the induced orbit volume, the physical vector is

\[
\Psi\bigl(g(q+Y)g^\dagger\bigr)
=v_q^{-1/2}J(Y)^{-1/2}\mathcal U_F(g)
\frac{\eta(Y)\phi_W(Y)\chi}{\|\eta\phi_W\|}.
\tag{13}
\]

It is extended by zero outside the tube. Stabilizer invariance makes this expression single valued. The \(J^{-1/2}\) factor makes it an exact isometry, rather than an approximate gauge projection. The vector belongs to the original invariant form domain.

The cutoff does not impose a loss at the planar scale. Since the Gaussian precision satisfies \(W\ge w\), every scalar \(v^\dagger Y_Iv\) has variance at most \(1/(2Nw)\). A fixed fine net on the complex unit sphere gives

\[
\mathbb P\left(\max_I\|Y_I\|_{\mathrm{op}}>\rho/128\right)
\le18\exp(C_2N-c_2Nw\rho^2)
\tag{14}
\]

with numerical positive constants. Here \(w\rho^2=2M^7\). Thus a numerical choice \(M\ge M_0\) gives a tail at most \(C_Me^{-c_MN}\), with \(c_M>0\). At fixed \(M\), every required discarded moment and cutoff derivative is bounded by a polynomial in \(N\) times an exponential tail. The companion geometric note checks the normal-connection derivatives as well as the vertical derivatives. Normalization and all cutoff errors are therefore \(o(N^2)\).

## Full energy

The vertical kinetic energy and center-quadratic bosonic energy of each cross block sum to \(8n_in_jr_{ij}\). The chosen cross fermion sea contributes exactly \(-8n_in_jr_{ij}\). These terms cancel with their original Hamiltonian normalizations. Gaussian parity removes the remaining cubic and linear Yukawa expectations. No cross-mode excitation or gauge derivative is discarded.

The vertical-energy estimate, including the full quartic interaction, gives

\[
\begin{aligned}
\limsup_{N\to\infty}\frac{E_{\mathrm{vertical+potential}}}{N^2}
\le{}&
\frac{27}{4}M^{-12}
+8M^{-6}A_M+\frac{57}{8}A_M^2\\
&+\frac{m^2}{2}Q_M
+\frac98m^2M^{-6}+2m^2A_M.
\end{aligned}
\tag{15}
\]

The pure-cross quartic estimate retains both backtracking and three-block paths. The normal covariances are spatial projections, and their correlations are included in the stated bound.

The remaining physical kinetic terms are controlled separately in the weighted geometry note. Their sum, including the normal Jacobian potential and the full horizontal square with its real drift, is at most

\[
N^2
\left(3A_{M,N}^2+\frac{6f_{\max,N}}{w}A_{M,N}+13B_{M,N}\right)+o(N^2).
\tag{16}
\]

Here \(A_{M,N},B_{M,N}\) are the rows (8) with the actual fractions \(f_{j,N}\), and \(f_{\max,N}=\max_jf_{j,N}\). At fixed \(M\), they converge to \(A_M,B_M,f\). In particular,

\[
\frac{f}{w}A_M=\frac12M^{-6}A_M=O(M^{-12}).
\tag{17}
\]

The estimates behind (16) retain the actual gauge geometry. For the bosonic angular term, the cross-frequency difference is bounded by the intervening full root distance, which converts the weighted three-block sum to \(A_{M,N}^2\). The internal-to-cross contribution is bounded by \(f_{\max,N}A_{M,N}/w\). The pure Gaussian fermion vector has variance at most \(8N\) for each normalized color generator, giving the \(B_{M,N}\) bound. A weighted adjoint contraction controls the Jacobian and horizontal drift by the same \(B_{M,N}\), without a scalar replacement of all pairwise gaps by \(\rho\).

Combining (9), (11), and (15)–(17), and absorbing \(m^2M^{-6}\) into \(m^2M^{12}\), gives

\[
\limsup_{N\to\infty}
\frac{\langle\Psi,H_{N,m}\Psi\rangle}{N^2}
\le C_0M^{-12}+C_1m^2M^{12}.
\tag{18}
\]

Explicit valid choices are \(C_0=27/4+11a_9+(81/8)a_9^2+13b_9\) and \(C_1=3/2+2a_9\). The variational principle proves (3). For \(0<m\le M_0^{-12}\), take \(M=\lceil m^{-1/12}\rceil\). Then \(M\ge M_0\), \(M^{-12}\le m\), and \(m^2M^{12}\le2^{12}m\). This proves (2), for example with \(C=C_0+2^{12}C_1\) and \(m_0=7^{-12}\). These constants are not optimized.

## Limit scope

The proof uses finitely many blocks at every fixed positive mass. For each selected \(M\), the physical trial vector exists for all sufficiently large ranks, including nonmultiples of \(K\). The estimate for every fixed \(M\) is established before substituting \(M=M(m)\). This substitution still leaves \(M\) fixed during \(N\to\infty\). Thus there is no rank-dependent block count inside the planar limit and no exchange of the prescribed limits.

The result improves a vacuum upper envelope through an actual full-form singlet construction. It supplies one state at each sufficiently large rank. It establishes neither a stronger low-energy entropy exponent nor convergence of the interacting vacuum or thermal sequence. The full thermal mass-removal limit and the target \(14/5\) law remain unresolved.
