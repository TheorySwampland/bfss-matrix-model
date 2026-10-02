# Multiblock triangle audit

The degree \(-2\) interface coefficient cancels for arbitrary ordered collinear block centers in the distinguished-matrix spectral chart. In addition to the two-block terms, this cancellation requires a scalar orbital term quadratic in two different cross blocks and a fast-fast fermion term associated with each color triangle. The latter has the triangle perimeter as its excitation denominator. For collinear centers only its two shorter edges act on the sea.

This is an independent calculation of the coefficient. It does not prove a rank-uniform remainder, a many-block trial isometry, or an entropy estimate. The [entry](../ENTRY.md), [problem](../input/problem.md), [physical block dressing](physical-block-dressing.md), [spectral geometry](dilute-geometry-review.md), [first corrector](fast-first-correction.md), and [normal quartic contraction](normal-cloud-energy.md) supply the precise conventions. The finite color calculation is also checked by [an exact symbolic script](check-multiblock-triangle.py), executed using uv.

## Setting

Let \(q_1<\cdots<q_K\), let \(n_i\ge1\), and put \(N=\sum_i n_i\). Subtract the weighted mean from the \(q_i\). The distinguished matrix has the slice form

\[
D=\operatorname{diag}(q_i1_{n_i})+A_1,\qquad
X_I=A_I+Y_I,\quad 2\le I\le9,
\qquad r_{ij}=q_j-q_i\quad(i<j).
\tag{1}
\]

The \(A_I\) are full block-diagonal traceless Hermitian matrices, including relative centers. The \(Y_I\) have only off-block entries. Each real slow coordinate has Gaussian precision \(Nw\). At \(A_1=0\), each real \(ij\) cross coordinate has precision \(Nr_{ij}\), hence variance \(1/(2Nr_{ij})\). Away from this point one uses the conditional frequency \(r_{ij}+A_{1,j}^{\mathrm{right}}-A_{1,i}^{\mathrm{left}}\).

The fast sea fills the same eight \(\Gamma^1\) eigenspecies on every oriented \(i<j\) block. Retain every slow fermion label. The exact spectral geometry includes the inverse partial Vandermonde and the orbital form

\[
\frac1{2N}\sum_{t\in\mathfrak p}
\left\|r_t^{-1}(Q_t-\mathcal L_t)\Psi\right\|^2
\quad\text{at }A_1=0,\qquad
\mathcal L_t=-i\sum_{I=2}^9
C_t(A_I+Y_I)\cdot\nabla_{A_I,Y_I},
\quad C_tZ=i[t,Z].
\tag{2}
\]

The harmonic Vandermonde removes its scalar potential exactly. The coefficient calculated below is the term homogeneous of degree \(-2\) in the gaps after the transverse slow rotation cancels the degree \(-1\) term, and after the first fast corrector is included. The slow Gaussian must remain dynamical while differentiating (2).

## Pair contribution

For one block edge \(ij\), write

\[
h_{ij}=n_in_j,\qquad
p_{ij}=\frac{n_in_j(n_i+n_j)}N.
\tag{3}
\]

The two-block color contraction generalizes with \(N\) in the kinetic coefficient and \(n_i+n_j\) in the restricted color Casimir. In fact, if \(t\) is a normalized real or imaginary matrix unit crossing \(i,j\), and \(D_t=C_t|_{\mathfrak s}\) maps the complete slow color space into this cross block, then

\[
\operatorname{Tr}D_t^*D_t=n_i+n_j,\qquad
\sum_{e\in\mathfrak s}
\operatorname{Tr}_{\mathfrak p_{ij}}\Lambda(e)^2
=2n_in_j(n_i+n_j).
\tag{4}
\]

These follow by summing matrix units in the two endpoint blocks. The common scalar is removed from the entire \(N\)-dimensional color space, but it commutes with everything and hence does not change either contraction.

All contributions involving only these two endpoint blocks are therefore

\[
\boxed{
\frac{p_{ij}}{r_{ij}^2}
\left(
7_{\rm quartic}
+1_{\partial\phi}
+8_{\partial T}
-4_{\rm scalar\ orbit}
+4_{\rm fermion\ orbit}
-16_{\rm slow\text{-}fast\ Schur}
\right)=0.
}
\tag{5}
\]

Here the Schur term includes both the fast-fermion energy change and the flat kinetic cost of the first corrector. The coefficient \(8_{\partial T}\) comes from differentiating the transverse slow fermion rotation. The coefficient \(-4_{\rm scalar\ orbit}\) is the interference between \(A\cdot\partial_Y\) and \(Y\cdot\partial_A\), after averaging the actual slow Gaussian. It would be lost by freezing \(A_\perp\) before differentiating.

For completeness, the covariance identity that fixes that interference is

\[
\mathbb E\sum_{I=2}^9
C_{A_I}^*C_{A_I}\big|_{\mathfrak p_{ij}}
=\frac{4(n_i+n_j)}{Nw}1_{\mathfrak p_{ij}}.
\tag{6}
\]

The \(-2w\) term in the orbital square has coefficient \(-w/(2r_{ij}^2)\) times its real trace. Equation (6) gives exactly \(-4p_{ij}/r_{ij}^2\). The remaining positive leading orbital term and the mixed quartic cancel the negative transverse slow-fermion energy, as in the two-block calculation.

### Slow-label identity

Equation (5) is an operator identity on the complete slow fermion module. A maximally mixed slow state is unnecessary. For each edge, the non-scalar term in the fast contraction is a slow quadratic Clifford operator whose color coefficient is proportional to

\[
\sum_{t\in\mathfrak p_{ij}}D_t^*J_{ij}D_t=0,
\tag{7}
\]

where \(J_{ij}\) is the oriented complex structure on the real cross space. To verify (7), use the double commutator with the block-scalar center \(q\): \(\sum_{t\in\mathfrak p_{ij}}[t,[q,t]]\) is a scalar on block \(i\), a scalar on block \(j\), and zero on other blocks. Its commutator with every block-diagonal matrix is zero. Since \(C_q=r_{ij}J_{ij}\) on this edge, the same double-commutator reduction as in the first-corrector calculation proves (7).

For the orbital Casimir, the non-scalar covariance again has precisely this color coefficient, with a different spin factor. The scalar slow-fast contributions, summed over the two real directions of every complex entry and over all color entries on the edge, are

\[
P_F\sum_{t\in\mathfrak p_{ij}}
B_{t,I}^{\rm sf\,2}P_F
=8n_in_j(n_i+n_j)P_F,\qquad
P_F\sum_{t\in\mathfrak p_{ij}}
Q_t^{\rm sf\,2}P_F
=8n_in_j(n_i+n_j)P_F.
\tag{8}
\]

The first identity is for one transverse spatial direction. Its one-boson, one-fast-fermion excitation energy is \(2r_{ij}\). Multiplication by the boson variance and summation over eight transverse directions gives \(16p_{ij}/r_{ij}^2\). The second identity, multiplied by \(1/(2Nr_{ij}^2)\), gives \(4p_{ij}/r_{ij}^2\).

## Three-color fermion contraction

It remains to consider three different endpoint blocks. Fix one color in each of three ordered blocks and rename them \(1,2,3\). Write

\[
a=q_2-q_1,\qquad b=q_3-q_2,\qquad c=q_3-q_1=a+b.
\tag{9}
\]

Use normalized root generators

\[
S_{uv}=\frac{E_{uv}+E_{vu}}{\sqrt2},\qquad
A_{uv}=\frac{i(E_{uv}-E_{vu})}{\sqrt2}.
\tag{10}
\]

On the complexification of the real Hermitian color space, use the orthonormal root vectors \(E_{uv}\), \(u\ne v\). The one-particle center operator is \(h_0=-\Gamma^1\operatorname{ad}_q\), up to simultaneous reversal of the sea convention. The Yukawa coefficient for a transverse direction is \(h_{t,I}=-\Gamma^I\operatorname{ad}_t\). The orbital coefficient is \(h_t^Q=-1_{16}\otimes\operatorname{ad}_t\).

Let \(P_+\) and \(P_-\) denote the positive and negative spectral projectors of \(h_0\) on fast color. The variance of a centered pure-fast quadratic Majorana operator is

\[
\langle B^2\rangle
=\frac12\operatorname{Tr}(P_+h_BP_-h_B).
\tag{11}
\]

The factor \(1/2\) accounts for the doubled Majorana one-particle space. The spin trace is sixteen. For example \([S_{12},E_{23}]=E_{13}/\sqrt2\) and \([S_{12},E_{31}]=-E_{32}/\sqrt2\); the other nonzero entries follow by transposition. Inserting these matrix entries in (11), and summing \(S_{uv},A_{uv}\), gives the following exact table for one transverse direction:

| External edge | \(\sum_t\|B_{t,I}^{\rm ff}\Omega_F\|^2\) | Fermion excitation energy | \(\sum_t\|Q_t^{\rm ff}\Omega_F\|^2\) |
|---|---:|---:|---:|
| \(12\) | \(16\) | \(b+c\) | \(0\) |
| \(23\) | \(16\) | \(a+c\) | \(0\) |
| \(13\) | \(0\) | — | \(16\) |

The selection rule follows directly from the spin factor. A transverse \(\Gamma^I\) reverses the \(\Gamma^1\) sign; an occupied-to-unoccupied transition consequently requires the two signed color roots to have the same orientation. The short-edge color generators connect such roots. The orbital generator preserves the \(\Gamma^1\) sign, so its surviving transition is instead on the long edge.

Including the one boson, both nonzero Yukawa transitions have excitation energy

\[
a+(b+c)=b+(a+c)=a+b+c=2c.
\tag{12}
\]

Thus the fast-fast triangle Schur contribution is

\[
\boxed{
-E_{\triangle,\mathrm{Schur}}
=-\frac8{2N}
\left(\frac{16}{a(2c)}+\frac{16}{b(2c)}\right)
=-\frac{32}{Nab}.
}
\tag{13}
\]

Here \(E_{\triangle,\mathrm{Schur}}\) denotes the positive resolvent quadratic form, so the left side carries its energy-lowering sign. The formula uses both real color directions, eight transverse spatial directions, and variance \(1/(2Nr)\).

The fast-fast orbital term from the same triangle is, by the last table column,

\[
\boxed{
E_{\triangle,\mathrm{fermion\ orbit}}
=\frac{16}{2Nc^2}=\frac8{Nc^2}.
}
\tag{14}
\]

It is a scalar on the slow module. Cross products with a slow-fast coefficient have zero fast-sea compression because they contain an odd number of fast Majoranas.

## Scalar orbital triangle

The multi-block orbital derivative has a term absent in a two-block symmetric-pair decomposition. Let \(\Omega\) act on each real cross root plane by its positive gap. At \(A=0\), its action on the scalar Gaussian includes

\[
\mathcal L_t\phi
=iN\sum_{I=2}^9
\langle\Omega Y_I,C_tY_I\rangle\,\phi.
\tag{15}
\]

The sign depends on the generator convention and drops out of its square. For an external edge with gap \(r\), the two other root planes have gaps \(u,v\). On these four real coordinates, \(C_t\) is antisymmetric, has squared Hilbert–Schmidt norm \(2\), and exchanges the two planes. Set

\[
M_t=\frac12(\Omega C_t-C_t\Omega),\qquad
\Sigma=\frac1{2N}\operatorname{diag}(u^{-1}1_2,v^{-1}1_2).
\tag{16}
\]

The quadratic form in (15) is \(Y^{\mathsf T}M_tY\). Its mean vanishes and its variance is \(2\operatorname{Tr}(M_t\Sigma M_t\Sigma)\). For one normalized \(t\) this is \((u-v)^2/(4N^2uv)\). Sum both real root generators and eight independent spatial directions, then multiply by the orbital coefficient \(N/(2r^2)\). The result for the external edge is \(2(u-v)^2/(Nr^2uv)\).

Summing the three edges gives

\[
\begin{aligned}
E_{\triangle,\mathrm{scalar\ orbit}}
&=\frac2N\left[
\frac{(c-b)^2}{a^2bc}
+\frac{(c-a)^2}{b^2ac}
+\frac{(a-b)^2}{c^2ab}\right]\\
&=\boxed{\frac4{Nab}-\frac8{Nc^2}}.
\end{aligned}
\tag{17}
\]

The expression is nonnegative, since \(c=a+b\) implies \(c^2\ge4ab\). Its cross term with the slow-fast scalar orbital derivative vanishes by Gaussian parity. The scalar orbital derivative is imaginary, whereas the expectation of a Hermitian fermion orbital generator is real. Their real kinetic cross term therefore vanishes as well. This last statement continues to hold for a real scalar amplitude multiplied by a pointwise fermion unitary; controlling the changes of the operator square after that unitary is a separate remainder problem.

## Quartic contraction and cancellation

All collinear cross spatial projectors equal the rank-eight transverse projector. The normal quartic Wick contraction simplifies exactly to

\[
\mathbb EV_Y=\frac7N\sum_{\alpha=1}^N
\left(\sum_{\beta=1}^N\varrho_{\alpha\beta}\right)^2,
\qquad
\varrho_{\alpha\beta}=
\begin{cases}
r_{ij}^{-1},&\alpha\in i,\ \beta\in j,\ i\ne j,\\
0,&i=j.
\end{cases}
\tag{18}
\]

The terms whose endpoints lie in two blocks give \(7p_{ij}/r_{ij}^2\), already included in (5). One color triangle contributes

\[
\boxed{
E_{\triangle,\mathrm{quartic}}
=\frac{14}N\left(\frac1{ab}+\frac1{ac}+\frac1{bc}\right)
=\frac{28}{Nab}.
}
\tag{19}
\]

Combining (13), (14), (17), and (19) proves

\[
\boxed{
E_\triangle^{(-2)}
=\frac{28}{Nab}
-\frac{32}{Nab}
+\left(\frac4{Nab}-\frac8{Nc^2}\right)
+\frac8{Nc^2}
=0.
}
\tag{20}
\]

For blocks of ranks \(n_i,n_j,n_k\), each expression in (13), (14), (17), and (19) is multiplied by \(n_in_jn_k\). There are exactly that many choices of the three endpoint colors. Distinct choices have zero cross contraction: in the bosonic calculation their Gaussian matrix entries do not match; in the fast-fermion calculation their excited root modes do not match. The color commutator changes at most one endpoint, so no four-block term occurs in these degree \(-2\) contractions.

Equations (5) and (20) therefore cancel the complete coefficient for every ordered collinear partition. There is no non-scalar slow-label residue: the only terms involving slow fermions are the edge contractions covered by (7)–(8), while each triangle acts wholly inside the fast sea.

## Scope of the audit

The fast resolvent acting on the triangle term has denominator \(2r_{ik}\) for \(i<j<k\), rather than a common pair gap. A pointwise unitary corrector can reproduce this first-order vacuum action by keeping the vacuum-changing quadratic fermion part on each boson edge and dividing its creation part by its boson-plus-fermion excitation energy, with the adjoint annihilation part assigned the opposite sign. This describes the required first-order action; it does not estimate the resulting generator or its derivatives uniformly in rank and block count.

In particular, the present cancellation cannot replace estimates of the conditional frequency perturbation, the full dressed orbital generator, overlap between first-order rotations, spectral cutoffs, or entropy preservation. Its concrete use is to identify the complete coefficient which such a physical many-block construction must reproduce. Retaining only pairwise terms would omit both (13) and (17), and retaining the triangle Yukawa correction alone would leave a spurious negative physical coefficient.
