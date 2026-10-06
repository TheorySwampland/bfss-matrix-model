# Graph leakage shift bound

This note gives the quantitative shift estimates requested in the [graph leakage shift task](live-graph-shift-task18.md). The complete entry and problem were read. The fixed graph canonical pair is a dependency and is not re-audited. The argument below keeps every spatial direction, uses the physical real Hilbert–Schmidt metric, and treats the graph projection as fixed. The actual diagonal coordinates vary subject to a stated lower fast-gap bound.

The shift has a rank-independent matrix Gram bound and a derivative controlled by common slow neighbors. Its frequency-weighted derivative trace can be estimated directly, without multiplying an operator norm by the full slow coordinate dimension. The [independent shift check](live-graph-shift-bound-check18.md) and [diagonal derivative calculation](live-graph-shift-diagonal18.md) check the new estimates.

## Convention

Let \(G\) be a fixed simple graph, with maximum degree \(\Delta\), slow projection \(P_{\rm s}\) onto its root planes and the full traceless diagonal space, and fast projection \(P_{\rm f}=1-P_{\rm s}\). Set

\[
B_I=D_I+A_I,\qquad D_I=\operatorname{diag}(d_{1,I},\ldots,d_{N,I}),
\qquad d_i\in\mathbb R^9,\qquad \sum_i d_i=0,
\]
\[
A_I^*=A_I,\qquad (A_I)_{ii}=0,\qquad P_{\rm s}A_I=A_I,
\qquad
\omega_{ij}=|d_i-d_j|\ge r>0\quad\text{on fast pairs}.
\tag{1}
\]

The real input Hilbert space is the orthogonal sum of all slow off-diagonal and traceless diagonal coordinates. The output is the full fast root space, with all nine spatial components. For Hermitian tuples and two-form arrays use

\[
\|H\|_{\rm phys}^2=\sum_I\operatorname{Tr}H_I^2
=\sum_{i,j,I}|(H_I)_{ij}|^2,\qquad
\|L\|_\wedge^2=\sum_{i,j}\sum_{I<J}|(L_{IJ})_{ij}|^2.
\tag{2}
\]

Thus spatial two-forms use unordered \(I<J\), while color entries use ordered \(ij\). A normalized real root basis has \((H_I)_{ij}=(h^R_{I,ij}-ih^I_{I,ij})/\sqrt2\) for \(i<j\); its two real coordinate squares are exactly the sum of the two oriented entry squares. No further factor of two is inserted into (2).

Write

\[
a_{ij}=((A_I)_{ij})_{I=1}^9,\quad b_{ij}=|a_{ij}|,\quad
s_i=\sum_jb_{ij}^2\le\sigma^2,\quad
\mathcal C_{ij}=N_G(i)\cap N_G(j),\quad
\mu=\max_{ij\ {\rm fast}}|\mathcal C_{ij}|.
\tag{3}
\]

An empty maximum is zero. The Hermitian leakage is

\[
L_{IJ}=P_{\rm f}(-i[B_I,B_J])=P_{\rm f}(-i[A_I,A_J]),
\qquad
L_{ij}=-i\sum_{k\in\mathcal C_{ij}}a_{ik}\wedge a_{kj}.
\tag{4}
\]

For \(u,v\in\mathbb C^9\), the wedge is complex bilinear and satisfies
\(|u\wedge v|^2=|u|^2|v|^2-|\langle u,v\rangle|^2\).
For real \(d\), contraction is \((\iota_d L)_J=\sum_I d_I L_{IJ}\), with operator norm \(|d|\).

## Shift and square

For each fast root define

\[
(Y_0)_{ij}=i\,\frac{\iota_{d_{ij}}L_{ij}}{\omega_{ij}^2},
\qquad d_{ij}=d_i-d_j,
\tag{5}
\]

and give \(Y_0\) zero diagonal and slow entries. Since \(d_{ji}=-d_{ij}\) and \(L_{ji}=\overline{L_{ij}}\), equation (5) gives
\((Y_0)_{ji}=\overline{(Y_0)_{ij}}\). Thus \(Y_0\) is a Hermitian traceless tuple. Its fast entries are transverse: \(d_{ij}\cdot(Y_0)_{ij}=0\).

Let

\[
\mathcal C_d y=-i\,d\wedge y,\qquad
\Pi_d L=\frac{d\wedge\iota_dL}{|d|^2}.
\]

The operator \(\Pi_d\) is the orthogonal projection onto the range of \(\mathcal C_d\). The signs and square completion are

\[
\boxed{
\mathcal C_{d_{ij}}(Y_0)_{ij}=\Pi_{d_{ij}}L_{ij},\qquad
|\mathcal C_{d_{ij}}y_{ij}+L_{ij}|^2
=|\mathcal C_{d_{ij}}(y_{ij}+(Y_0)_{ij})|^2
+|(1-\Pi_{d_{ij}})L_{ij}|^2.
}
\tag{6}
\]

This holds for all nine components of \(y_{ij}\), including its longitudinal component. The translated coordinate is \(z=y+Y_0\), so substitution into the original operator uses \(y=z-Y_0\). The orthogonal leakage in (6) is nonnegative and is retained.

## Row and Gram bound

Set \(\ell_{ij}=|L_{ij}|\) on fast pairs, zero elsewhere, and let \(W=(b_{ij})\). These scalar matrices are real, symmetric, and nonnegative. The path formula gives

\[
\ell_{ij}\le(W^2)_{ij},\qquad
\sum_j\ell_{ij}\le\Delta\sigma^2,\qquad
\sum_j\ell_{ij}^2
\le\mu\sum_k b_{ik}^2s_k
\le\mu\sigma^2s_i
\le\mu\sigma^4.
\tag{7}
\]

For the first row sum, use
\(\sum_j b_{kj}\le\sqrt{\Delta s_k}\le\sqrt\Delta\,\sigma\)
twice. For the squared row sum, Cauchy–Schwarz over \(\mathcal C_{ij}\) and the wedge estimate give
\(\ell_{ij}^2\le\mu\sum_{k\in\mathcal C_{ij}}b_{ik}^2b_{kj}^2\);
enlarging the endpoint sum proves (7). The same estimates hold for columns. The total refinement is
\(\|L\|_\wedge^2\le\mu\sum_i s_i^2\).

For a Hermitian tuple define its row/column norm

\[
\rho(Z)=\left\|\sum_I Z_I^2\right\|_{\rm op}^{1/2}.
\]

If \(q_{ij}=|(Y_0)_{ij}|\), the column operator \(v\mapsto((Y_0)_Iv)_I\) is dominated by the scalar matrix \((q_{ij})\) acting on \((|v_j|)_j\). Its row norm is the same because every component is Hermitian. Hence

\[
\boxed{
\rho(Y_0)\le\frac{\|W\|_{\rm op}^2}{r}
\le\frac{\Delta\sigma^2}{r},\qquad
\sum_I(Y_0)_I^2\le\frac{\Delta^2\sigma^4}{r^2}I.
}
\tag{8}
\]

The first inequality follows from \(q_{ij}\le\ell_{ij}/r\le(W^2)_{ij}/r\) and monotonicity of the norm for nonnegative scalar matrices; it uses no Schur-multiplier estimate for a general operator matrix. The rowwise and total physical bounds are

\[
\sum_j|(Y_0)_{ij}|^2\le\frac{\mu\sigma^2s_i}{r^2},\qquad
\|Y_0\|_{\rm phys}^2
\le\frac{\mu}{r^2}\sum_i s_i^2
\le\frac{N\mu\sigma^4}{r^2}.
\tag{9}
\]

If \(\mu=0\), the shift is identically zero, even though the coarse right side of (8) need not be zero.

## Off-diagonal differential

Let \(H_A\) be a Hermitian slow off-diagonal variation, let \(h_{ij}=((H_{A,I})_{ij})_I\), and put \(s_i^H=\sum_j|h_{ij}|^2\). The differential of the leakage is

\[
(\dot L_A)_{ij}
=-i\sum_{k\in\mathcal C_{ij}}
\left(h_{ik}\wedge a_{kj}+a_{ik}\wedge h_{kj}\right).
\tag{10}
\]

Cauchy–Schwarz over common neighbors, followed by
\(|u+v|^2\le2(|u|^2+|v|^2)\), gives

\[
\|\dot L_A\|_\wedge^2
\le4\mu\sum_i s_i s_i^H
\le4\mu\sigma^2\|H_A\|_{\rm phys}^2.
\]

At fixed diagonal, contraction in (5) has norm \(1/\omega_{ij}\). Therefore

\[
\boxed{
\|d_A Y_0[H_A]\|_{\rm phys}
\le\frac{2\sqrt\mu\,\sigma}{r}\|H_A\|_{\rm phys}.
}
\tag{11}
\]

The weaker \(\sqrt\Delta\) estimate follows from \(\mu\le\Delta\). The common-neighbor version vanishes precisely when the leakage map is identically zero. A diagonal slow variation does not enter (10); it is treated separately below.

## Diagonal differential

For fixed \(L\), differentiation of \(d/|d|^2\) is a scaled reflection:

\[
D_h\!\left(\frac d{|d|^2}\right)
=\frac{R_dh}{|d|^2},\qquad
R_d=I-2\frac{dd^T}{|d|^2},\qquad R_d^TR_d=I.
\]

Thus for a diagonal variation \(H_{D,I}=\operatorname{diag}(h_{1,I},\ldots,h_{N,I})\),

\[
\boxed{
(d_DY_0[H_D])_{ij}
=\frac i{\omega_{ij}^2}
\iota_{R_{d_{ij}}(h_i-h_j)}L_{ij},\qquad
|(d_DY_0[H_D])_{ij}|
\le\frac{\ell_{ij}|h_i-h_j|}{\omega_{ij}^2}.
}
\tag{12}
\]

The local constant one is exact; estimating the numerator and denominator derivatives separately would lose it. Symmetry and (7) give

\[
\boxed{
\|d_DY_0[H_D]\|_{\rm phys}^2
\le\frac4{r^4}\sum_i|h_i|^2\sum_j\ell_{ij}^2
\le\frac{4\mu\sigma^4}{r^4}\|H_D\|_{\rm phys}^2.
}
\tag{13}
\]

The diagonal traceless metric is \(\|H_D\|_{\rm phys}^2=\sum_i|h_i|^2\), so (13) has no additional root-normalization factor. The derivative itself need not remain transverse:

\[
d_{ij}\cdot(d_DY_0[H_D])_{ij}
=-(h_i-h_j)\cdot(Y_0)_{ij}.
\tag{14}
\]

All components in (14) remain in our output norm. Projecting to a moving transverse frame would require its connection and is not part of this estimate.

For \(T=d_{(A,D)}Y_0\), the input blocks are orthogonal. Equations (11) and (13), followed by two-variable Cauchy–Schwarz, yield

\[
\boxed{
\|T\|_{{\rm phys}\to{\rm phys}}
=\|T^*\|_{{\rm phys}\to{\rm phys}}
\le d_*:=
\frac{2\sqrt\mu\,\sigma}{r}
\sqrt{1+\frac{\sigma^2}{r^2}}.
}
\tag{15}
\]

The same bound controls the adjoint mixed derivative entering the triangular-coordinate kinetic connection. The [diagonal note](live-graph-shift-diagonal18.md#adjoint-structure) identifies \(T_D^*T_D\) exactly as a matrix-weighted graph Laplacian and gives a separate rank-independent row/column bound for its whole derivative family.

## Frequency-weighted differential

Let \(\Omega\) multiply every one of the nine complex spatial components of fast root \(ij\) by \(\omega_{ij}\), on the real Hermitian output space. This is an auxiliary scalar root-frequency weight; it is not the Hessian on longitudinal directions. The same rootwise estimates give

\[
\boxed{
\|\Omega^{1/2}T_AH_A\|_{\rm phys}
\le\frac{2\sqrt\mu\,\sigma}{\sqrt r}\|H_A\|_{\rm phys},\qquad
\|\Omega^{1/2}T_DH_D\|_{\rm phys}
\le\frac{2\sqrt\mu\,\sigma^2}{r^{3/2}}\|H_D\|_{\rm phys}.
}
\tag{16}
\]

In particular, no upper-gap hypothesis is needed. Multiplying these operator bounds by the two input dimensions \(18|E(G)|\) and \(9(N-1)\) gives a valid trace bound, but the following direct calculation is sharper.

For a unit real vector \(u\) and \(a\in\mathbb C^9\), define the complex-linear map

\[
\mathcal M_{u,a}h=\iota_u(h\wedge a)
=(u\cdot h)a-(u\cdot a)h.
\]

Its complex Hilbert–Schmidt square is

\[
\|\mathcal M_{u,a}\|_{\rm HS,\mathbb C}^2
=|a|^2+7|u\cdot a|^2.
\tag{17}
\]

For one fast output pair \(ij\), the input edges \(ik,kj\), with \(k\in\mathcal C_{ij}\), are all distinct as unordered slow edges. Therefore no cross terms survive the trace over an orthonormal physical slow-root input basis. Realification contributes \(1/\sqrt2\) in each of the real and imaginary input directions, whose squared contributions add to the complex trace in (17). The physical output is then the sum over ordered fast pairs. With \(u_{ij}=d_{ij}/\omega_{ij}\), the exact trace is

\[
\boxed{
\operatorname{Tr}_{\mathbb R}(\Omega T_AT_A^*)
=\sum_{ij\ {\rm fast,\ ordered}}\frac1{\omega_{ij}}
\sum_{k\in\mathcal C_{ij}}
\left[
b_{ik}^2+7|u_{ij}\cdot a_{ik}|^2
+b_{kj}^2+7|u_{ij}\cdot a_{kj}|^2
\right].
}
\tag{18}
\]

For a slow edge \(e=ik\), put

\[
m_e=\deg_G(i)+\deg_G(k)-2-2|N_G(i)\cap N_G(k)|.
\]

It counts third vertices whose two connecting edges to \(i,k\) have exactly one slow edge. Each summand in (17) is at most \(8|a|^2\). Reindexing the length-two paths in (18) consequently gives, for \(\Delta\ge1\),

\[
\boxed{
\operatorname{Tr}_{\mathbb R}(\Omega T_AT_A^*)
\le\frac{16}{r}\sum_{e\ {\rm slow,\ unordered}}m_e b_e^2
\le\frac{16(\Delta-1)}r\|A\|_{\rm phys}^2
\le\frac{16N(\Delta-1)\sigma^2}{r}.
}
\tag{19}
\]

For an edgeless graph the trace is zero. The first bound in (19), rather than its last simplification, also vanishes for a graph that is a disjoint union of cliques.

For diagonal input, an orthonormal traceless Cartan basis satisfies
\(\sum_a(h_i^a-h_j^a)^2=2\) for \(i\ne j\). Orthogonality of \(R_d\) and the two-form contraction identity give
\(\sum_{K=1}^9|\iota_{R_de_K}L|^2=2|L|^2\).
Their two factors of two yield the exact physical trace

\[
\boxed{
\operatorname{Tr}_{\mathbb R}(\Omega T_DT_D^*)
=4\sum_{ij\ {\rm fast,\ ordered}}\frac{\ell_{ij}^2}{\omega_{ij}^3}
\le\frac{4\mu}{r^3}\sum_i s_i^2
\le\frac{4N\mu\sigma^4}{r^3}.
}
\tag{20}
\]

Since the slow input is the orthogonal sum of its root and diagonal parts, the full trace is the sum of (18) and (20). In particular,

\[
\boxed{
\operatorname{Tr}_{\mathbb R}(\Omega TT^*)
\le \frac{16N(\Delta-1)_+\sigma^2}{r}
+\frac{4N\mu\sigma^4}{r^3}.
}
\tag{21}
\]

These are traces of real finite-dimensional derivative maps. Equation (21) is not itself an oscillator heat bound or a physical eight-direction trace.

## Coordinate transport

Let \(\mathcal U\) be any fixed open slow-coordinate region on which the graph is fixed and every fast \(\omega_{ij}\) is nonzero. The shift is smooth on \(\mathcal U\). On the full fast Cartesian space the triangular map and its pullback are

\[
\Phi(B,Y)=(B,Z=Y+Y_0(B)),\qquad
(U\Psi)(B,Z)=\Psi(B,Z-Y_0(B)).
\tag{22}
\]

Its real Jacobian determinant is one. Therefore \(U\) is unitary between the corresponding flat-coordinate \(L^2\) spaces, also after tensoring the complete fermion space. It maps compact smooth cores in an open domain to those in the image domain. The exact momentum transport is

\[
Up_YU^{-1}=p_Z,\qquad
Up_{B_\nu}U^{-1}
=p_{B_\nu}+\sum_\eta
(\partial_{B_\nu}Y_{0,\eta})p_{Z_\eta}.
\tag{23}
\]

Here \(\nu,\eta\) are orthonormal physical real-coordinate indices, and the full derivative in (15), including its longitudinal output, occurs. The coefficient is independent of \(Z\), so the displayed mixed momentum term has no additional divergence in \(Z\). Its dependence on \(B\) must be retained when taking the complete square. No derivative connection is discarded.

The fast Gram cap transports exactly to
\(\rho(Z-Y_0(B))<\tau\). The triangle inequality and (8), with \(\kappa=\Delta\sigma^2/r\), give

\[
\{\rho(Z)<(\tau-\kappa)_+\}
\subseteq
\{\rho(Z-Y_0(B))<\tau\}
\subseteq
\{\rho(Z)<\tau+\kappa\}.
\tag{24}
\]

The first set is empty when \(\tau\le\kappa\). Thus the shift gives a precise moving fiber cap, together with elementary containing and contained caps. It does not change the number of fast coordinates.

## Scope

Equations (5)–(21) are estimates on the actual fixed-graph matrix coefficients with the stated actual-gap and vertex-cap hypotheses. Equation (23) is their Cartesian coordinate transport, with the complete derivative connection. The original full Gauss generators must be conjugated by the same \(U\); they are not replaced by a graph Lie algebra. Since the graph splitting is fixed in a chosen color frame, these statements do not construct an invariant physical slice or its kinetic metric.

Applying (6) to the diagonal curl leaves the \(A\)-dependent fast curl, the slow-output \(Y^2\) term, the perpendicular leakage, and the paired half-Yukawa interaction present after \(Y=Z-Y_0(B)\). None has been bounded away here. The full shifted reference, its Gauss-compatible realization, and a heat comparison require separate work. The weighted derivative trace is available for that accounting, but does not establish it.
