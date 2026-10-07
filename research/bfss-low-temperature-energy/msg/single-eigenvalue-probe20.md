# Single eigenvalue contraction probe

This bounded probe does not establish a new actual Gibbs operator-norm tail. It derives an exact same-rank singlet-preserving contraction on an isolated-eigenvalue region, including cancellation of its scalar Jacobian kinetic term, and tests whether the favorable quartic change absorbs the remaining angular kinetic term. That absorption fails as a uniform form statement for explicit states in the original physical Hilbert space. The existing one-spike heat theorem also retains charged child multiplicities that the new singlet rank continuity estimate does not compare.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. Inputs read in full are [radial core reduction](../work/radial-core-reduction.md), its actual matrix-kernel argument and referenced [operator audit](../work/operator-audit.md), [Gibbs block irreducibility](../work/gibbs-block-irreducibility.md), [single-trace Gibbs moment response](single-trace-moment-response18.md), and [ordered live reference heat](../work/ordered-live-reference-heat.md). Their established estimates are reused. In particular, this note never treats a fermionic Euclidean weight as a positive conditional Gaussian measure.

## Exact physical transport

Fix an ordered region where the largest eigenvalue of the first traceless Hermitian matrix is isolated. Write its eigenvalues as \(\lambda_1>\lambda_b\), \(b>1\), its rank-one spectral projector as \(P_1\), and \(g_b=\lambda_1-\lambda_b\). Fix a constant \(\delta>0\). On the invariant open set where every \(g_b>\delta\), define

\[
Y_1=\Phi_\delta(X_1)
=X_1-\delta(P_1-I/N),
\qquad Y_J=X_J\quad(J\ne1).
\tag{1}
\]

The top eigenvalue decreases by \(\delta(1-1/N)\), every other eigenvalue increases by \(\delta/N\), and each top gap becomes \(g_b-\delta\). The map is a smooth diffeomorphism onto its image. Lower eigenvalue degeneracies cause no singularity because only the isolated top spectral projector occurs. Equivariance under simultaneous conjugation is exact.

On real diagonal tangent directions, the derivative of (1) is the identity. On the two real Hermitian off-diagonal directions between eigenvectors \(1\) and \(b\), it is multiplication by \((g_b-\delta)/g_b\). It is the identity on all other off-diagonal directions. Its positive Jacobian and half-density transport are therefore

\[
J_\delta(X)=\prod_{b>1}(1-\delta/g_b)^2,
\qquad
(U_\delta\psi)(\Phi_\delta(X))
=J_\delta(X)^{-1/2}\psi(X).
\tag{2}
\]

This is a unitary between the two local Dirichlet Hilbert spaces, acts trivially on the full original fermion fiber, and preserves their exact singlet subspaces. It preserves entropy of every density operator to which it is applied. The following identities are first statements on compactly supported smooth physical vectors in the source open set; they do not claim that the full Gibbs state has already been localized there or that a global variable-amplitude clipping has the same formulas.

## Kinetic cancellation

Put \(h=J_\delta^{1/2}\). The Euclidean kinetic transformation is

\[
q_T[U_\delta\psi]
=\frac1{2N}\int
\left|D\Phi_\delta^{-\mathsf T}
\bigl(\nabla\psi-\tfrac12\nabla\log J_\delta\,\psi\bigr)\right|^2\,dX.
\tag{3}
\]

The logarithmic Jacobian gradient is diagonal in the eigenbasis of \(X_1\), so the inverse derivative leaves that gradient unchanged. After integration by parts, its scalar contribution is

\[
\frac12\Delta_{X_1}\log J_\delta
+\frac14|\nabla_{X_1}\log J_\delta|^2
=\frac{\Delta_{X_1}h}{h}=0.
\tag{4}
\]

Here is the cancellation explicitly. On a chamber let \(\mathcal V(\lambda)=\prod_{a<b}(\lambda_a-\lambda_b)\) and let \(a=\delta(e_1-\mathbf1/N)\), tangent to the trace-zero eigenvalue hyperplane. Then \(h=\mathcal V(\lambda-a)/\mathcal V(\lambda)\). The radial matrix Laplacian is \(\mathcal V^{-2}\operatorname{div}_\lambda(\mathcal V^2\nabla_\lambda)\). The Vandermonde is harmonic: its Laplacian is an alternating polynomial of degree lower than that of the least-degree nonzero alternating polynomial, so it vanishes; translation along the trace-zero hyperplane preserves harmonicity. Consequently the radial Laplacian of the displayed ratio is zero. The expression extends through lower-eigenvalue coincidences by smoothness.

Let \(\Pi_{1b}^{\rm off}\) denote the orthogonal projection onto those two real off-diagonal tangent directions. The exact remaining difference is

\[
\boxed{
q_T[U_\delta\psi]-q_T[\psi]
=\frac1{2N}\int\sum_{b>1}
\left[\frac{g_b^2}{(g_b-\delta)^2}-1\right]
\left|\Pi_{1b}^{\rm off}\nabla_{X_1}\psi\right|^2\,dX.
}
\tag{5}
\]

This angular term is positive. It rotates the first matrix alone; singlet invariance concerns simultaneous rotations of all nine matrices and the fermion fiber. Thus singlet invariance does not set (5) to zero. Neither its rank \(2(N-1)\) nor color isotropy bounds its actual thermal expectation by the fraction \(2(N-1)/(N^2-1)\) of total kinetic energy: its tangent projector is selected by the random matrix \(X_1\).

## Multiplication change

The original mass and quartic potentials change exactly by

\[
M(Y)-M(X)
=-Nm^2\delta\lambda_1
+\frac{Nm^2\delta^2}{2}(1-1/N),
\tag{6}
\]

\[
V(Y)-V(X)
=N\sum_{J\ne1}\sum_{b>1}
(-2\delta g_b+\delta^2)|(X_J)_{1b}|^2
\le0.
\tag{7}
\]

All untouched ordered commutator pairs cancel in (7); the two orders containing the first matrix give the displayed coefficient. The exact one-direction CAR norm from the current calculation in [single-trace Gibbs moment response](single-trace-moment-response18.md#moment-and-force) gives

\[
\|F(Y)-F(X)\|
=8\sum_{a<b}|\mu_a-\mu_b|
=8(N-1)\delta,
\qquad
(\mu_1,\ldots,\mu_N)
=(-\delta(1-1/N),\delta/N,\ldots,\delta/N).
\tag{8}
\]

Thus the fermion cost has the desired order \(N\delta\), with all fermions retained. The favorable mass gain for an outlier of size \(L\) is of order \(Nm^2L\delta\). The issue is the actual expectation of (5), or a thermal cancellation between (5) and (7).

## Absorption test inside the original singlet space

There is no state-independent absorption of (5) by the decrease (7) plus a bounded scalar allowance on a fixed compact configuration region. This can be tested in the actual model, without a comparison toy Hamiltonian.

Choose a real smooth gauge-invariant compactly supported function \(\chi\) in the source region, normalized in bosonic \(L^2\), whose support contains configurations with \([X_1,X_2]\ne0\). Let \(v_0\) be the invariant fermion vacuum. For every real \(\ell\), the vectors

\[
\psi_\ell(X)=\chi(X)
e^{i\ell\operatorname{Tr}(X_1X_2)}v_0
\tag{9}
\]

are normalized smooth compactly supported full singlets. Their position density and every multiplication expectation, including (6), (7), and the signed Yukawa difference, are independent of \(\ell\). Since \(\chi\) and the invariant phase are real, the cross term between their gradients vanishes. Substitution in (5) yields

\[
\Delta q_T[\psi_\ell]
=\Delta q_T[\psi_0]+c_\chi\ell^2,
\qquad
c_\chi=\frac1{2N}\int\chi^2
\sum_{b>1}
\left[\frac{g_b^2}{(g_b-\delta)^2}-1\right]
\left|\Pi_{1b}^{\rm off}X_2\right|^2\,dX>0,
\tag{10}
\]

provided the support is chosen to have a nonzero top-to-bottom component of \(X_2\), which is compatible with every stated support and singlet condition. Hence no scalar remainder depending only on that compact region and its fixed parameters can make the desired form absorption valid for every physical vector. This is a failure of this uniform absorption mechanism; these vectors are not asserted to describe the Gibbs state or disprove a thermal tail.

For gaps satisfying \(L\le g_b\le aL\) with fixed \(a\ge1\) and \(0<\delta\le L/2\), the coefficient in (5) is of order \(\delta/L\). Bounding its adaptive kinetic form by the known total actual Gibbs kinetic scale \(O_{m,I}(N^2)\) would cost \(O_{m,I}(N^2\delta/L)\). Against the gain \(Nm^2L\delta\), that coarse estimate reaches only the already-known scale \(L\) of order \(\sqrt N\), with mass-dependent constants. A global smooth clipping also changes diagonal derivatives and its Jacobian scalar term; (4) does not cover those transition regions. The contraction therefore has not produced an actual thermal improvement, and the open adaptive angular stress is closely related to the already recorded weighted kinetic Ward problem.

## Retained child heat check

The suggested one-color deletion route would be useful if its numerator could retain the original singlet child partition function. [Singlet rank continuity](../work/singlet-rank-continuity.md#actual-gibbs-modulus) implies, at fixed positive mass and on a compact temperature interval,

\[
\log Z_{n,m}(\beta)-\log Z_{n+1,m}(\beta)
\le C_{m,I}n^{13/7}+O_{m,I}(n).
\tag{11}
\]

The normalization correction in passing from pressure to log partition function is of order \(n\), using the established uniform pressure bounds. Formally, a remaining one-spike mass penalty of order \(NL^2\) could beat the first term of (11) once \(L\) exceeds order \(N^{3/7}\). This scale arithmetic is not a tail theorem.

The exact [ordered live reference heat](../work/ordered-live-reference-heat.md#exact-residual-heat-comparison) formula does not furnish that singlet numerator. With \(N\ge3\), \(p=N-1\ge2\), \(q=1\), and no external representation, its residual reference trace is a sum over complete child multiplicities. Already the second bosonic excitation degree contains a fundamental times antifundamental pair of the rank-\(p\) child. The residual central charge cancels and the pair contains its adjoint representation. Therefore the exact reference trace contains, with positive multiplicity, the summand

\[
e^{-2s_b}Z_{p,\mathrm{Adj}}^{(N),m}(u),
\qquad u=\beta c,\qquad s_b=\beta r\gamma_B.
\tag{12}
\]

The notation is the complete charged multiplicity trace with ambient coefficient \(N\), exactly as in that source; it is not the rank-\(p\) singlet trace. The reference vacua are residual trivial, but restricting to those vacua would lower the reference heat trace and cannot replace its upper bound for all actual states. Equation (11) controls no ratio involving (12). The source's envelope hypothesis (33) is precisely the missing charged comparison when one seeks to replace that sum by singlet child data. Its spectral box, row/column cross-coordinate cap, curvature alternative, coefficient loss, and localization cover must also be retained. No global cover of the single-eigenvalue event or control of its cap complement has been supplied.

## Scope

The new calculation is the exact physical transport identity (5), including the cancellation (4), and the actual-singlet test (9)–(10) of the proposed quartic absorption. They identify a concrete surviving quantum angular cost at the spike; the fermion perturbation itself has the favorable rank-one scale (8). The retained-child heat check locates a distinct actual representation obstruction at the first adjoint-carrying reference degree.

Neither mechanism yields a new Gibbs tail in this probe. No improved single-trace moment, rank limit, mass-removal statement, or low-temperature coefficient follows. In particular, all coercive mass gains used here disappear as the prescribed positive mass tends to zero. A genuine thermal bound or cancellation for the adaptive angular stress, or a charged-child comparison compatible with the actual spectral cover, would add information; this note does not assert either.
