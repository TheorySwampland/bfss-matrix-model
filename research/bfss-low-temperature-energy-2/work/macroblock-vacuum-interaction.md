# Macroscopic block vacuum interaction

The full-vector fast vacuum compression extends to a fixed number of macroscopic blocks. Internal matrices remain in the slow Hamiltonian exactly. Block tracelessness cancels the mixed center/internal quadratic term and the internal-background fast Yukawa expectation. The remaining algebraic vacuum cost is bounded by
\[
36\,\frac{N^2A^2}{R}+\frac{227}{32}\frac{N^2}{R^2}.
\]
The positive fast zero-point energy is retained.

This is a frozen center-normal fiber statement. It requires separation of block centers, not separation of all eigenvalues within the blocks. It does not establish the measure or Gibbs probability of such a region, moving-slice kinetic control, or a reset of an arbitrarily charged slow marginal. The [singleton calculation](full-vector-vacuum-interaction.md) supplies the Gaussian quartic identity used below.

## Block reference

Partition the colors into \(k\) blocks of ranks \(n_p\), with \(\sum_pn_p=N\). Set
\[
C_i=\bigoplus_{p=1}^k c_p^i1_{n_p},\qquad
A_i=\bigoplus_{p=1}^k A_{p,i},\qquad
\operatorname{Tr}A_{p,i}=0,\qquad
\sum_pn_pc_p=0.
\tag{1}
\]
The internal matrices are Hermitian; they need not commute. Assume
\[
r_{pq}=|c_p-c_q|\ge R>0,\qquad
n_{pq}=\frac{c_p-c_q}{r_{pq}},\qquad
P_{pq}=1_9-n_{pq}n_{pq}^{\mathsf T},\qquad
\Omega_{pq}=\sqrt{r_{pq}^2+s}.
\tag{2}
\]

Let \(Y_i\) have only cross-block entries, with
\[
Y_i^{qp}=(Y_i^{pq})^\dagger,\qquad
\sum_i n_{pq}^iY_i^{pq}=0.
\]
The reference is the true normal fiber at the block-scalar center configuration \(C\). No assertion is made that this linear fiber is an exact gauge slice for the full noncommuting \(C+A+Y\).

For \(p<q\), the Gaussian covariance on the rectangular space
\(E_{pq}=\operatorname{Hom}(\mathbb C^{n_q},\mathbb C^{n_p})\)
is the identity in color:
\[
\mathbb E\,
(Y_i^{pq})_{ab}\overline{(Y_j^{pq})_{a'b'}}
=\frac{(P_{pq})_{ij}}{2N\Omega_{pq}}
\,\delta_{aa'}\delta_{bb'},\qquad
\mathbb E\,(Y_i^{pq})_{ab}(Y_j^{pq})_{a'b'}=0.
\tag{3}
\]
All unordered cross-color roots are independent. In particular, the fast reference is uniform within each rectangle.

## Complete bosonic expansion

Write
\[
B_{ij}=[A_i,A_j],\quad
L^C_{ij}=[C_i,Y_j]+[Y_i,C_j],\quad
L^A_{ij}=[A_i,Y_j]+[Y_i,A_j],\quad
D_{ij}=[Y_i,Y_j].
\]
Since \(C_i\) is block scalar, it commutes with every \(A_j\), and
\[
[X_i,X_j]=B_{ij}+L^C_{ij}+L^A_{ij}+D_{ij}.
\]
The matrix \(B_{ij}\) is block diagonal, while \(L^C_{ij},L^A_{ij}\) are cross-block. Their Hilbert–Schmidt pairing vanishes identically. Hence the potential
\(V(X)=\frac N2\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2\)
decomposes exactly as
\[
\begin{aligned}
V(C+A+Y)={}&V(A)+V_2(C;Y)+V_2(A;Y)+V_4(Y)\\
&+N\sum_{i<j}\operatorname{Re}
 \langle L^C_{ij},L^A_{ij}\rangle_{\rm HS}\\
&+N\sum_{i<j}\operatorname{Re}
 \langle B_{ij},D_{ij}\rangle_{\rm HS}
+V_3(C,A;Y),
\end{aligned}
\tag{4}
\]
where
\[
V_2(A;Y)=\frac N2\sum_{i<j}\|L^A_{ij}\|_{\rm HS}^2,\qquad
V_4(Y)=\frac N2\sum_{i<j}\|D_{ij}\|_{\rm HS}^2,
\]
and
\[
V_3(C,A;Y)
=N\sum_{i<j}\operatorname{Re}
\langle L^C_{ij}+L^A_{ij},D_{ij}\rangle_{\rm HS}.
\]
The term \(V(A)\) remains the original internal commutator potential.

The scalar regulator has no mixed term:
\[
\frac{sN}{2}\sum_i\operatorname{Tr}(C_i+A_i+Y_i)^2
=\frac{sN}{2}\sum_i
\bigl[\operatorname{Tr}C_i^2+\operatorname{Tr}A_i^2+
\operatorname{Tr}Y_i^2\bigr].
\tag{5}
\]

## Vanishing quadratic cross term

On \(E_{pq}\), define the Hermitian color superoperators
\[
\mathsf D_i^{pq}=L_{A_{p,i}}-R_{A_{q,i}},\qquad
\mathsf D_i Z=A_{p,i}Z-ZA_{q,i}.
\tag{6}
\]
Their traces are
\[
\operatorname{Tr}_{E_{pq}}\mathsf D_i
=n_q\operatorname{Tr}A_{p,i}-n_p\operatorname{Tr}A_{q,i}=0.
\tag{7}
\]
Inside the rectangle,
\[
(L^C_{ij})^{pq}=r_{pq}^iY_j^{pq}-r_{pq}^jY_i^{pq},
\qquad
(L^A_{ij})^{pq}=\mathsf D_iY_j^{pq}-\mathsf D_jY_i^{pq}.
\]
Every Gaussian contraction of their inner product is a scalar spatial covariance times \(\operatorname{Tr}_{E_{pq}}\mathsf D_i\) or \(\operatorname{Tr}_{E_{pq}}\mathsf D_j\). Equation (7) therefore proves
\[
\boxed{\mathbb E\langle L^C_{ij},L^A_{ij}\rangle_{\rm HS}=0.}
\tag{8}
\]
This cancellation uses the rectangular color identity in (3), not a common spatial direction or commutativity of the internal matrices.

For the other quadratic cross term,
\[
\mathbb E(Y_iY_j)^{pp}
=\left[\sum_{q\ne p}\frac{n_q(P_{pq})_{ij}}{2N\Omega_{pq}}\right]1_{n_p},
\qquad
\mathbb E(Y_iY_j)^{pq}=0\quad(p\ne q).
\]
The spatial covariance is symmetric in \(i,j\), so
\[
\boxed{\mathbb E[Y_i,Y_j]=0,\qquad
\mathbb E\langle[A_i,A_j],[Y_i,Y_j]\rangle_{\rm HS}=0.}
\tag{9}
\]

## Exact internal quadratic cost

Using (3), summation over spatial indices gives the exact rectangle contribution
\[
\begin{aligned}
v_{2,A}^{pq}
&:=N\sum_{i<j}\mathbb E
 \|\mathsf D_iY_j^{pq}-\mathsf D_jY_i^{pq}\|_{\rm HS}^2\\
&=\frac1{2\Omega_{pq}}
\left[
7\sum_i\operatorname{Tr}_{E_{pq}}\mathsf D_i^2
+\operatorname{Tr}_{E_{pq}}
 \left(\sum_i n_{pq}^i\mathsf D_i\right)^2
\right].
\end{aligned}
\tag{10}
\]
The factor \(N\) includes the two conjugate rectangles in the full matrix norm. To obtain the last line, use
\(\operatorname{Tr}P_{pq}=8\) and
\(P_{pq}=1-n_{pq}n_{pq}^{\mathsf T}\).

Block tracelessness also yields
\[
\operatorname{Tr}_{E_{pq}}\mathsf D_i^2
=n_q\operatorname{Tr}A_{p,i}^2+
 n_p\operatorname{Tr}A_{q,i}^2.
\tag{11}
\]
The same identity applies to the linear combination \(\sum_i n_{pq}^iA_{p,i}\). Thus (10) may be expressed entirely in internal Hilbert–Schmidt radii. Hilbert-space Cauchy–Schwarz gives
\[
\operatorname{Tr}_{E_{pq}}\left(\sum_i n_{pq}^i\mathsf D_i\right)^2
\le\sum_i\operatorname{Tr}_{E_{pq}}\mathsf D_i^2.
\]
Summing over \(p<q\) proves
\[
\boxed{
0\le v_{2,A}:=\mathbb E V_2(A;Y)
\le\frac4R\sum_p(N-n_p)\sum_i\operatorname{Tr}A_{p,i}^2.}
\tag{12}
\]

In particular, if \(\|A_{p,i}\|_{\rm op}\le A\) for all nine directions and every block, then
\[
\boxed{
v_{2,A}\le
36\,\frac{A^2}{R}\left(N^2-\sum_pn_p^2\right)
\le36\,\frac{N^2A^2}{R}.}
\tag{13}
\]
No smallness assumption on \(A/R\) is needed for the exact compression or this upper bound.

## Cross-block quartic cost

Set
\[
\mathcal A_p=\sum_{q\ne p}\frac{n_qP_{pq}}{\Omega_{pq}}.
\]
The Wick calculation from the singleton note still applies when within-block root covariances are zero. It gives
\[
\boxed{
v_4^{\rm block}
=\mathbb E V_4(Y)
=\frac1{8N}\sum_pn_p
\left[(\operatorname{Tr}\mathcal A_p)^2-
\operatorname{Tr}(\mathcal A_p^2)\right].}
\tag{14}
\]
In particular, commutator entries generated *within* a block are retained in this expression; they are not discarded with the missing within-block fast coordinates.

The corresponding exact pair-and-triangle formula is
\[
\begin{aligned}
v_4^{\rm block}
={}&\frac7N\sum_{p<q}
\frac{n_pn_q(n_p+n_q)}{\Omega_{pq}^2}\\
&+\frac1{4N}\sum_{p<q<t}n_pn_qn_t
\left[
\frac{57-\cos^2\theta_p}{\Omega_{pq}\Omega_{pt}}
+\frac{57-\cos^2\theta_q}{\Omega_{pq}\Omega_{qt}}
+\frac{57-\cos^2\theta_t}{\Omega_{pt}\Omega_{qt}}
\right],
\end{aligned}
\tag{15}
\]
where the angles belong to the triangle of block centers. The first line includes both identical roots and distinct roots sharing the same other block.

Using \(\sum_{\triangle}\cos^2\theta\ge3/4\), write
\(Q_2=\sum_pn_p^2\), \(Q_3=\sum_pn_p^3\). Then
\[
\boxed{
0\le v_4^{\rm block}
\le\frac{227N^3-457NQ_2+230Q_3}{32NR^2}
\le\frac{227}{32}\frac{N^2}{R^2}.}
\tag{16}
\]
The first inequality follows by counting weighted pairs and triples in (15). The second uses \(Q_3\le NQ_2\). For two blocks this specializes to
\(v_4^{\rm block}=7n_1n_2/\Omega_{12}^2\),
including macroscopic ranks.

## Fermion and odd-term compression

On a rectangle, let
\[
h_{A,pq}=\sum_i\Gamma_i\otimes\mathsf D_i,\qquad
\Pi_-(n)=\frac{1-\Gamma\cdot n}{2}.
\]
The fast center vacuum fills the negative spin band, so its one-particle covariance is
\(\Pi_-(n_{pq})\otimes1_{E_{pq}}\).
For the symmetrically normal-ordered internal-background Yukawa term,
\[
\begin{aligned}
\langle F_{A,pq}\rangle
&=\operatorname{Tr}\bigl[
(\Pi_-\otimes1)h_{A,pq}\bigr]
-\frac12\operatorname{Tr}h_{A,pq}\\
&=-8\sum_i n_{pq}^i
\left(n_q\operatorname{Tr}A_{p,i}
-n_p\operatorname{Tr}A_{q,i}\right)=0.
\end{aligned}
\tag{17}
\]
The normal-order scalar vanishes separately because
\(\operatorname{tr}_{16}\Gamma_i=0\).
Thus the cancellation is an operator statement on the internal slow variables, not an average over an assumed internal Gibbs state:
\[
\boxed{\mathcal P_0F_{A,\rm cross}\mathcal P_0=0.}
\tag{18}
\]

All cubic terms in (4) are odd under \(Y\mapsto-Y\), and the remaining Yukawa term \(F_Y\) is linear in \(Y\). Therefore
\[
\boxed{\mathcal P_0V_3\mathcal P_0=0,\qquad
\mathcal P_0F_Y\mathcal P_0=0.}
\tag{19}
\]
These statements hold for arbitrary slow internal fermions. The internal Yukawa Hamiltonian \(F_{A,\rm slow}\) remains untouched.

## Frozen compression and physical scope

Keep the original internal Hamiltonian \(H_{\rm slow}\), including its original kinetic normalization, commutator potential, internal Yukawa term, and regulator. Include the center regulator energy as an unchanged slow multiplication term. The center fast reference has
\[
E_0(c,s)=8\sum_{p<q}n_pn_q(\Omega_{pq}-r_{pq})\ge0.
\tag{20}
\]
For the flat frozen-fiber Hamiltonian assembled above, equations (8)–(19) give
\[
\boxed{
\mathcal P_0 H_{\rm frozen}\mathcal P_0
=
\left[H_{\rm slow}+E_0(c,s)+v_{2,A}+v_4^{\rm block}\right]\mathcal P_0.}
\tag{21}
\]
Derivatives of the center-dependent vacuum are not included in \(H_{\rm frozen}\). Equation (21) retains \(E_0\), and the only new algebraic compression cost is the nonnegative quantity bounded by (13) and (16).

For fixed block number \(k\) and \(n_p/N\to\alpha_p>0\), both bounds have a finite limit after division by \(N^2\). Only the block centers must separate. There is no requirement that every constituent eigenvalue have a nearest-neighbor gap \(R\).

The vacuum is invariant under the residual block group
\(H=S(\prod_pU(n_p))\).
Indeed, the bosonic covariance is a color identity. On a rectangle let
\(R_{pq}=U_p\otimes\overline U_q\).
The physical fermion action is
\[
\det_{E_{pq}}(R_{pq})^{-8}
\Lambda^\bullet(1_{16}\otimes R_{pq}).
\]
Filling all eight negative-band spin modes contributes
\(\det_{E_{pq}}(R_{pq})^8\), cancelling that normal-order character. Thus the combined fast vacuum carries the trivial representation of \(H\).

The projector \(\mathcal P_0\) consequently preserves total singlets. Replacing the fast state by this neutral vacuum while retaining the slow marginal is a physical reset only when the retained slow marginal is supported in its own \(H\)-singlet sector. A slow representation compensated by a charged fast state cannot be retained after this replacement. The [charge-preserving reset theorem](charge-preserving-gibbs-reset.md) and [charged Gibbs obstruction](charged-gibbs-resonance.md) describe this separate issue.

The result supplies the exact macroblock interaction compression. A full regulator-removal argument still needs the lower comparison, moving-fiber kinetic and orbit control, physical charge handling, and a statement that the relevant macroblock regions cover the required actual Gibbs contribution.
