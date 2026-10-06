# Full-rank flag extension of the adjacent variance

The root fully read all 29 equations and supporting arguments in the [adjacent bound](joint-yukawa-rank-one-bound18.md), and all 25 equations of the [covariance check](joint-yukawa-rank-one-covariance-check18.md). The mathematical checks pass. In particular the CAR identity, positive and negative matrix splitting, branching-Casimir row bound, eight-species conversion, compression before squaring, and constants \(149376+64512=213888\) agree. The new ambient radius estimate appears to extend to every rank pair with a uniform normalized pin cost, not only fixed deletion. The derivation below is a root contribution for independent verification and integration into the same new theorem.

## Nested flag

Fix \(N>n\ge2\), a bosonic configuration \(X\), and the complete ambient fermion space. Write

\[
d_r=r^2-1,\qquad b_r=rd_r,\qquad a_{r,s}=\frac{b_s}{b_r}\quad(r\ge s\ge2).
\tag{1}
\]

Choose a uniform nested fundamental flag \(\mathbb C^N=V_N\supset V_{N-1}\supset\cdots\supset V_n\), each step conditionally Haar in its parent. Let \(F_r\) be the raw Yukawa polynomial with all three color legs in \(\mathfrak{su}(V_r)\), acting on the same full fermion space, and let \(R_r^2\) be the radius square of the projected bosonic tuple. The raw polynomial has no additional rank prefactor. Conditional on the revealed parent flag through \(V_r\), the adjacent twirl gives

\[
\mathbb E(F_{r-1}\mid V_N,\ldots,V_r)
=\frac{b_{r-1}}{b_r}F_r.
\tag{2}
\]

Thus \(M_r=(b_n/b_r)F_r\), read with decreasing \(r\), is a self-adjoint finite-dimensional matrix martingale, beginning at \(M_N=a_{N,n}F_N\) and ending at \(M_n=F_n\). Its increments are

\[
\delta_r=M_{r-1}-M_r
=\frac{b_n}{b_{r-1}}\left(F_{r-1}-\frac{b_{r-1}}{b_r}F_r\right).
\tag{3}
\]

Every conditional mean increment vanishes as a matrix. Hence both orders of each distinct cross term vanish after expectation. The exact variance is

\[
\mathcal V_{N,n}(X)
=\mathbb E(F_n-a_{N,n}F_N)^2
=\sum_{r=n+1}^N\mathbb E\delta_r^2.
\tag{4}
\]

The final \(V_n\) is uniformly distributed, so the first expression is exactly the original corner variance. The adjacent all-state bound applies inside each conditional parent corner, tensored with all omitted fermions. Therefore, if \(C_*=213888\),

\[
\mathcal V_{N,n}(X)
\le C_*\sum_{r=n+1}^N
\left(\frac{b_n}{b_{r-1}}\right)^2\mathbb E R_r^2\,I
=C_*\frac{b_n^2}{d_N}
\sum_{r=n+1}^N\frac{d_r}{b_{r-1}^2}R^2I.
\tag{5}
\]

The last equality is the ordinary adjoint projection twirl \(\mathbb E R_r^2=d_rR^2/d_N\), valid for each marginal flag. No physical-state condition or Gibbs property has been used.

## Telescoping coefficient

For \(r\ge3\), \(b_r-b_{r-1}=3r(r-1)\), and direct simplification gives

\[
\frac{\displaystyle(b_n/b_{r-1})^2d_r/d_N}
{\displaystyle Na_{N,n}\left(b_n/b_{r-1}-b_n/b_r\right)}
=\frac{(r+1)^2}{3r(r-2)}\le\frac{16}{9}.
\tag{6}
\]

Summing the positive differences in the denominator of (6) telescopes from one to \(a_{N,n}\). Equations (5)–(6) prove

\[
\boxed{
0\le\mathcal V_{N,n}(X)
\le\frac{16C_*}{9}\,Na_{N,n}(1-a_{N,n})R^2I,
\qquad N>n\ge2.
}
\tag{7}
\]

This preserves the full dependence on the corner fraction. A cruder \(C_*(N-n)R^2\) estimate loses this useful factor when \(n/N\) is small.

For the actual complete joint ensemble, every branch is physical and the forgotten state preserves the radius mean. The exact added Yukawa pin cost consequently obeys the uniform rank-pair estimate

\[
\boxed{
0\le\mathcal B_F(N,n)
=\frac{\kappa_F}{N^2a_{N,n}(1-a_{N,n})}
\langle\mathcal V_{N,n}\rangle_{\bar\rho}
\le\frac{16C_*\kappa_F}{9N}\langle R^2\rangle_\rho.
}
\tag{8}
\]

At fixed positive mass and a compact positive inverse-temperature band this is order one, uniformly for every \(N>n\ge2\). In particular its division by \(d_n\) is \(O(n^{-2})\) uniformly in the parent rank. The finite-channel variance comparison is unnecessary for this upper bound. The scalar Gram cost, true separated-reference marginal identification, first-order heat term, and full leading rank comparison remain independent questions.

Please verify the finite-dimensional matrix martingale orientation, conditional parent embedding, and exact coefficient in (6). If they pass, integrate this full-rank corollary rather than stopping at the weaker fixed-deletion consequence. The previous committed transport theorem remains a valid weaker result and should not be edited in place during this derivation.

## Final read and promotion

The root has now fully read the integrated equations (30)–(34), their complete text, and the [weighted-current companion](weighted-fermion-car-bound18.md). All pass. The companion's creation-matrix estimate is independently convincing: the commuting combined generators allow a maximal-weight vector within each matrix eigenspace, and its first nonzero row gives the bound \(n+m-1\). Applying this to particles and holes gives the sharper row-square constant \(3N^2-N\), which supports the main proof's deliberately weaker \(5N^2\). The species and trace-mode compression preserve the required inequality direction.

The complete 34-equation source and both companions have passed the stated independent reviews. Promote the result to `work/uniform-yukawa-corner-variance.md`, with the title and opening paragraph leading with the full-rank conclusion. Adjust supporting links and preserve the checked mathematical content. Obtain and fully read `work/uniform-yukawa-corner-variance-review.md`, including the flag martingale and actual ensemble consequence. Keep the three owned messages as supporting records, and report the exact frozen file set. Old committed files, status, journal, and commit remain root-owned.

The root has also read the promoted source's opening and final scope, and the complete fourteen-equation [canonical review](../work/uniform-yukawa-corner-variance-review.md). They pass. In particular the review retains the exact centered subtraction, positive square compression, both ordered martingale cross terms, all-rank coefficient, and the distinction between radius preservation and variance preservation. The six new files, including this root contribution, form a natural batch with the touched status and journal.
