# Invariant interacting supercharge current

Status: exact compact-core decomposition, its ordinary finite-mass Gibbs consequence, and a precise remaining signed residual. Spinor averaging and Gauss' law extract a negative fermionic gauge-Casimir term, but leave mixed angular and cubic scalar observables. Gauge and rotation invariance do not remove these observables. No inverse-inertia bound for the complete current has been proved.

The [entry](../ENTRY.md) and current status were reread in full. This calculation continues [supercharge mass response](supercharge-mass-response.md), without re-auditing its normalization or the accepted spectral papers. All operators below retain the original fermions and physical gauge-singlet space.

## Exact decomposition

Put \(d=N^2-1\), \(n=9d\), and

\[
\overline J=\frac1{16}\sum_{\alpha=1}^{16}i[Q_\alpha,C_\alpha],
\qquad
Q_\alpha=K_\alpha+L_\alpha,
\qquad
C_\alpha=\sqrt N x_i^a\Gamma^i_{\alpha\beta}\psi_\beta^a.
\]

The kinetic and quadratic parts \(K,L\) have the definitions in the preceding note. Write \(\overline J=\overline J_K+\overline J_L\). Contracting the spinor index gives

\[
\overline J_K
=\frac n2+
\frac i{16}\sum_{i,j,a,b,\beta,\gamma}
x_j^bp_i^a(\Gamma^i\Gamma^j)_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^b].
\tag{1}
\]

The contact term \(n/2\) is a scalar, independent of temperature and mass. The remaining expression has both a spin-identity and a two-gamma component.

Define color angular tensors, with \(a<b\), by

\[
O_{ab}=\sum_i(x_i^ap_i^b-x_i^bp_i^a),
\qquad
S_{ab}=-\frac i2\sum_\beta[\psi_\beta^a,\psi_\beta^b].
\tag{2}
\]

For the two-gamma component define the symmetric-color tensors

\[
\begin{aligned}
\mathsf O_{ij}^{ab}
&=\frac12(x_i^ap_j^b+x_i^bp_j^a-x_j^ap_i^b-x_j^bp_i^a),\\
\mathsf S_{ij}^{ab}
&=-\frac i4\sum_{\beta,\gamma}
\psi_\beta^a\Gamma^{ij}_{\beta\gamma}\psi_\gamma^b,
\qquad i<j.
\end{aligned}
\tag{3}
\]

The second tensor is symmetric in \(a,b\), by the CAR and antisymmetry of \(\Gamma^{ij}\). Both tensors are Hermitian. Their color traces are

\[
O_{ij}^{\rm sp}=\sum_a\mathsf O_{ij}^{aa},
\qquad S_{ij}^{\rm sp}=\sum_a\mathsf S_{ij}^{aa}.
\]

Let a superscript \(0\) remove the color trace from (3). Directly splitting \(\Gamma^i\Gamma^j=\delta_{ij}+\Gamma^{ij}\) in (1) gives

\[
\overline J_K
=\frac n2
+\frac18\sum_{a<b}O_{ab}S_{ab}
+\frac1{2d}\sum_{i<j}O_{ij}^{\rm sp}S_{ij}^{\rm sp}
+\frac12\sum_{i<j,a,b}\mathsf O_{ij}^{0,ab}\mathsf S_{ij}^{0,ab}.
\tag{4}
\]

The last term is a mixed color/spatial angular contraction. Spinor averaging does not reduce it to either a pure color or a pure spatial Casimir.

## Gauss reduction

Use the Euclidean inner product \(A\cdot B=\sum_{a<b}A_{ab}B_{ab}\) on antisymmetric color tensors. The adjoint-generator tensors \(f_{cab}\) have squared norm \(N\):

\[
\sum_{a<b}f_{cab}f_{eab}=N\delta_{ce}.
\]

Let \(O^\perp,S^\perp\) denote the orthogonal complements to their span, and define

\[
G_c^{\rm orb}=\sum_{a<b}f_{cab}O_{ab},
\qquad
G_c^{\rm F}=\sum_{a<b}f_{cab}S_{ab},
\qquad
\mathcal C_{\rm F}^{\rm gauge}=\sum_c(G_c^{\rm F})^2.
\]

Gauss' law is \((G_c^{\rm orb}+G_c^{\rm F})\Phi=0\). Bosonic and fermionic generators commute with each other, so on physical states

\[
\boxed{
\sum_{a<b}O_{ab}S_{ab}
=-\frac1N\mathcal C_{\rm F}^{\rm gauge}
+O^\perp\cdot S^\perp.
}
\tag{5}
\]

Thus the gauge part of the color-angular current contributes the nonpositive operator \(-\mathcal C_{\rm F}^{\rm gauge}/(8N)\). Gauss' law controls this projection; it does not impose \(O_{ab}=-S_{ab}\) for all of \(\mathfrak{so}(d)\).

The spatial rotation generators are \(J_{ij}^{\rm sp}=O_{ij}^{\rm sp}+S_{ij}^{\rm sp}\), in the convention (3). If \(\mathcal C_{\rm tot}^{\rm sp},\mathcal C_{\rm orb}^{\rm sp},\mathcal C_{\rm F}^{\rm sp}\) are their corresponding sums of squares, then

\[
\frac1{2d}\sum_{i<j}O_{ij}^{\rm sp}S_{ij}^{\rm sp}
=\frac1{4d}
\left(\mathcal C_{\rm tot}^{\rm sp}
-\mathcal C_{\rm orb}^{\rm sp}-\mathcal C_{\rm F}^{\rm sp}\right).
\tag{6}
\]

Rotation invariance of the Gibbs density means it commutes with \(J_{ij}^{\rm sp}\); it does not restrict the trace to rotation singlets. In particular, \(\langle\mathcal C_{\rm tot}^{\rm sp}\rangle\) cannot be set to zero.

## Cubic contraction

Let

\[
M_{cd}=\sum_jx_j^cx_j^d,
\qquad (A_i)_{ac}=f_{abc}x_i^b.
\]

Here \(M\) is positive symmetric and \(A_i\) is real antisymmetric. The gamma identity

\[
\Gamma^{ij}\Gamma^k
=\Gamma^{ijk}+\delta_{jk}\Gamma^i-\delta_{ik}\Gamma^j
\]

splits the cubic current exactly as

\[
\boxed{\overline J_L=J_1+J_3,}
\tag{7}
\]

\[
J_1=-\frac{iN}{32}
\sum_{i,a,d,\beta,\gamma}
\{A_i,M\}_{ad}\Gamma^i_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^d],
\tag{8}
\]

\[
J_3=-\frac{iN}{32}
\sum_{i,j,k,a,b,c,d,\beta,\gamma}
f_{abc}x_i^bx_j^cx_k^d\Gamma^{ijk}_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^d].
\tag{9}
\]

The transpose of \(\Gamma^{ij}\) supplies the minus sign in these formulas. The two one-gamma contractions are equal after exchanging \(i,j\), and symmetrization against the fermions replaces \(A_iM\) by \(\{A_i,M\}/2\), giving (8).

The spin-symmetric one-gamma tensor in (8) selects antisymmetric color indices. The spin-antisymmetric three-gamma tensor in (9) selects their symmetric color part. Both complete contractions are gauge and Spin(9) scalars. They are distinct from the spin-identity/color-adjoint tensor in the linear Gauss constraint.

The terms are nonzero already at rank two. With \(t_a=\sigma_a/\sqrt2\), cross-product algebra gives the special identity

\[
J_1=\frac N{16}F(\mathcal I_X X),\qquad N=2,
\tag{10}
\]

where \(F(Y)\) means the original Yukawa operator with its linear matrix argument replaced by \(Y\). On \(X_1=a t_1,X_2=b t_2\) this is generally nonzero, while \(J_3=0\). On \(X_1=a t_1,X_2=b t_2,X_3=c t_3\), one obtains

\[
J_3=-\frac{iN\sqrt2\,abc}{16}
\sum_{a,\beta,\gamma}\Gamma^{123}_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^a],
\tag{11}
\]

also a nonzero operator. These examples occur on principal gauge orbits. A compact gauge-slice wavefunction can choose a fermion vector with nonzero expectation and extend equivariantly to a physical state. Averaging its density over Spin(9) preserves the expectation of the scalar observable. Thus gauge and rotation invariance alone do not force either cubic expectation to vanish. These states are not asserted to be Gibbs states.

## Actual signed residual

Combining (4)–(9), define

\[
\begin{aligned}
\mathcal R={}&-\frac1{8N}\mathcal C_{\rm F}^{\rm gauge}
+\frac18O^\perp\cdot S^\perp\\
&+\frac1{4d}
\left(\mathcal C_{\rm tot}^{\rm sp}
-\mathcal C_{\rm orb}^{\rm sp}-\mathcal C_{\rm F}^{\rm sp}\right)
+\frac12\sum_{i<j,a,b}\mathsf O_{ij}^{0,ab}\mathsf S_{ij}^{0,ab}
+J_1+J_3.
\end{aligned}
\tag{12}
\]

Then \(\overline J=9d/2+\mathcal R\) on singlets, and the current appearing in the actual mass-response reduction is

\[
j_N(\beta,s)=\frac{9d}{2N^2}
+\frac{\langle\mathcal R\rangle_{\beta,s}}{N^2}.
\]

Therefore the unresolved singular part of the signed response is exactly

\[
\boxed{
\frac{j_N(\beta,s)-j_N(\beta_*,s)}s
=\frac{
\langle\mathcal R\rangle_{\beta,s}
-\langle\mathcal R\rangle_{\beta_*,s}}{sN^2}.
}
\tag{13}
\]

The full \(O(N^2)\) contact contribution cancels identically. Equation (13) retains the negative gauge Casimir and all remaining signed angular/cubic contributions. At each positive mass their thermal expectations are legitimate by the polynomial Gibbs estimates established in [Gibbs inertia transport](gibbs-inertia-transport.md); no zero-mass trace is taken.

There is one further exact thermal sign relation. For each spinor index, \([H_s,C_\alpha]=-iB_\alpha\) gives

\[
\left\langle i[K_\alpha,C_\alpha]-2i[L_\alpha,C_\alpha]\right\rangle
=\left\langle[C_\alpha,[H_s,C_\alpha]]\right\rangle
=\beta\,\mathscr D_\beta(B_\alpha)\ge0.
\tag{14}
\]

The prior ordinary Ward identity also gives \(\langle i[K,C]+i[L,C]\rangle\ge0\). If \(a=\langle\overline J_K\rangle\) and \(p=\langle\overline J_L\rangle\), then

\[
a\ge0,\qquad -a\le p\le a/2.
\tag{15}
\]

These thermal inequalities constrain the complete signed cubic term; they do not make its one- and three-gamma parts individually nonpositive, and they do not bound \(a\) by an inverse inertia moment.

The new decomposition extracts everything supplied directly by spinor contraction, the exact Gauss constraint, and global rotation invariance. A bound for (13) still needs a dynamical cancellation among its remaining scalar terms. The known inverse-inertia moment controls none of the displayed angular or cubic expectations solely by symmetry. In particular, discarding the mixed angular contraction, restricting the ordinary trace to Spin(9) singlets, or replacing the conditional fermion density by a static Gaussian would remove parts of the specified problem. No such replacement is made here.
