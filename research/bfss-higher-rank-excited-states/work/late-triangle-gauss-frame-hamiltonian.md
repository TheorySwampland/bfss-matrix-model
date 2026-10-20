# Fixed-slice Gauss and frame Hamiltonian

This Batch 066 note derives the geometric Hamiltonian terms needed for the missing degree-five coefficient in the [four-column radiation calculation](binary-four-column-radiation.md). The starting point is the exact fixed-\(e\) slice Gauss identity in [the supplied fast-analysis source](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), equation `fast:gauge-momentum`. The calculation uses the same slice and oscillator normalization as [the pair-transfer note](equilateral-pair-transfer.md) and the [full-Cartan static engine](late-triangle-bright-column.py).

The statements below are exact at the displayed maximal normal degree in the fast variables. The full lower-degree Hamiltonian is not being computed here. Slow Weyl corrections must still be retained in the canonical transformation; they are handled in the [canonical geometry calculation](late-triangle-canonical-geometry.md).

## Slice convention

Write the diagonal center as \(c\), the transverse off-diagonal coordinate as \(t_r\), and impose \(t_e=0\). Put

\[
d_{ab}=c_{a,e}-c_{b,e},
\qquad
v_{ab,r}=c_{a,r}-c_{b,r},
\qquad r\perp e .
\tag{1}
\]

The source identity places every coordinate coefficient to the left of its derivative. Solving its off-diagonal color component gives

\[
\begin{aligned}
(p_0)_{ab}
   &=-\frac1{d_{ab}}\sum_r v_{ab,r}p_{ab,r},\\
(p_{\mathrm{orb}})_{ab}
   &=-\frac1{d_{ab}}\sum_r[t_r,p_r]_{ab},\\
(p_{\mathrm{spin}})_{ab}
   &=\frac{i}{d_{ab}}\sum_k\theta_{ak}^{\,T}\theta_{kb},\\
(T\xi)_{ab}
   &=\frac1{d_{ab}}\sum_r t_{ab,r}
      (\xi_{a,r}-\xi_{b,r}).
\end{aligned}
\tag{2}
\]

Here \(\xi=-ih\partial_c\) is the scaled slow momentum, and the last line is the coefficient-left meaning of \(-[t,\xi_{\mathrm{diag}}]/d\). Set \(P=p_{\mathrm{orb}}+p_{\mathrm{spin}}\). In the order parameter used for the cubic and quartic static Hamiltonian, the solved momentum is

\[
p_e=p_0+h(P+T\xi).
\tag{3}
\]

There is no expansion of the gauge denominator in fast coordinates: the fixed slice makes \(d_{ab}\) a function of \(c\) alone. The exact slice density \(j(c)=|\det\operatorname{ad}(c_e)|\) also contains no fast coordinate.

## Frame convention

Let \(U(c)\) map oscillator coefficients to the physical fast fiber. Define

\[
A_j=U^\dagger\partial_jU,\qquad
A_j^\dagger=-A_j,\qquad
\mathcal B_j=-iA_j.
\tag{4}
\]

Thus \(U^\dagger\xi_jU=\xi_j+h\mathcal B_j\). The quantities \(p_0,P,T\) below are their instantaneous-frame representations. Conjugating (3), without changing the coefficient-left order, gives

\[
p_e=p_0+h(P+T\xi)+h^2T\mathcal B.
\tag{5}
\]

The sign of the last term is therefore fixed:

\[
h^2T\mathcal B=-ih^2TA.
\tag{6}
\]

This term comes from the diagonal slow momentum inside the solved Gauss constraint. It is present even when the slow symbol is subsequently evaluated at \(\xi=0\).

The slow kinetic energy has the corresponding form

\[
\frac12\sum_j(\xi_j+h\mathcal B_j)^2.
\tag{7}
\]

The index \(j\) ranges over an orthonormal slow-coordinate system. Equivalently one may sum over the three center labels with the traceless constraint: all rootwise connections have vanishing sum over the center label. The map \(T_j\) vanishes for a derivative in the \(e\) direction, since \(t_e=0\).

## Hamiltonian expansion

For matrix-valued fast operators write

\[
\langle X,Y\rangle_{\mathrm{sym}}
  =\frac12\operatorname{Tr}(XY+YX).
\tag{8}
\]

Expanding \(\frac12\operatorname{Tr}p_e^2\) using (5), and adding (7), gives the following geometric terms. Products in (9) denote their maximal normal-degree symbols; an ordered expression is obtained by the anticommutators in (7) and (8):

\[
\begin{aligned}
H_{1,\mathrm{geom}}
  &=\sum_j\xi_j\mathcal B_j
    +\operatorname{Tr}p_0T\xi,\\
H_{2,\mathrm{geom}}
  &=\frac12\sum_j\mathcal B_j^2
    +\operatorname{Tr}p_0T\mathcal B
    +\operatorname{Tr}P\,T\xi
    +\frac12\operatorname{Tr}(T\xi)^2,\\
H_{3,\mathrm{geom}}
  &=\operatorname{Tr}(P+T\xi)T\mathcal B.
\end{aligned}
\tag{9}
\]

The static terms already included in the engine are

\[
H_{1,\mathrm{static}}
 =V_3+Y+\operatorname{Tr}p_0P,
\qquad
H_{2,\mathrm{static}}
 =V_4+\frac12\operatorname{Tr}P^2.
\tag{10}
\]

In particular, at zero slow momentum the missing quartic and direct quintic geometric symbols are

\[
\boxed{
G_4=-\frac12\sum_jA_j^2-i\operatorname{Tr}p_0TA,
\qquad
G_5=-i\operatorname{Tr}P\,TA .
}
\tag{11}
\]

The factor and sign in the second formula follow from the cross term between \(hP\) and \(-ih^2TA\) in \(\frac12\operatorname{Tr}p_e^2\). There is no additional factor \(1/2\) after the two cross terms are combined at maximal degree.

It is useful to introduce the purely bosonic quadratic symbol and the cubic symbol

\[
B_j=\operatorname{Tr}(p_0T_j),
\qquad
C_j=\operatorname{Tr}(p_{\mathrm{spin}}T_j).
\tag{12}
\]

The \(B_j\) here is the metric cross term; it is distinct from the Hermitian frame connection \(\mathcal B_j=-iA_j\). Equations (9) and (11) become

\[
H_{1,\mathrm{geom}}
 =\sum_j\xi_j(B_j-iA_j),
\qquad
G_4=-\frac12\sum_jA_j^2-i\sum_jB_jA_j,
\tag{13}
\]

with the last product symmetrized before taking its highest degree.

## Spin-frame extension

For one unordered root let \(d=c_{a,e}-c_{b,e}\), \(v=c_{a,\perp}-c_{b,\perp}\), \(\delta=|d|\), and \(r^2=d^2+|v|^2\). Let \(\Gamma=\gamma_e\). The radial spin lift

\[
R(d,v)=
\frac{(r+\delta)I+\operatorname{sgn}(d)\gamma(v)\Gamma}
     {\sqrt{2r(r+\delta)}}
\tag{14}
\]

satisfies

\[
R\Gamma R^T
 =\operatorname{sgn}(d)\frac{d\Gamma+\gamma(v)}r .
\tag{15}
\]

It exactly extends the rotations used by the static engine. At the late center \(c_1=-e/2,\ c_2=\sqrt2u,\ c_3=e/2\), the \(12\) and \(23\) rotations are respectively \(\sqrt{2/3}I+\gamma_u\Gamma/\sqrt3\) and \(\sqrt{2/3}I-\gamma_u\Gamma/\sqrt3\); the \(13\) rotation is the identity.

For \(v=v_u u\) and \(w\perp e,u\), differentiating (14) gives

\[
K_w:=R^T\partial_{v_w}R
 =\frac{\operatorname{sgn}(d)}{2r}\gamma_w\Gamma
  +\frac{v_u}{2r(r+\delta)}\gamma_u\gamma_w .
\tag{16}
\]

The first term changes the particle-hole splitting and produces pair creation and annihilation. The second term preserves that splitting and supplies the number terms. Both are required for the full canonical coefficient.

Let \(\Theta_{ab}\) denote the reference particle-hole spinor in the instantaneous frame. For \(a<b\), the complete Fock connection for the root is

\[
A^{\mathrm F}_{ab,w}
 =\Theta_{ba}^{\,T}K_w\Theta_{ab}.
\tag{17}
\]

Indeed \([\Theta_{ab},A^{\mathrm F}_{ab,w}]=K_w\Theta_{ab}\), which is the derivative convention fixed by (4). For a center derivative \(\partial_{c_{q,w}}\), multiply (16) by \(\delta_{qa}-\delta_{qb}\).

## Bosonic-frame extension

On the same root the exact quadratic bosonic symbol is

\[
\frac12p^T\left(I+\frac{vv^T}{d^2}\right)p
 +\frac12t^T(r^2I-vv^T)t.
\tag{18}
\]

The Gaussian matrix and a positive square-root coordinate frame are

\[
G=rI-\frac{vv^T}{r},
\qquad
D=G^{-1/2}
 =r^{-1/2}\left(I+\left(\frac r\delta-1\right)P_v\right).
\tag{19}
\]

Thus \(t=Dq\), \(p=D^{-T}p_q\). At \(v=v_u u\), \(D_u=\sqrt r/\delta\) and \(D_w=1/\sqrt r\), reproducing the static engine's in-plane factor \(\kappa=r/\delta\). If \(L=D^{-1}\partial D\), the real canonical generator is

\[
A^{\mathrm B}
 =-\frac i2\left(p_q^TLq+q^TL^Tp_q\right).
\tag{20}
\]

For an off-plane center derivative with incidence \(\Delta=\delta_{qa}-\delta_{qb}\), its complex-root pair and number coefficients can be expressed as

\[
M_{uw}=-\frac{\Delta v_u}{r\delta},
\qquad
N_{uw}=M_{uw}\frac{r-\delta}{2(r+\delta)}.
\tag{21}
\]

The pair generator has coefficient \(-M_{uw}/2\) on each of \(B^\dagger_{ab,u}B^\dagger_{ba,w}\) and \(B^\dagger_{ab,w}B^\dagger_{ba,u}\), with the opposite annihilation coefficients. The number generator has \(N_{uw}\) on \(B^\dagger_{\alpha,u}B_{\alpha,w}\) and \(-N_{uw}\) on the reversed polarization term, for either root orientation \(\alpha\). At the late center, the short-root number coefficient is \(M_{uw}/4\), while the long-root bosonic off-plane connection vanishes.

The [frame-connection API](late-triangle-frame-connection.py) implements (16), (17), and (21), retaining pair, number, and annihilator terms for every root. Its import does not rebuild a Hamiltonian.

## Degree inventory

Assign degree one to each fast bosonic or off-diagonal fermionic oscillator. The maximal degrees of \(p_0,P,T_j,A_j\) are respectively \(1,2,1,2\). The zero-\(\xi\) terms in (11) therefore have degrees four and five.

Reordering an even fast polynomial uses a bosonic CCR or a fermionic CAR contraction and removes at least two fast factors. Consequently, different self-adjoint orderings of the quartic and quintic products in (11) agree at their displayed maximal degree. The scalar density correction has degree zero. Differentiating a coefficient in the coefficient-left Gauss formula does not introduce a new fast factor; for example the slow Weyl correction to \(T\xi\) is linear in the fast variables. Such terms cannot supply a new degree-five contribution after a commutator with the cubic static generator.

This degree argument does **not** remove slow Weyl brackets between the displayed symbols. For operator-valued slow symbols, the first-order star commutator is

\[
[a,b]_\star
 =[a,b]
 +\frac{ih}{2}\sum_j
 \left(
   \{\partial_{c_j}a,\partial_{\xi_j}b\}
   -\{\partial_{\xi_j}a,\partial_{c_j}b\}
 \right)+O(h^2).
\tag{22}
\]

In particular, a slow derivative of a cubic symbol multiplied by \(\partial_\xi H_{1,\mathrm{geom}}=B-iA\) has degree five without a fast contraction. This is why the canonical geometry calculation must combine (11) with the slow Weyl and homological terms.

For the selected \(S_{RA}\)-to-\(t_{3A}\) row, the required new long-root fermion pair is the creation part of \(A_{13,j}\). In the direct quintic term, this pair is uncontracted and the remaining cubic term must remove the short-root fermion. The orbital Gauss term contains no fermion and cannot do that; hence the selected direct term reduces to

\[
G_{5,\mathrm{selected}}
 =-i\sum_j A^{\mathrm{pair}}_{13,j} C_j .
\tag{23}
\]

This restriction is specific to the selected row: \(p_{\mathrm{orb}}\) remains part of the full identity (11). Likewise, all rootwise pieces of \(A_j\) must be retained inside the commutators entering the canonical reduction. Restricting the interior connection to its long-root creation part would discard number and short-root contributions that can change the coefficient.

Equations (2), (5), (11), and (22) provide the required Hamiltonian and degree inventory. The numerical value of the canonical coefficient and its consequence for the four-column radiation map belong to the linked canonical geometry calculation.
