# Low rank buffer Yukawa

Removing the span of the buffer columns from a protected core eliminates every buffer Yukawa coupling to the remaining intrinsic core fermions. The newly external Clifford space has \(O(n_0q)\) Majoranas. The new core-to-removed-core matrix entries cost at most \(144N\ell R\) in the full Yukawa norm, where \(\ell\le9q\) is the removed core rank and \(R\) bounds its original internal operator width.

This is an exact algebraic statement for a fixed defining-space projection. The dimension of the external fermion space does not itself bound its heat trace: a diagonal rank-\(q\) buffer already produces a negative cross-core vacuum energy of size \(8mq\,t\). Those fermions must retain an appropriate differential or bosonic comparison.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The inputs are [protected core curvature obstruction](protected-core-curvature-obstruction.md) and the full Yukawa trace-norm estimate in [cold separated block heat](cold-separated-block-heat.md). These deductions have not undergone independent review.

## Protected projection

Use the decomposition \(P_0+P_h+Q=1\) from the protected-core note, with \(n_0=\operatorname{rank}P_0\) and \(q=\operatorname{rank}Q\). For the retained buffer field \(\beta\), put

\[
L=\operatorname{span}_{1\le I\le9}\operatorname{ran}(P_0\beta_IQ),
\qquad
\ell=\dim L\le9q,
\qquad
P_1=P_0-P_L,
\qquad
m=n_0-\ell.
\tag{1}
\]

Assume \(m\ge2\); the fermionic statements with a trivial core have the evident interpretation. By construction and Hermiticity,

\[
P_1\beta_I=\beta_IP_1=0,
\qquad
[\beta_I,T]=0
\quad\text{for every }T\in\mathfrak k:=\mathfrak{su}(P_1\mathbb C^N).
\tag{2}
\]

A common scalar trace correction has no effect on the commutator statement. The projection \(P_L\) lies inside the original protected block, so it commutes with that block's scalar center. No global projection mixing distinct halo centers is used.

Write the orthogonal real color split

\[
\mathfrak{su}(N)=\mathfrak k\oplus\mathfrak e.
\tag{3}
\]

The adjoint action of \(\beta_I\) annihilates \(\mathfrak k\). Its adjointness then makes the two mixed matrix blocks zero. Consequently its one-particle Yukawa coefficient \(\sum_I\Gamma^I\otimes\operatorname{ad}\beta_I\) has both endpoints in \(\mathfrak e\).

## Clifford factor

The full Majorana space is \(\mathbb R^{16}\otimes\mathfrak{su}(N)\). Its fixed orthogonal split gives a graded Clifford factorization

\[
\mathscr F_N\simeq
\mathscr F_m\widehat\otimes\mathscr F_{\mathfrak e},
\qquad
\dim\mathscr F_{\mathfrak e}
=2^{8(N^2-m^2)}.
\tag{4}
\]

Even quadratic operators in the two Clifford factors commute. In particular,

\[
\boxed{F_N(\beta)=I_{\mathscr F_m}\otimes F_{\mathfrak e}(\beta).}
\tag{5}
\]

Compared with the original intrinsic core of rank \(n_0\), the newly external color and Majorana dimensions are exactly

\[
d_{\rm new}=n_0^2-m^2=2n_0\ell-\ell^2,
\qquad
d_{\rm Majorana,new}=16d_{\rm new},
\tag{6}
\]

and the associated finite-dimensional Clifford multiplicity is \(2^{8d_{\rm new}}\). These formulas count only the newly sacrificed core modes; the external factor in (4) already includes the halo and the original buffer modes.

## Bounded new incidence

At selected fluctuation \(Y=0\), the retained background has no protected-core-to-halo near field. After splitting off \(L\), the only newly incident matrix field is

\[
W_I=P_1B_IP_L+P_LB_IP_1,
\qquad
\max_I\|B_I\|_{\rm op}\le R.
\tag{7}
\]

The scalar part of \(B_I\) contributes nothing. The offdiagonal \(2\times2\) block form gives

\[
\|W_I\|_{\rm op}\le R,
\qquad
\operatorname{rank}W_I\le2\ell,
\qquad
\operatorname{Tr}|W_I|\le2\ell R.
\tag{8}
\]

The full-module Yukawa estimate is

\[
\|F_N(Z)\|
\le8N\sum_{I=1}^9\operatorname{Tr}|Z_I|.
\tag{9}
\]

Thus the new incidence has the explicit norm bound

\[
\boxed{\|F_N(W)\|\le144N\ell R.}
\tag{10}
\]

Put \(A_{\rm diag}=P_1AP_1+(1-P_1)A(1-P_1)\), so \(A=A_{\rm diag}+W\) in this retained-background setting, and let \(B_1=P_1AP_1\). The block-diagonal adjoint action preserves both color spaces in (3), and its restriction to \(\mathfrak k\) is the intrinsic adjoint action of \(B_1\). Therefore

\[
\boxed{
F_N(A)
=F_m(B_1)\otimes I
+I\otimes F_{\mathfrak e}(A_{\rm diag})
+F_N(W).
}
\tag{11}
\]

In particular, replacing the last term by \(-144N\ell R\) is a valid full-module operator lower bound. The external coefficient in (11) can depend on \(B_1\) through cross-core fermions; it is not asserted to be a function only of the external bosonic coordinates.

For a nonzero selected field \(Y\), its protected-core-to-halo entries add to the incidence. The bound (10) concerns only the new bounded field (7). It does not silently include or discard the existing selected fast interaction.

## External vacuum obstruction

Consider a separate two-block example with ranks \(m\) and \(q\), \(N=m+q\). Let

\[
X_1=t\left(Q-\frac qN I_N\right),
\qquad
X_I=0\quad(I\ge2),
\qquad t>0.
\tag{12}
\]

The tuple is traceless and commuting. Its intrinsic rank-\(m\) core commutator and full scalar quartic potential both vanish pointwise. The cross-core/buffer gap is exactly \(t\), and its original Yukawa ground energy is

\[
\boxed{E_{\rm F,cross}=-8mq\,t.}
\tag{13}
\]

There are \(16mq\) complex cross-fermion occupation modes of excitation frequency \(t\). Their exact heat factor is

\[
\boxed{
Z_{\rm F,cross}(\beta;t)
=e^{8\beta mq t}(1+e^{-\beta t})^{16mq}.
}
\tag{14}
\]

It therefore cannot be bounded by a Clifford multiplicity times \(\exp(CNq\log(\mathrm e+t))\), uniformly as \(t\to\infty\). The number of affected fermions is small, but their negative vacuum energy grows linearly with the buffer amplitude.

In the full differential Hamiltonian the corresponding normal bosonic oscillators can cancel this vacuum energy. Equation (14) is only an obstruction to replacing the external dynamics by finite-dimensional entropy or by a scalar potential deletion. It is not an obstruction to a physical heat theorem that retains those oscillators or another justified positive external operator.

Finally, the projection in (1) depends on the original buffer field. Equations (2)–(11) are pointwise and exact after freezing that projection. Using them in a differential rank-reduction chart additionally requires control of the change of projection and its localization or connection cost. No such differential step is asserted here.
