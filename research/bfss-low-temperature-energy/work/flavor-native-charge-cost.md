# Flavor native charge cost

A coordinate-frame example retains a large native-cutoff kinetic cost after averaging over the complete \(U(8q)\) flavor group and after normalizing the averaged Gram matrix. For unrestricted labels it shows that an arbitrary Hilbert–Schmidt frame cannot retain the reference \(C_\lambda/n\) charge scale. Its lower bound has the size \(C_\lambda/q\), so it does not disprove the weaker estimate currently sought for the averaged construction.

The complete [entry](../ENTRY.md) was read. Use the actual clipped carrier and fermion convention of [Adaptive partial screen](radial-screen-control.md). The polynomial, determinant weight, Sobolev argument, and physical cross kinetic coefficient agree with [Native normal frame obstruction](native-normal-frame-obstruction.md). The new feature is to pack complete color-row spaces, including every flavor, into physical columns.

Equations (1)–(13), the common averaged Gram normalization, and the distinction between unrestricted and clipped labels passed the [independent review](flavor-native-charge-cost-review.md).

## Column frame

Put \(r=8q\), \(s=9q\), \(M=n+q\). Choose integers satisfying

\[
9q\le n,\qquad
1\le d\le4q,\qquad
2d\le n,\qquad
dr\le n.
\tag{1}
\]

As before split \(Y=[Y_+,Y_-]\in M_{n,r}\), with each half having \(4q\) columns, and let

\[
P_k(Y)=
\det(Y_+[1\!:\!d,1\!:\!d])^k\,
\overline{\det(Y_-[n-d+1\!:\!n,1\!:\!d])^k}.
\tag{2}
\]

Choose a complex Hilbert–Schmidt coordinate isometry \(V:M_{n,r}\to M_{n,s}\) which maps all \(dr\) input coordinates in the first \(d\) color rows into distinct entries of output column one. Map all \(dr\) coordinates in the last \(d\) rows into distinct entries of output column two. The capacity condition is exactly \(dr\le n\). Extend these assignments to an injection of the entire input coordinate basis into the output coordinate basis.

The image is a coordinate subspace invariant under independent output column phases. On that subspace, these two phases induce common phases on the respective first and last \(d\) input color rows, together with possible phases on inactive coordinates. The polynomial does not depend on any inactive coordinate.

Let

\[
\Omega_V=\{Y:\|VY\|_{\rm op}<a\},
\qquad
w(Y)=\det(I_n-(VY)(VY)^*/a^2)^{p/2}
\mathbf1_{\Omega_V}(Y),
\tag{3}
\]

with \(a>0\) and even integer \(p\ge2\). The weight and domain are invariant under the two output column phases. Its polynomial multiples have zero extensions in \(H_0^1(\Omega_V)\).

## Complete flavor average

For every \(g\in U(r)\), right multiplication \(Y\mapsto Yg\) preserves the first and last \(d\) input color-row spaces. Consequently \(P_k(Yg)\) remains holomorphic of degree \(dk\) in the first block and antiholomorphic of degree \(dk\) in the second block. This fact uses the complete flavor group, including rotations mixing the original positive and negative column sets.

Let \(\mathscr L_i\) generate the phase of physical output column \(i\). For every \(g\),

\[
\mathscr L_1\bigl(w(Y)P_k(Yg)\bigr)
=idk\,w(Y)P_k(Yg),
\qquad
\mathscr L_2\bigl(w(Y)P_k(Yg)\bigr)
=-idk\,w(Y)P_k(Yg).
\tag{4}
\]

Every output column has Euclidean norm at most \(a\). Its coordinate phase field therefore has length at most \(a\), and the first two column-coordinate groups are orthogonal. Pointwise Cauchy–Schwarz, integrated with the physical coefficient \(1/(4M)\), gives

\[
\frac1{4M}\int
\left|\nabla\bigl(w(Y)P_k(Yg)\bigr)\right|^2\,dY
\ge
\frac{d^2k^2}{2Ma^2}
\int|w(Y)P_k(Yg)|^2\,dY.
\tag{5}
\]

The same estimate holds with the unchanged matching fermion extremal vector tensored in. It does not require the coordinate column phases to be physical color generators.

Let \(E\) be the complete finite-dimensional carrier factor, and define \(A_g:E\to L^2(\Omega_V)\otimes\mathcal F\) by multiplication by \(w\) after its right coordinate rotation. Denote the averaged norm and kinetic matrices by

\[
\overline G=\int A_g^*A_g\,dg>0,
\qquad
\langle v,\overline Kv\rangle
=\frac1{4M}\int_{U(r)}\int
|\nabla(A_gv)|^2\,dY\,dg.
\tag{6}
\]

For the input coefficient vector \(v_k\) of the displayed extremal polynomial and matching fermion, equation (5) holds for every \(g\), hence

\[
\frac{\langle v_k,\overline Kv_k\rangle}
{\langle v_k,\overline Gv_k\rangle}
\ge\frac{d^2k^2}{2Ma^2}.
\tag{7}
\]

The normalized channel has Kraus maps \(A_g\overline G^{-1/2}\) and kinetic compression \(\overline G^{-1/2}\overline K\overline G^{-1/2}\). Testing it on \(\overline G^{1/2}v_k/\sqrt{\langle v_k,\overline Gv_k\rangle}\) gives exactly the quotient in (7). Thus neither averaging nor the averaged Gram normalization removes this lower bound.

## Unrestricted charge scale

Use the actual clipped fermionic width \(8q\). Write

\[
L=k+8q,\qquad
\lambda=(L^d,0,\ldots,0,-L^d),
\qquad
C_\lambda=2dL(L+n-d).
\tag{8}
\]

Its bosonic clipped weight is \((k^d,0,-k^d)\), and its fermionic clipped weight is \(((8q)^d,0,-(8q)^d)\). Choose matching extremal vectors in the common creation-coordinate convention, or matching lowest vectors under geometric pullback. Fundamental and antifundamental degrees balance in both factors.

At fixed \(n,q,d\), letting \(k\to\infty\) gives

\[
\frac{d^2k^2/(2M)}
{nq+C_\lambda/n}
\longrightarrow\frac{nd}{4M},
\qquad
\frac{d^2k^2/(2M)}
{C_\lambda/q}
\longrightarrow\frac{qd}{4M}.
\tag{9}
\]

For \(d\) comparable to \(n/(8q)\), the first ratio grows as \(n/q\), while the second stays bounded above and below by positive constants. Thus the \(n/q\) loss on the charge term is necessary for a uniform statement over unrestricted carrier labels and arbitrary frames. These unrestricted large-\(k\) examples need not obey the prescribed charge cutoff. Equation (9) is not a counterexample to the weaker target \(a^{-2}(nq+C_\lambda/q)\).

## Admissible clipped sequence

There is also an explicit sequence within the actual cutoff. For integer \(u\ge8\), set

\[
q=u^4,\qquad n=8u^5,\qquad
d=u,\qquad k=u^6,\qquad L=k+8q.
\tag{10}
\]

Then \(dr=n\), so the first and last \(d\) input row spaces fill the two selected output columns exactly. All conditions (1) hold, and \(q/n=1/(8u)\to0\). Since \(L\le2k\) and \(L+n-d\le3k\),

\[
C_\lambda
\le12dk^2
=12u^{13}
<32nq^2=256u^{13}.
\tag{11}
\]

The label is therefore permitted by the exact choice \(R=32nq^2\). All fermion fillings are the existing physical ones described after (8); no extra flavors are introduced.

Using \(M=8u^5+u^4\le9u^5\), the normalized averaged channel has a normalized input vector whose output kinetic expectation is at least

\[
T_{\rm native}
\ge\frac{u^9}{18a^2}
\ge\frac{C_\lambda}{216q a^2},
\qquad
nq=8u^9.
\tag{12}
\]

Thus a charge cost of order \(C_\lambda/q\) can survive complete flavor averaging inside the cutoff. The displayed lower bound is also of the same scale as the vacuum term \(nq/a^2\); no upper bound for the actual output energy is proved here.

This distinction is essential. Under \(C_\lambda\le32nq^2\), the complete candidate upper bounds obey

\[
nq
\le nq+\frac{C_\lambda}{n}
\le nq+\frac{C_\lambda}{q}
\le33nq.
\tag{13}
\]

They are equivalent up to a uniform numerical factor on the clipped label set. Therefore the admissible sequence does not establish necessity of an \(n/q\) loss in the complete additive upper bound. The unrestricted necessity statement in (9) and the admissible surviving charge cost in (12) are different conclusions.

## Scope

The construction retains the full Haar average \(U(8q)\) and the averaged Gram normalization. It improves on a fixed unrotated example only in this specific respect. It provides neither an upper bound nor a counterexample for the sought estimate \(a^{-2}(nq+C_\lambda/q)\).

No claim is made that the coordinate image of \(V\) is realizable as the actual BFSS Sylvester normal space. The result assigns no Gibbs weight to the selected labels and proves no thermal limit. The actual normal-frame structure and a uniform averaged energy estimate remain open.
