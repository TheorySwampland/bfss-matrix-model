# Orthogonal source Gibbs transfer

A complete source can be replaced by an orthogonal block-centroid source in the actual Gibbs state with a squared approximation cost and a kinetic–potential correction. The estimate does not multiply the source error by the total radius. It applies before any gauge or horizontal decomposition, and therefore retains the full weak current of a partition boundary.

The [entry](../ENTRY.md) was reread in full. The physical Ward normalization is that of [horizontal Duhamel remainder](horizontal-duhamel-remainder.md), and the exact linear-source commutator is the one in [balanced supercharge split](balanced-supercharge-split.md). No conditional fast density or charged intermediate state is introduced.

## Difference of thermal means

Let \(\rho=Z^{-1}e^{-\beta H_s}\) be the actual physical singlet Gibbs density. For physical operators define the Duhamel and arithmetic inner products

\[
(A,B)_{\mathrm D}
=\int_0^1\operatorname{Tr}(\rho^{1-u}A^*\rho^uB)\,du,
\qquad
(A,B)_+
=\frac12\operatorname{Tr}\rho(A^*B+BA^*).
\tag{1}
\]

Their diagonal values are positive. If \([H_s,A]\) and \(B\) have finite arithmetic norms, then

\[
\boxed{
|(A,B)_+-(A,B)_{\mathrm D}|
\le\frac{\beta}{2}\|[H_s,A]\|_+\|B\|_+.
}
\tag{2}
\]

Only the first operator is differentiated. To prove (2), diagonalize \(H_s\) on the physical Hilbert space. For an energy pair with \(\Delta=E_i-E_j\), set \(x=\beta\Delta/2\). The arithmetic and logarithmic weights satisfy

\[
a_{ij}=\frac{p_i+p_j}{2},
\qquad
\ell_{ij}=a_{ij}\frac{\tanh x}{x},
\qquad
0\le a_{ij}-\ell_{ij}\le a_{ij}|x|.
\tag{3}
\]

The final inequality follows from \(0\le1-\tanh x/x\le\min(1,|x|)\). Weighted Cauchy–Schwarz gives (2). Finite spectral compressions followed by the indicated norm convergence justify the same inequality for unbounded operators. Both thermal weights in this proof stay within the singlet space.

## Full source comparison

For a real gauge-equivariant nine-matrix field \(B(X)\), write

\[
C_{B,\alpha}
=\sqrt N\sum_{I,a,\delta}\Gamma^I_{\alpha\delta}B_I^a(X)\psi_\delta^a,
\qquad
C_{B,\alpha}^2=\frac N2|B|^2I.
\tag{4}
\]

For smooth sources the normalized complete current and its exact Ward expression are

\[
\begin{aligned}
k_N(B)
&=\frac1{16N^2}\sum_\alpha
\langle i[Q_\alpha,C_{B,\alpha}]\rangle\\
&=\frac{\beta s}{16N^2}\sum_\alpha
(C_{X,\alpha},C_{B,\alpha})_{\mathrm D}.
\end{aligned}
\tag{5}
\]

The second line also defines the weak complete current for any measurable equivariant source with a finite second moment. It is continuous in that source norm. Smooth equivariant approximations therefore retain the whole current, including any limiting decision-surface contribution; (5) does not replace a discontinuous source by its derivative away from the boundary.

Set

\[
E=X-B,
\qquad
d_E^2=\frac{\langle|E|^2\rangle}{2N},
\qquad
q_E=\frac{\langle X\cdot E\rangle}{2N},
\qquad
\mathfrak r_N^2
=\frac1{16N^2}\sum_\alpha
\|[H_s,C_{X,\alpha}]\|_+^2.
\tag{6}
\]

The CAR give the exact arithmetic pairing
\((C_{X,\alpha},C_{E,\alpha})_+=N\langle X\cdot E\rangle/2\).
Applying (2) inside (5) proves

\[
\boxed{
\frac{|k_N(X)-k_N(B)|}{s}
\le \beta |q_E|+\frac{\beta^2}{2}\mathfrak r_Nd_E.
}
\tag{7}
\]

There is no derivative of \(B\) or \(E\) on the right. In the usual normalization \(Q_\alpha=K_\alpha+L_\alpha\), \(K_\alpha^2=T\), \(L_\alpha^2=V\), and

\[
i[H_s,C_{X,\alpha}]
=Q_\alpha-3L_\alpha
=K_\alpha-2L_\alpha.
\tag{8}
\]

Consequently, with \(t_N=\langle T\rangle/N^2\), \(v_N=\langle V\rangle/N^2\), and \(u_{0,N}=\langle H_0\rangle/N^2\),

\[
\boxed{
\mathfrak r_N
\le \min\{\sqrt{t_N}+2\sqrt{v_N},
\sqrt{u_{0,N}}+3\sqrt{v_N}\}.
}
\tag{9}
\]

The scalar regulator commutes with \(C_X\). Formula (8) retains the complete Yukawa contribution.

If the discarded source is pointwise orthogonal to the retained source, \(B\cdot E=0\), then \(X\cdot E=|E|^2\). Equation (7) becomes the actual signed comparison

\[
\boxed{
\frac{|k_N(X)-k_N(B)|}{s}
\le \beta d_E^2+\frac{\beta^2}{2}\mathfrak r_Nd_E.
}
\tag{10}
\]

This is a bound on the difference of complete currents. It is not a comparison of their separate gauge components.

## Commuting projection and block centroid

Let \(\mathcal M\) be the commuting cone and choose a nearest commuting tuple \(C\) to \(X\). In a joint diagonal basis, write its eigenvalue vectors as \(c_a\in\mathbb R^9\). The corresponding diagonal tuple space is a linear subspace contained in \(\mathcal M\). Since \(C\) minimizes distance even within that subspace,

\[
X-C\perp\{\text{all traceless diagonal tuples in this basis}\}.
\tag{11}
\]

Partition the joint eigenvalue vectors into groups \(G_p\) and replace them by their arithmetic group means \(\bar c_p\). Denote the resulting commuting tuple by \(B\). This operation preserves the total trace. The projection within each group gives

\[
\boxed{
B\cdot(X-B)=0,
\qquad
|X-B|^2=d_{\mathcal M}(X)^2
+\sum_p\sum_{a\in G_p}|c_a-\bar c_p|^2.
}
\tag{12}
\]

The cross term between \(X-C\) and \(C-B\) vanishes by (11). No separation between groups is required for (12).

If every group lies in a joint-coordinate cube of side \(L\), the coordinate variance bound yields

\[
d_E^2
\le \mathfrak e_N+\frac98L^2,
\qquad
\mathfrak e_N
:=\frac{\langle d_{\mathcal M}(X)^2\rangle}{2N}.
\tag{13}
\]

More generally, a group diameter at most \(L\) gives the slightly simpler bound \(d_E^2\le\mathfrak e_N+L^2/2\). These statements apply to a measurable equivariant partition rule, including a randomly shifted cube rule. At exceptional nonunique nearest points one can use an equivariant completion; alternatively the unique almost-everywhere nearest field and its weak current suffice.

For an average \(\overline B=\mathbb E_\theta B_\theta\) of such centroid sources, orthogonality need not hold for \(\overline B\) itself. It is unnecessary to assert it: linearity and the CAR give

\[
q_{X-\overline B}
=\mathbb E_\theta d_{X-B_\theta}^2,
\qquad
d_{X-\overline B}^2
\le\mathbb E_\theta d_{X-B_\theta}^2.
\tag{14}
\]

Thus the same right side in (10), with the averaged squared error, controls the complete phase-averaged current. Neither a gradient property of the averaged field nor factorization of its phase-correlated gauge cubic is used.

## Homogeneous Moreau source

There is a related improvement for the continuous commuting-cone Moreau field. Let

\[
\Phi(Z)=\sup_{D\in\mathcal M}
\{Z\cdot D-\tfrac12|D|^2\},
\qquad
q=\nabla\Phi_\lambda(X),
\qquad
B=(1+\lambda)q,
\qquad X=Z+\lambda q.
\tag{15}
\]

Represent \(q=\sum_i p_iD_i\) using active nearest points of \(Z\), and put \(V_{\rm face}=\sum_i p_i|D_i-q|^2\). Conic homogeneity gives \(Z\cdot D_i=|D_i|^2\), hence

\[
X\cdot(X-B)
=|X-B|^2+(1+\lambda)V_{\rm face}.
\tag{16}
\]

The [active-face inequality](quantized-nearest-source-current.md#active-face-variance), specialized to the cone, therefore proves

\[
\boxed{
|X-B|^2\le X\cdot(X-B)\le d_{\mathcal M}(X)^2.
}
\tag{17}
\]

In particular, (7) gives

\[
\boxed{
\frac{|k_N(X)-k_N(B)|}{s}
\le\beta\mathfrak e_N
+\frac{\beta^2}{2}\mathfrak r_N\sqrt{\mathfrak e_N}.
}
\tag{18}
\]

This statement does not require that the Moreau value \(B(X)\) itself be commuting. It is specific to the conic target; a lattice target has no conic identity (16).

## Gaussian approximation

The sharper comparison survives Gaussian smoothing without introducing a total-radius moment. Suppose a measurable physical source has error \(E_0=X-B_0\) satisfying

\[
|E_0(X)|\le r(X),
\qquad
0\le X\cdot E_0(X)\le r(X)^2,
\tag{19}
\]

where \(r\ge0\) is 1-Lipschitz. Let \(B_\sigma(X)=\mathbb E B_0(X+Z)\), where the configuration-space Gaussian has covariance \(\sigma^2I/2\), \(\sigma^2=\delta^2/N\), and \(D=9(N^2-1)\). Then \(E_\sigma=\mathbb E E_0(X+Z)\). Since \(r(X+Z)\le r(X)+|Z|\),

\[
\begin{aligned}
|E_\sigma(X)|^2
&\le 2r(X)^2+2\mathbb E|Z|^2,\\
|X\cdot E_\sigma(X)|
&\le r(X)^2+3r(X)\mathbb E|Z|+2\mathbb E|Z|^2\\
&\le 3r(X)^2+4\mathbb E|Z|^2.
\end{aligned}
\tag{20}
\]

No derivative of the unsmoothed field is used here. Writing \(D_r^2=\langle r(X)^2\rangle/(2N)\) and \(\mathbb E|Z|^2=\sigma^2D/2\) gives

\[
\boxed{
d_{E_\sigma}^2\le2D_r^2+\frac92\delta^2,
\qquad
|q_{E_\sigma}|\le3D_r^2+9\delta^2.
}
\tag{21}
\]

Substitution into (7) is the actual smoothed-source estimate. For the cone Moreau source take \(r=d_{\mathcal M}\). For the block-centroid source in (13), take \(r=(d_{\mathcal M}^2+9NL^2/4)^{1/2}\), which is also 1-Lipschitz. Hence arbitrary partition boundaries can be smoothed while retaining a squared \(L,\delta\) error budget.

## Mass scale and scope

The actual squared-distance estimate from [rank-truncated commuting source](rank-truncated-commuting-source.md#actual-gibbs-estimate), together with the kinetic and potential bounds used in [equivariant Majorana current](equivariant-majorana-current.md#full-inertia-coefficient-and-mass-scale), gives on a compact positive-temperature interval

\[
\mathfrak e_N
\le C_I s^{-1+2\epsilon}\ell(s)^{1-2\epsilon},
\qquad
t_N+v_N\le C_I s^{-1/2}\ell(s)^{1/2},
\qquad
\ell(s)=\log(e/s),
\qquad \epsilon=\frac1{17496}.
\tag{22}
\]

Equations (9), (13), and (21) give the complete-current replacement envelope

\[
\boxed{
\frac{|k_N(X)-k_N(B_\sigma)|}{s}
\le C_I\left[
s^{-1+2\epsilon}\ell(s)^{1-2\epsilon}
+L^2+\delta^2
+s^{-3/4+\epsilon}\ell(s)^{3/4-\epsilon}
+s^{-1/4}\ell(s)^{1/4}(L+\delta)
\right].
}
\tag{23}
\]

All terms are mass integrable when \(L=s^{-\gamma}\), \(\delta=s^{-\eta}\), and \(0\le\gamma,\eta<1/2\). The distance term improves the earlier radius-weighted exponent from \(-1+\epsilon\) to \(-1+2\epsilon\), while the extra kinetic–potential term has exponent \(-3/4+\epsilon\).

This theorem controls the replacement of the full source, including its boundary current. It does not show that the retained block-centroid or Moreau current is small. In particular, it supplies no estimate of a separately subtracted gauge component, no rank-linear boundary-current theorem, and no decay of the weak-inertia fraction. Those are separate requirements of a full current decomposition.
