# Cubic Gibbs stress response

The actual full-singlet Gibbs Ward identity can be justified by a monotone spectral truncation, including its quantum correction, all fermions, and the original positive mass. The completed radial tail makes the resulting untruncated weighted kinetic stress finite. No estimate of order \(N^2\) for that stress is proved. The existing inputs give order \(N^3\), which recovers the existing order \(N^2\) fourth-moment bound. More precisely, the difference between kinetic stress and the favorable quartic-force term is equivalent, up to order \(N^2\), to the missing single-trace fourth moment.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The fixed-mass actual-state inputs are the separate energy-component bounds recorded in [Corner dilation slack](../work/corner-dilation-slack.md), equation (3), and the Gaussian radial tail in [Radial core reduction](../work/radial-core-reduction.md), equation (2), with its completed review. These inputs are used without reauditing their proofs. The algebra, truncation derivative bounds, radial Laplacian bound, and Gibbs-flow justification below were independently checked by the `cubic_identity_check` subagent.

## Truncated field

Write \(d=N^2-1\), \(R^2=\sum_I\operatorname{Tr}X_I^2\), and \(H=T+V+F+M\), in the prescribed normalization. For \(L>0\), set

\[
h_L(t)=\frac{t^3}{1+t^2/L^2},\qquad
b_{L,I}(X)=h_L(X_I)-\frac{\operatorname{Tr}h_L(X_I)}N\mathbf1.
\tag{1}
\]

This field is smooth, equivariant, and globally Lipschitz on the traceless Hermitian configuration space. It has at most linear growth, so its complete flow defines a unitary change of coordinates, with its actual Jacobian half-density. That unitary acts trivially on the fermion factor and commutes with the full gauge action; it therefore preserves the prescribed physical Hilbert space.

Put \(u=t^2/L^2\). The scalar derivative facts are

\[
0\le h'_L(t)=\frac{t^2(3+u)}{(1+u)^2}\le\frac98L^2,
\qquad
h'''_L(t)=6\frac{1-6u+u^2}{(1+u)^4},
\qquad |h'''_L|\le6.
\tag{2}
\]

For fixed \(t\), \(h'_L(t)\) increases to \(3t^2\). In an eigenbasis of \(X_I\), the quadratic form of \(Db_{L,I}\), tested on a traceless Hermitian \(Y\), is

\[
\langle Y,Db_{L,I}Y\rangle
=\sum_{i,j}h_L^{[1]}(\lambda_i,\lambda_j)|Y_{ij}|^2,
\qquad
h_L^{[1]}(a,b)=\int_0^1h'_L((1-s)a+sb)\,ds.
\tag{3}
\]

The trace projection does not change this quadratic form. Consequently \(Db_{L,I}\ge0\), and its quadratic form increases to that of the projected cubic derivative.

## Quantum correction

For one matrix, its divergence is the symmetric spectral function

\[
g_L(\lambda)=\operatorname{div}b_L
=\left(1-\frac1N\right)\sum_i h'_L(\lambda_i)
+2\sum_{i<j}h_L^{[1]}(\lambda_i,\lambda_j).
\tag{4}
\]

Here the derivatives in the next display are initially taken in all \(N\) eigenvalues, and the traceless projection is then retained explicitly. If \(C_0=\|h'''_L\|_\infty\le6\), direct differentiation of the integral in (3) gives

\[
|\partial_{ii}g_L|
\le C_0\left(\frac{2N+1}{3}-\frac1N\right),
\qquad
|\partial_{ij}g_L|\le\frac{C_0}{3}\quad(i\ne j),
\qquad
\|D^2g_L\|_{\rm op}\le C_0\left(N-\frac1N\right).
\tag{5}
\]

Let \(P=I-\mathbf1\mathbf1^T/N\). The traceless Hermitian radial Laplacian is

\[
\Delta g_L
=\operatorname{Tr}(PD^2g_L)
+2\sum_{i<j}\frac{\partial_i g_L-\partial_j g_L}{\lambda_i-\lambda_j}.
\tag{6}
\]

Symmetry under exchanging \(\lambda_i,\lambda_j\) bounds each quotient in (6) by the Hessian operator norm in (5). The coincident-eigenvalue value follows by continuity. Therefore

\[
|\Delta\operatorname{div}b_L|
\le C_0\frac{(N^2-1)^2}{N}
\quad\hbox{for one matrix},
\qquad
|q_L(X)|:=\left|\frac1{4N}\sum_I\Delta_I\operatorname{div}b_{L,I}\right|
\le\frac{27}{2}\frac{(N^2-1)^2}{N^2}.
\tag{7}
\]

In particular the quantum correction is uniformly order \(N^2\), independently of the cutoff \(L\).

## Actual Gibbs identity

Define the nonnegative kinetic form, mass moment, and quartic-force multiplication function by

\[
\begin{aligned}
K_L&=\frac1N\sum_{I,a,b}p_I^a(Db_{L,I})_{ab}p_I^b,\\
A_L&=\sum_I\operatorname{Tr}\bigl(X_Ih_L(X_I)\bigr),\\
B_L&=-N\sum_{I,J}\operatorname{Tr}[h_L(X_I),X_J][X_I,X_J]\ge0.
\end{aligned}
\tag{8}
\]

The last sign follows by diagonalizing \(X_I\): every contribution has the sign of \((h_L(a)-h_L(b))(a-b)\ge0\). The complete fermionic variation is

\[
F_L=-\frac12\sum_{I,\alpha,\beta}
\operatorname{Tr}\psi_\alpha\Gamma^I_{\alpha\beta}[h_L(X_I),\psi_\beta].
\tag{9}
\]

For the genuine full-singlet Gibbs state, Gibbs variation under the complete coordinate flow gives

\[
\boxed{
Nm^2\langle A_L\rangle+\langle B_L+F_L\rangle
=\langle K_L\rangle-\langle q_L\rangle.
}
\tag{10}
\]

For clarity, this is justified by the variational principle, not bare trace-cyclicity for an unbounded commutator. The unitary flow preserves entropy and singlet support. At fixed \(N,L\), the energy along that flow has its minimum at zero. The derivatives are dominated by the known finite forms: \(K_L\le(9/4)L^2T\), \(B_L\le(9/2)L^2V\), \(Nm^2A_L\le2L^2M\), \(\|F_L(X)\|\le C_NL^2R\), and (7). Bounded derivatives of the smooth field control the kinetic pullback and its half-density. The commutator estimate \(\|[h_L(X),Y]\|_{\rm HS}\le(9/8)L^2\|[X,Y]\|_{\rm HS}\) controls the quartic form along the flow. These facts provide the common form domain and differentiation at zero. Equivalently, on the smooth core, the kinetic derivative is exactly \(K_L-q_L\); the half-density is responsible for \(q_L\).

## Removing the cutoff

The established Gaussian radial tail implies \(\langle R^{2p}\rangle=O_{p,m,I}(N^p)\) for every fixed \(p>0\), by integrating its minimum with one. The quantities \(A_L,B_L,K_L\) increase to \(A_4,B_3,K_3\), respectively, where

\[
A_4=\sum_I\operatorname{Tr}X_I^4,
\qquad
0\le B_3\le12R^2V\le CNR^6.
\tag{11}
\]

The increase of \(B_L\) follows from the increase of the divided differences in (3). Its integrability follows from the sixth radial moment. The fermionic current obeys the exact one-direction norm and its summed upper bound

\[
\|F_{L,I}(X)\|
=8\sum_{i<j}|h_L(\lambda_i)-h_L(\lambda_j)|,
\qquad
\|F_L(X)\|\le8(N-1)\sum_I\operatorname{Tr}|X_I|^3.
\tag{12}
\]

Thus dominated convergence applies to \(F_L\). Equations (7), (10), and (11) bound \(\langle K_L\rangle\) uniformly in \(L\) at each fixed rank, so monotone convergence proves that \(K_3\) is integrable. Finally (4) tends to

\[
\operatorname{div}b_3=\left(2N-\frac3N\right)\operatorname{Tr}X^2,
\]

and (7) permits dominated convergence for its Laplacian. The fully justified, untruncated identity is

\[
\boxed{
Nm^2\langle A_4\rangle+\langle B_3+F_3\rangle
=\langle K_3\rangle
-\frac{9(2N^2-3)(N^2-1)}{2N^2}.
}
\tag{13}
\]

The quantum correction has negative sign on the right and is asymptotic to \(-9N^2\). No gauge term appears: the entire coordinate generator is invariant before restriction to singlets.

## Conditional bound

For every \(\eta>0\), the fermion estimate implies, uniformly in \(L\),

\[
\|F_L(X)\|\le\eta Nm^2 A_L(X)+C_{m,\eta}N^2.
\tag{14}
\]

For example apply, eigenvalue by eigenvalue,

\[
\frac{r^3}{1+r^2/L^2}
\le\epsilon\frac{r^4}{1+r^2/L^2}+\frac{27}{256\epsilon^3},
\]

with \(\epsilon=\eta Nm^2/[8(N-1)]\). One permissible constant in (14) is \(3888\eta^{-3}m^{-6}\).

It follows from (10) that an actual-state estimate

\[
\sup_{L>0}\left[
\langle K_L\rangle-\theta Nm^2\langle A_L\rangle
\right]\le C_{m,I}N^2,
\qquad \theta<1,
\tag{15}
\]

would prove \(\langle A_4\rangle=O_{m,I}(N)\): choose \(0<\eta<1-\theta\), drop \(B_L\ge0\), absorb (14), and take \(L\to\infty\). In particular, \(\langle K_3\rangle=O(N^2)\) is sufficient. The desired observable satisfies

\[
A_4\le\operatorname{Tr}\left(\sum_I X_I^2\right)^2\le9A_4.
\tag{16}
\]

More generally, \(\langle K_3\rangle=O(N^{3-\delta})\), \(0<\delta\le1\), would imply the requested useful power improvement \(O(N^{2-\delta})\) for the observable in (16).

There is also an exact diagnostic that avoids asking for the entire positive kinetic stress to be small. From (10), (14), and (7),

\[
(1-\eta)Nm^2\langle A_L\rangle-C_{m,\eta}N^2
\le\langle K_L-B_L\rangle
\le(1+\eta)Nm^2\langle A_L\rangle+C_{m,\eta}N^2.
\tag{17}
\]

Here the constant includes the quantum correction. Thus an order \(N^2\) upper bound on the difference \(K_3-B_3\) is equivalent, up to these constants, to the desired order \(N\) moment. This equivalence is a reduction, not an independent estimate.

## Remaining obstruction

The existing separate estimates do give \(\langle B_3\rangle=O(N^3)\): on \(R^2\le KN\), use \(B_3\le12KNV\) and \(\langle V\rangle=O(N^2)\); on its complement use \(B_3\le CNR^6\) and the exponentially small radial tail, choosing fixed sufficiently large \(K=K_{m,I}\). Equation (13), \(\langle A_4\rangle\le\langle R^4\rangle=O(N^2)\), and (14) then give \(\langle K_3\rangle=O(N^3)\). This does not improve (16).

Replacing \(K_L\) by a classical temperature times \(\langle\operatorname{div}b_L\rangle\) is not a quantum Gibbs identity. Its momentum factors are correlated with the position-dependent positive matrix \(Db_L(X)\); stationarity proves (10), which retains those factors. Likewise, a componentwise KMS argument with noninvariant matrix coordinates or quadratic matrix entries would insert operators taking singlets into charged sectors. The ordinary physical Gibbs spectral argument cannot be applied to those intermediate sectors as if the physical trace were the ambient trace. Invariant scalar coordinate generators avoid that problem and lead back to the stress retained above.

The new established output is the cutoff-free actual Gibbs identity and the precise sufficient estimate (15), with the equivalent difference criterion (17). Neither an order \(N^2\) kinetic-stress bound nor any positive power improvement of the actual single-trace fourth moment has been obtained.
