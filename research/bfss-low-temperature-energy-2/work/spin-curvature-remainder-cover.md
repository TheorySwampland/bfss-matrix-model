# Spin curvature remainder cover

For an isotypic spin representation, the absolute curvature constraint controls the ordinary entropy of the selected off-diagonal remainder, including every unitary change of basis within the selected matrix's degenerate eigenspaces. If

\[
\kappa(X)^2\le A^2n,
\tag{1}
\]

then at every fixed operator mesh \(\epsilon>0\),

\[
\boxed{\log\mathcal N_{\rm ordinary}(R,\epsilon)
\le C_{A,\epsilon}n^2.}
\tag{2}
\]

The bound is independent of the largest matrix radius. It applies even when the remainder's normalized Hilbert–Schmidt norm grows with the spin.

An extension to direct sums uses a **separate largest-coefficient direction in each labeled isotypic block**. It does not assert that one global coordinate is a suitable direction for every block. With the same total curvature budget, the ordinary remainder entropy in that blockwise atlas still satisfies (2).

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new structured-subclass result, not a bound for all tuples of small curvature. The companion [spin spectral gauge entropy](spin-spectral-gauge-entropy.md) shows why retaining the curvature constraint matters.

## Isotypic spin tuple

Let \(j\ge\tfrac12\) be an integer or half-integer, \(q=2j+1\), and \(m\ge1\), with \(n=qm\). Let \(J_1,J_2,J_3\) be the usual spin-\(j\) Hermitian matrices and set \(S_a=J_a/j\). Their defining identities are

\[
[J_a,J_b]=i\varepsilon_{abc}J_c,
\qquad
\sum_aJ_a^2=j(j+1)I_q,
\qquad
\operatorname{Tr}(J_aJ_b)=\frac{qj(j+1)}3\delta_{ab}.
\tag{3}
\]

The matrices can be constructed by
\(J_3e_\nu=\nu e_\nu\) and
\(J_+e_\nu=\sqrt{(j-\nu)(j+\nu+1)}e_{\nu+1}\);
these formulas verify (3) directly.

Consider nine Hermitian matrices

\[
X_I=x_II_n+(a_I\cdot S)\otimes I_m,
\qquad
x_I\in\mathbb R,\quad a_I\in\mathbb R^3.
\tag{4}
\]

Scalar terms play no role in the remainder or curvature. If the whole isotypic tuple is traceless, they vanish; in a direct sum they may instead cancel between blocks.

Choose \(\ell\) such that

\[
a:=|a_\ell|=\max_I|a_I|.
\tag{5}
\]

If \(a=0\), the remainder is zero. Otherwise a spin rotation sends \(a_\ell\) to the third axis. This follows by exponentiating the commutator identities (3), which rotate the three generators as a real vector. In this basis,

\[
X_\ell=x_\ell I_n+aS_3\otimes I_m.
\tag{6}
\]

It has \(q\) distinct eigenvalues, each with multiplicity \(m\). Every nonscalar linear combination of the tuple has the same number \(q\) of distinct eigenvalues, because its spin part is another vector times \(S\). Thus (6) is a maximal-spectrum direction for this isotypic tuple.

Write

\[
a_I=(u_{I,1},u_{I,2},z_I),
\qquad
u_I=u_{I,1}-iu_{I,2},
\qquad
h=\max_I|u_I|.
\tag{7}
\]

The off-diagonal remainder relative to (6) is
\(R_I=(u_{I,1}S_1+u_{I,2}S_2)\otimes I_m\),
up to arbitrary unitary bases in the \(q\) spectral eigenspaces.

## Curvature limits transverse amplitude

Using (3), the curvature of (4) is exactly

\[
\boxed{
\frac{\kappa(X)^2}{n}
=\frac{j+1}{3j^3}
\sum_{I<J}|a_I\times a_J|^2.
}
\tag{8}
\]

Let \(\chi=\kappa(X)/\sqrt n\). For an index \(I\) realizing \(h\), the pair with \(\ell\) contributes \(a^2h^2\) to the sum in (8). Also \(h\le a\), by (5). Therefore

\[
h^2\le a^2,
\qquad
h^2\le\frac{3j^3\chi^2}{(j+1)a^2}.
\tag{9}
\]

Multiplying these inequalities gives

\[
\boxed{
h\le 3^{1/4}\sqrt{\chi j}.
}
\tag{10}
\]

In particular, \(\chi\le A\) implies \(h\le3^{1/4}\sqrt{Aj}\), independently of \(a\), of every longitudinal coefficient \(z_I\), and of the scalar terms \(x_I\).

## All residual multiplicity gauges

Order the selected weight spaces by \(\nu=-j,-j+1,\ldots,j\). A residual basis change has the form
\(G=\bigoplus_\nu U_\nu\), \(U_\nu\in U(m)\). The normalized raising operator becomes the block weighted shift

\[
T(W)_{\nu+1,\nu}=\gamma_\nu W_\nu,
\qquad
\gamma_\nu=\frac{\sqrt{(j-\nu)(j+\nu+1)}}j,
\qquad
W_\nu=U_{\nu+1}U_\nu^\dagger.
\tag{11}
\]

Every collection of \(q-1\) unitary matrices \(W_\nu\) occurs: set \(U_{-j}=I_m\) and define the remaining \(U_\nu\) recursively. Thus no residual multiplicity gauge is discarded.

Since each row and column of the block shift contains at most one nonzero block,

\[
\|T(W)-T(W')\|_{\rm op}
\le2\max_\nu\|W_\nu-W_\nu'\|_{\rm op},
\tag{12}
\]

where \(\gamma_\nu\le(j+\tfrac12)/j\le2\).
The full remainder is

\[
R_I(u,W)=\frac{u_IT(W)+\overline{u_I}T(W)^\dagger}{2}.
\tag{13}
\]

It follows that

\[
\|R(u,W)-R(u,W')\|_{\max}
\le2h\max_\nu\|W_\nu-W_\nu'\|_{\rm op}.
\tag{14}
\]

For fixed \(W\), the tuple is a unitary conjugate of the canonical spin expression. Hence

\[
\|R(u,W)-R(u',W)\|_{\max}
\le\max_I|u_I-u_I'|.
\tag{15}
\]

## Ordinary remainder count

The operator unit ball in the real vector space of complex \(m\times m\) matrices has dimension \(2m^2\). Ambient volume packing gives a net of \(U(m)\), with centers in \(U(m)\), of mesh \(\delta>0\) and size at most

\[
(1+2/\delta)^{2m^2}.
\tag{16}
\]

Indeed, a maximal separated subset of \(U(m)\) lies in the ambient operator unit ball; its disjoint radius-\(\delta/2\) balls lie in the radius-\(1+\delta/2\) ball.

The coefficient set \(\max_I|u_I|\le h\) is a radius-\(h\) ball in a real normed space of dimension \(18\). Cover it at mesh \(\epsilon/4\), and cover each \(W_\nu\) at mesh \(\epsilon/(8h)\), when \(h>0\).
Equations (14)–(15) give representative error at most \(\epsilon/2\). Selecting one actual remainder, together with its full-tuple preimage, from every nonempty product cell doubles this error to at most \(\epsilon\) and preserves all defining restrictions.
For \(h=0\), one point suffices.

Thus

\[
\boxed{
\log\mathcal N_{\rm ordinary}(R,\epsilon)
\le
\left[2(q-1)m^2+18\right]
\log\!\left(1+\frac{16h}{\epsilon}\right).
}
\tag{17}
\]

Taking \(h\) from (10), using \(qm=n\), and enlarging constants gives

\[
\log\mathcal N_{\rm ordinary}(R,\epsilon)
\le
\left(\frac{2n^2}{q}+18\right)
\left[
C_{A,\epsilon}+\frac12\log q
\right].
\tag{18}
\]

The elementary bound \((\log q)/q\le1/\mathrm e\) proves (2).
The selected index \(\ell\) has only nine possibilities. Allowing a permutation that globally orders the eigenvalues costs at most \(\log(n!)\le n\log n\le n^2\). These finite choices preserve (2).

The mechanism is explicit: a larger spin permits a transverse amplitude of order \(\sqrt q\), while its multiplicity-gauge dimension is at most \(2n^2/q\).

## Direct sum with blockwise direction

Now take a labeled direct sum of isotypic blocks \(\alpha=1,\ldots,s\), with

\[
n_\alpha=q_\alpha m_\alpha,
\qquad
q_\alpha=2j_\alpha+1,
\qquad
\sum_\alpha n_\alpha=n.
\tag{19}
\]

Each block has its own scalar and spatial coefficients as in (4). A \(q_\alpha=1\) scalar block contributes zero remainder and can be omitted from the following sums.

In each nontrivial block, choose its own index \(\ell_\alpha\) of largest coefficient, rotate that coefficient to the third axis, and retain every residual multiplicity gauge within that block.
This defines a blockwise atlas. The direction \(\ell_\alpha\) may depend on \(\alpha\); no claim about a single common maximal-spectrum direction is made.

Curvature is additive over the orthogonal blocks. The total bound (1) gives

\[
\sum_\alpha n_\alpha\chi_\alpha^2\le A^2n,
\qquad
\chi_\alpha\le A\sqrt{\frac n{n_\alpha}}.
\tag{20}
\]

Consequently, (10) implies

\[
h_\alpha\le
C\sqrt{Aq_\alpha}
\left(\frac n{n_\alpha}\right)^{1/4}.
\tag{21}
\]

Cover every block at mesh \(\epsilon/2\), then select one actual full-remainder preimage per nonempty product cell to obtain mesh \(\epsilon\). The maximum operator metric on a block direct sum does not introduce a factor depending on the number of blocks, and this final selection preserves the joint curvature budget. Equation (17), with the fixed factor of two absorbed into \(C_{A,\epsilon}\), yields

\[
\begin{aligned}
\log M
\le\sum_\alpha
\left(\frac{2n_\alpha^2}{q_\alpha}+18\right)
\left[
C_{A,\epsilon}
+\frac12\log q_\alpha
+\frac14\log\frac n{n_\alpha}
\right].
\end{aligned}
\tag{22}
\]

The terms weighted by \(n_\alpha^2/q_\alpha\) are \(O_{A,\epsilon}(n^2)\). Indeed,

\[
\begin{aligned}
\sum_\alpha n_\alpha^2&\le n^2,\\
\frac{\log q_\alpha}{q_\alpha}&\le\frac1{\mathrm e},\\
\sum_\alpha n_\alpha^2\log\frac n{n_\alpha}
&\le\frac{n^2}{\mathrm e}.
\end{aligned}
\tag{23}
\]

For the last inequality, set \(x_\alpha=n_\alpha/n\) and use
\(x_\alpha^2\log(1/x_\alpha)\le x_\alpha/\mathrm e\).
The remaining coefficient terms in (22) are at most
\(C_{A,\epsilon}s+C s\log n\le C_{A,\epsilon}n^2\).

There are at most \(2^{n-1}\) ordered compositions \((n_\alpha)\). For a fixed composition there are at most \(\prod_\alpha n_\alpha\le e^n\) choices of divisors \(q_\alpha\), and at most \(9^s\) choices of selected indices. Permutations of the final coordinate order add at most \(n!\). All these choices have total logarithm \(O(n^2)\).
Thus the union over all such labeled representation patterns and blockwise choices obeys

\[
\boxed{\log M\le C_{A,\epsilon}n^2.}
\tag{24}
\]

The atlas preserves the isotypic labels when choosing bases. It does not include arbitrary mixing between distinct labels inside accidentally coincident eigenvalues of a different global direction. Such mixing is a separate gauge freedom; no ordinary entropy assertion for it is implicit in (24).

## Large Hilbert–Schmidt remainder within the bound

For a single spin with \(m=1\), take

\[
X_i=\sqrt j\,S_i\quad(1\le i\le3),
\qquad X_I=0\quad(I>3).
\tag{25}
\]

Then

\[
\frac{\kappa(X)^2}{n}=\frac{j+1}{j}\le3,
\tag{26}
\]

while selection of \(X_3\) leaves \(R=(X_1,X_2,0,\ldots,0)\), with

\[
\frac{|R|^2}{n}=\frac{2(j+1)}3.
\tag{27}
\]

Thus normalized Hilbert–Schmidt radius alone grows like \(\sqrt j\), even though the ordinary remainder family is covered by (2). This explicitly demonstrates why a large profile does not settle the entropy question once the nonlinear spin structure is retained.

## Bounded common-support deformation

A routine finite-dimensional addition gives a structured low-rank corollary. Let \(H\) be a Hermitian nine-tuple supported on one subspace of dimension at most \(r\), with \(\|H\|_{\max}\le D\). Write

\[
H_I=UA_IU^\dagger,
\qquad U^\dagger U=I_r,
\qquad A_I=A_I^\dagger,\quad\|A\|_{\max}\le D.
\tag{28}
\]

The isometry space is contained in the operator unit ball of the \(2nr\)-dimensional real space of complex \(n\times r\) matrices. The same volume argument as (16) covers it at mesh \(\delta\) using at most \((1+2/\delta)^{2nr}\) actual isometries. The \(A\)-ball has dimension \(9r^2\). Since

\[
\|UA_IU^\dagger-U'A_I'U'^\dagger\|_{\rm op}
\le2D\|U-U'\|_{\rm op}+\|A_I-A_I'\|_{\rm op},
\tag{29}
\]

product packing followed by actual-center selection gives

\[
\boxed{
\log\mathcal N(H,\epsilon)
\le(2nr+9r^2)\log\!\left(1+\frac{16D}{\epsilon}\right).
}
\tag{30}
\]

For \(r=0\) the deformation is zero.

Consider any class whose chosen representatives admit

\[
C=X+H+E,
\tag{31}
\]

where \(X\) is a spin-block tuple above with
\(\|X\|_{\max}\le D\) and \(\kappa(X)^2\le A^2n\);
\(H\) satisfies (28); and \(|E|\le\sqrt n\,K\).
These are hypotheses on one joint decomposition; a curvature bound only on \(C\) does not substitute for the bound on \(X\).

The diagonal part of the selected spin-block representative lies in a radius-\(D\) ball of a \(9n\)-dimensional diagonal space. Its cover contributes \(C n\log(\mathrm e+D/\epsilon)\). Its remainder contributes (24), and \(H\) contributes (30).
The fixed-space Gaussian packing bound in [weak coordinate operator net](weak-coordinate-operator-net.md) covers the Hilbert–Schmidt noise \(E\) at fixed operator mesh with cost \(C_{K,\epsilon}n^2\).
Using each factor at mesh \(\epsilon/8\), and selecting one actual full-tuple preimage per nonempty product cell, gives

\[
\boxed{
\log M
\le C_{A,K,\epsilon}n^2
+C(nr+n)\log(\mathrm e+D),
}
\tag{32}
\]

because \(r^2\le nr\).

Equation (32) is an ordinary cover of the selected representatives. It also covers the full-gauge quotient of arbitrary common unitary conjugates of the class: conjugation preserves the support-rank and Hilbert–Schmidt-noise conditions. In that quotient version, store each original tuple with its chosen representative and report original preimages as centers, preserving even nongauge-invariant restrictions on the original class.

## Scope

The companion repeated-spin example has ordinary entropy of order \(n^2\log D\) after fixing a maximal-spectrum matrix if the curvature is allowed to grow like \(D^2\sqrt n\). The present estimate retains an absolute curvature cap and proves that the allowed multiplicity-gauge entropy then becomes extensive for the stated spin family.

No conclusion is drawn that a general tuple of bounded commutator curvature is close to a spin representation, to a finite-dimensional Lie-algebra model, or to the structured decomposition (31). The new result is the explicit ordinary remainder count for a nonlinear representation family, together with its blockwise and bounded-deformation extensions.
