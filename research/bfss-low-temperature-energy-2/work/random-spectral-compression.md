# Random spectral compression

There is no rank-independent upper comparison between the commutator energy of a nearest-point spectral block compression and that of the complete tuple. The spin family in [spin nearest linearization](spin-nearest-linearization.md) gives counterexamples even when the discarded buffer has rank \(q\asymp N/\log N\).

The mechanism is an exact fixed-size averaging identity. The linear commutator survives compression whenever its two endpoint colors survive, while a quadratic residual term requires an additional intermediate color. Thus a small random deletion weakens the cancellation between the linear and quadratic curvature.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This new deduction has not undergone independent review. It concerns joint-spectral projections of actual globally nearest commuting tuples, not arbitrary projections. Spatially separated or tightly concentrated protected cores are not asserted.

## Curvature decomposition

Let \(C\) be a globally nearest commuting tuple to a Hermitian tuple \(X=C+Y\), and choose a joint eigenbasis of \(C\). The diagonal first variation gives

\[
(Y_I)_{aa}=0.
\tag{1}
\]

For \(I<J\), write

\[
\begin{aligned}
\mathcal L_{IJ}
&=[C_I,Y_J]+[Y_I,C_J],\\
\mathcal Q_{IJ}
&=[Y_I,Y_J],\\
\mathcal F_{IJ}
&=[X_I,X_J]=\mathcal L_{IJ}+\mathcal Q_{IJ}.
\end{aligned}
\tag{2}
\]

Use the pair Hilbert–Schmidt norm
\(\|\mathcal A\|^2=\sum_{I<J}\|\mathcal A_{IJ}\|_{\rm HS}^2\).
The linear curvature has zero diagonal. Write \(\mathcal F_{\rm off}\) for the off-diagonal part of \(\mathcal F\) in the chosen basis.

For a color subset \(S\), let \(P_S\) be its diagonal projection, and let
\(\mathcal F^S_{IJ}=[P_SX_IP_S,P_SX_JP_S]\), viewed as an operator on \(\operatorname{ran}P_S\).

## Fixed-size identity

Choose \(S\) uniformly among subsets of size \(m=N-q\), where
\(N\ge3\) and \(2\le m\le N\). For distinct \(a,b\in S\),

\[
(\mathcal F^S_{IJ})_{ab}
=(\mathcal L_{IJ})_{ab}
+\sum_{c\in S}
\left[(Y_I)_{ac}(Y_J)_{cb}-(Y_J)_{ac}(Y_I)_{cb}\right].
\tag{3}
\]

The intermediate terms \(c=a,b\) vanish by (1). Conditional on \(a,b\in S\), every other color belongs to \(S\) with probability

\[
p=\frac{m-2}{N-2},
\qquad
\varepsilon=1-p=\frac q{N-2}.
\tag{4}
\]

Therefore the conditional mean is exactly

\[
\boxed{
\mathbb E\bigl[(\mathcal F^S_{IJ})_{ab}\mid a,b\in S\bigr]
=\varepsilon(\mathcal L_{IJ})_{ab}
+(1-\varepsilon)(\mathcal F_{IJ})_{ab}.
}
\tag{5}
\]

The probability that both endpoints belong to \(S\) is

\[
\alpha_{N,m}=\frac{m(m-1)}{N(N-1)}.
\tag{6}
\]

Apply Jensen to each complex matrix entry, sum over all ordered off-diagonal endpoints and spatial pairs, and omit the nonnegative diagonal contribution. This proves

\[
\boxed{
\mathbb E\|\mathcal F^S\|^2
\ge
\alpha_{N,m}
\|\varepsilon\mathcal L+(1-\varepsilon)\mathcal F_{\rm off}\|^2.
}
\tag{7}
\]

No independence among the remaining intermediate colors is needed: only their conditional inclusion probabilities enter the mean.

Since \(\|\mathcal F_{\rm off}\|\le\|\mathcal F\|\), some subset of exactly this size satisfies

\[
\boxed{
\|\mathcal F^S\|^2
\ge\alpha_{N,m}
\left(
\varepsilon\|\mathcal L\|
-(1-\varepsilon)\|\mathcal F\|
\right)_+^2.
}
\tag{8}
\]

The projection \(P_S\) commutes with every \(C_I\), including when joint eigenvalues are degenerate. The complementary compression contributes another nonnegative term, so the same lower bound holds for the full two-block pinching.

## Globally nearest spin family

Let \(J_1,J_2,J_3\) be the irreducible spin-\(j\) generators, \(N=2j+1\), and set the remaining six matrices to zero. They obey

\[
[J_i,J_j]=i\epsilon_{ijk}J_k,
\qquad
\sum_iJ_i^2=j(j+1)I,
\qquad
S_N:=\|\mathcal F\|^2=Nj(j+1).
\tag{9}
\]

For any globally nearest commuting tuple \(C\), let
\(E_N=|J-C|^2\) and \(A_N=|C|^2=S_N-E_N\).
The spin note proves, without identifying an optimal basis,

\[
E_N\le C N^{7/3},
\qquad
\boxed{\|\mathcal L\|^2\ge\frac{2A_N^2}{E_N}.}
\tag{10}
\]

The first estimate uses an explicit commuting approximation by scalar magnetic blocks and cyclic shifts. The second follows from the exact cyclic identity

\[
\operatorname{Tr}([J_k,C_i](J_j-C_j))
=\pm i\|C_i\|_{\rm HS}^2
\quad(i,j,k\text{ distinct}),
\tag{11}
\]

commutativity of the \(C_i\), and the nearest-point horizontal condition. As a result,

\[
\frac{\|\mathcal L\|}{\|\mathcal F\|}
\ge cN^{1/3}
\tag{12}
\]

for sufficiently large \(N\), for every globally nearest \(C\).

Combining (8) and (12), for every admissible \(q\) there is a joint-spectral rank-\((N-q)\) projection with

\[
\boxed{
\frac{\|\mathcal F^S\|^2}{\|\mathcal F\|^2}
\ge
\alpha_{N,N-q}
\left[
c\,\frac{qN^{1/3}}{N-2}
-\left(1-\frac q{N-2}\right)
\right]_+^2.
}
\tag{13}
\]

In particular, if \(q=o(N)\) but \(q/N^{2/3}\to\infty\), the right side diverges. Taking
\(q=\lceil N/\log N\rceil\) gives

\[
\boxed{
\frac{\|\mathcal F^S\|^2}{\|\mathcal F\|^2}
\ge c'\frac{N^{2/3}}{(\log N)^2}
\longrightarrow\infty.
}
\tag{14}
\]

Consequently no finite constant \(K\), independent of rank, can satisfy

\[
\sum_p\sum_{I<J}
\|[P_pX_IP_p,P_pX_JP_p]\|_{\rm HS}^2
\le K\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2
\tag{15}
\]

for all tuples with a globally nearest commuting approximation and all joint-spectral pinchings.

This also rules out a uniform comparison for a single retained core of codimension \(O(N/\log N)\). The same conclusion holds with the common BFSS factor \(N/2\) in both potentials. Changing the retained-core factor from \(N\) to \(N-q\) does not alter the divergence in (14), since \(q=o(N)\).

## Radius and classical energy

The obstruction is homogeneous. To give the tuple normalized radius exactly \(D\), use

\[
X_i=\frac{D}{\sqrt{j(j+1)}}J_i.
\tag{16}
\]

Scaling preserves nearestness, the selected spectral projection, and the ratio in (14). The exact commutator energy and original BFSS potential are

\[
\|\mathcal F(X)\|^2=\frac{ND^4}{j(j+1)},
\qquad
V_N(X)=\frac{N^2D^4}{2j(j+1)}.
\tag{17}
\]

Thus \(V_N(X)/N^2\to0\) when \(D=N^\zeta\) with \(0<\zeta<1/2\). The nearest residual bound becomes

\[
\frac{|Y|^2}{ND^2}=O(N^{-2/3}),
\qquad
\frac{|Y|}{\sqrt N D}=O(N^{-1/3}).
\tag{18}
\]

For this polynomial radius scale, the choice \(q\asymp N/\log N\) also satisfies
\(q\log(\mathrm e+D)=O(N)\).
The compression failure is therefore compatible with polynomial relative Hilbert–Schmidt thinness and a small-buffer dimension budget.

## Geometric limitation

The subset produced by (8) is spectral, but it is not shown to form a spatially concentrated cluster of joint centers. No gap between that subset and its complement is established, and no local-density or capped-logarithm profile of the actual nearest spin centers is asserted.

The result therefore does not contradict the separated protected-core geometry or the established dense and capped-logarithm local heat theorems. Nor is it a counterexample to a physical heat bound. It disproves the proposed general nearest-point potential comparison and identifies a real cancellation mechanism that survives global nearestness and a sublinear discarded rank.
