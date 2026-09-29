# Block normal geometry

Two local normal constructions handle a prescribed block decomposition. The block-scalar commuting stratum puts internal matrices in the normal fiber and retains their exact vertical kinetic coefficient. A larger, partially noncommuting reducible branch puts all internal matrices in the base and removes their amplitudes from the shape bound. Both constructions have a rank-uniform curvature cost controlled by an interblock gap. Neither construction alone proves a comparison with retained internal BFSS Hamiltonians.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [normal metric derivation](normal-tube-metric-review.md), and [frozen fiber theorem](normal-fiber-completion.md) were read. The block-scalar geometry and divergence calculation below were independently checked by a second agent. Both constructions subsequently passed the [complete independent review](block-normal-review.md). No global collision cover or injectivity statement is assumed from the local curvature bounds.

## Block-scalar stratum

Fix ranks \(n_1+\cdots+n_k=N\), with \(k\ge2\), and set

\[
q=N^2-\sum_p n_p^2,
\qquad d=N^2-1.
\]

At a labeled representative, let

\[
C_I=\bigoplus_{p=1}^k c_{p,I}1_{n_p},
\qquad \sum_p n_pc_p=0,
\qquad \rho=\min_{p<s}|c_p-c_s|>0.
\]

Center variations have dimension \(9(k-1)\), with metric \(\sum_p n_p|dc_p|^2\). Cross-block orbit variations \([K,C]\), with anti-Hermitian cross-block \(K\), have dimension \(q\). These tangent spaces are orthogonal. The normal space is the orthogonal sum

\[
Z=A+Y,
\qquad
A_I=\bigoplus_p A_I^p,
\quad \operatorname{Tr}A_I^p=0,
\qquad
\Delta_{ps}\cdot Y_{ps}=0,
\quad \Delta_{ps}=c_s-c_p.
\tag{1}
\]

The internal part has dimension \(9\sum_p(n_p^2-1)\), and the cross part has dimension \(8q\). In particular, internal block traces belong to the center tangent space rather than to \(A\).

Let \(H\) denote a center tangent and \(v_K=[K,C]\) an orbit tangent. Differentiating \(e^K(C+H)e^{-K}\) gives

\[
\mathrm{II}(H,H')=0,
\quad
\mathrm{II}(H,v_K)=P^\perp[K,H],
\quad
\mathrm{II}(v_K,v_L)=P^\perp[K,[L,C]].
\tag{2}
\]

The last expression is symmetric after normal projection because its antisymmetric part is \([[K,L],C]\), which is tangent. Since \(\|K\|\le\|v_K\|/\rho\), the same commutator estimate as in the regular stratum gives

\[
\|S_Z\|_{\rm op}
\le3(1+\sqrt5)\frac{\max_I\|Z_I\|_{\rm op}}\rho
\le10\frac{a_A+a_Y}\rho,
\qquad a_A=\max_I\|A_I\|_{\rm op},\quad a_Y=\max_I\|Y_I\|_{\rm op}.
\tag{3}
\]

The stratum is minimal. Individual root-orbit accelerations need not be tangent: their diagonal part can have nonzero block-traceless components. However, summing the two real normalized root directions over all color pairs joining blocks \(p,s\) gives the block-scalar tuple

\[
\frac{2\Delta_{ps}}{|\Delta_{ps}|^2}
\left(n_s1_{n_p}-n_p1_{n_s}\right),
\]

which is tangent. Center lines have zero acceleration, so the normal trace of \(\mathrm{II}\) vanishes.

The full Casimir identity \(\sum_t\|[t,W]\|^2=2N\|W\|^2\) bounds the ordered mixed contribution by \(36N(k-1)/\rho^2\) and the orbit-orbit contribution by \(2Nq/\rho^2\). Thus

\[
|\mathrm{II}|^2
\le\frac{36N(k-1)+2Nq}{\rho^2}
\le\frac{2N(N-1)(N+18)}{\rho^2}
\le\frac{40Nd}{3\rho^2}.
\tag{4}
\]

The mixed term can be sharpened to \(32\sum_{p<s}(n_p+n_s)/|\Delta_{ps}|^2\): weighted center evaluation has squared norm \(1/n_p+1/n_s\), normal projection retains eight of its nine spatial directions, and there are \(2n_pn_s\) real orbit directions and two orders. The weaker bound (4) suffices below.

## Exact metric consequence

On an injective normal patch, set \(R_Z=1-S_Z\), \(J=\det R_Z>0\), and \(\ell=\log J\). The normal connection is retained inside the horizontal derivative \(\mathcal H\). The exact metric and volume are

\[
ds^2=|R_Z\,dp|^2+|dz+\omega(dp)z|^2,
\qquad dX=J\,d\mathrm{vol}_M\,dz.
\]

After \(u=J^{1/2}\psi\), the exact kinetic form is

\[
\frac1{2N}\int\bigl(|\nabla_Au|^2+|\nabla_Yu|^2\bigr)
+\frac1{2N}\int
\left|R_Z^{-1}\left(\mathcal H u-\tfrac12\mathcal H\ell\,u\right)\right|^2
+\int V_J|u|^2,
\tag{5}
\]

\[
V_J=\frac{\Delta_{A,Y}\ell}{4N}
+\frac{|\nabla_{A,Y}\ell|^2}{8N}
\ge-\frac{|\mathrm{II}|^2}{4N(1-\kappa)^2},
\qquad \|S_Z\|\le\kappa<1.
\tag{6}
\]

Thus the internal kinetic term is exactly \(-\Delta_A/(2N)\). No internal oscillator or internal zero-point energy is introduced by the geometry. The horizontal Jacobian drift remains in the complete positive square. On \(a_A+a_Y\le\rho/32\), one may take \(\kappa=5/16\), and (4) gives

\[
V_J\ge-\frac{2560d}{363\rho^2}\ge-\frac{8d}{\rho^2}.
\tag{7}
\]

In particular, imposing \(a_A,a_Y\le\rho/64\) suffices. These statements hold on compact smooth cores and pass to Friedrichs closure on patches with a positive lower gap. The shape bound ensures local nonsingularity, not global injectivity.

## Block-scalar nonlinear divergence

At fixed \(C\), let \(L_CY\) and \(Q(Z)\) be the two-forms

\[
(L_CY)_{IJ}=[C_I,Y_J]-[C_J,Y_I],
\qquad Q(Z)_{IJ}=[Z_I,Z_J],
\quad I<J.
\]

On the cross normal space, \(L_C^*L_C=\Omega^2\), with frequency \(\omega_{ps}=|\Delta_{ps}|\) on each of the \(16n_pn_s\) real coordinates of a block pair. Set \(U=L_C\Omega^{-1}\), \(P=UU^*\), and

\[
b(A,Y)=U^*Q(A+Y).
\]

Then

\[
\operatorname{div}_Y b(A,Y)=0.
\tag{8}
\]

The internal term \(Q(A)\) is block diagonal and is killed by \(U^*\). The pure cross term \(Q(Y)_{ps}\) only uses intermediate blocks different from \(p,s\), so it contains none of its own output block-pair coordinates. For the mixed term, contraction with \(\Delta_{ps}/\omega_{ps}\) gives, up to the common orientation convention,

\[
Y_j\longmapsto A_n^pY_j-Y_jA_n^s
\]

on eight complex transverse spatial modes. Its real trace is

\[
16\left(n_s\operatorname{Tr}A_n^p-n_p\operatorname{Tr}A_n^s\right)=0.
\]

Consequently the full fixed normal-fiber bosonic operator has the exact identity

\[
\begin{aligned}
&-\frac{\Delta_A+\Delta_Y}{2N}
+\frac N2\|L_CY+Q(A+Y)\|^2-E_{\rm B}(C)\\
&\quad=-\frac{\Delta_A}{2N}
+\frac1{2N}\sum_j\mathcal A_j^*\mathcal A_j
+\frac N2\|(1-P)Q(A+Y)\|^2,
\end{aligned}
\tag{9}
\]

where

\[
\mathcal A_j=\partial_{Y_j}+N\bigl((\Omega Y)_j+b_j(A,Y)\bigr),
\qquad E_{\rm B}=8\sum_{p<s}n_pn_s\omega_{ps}.
\]

This is an exact compact-core identity and has only the cross zero-point subtraction. It does not separately retain the internal potential: the block-diagonal residual contains \([A,A]+[Y,Y]_{\rm block}\), whose squared norm cannot be split by discarding the mixed term. A comparison retaining the complete internal BFSS operator, including its fermions, needs another argument.

## Partially noncommuting branch

Now allow an arbitrary block-diagonal nine-tuple

\[
B_I=\bigoplus_p B_I^p,
\qquad \sum_p\operatorname{Tr}B_I^p=0,
\]

and let all block-diagonal variations be tangent. On a rectangular matrix joining blocks \(p,s\), assume the positive intertwiner operator satisfies

\[
\mathscr S_{ps}
=\sum_I\left(B_I^p\,\cdot-\,\cdot\,B_I^s\right)^2
\ge r^2,
\qquad r>0.
\tag{10}
\]

Equivalently, for \(L_BK=([K,B_I])_I\) on cross anti-Hermitian matrices, \(L_B^*L_B\ge r^2\). The derivative of

\[
(H,K)\longmapsto e^K(B+H)e^{-K}
\]

at zero is the orthogonal sum \(H+L_BK\), and is injective. The constant-rank theorem therefore gives an embedded local branch after restricting the parameter neighborhood. Its tangent and normal spaces are

\[
T_BM=\{\text{all block-diagonal traceless tuples}\}\oplus\operatorname{ran}L_B,
\qquad
N_BM=\{Y\text{ cross}:\sum_I[B_I,Y_I]=0\}.
\tag{11}
\]

Their dimensions are \(9(\sum_pn_p^2-1)+q\) and \(8q\). The three formulas (2) remain valid with \(C\) replaced by \(B\) and arbitrary block-diagonal \(H\). In particular,

\[
\|S_Y\|_{\rm op}\le10\frac{a_Y}{r}.
\tag{12}
\]

There is no internal amplitude in this bound. The branch is minimal: diagonalize \(L_B^*L_B\) separately in each block-pair subspace to choose an orthonormal orbit tangent basis. Each generating \(K\) is supported in one pair, so \([K,[K,B]]\) is block diagonal and tangent. Block-diagonal lines have zero acceleration. Thus every diagonal term of \(\mathrm{II}\) in this basis has zero normal projection.

For a cross generator \(K\) supported in the pair \(p,s\), a complete orthonormal block-diagonal tangent basis satisfies

\[
\sum_H\|[K,H]\|^2=9(n_p+n_s)\|K\|^2.
\tag{13}
\]

Indeed, each block Hermitian basis obeys \(\sum_t t^2=n_p1_{n_p}\); removing the global scalar direction changes no commutator. There are \(2n_pn_s\) real orbit directions for this pair, and their generators have squared norm at most \(r^{-2}\). Counting both mixed orders gives

\[
|\mathrm{II}|_{\rm mixed}^2
\le\frac{36}{r^2}\sum_{p<s}n_pn_s(n_p+n_s)
\le\frac{18Nq}{r^2}.
\]

For the orbit-orbit sum, the intertwiner inverse bound and the full Casimir give at most \(2N/r^2\) for each unit orbit tangent. Therefore

\[
\boxed{|\mathrm{II}(B)|^2\le\frac{20Nq}{r^2}.}
\tag{14}
\]

The normal metric formula (5) applies with only \(Y\) vertical and the enlarged branch as base. On \(a_Y\le r/32\), its vertical Jacobian potential satisfies

\[
\boxed{V_J\ge-\frac{1280q}{121r^2}\ge-\frac{11q}{r^2}.}
\tag{15}
\]

All internal matrices are now horizontal degrees of freedom. The exact positive horizontal square remains available, but replacing it by a smaller uniformly elliptic form generally reduces the coefficient of their kinetic energy. Thus (15) does not by itself retain internal BFSS supersymmetric cancellation.

## Branch qualification

The entire reducible locus for fixed block ranks need not be an embedded manifold. At a commuting tuple with simple joint spectrum, different groupings into ranks such as \((2,1)\) produce distinct branches with different tangent spaces at the same ambient point, even though each selected grouping has a positive cross intertwiner gap. Equations (10)–(15) concern a chosen decomposition branch and an injective normal patch over it. They do not replace a global branch selection, overlap estimate, collision cover, or physical singlet heat bound.
