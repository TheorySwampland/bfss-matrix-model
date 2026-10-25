# Two matrix residual concentration

An irreducible two-matrix family defeats a rank-uniform lower bound for the affine Mehler weight in terms of the normalized curvature floor alone, even after removing any prescribed fixed operator-width neighborhood of commuting pairs. There is no spectator direct-sum block. The obstruction is instead concentration of the noncommutativity in a low-rank coupling.

For this family, the curvature floor after every allowed operator-norm perturbation tends to infinity, while the exact favorable heat weight divided by \(n^2\) tends to zero. The full fermionic vacuum is retained and bounded explicitly. Thus a repaired profile estimate must record concentration or separately treat low-rank buffers; widening the discarded commuting tube by a fixed factor does not suffice.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The affine quantities are those of [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md). The construction and its estimates are direct deductions and have not undergone independent review.

## Family

Fix an arbitrary perturbation width \(w\ge0\), and put

\[
b=1+24w.
\tag{1}
\]

For \(n\ge2\), define

\[
A_n=\operatorname{diag}\left(-1+\frac{2(j-1)}{n-1}\right)_{j=1}^n,
\qquad
u_n=\frac1{\sqrt n}(1,\ldots,1)^T,
\qquad
P_n=\nu_n\nu_n^*,
\qquad Q_n=P_n-\frac1n1_n.
\tag{2}
\]

Let

\[
a_n=n^{3/4},
\qquad B_1=a_n A_n,
\qquad B_2=bQ_n,
\qquad B_I=0\quad(I\ge3).
\tag{3}
\]

Both active matrices are traceless Hermitian. The spectrum of \(A_n\) is simple, and every entry of \(\nu_n\) is nonzero. Any matrix commuting with \(A_n\) is diagonal; if it also commutes with \(P_n\), all its diagonal entries agree. Hence the pair in (3) has scalar commutant and is irreducible.

The coupling \(Q_n\) is a rank-one projection modulo a scalar. Its scalar part has no commutator or Yukawa effect. Its Hilbert–Schmidt norm satisfies

\[
\|Q_n\|_{\rm HS}^2=1-1/n\le1,
\qquad \|Q_n\|_{\rm op}\le1.
\tag{4}
\]

## Curvature floor

Write \([X,Y]_R=-i[X,Y]\), and define

\[
v_w(B)=\frac1n\inf_{\max_I\|\Delta_I\|_{\rm op}\le w}
\sum_{I<J}\|[B_I+\Delta_I,B_J+\Delta_J]_R\|_{\rm HS}^2.
\tag{5}
\]

The perturbations may be arbitrary Hermitian matrices; permitting scalar parts only strengthens the lower bound below. It suffices to retain the \((1,2)\) commutator.

Set

\[
C_n=[A_n,P_n]_R,
\qquad
\sigma_n^2=\langle\nu_n,A_n^2\nu_n\rangle
=\frac{n+1}{3(n-1)}.
\tag{6}
\]

Since \(\langle\nu_n,A_n\nu_n\rangle=0\), the only nonzero eigenvalues of \(C_n\) are \(\pm\sigma_n\). Therefore

\[
\frac23\le\|C_n\|_{\rm HS}^2\le2,
\qquad \|C_n\|_1\le2,
\qquad \|[A_n,C_n]_R\|_1\le4.
\tag{7}
\]

For \(\|\Delta_1\|_{\rm op},\|\Delta_2\|_{\rm op}\le w\), let

\[
R_\Delta=[a_nA_n+\Delta_1,bQ_n+\Delta_2]_R.
\]

Pairing this commutator with \(C_n\) gives

\[
\begin{aligned}
\langle C_n,R_\Delta\rangle
={}&a_nb\|C_n\|_{\rm HS}^2
+a_n\langle C_n,[A_n,\Delta_2]_R\rangle\\
&+\langle C_n,[\Delta_1,bQ_n+\Delta_2]_R\rangle.
\end{aligned}
\tag{8}
\]

Trace duality and (7) bound the two errors by

\[
\begin{aligned}
\left|a_n\langle C_n,[A_n,\Delta_2]_R\rangle\right|
&\le4a_nw,\\
\left|\langle C_n,[\Delta_1,bQ_n+\Delta_2]_R\rangle\right|
&\le\|[C_n,\Delta_1]_R\|_1\,(b+w)\\
&\le4w(b+w).
\end{aligned}
\tag{9}
\]

There is no factor \(\sqrt n\) in the second estimate: the commutator witness has bounded nuclear norm. By (1), the leading term minus the first error is at least \(a_nb/2\). Once

\[
a_n\ge16w(b+w)/b,
\]

(8)–(9) yield \(\langle C_n,R_\Delta\rangle\ge a_nb/4\). Cauchy–Schwarz and (7) now give

\[
\boxed{
\|R_\Delta\|_{\rm HS}\ge\frac{a_nb}{4\sqrt2},
\qquad
\frac{a_n^2b^2}{32n}\le v_w(B)
\le\frac{2a_n^2b^2}{n}.
}
\tag{10}
\]

The upper bound takes \(\Delta=0\). Thus

\[
v_w(B)\asymp_w n^{1/2}\longrightarrow\infty.
\tag{11}
\]

In particular, for all sufficiently large \(n\),

\[
d_{\rm op}(B,\mathrm{Comm})
:=\inf_{[C_1,C_2]=0}\max_{I=1,2}\|B_I-C_I\|_{\rm op}>w.
\]

This is true for every prescribed fixed \(w\), including \(w\) equal to any fixed multiple of the Mehler tube width. Thus choosing \(b=1+24w\) makes the family survive removal of that entire commuting tube.

## Mehler penalty

Let

\[
(\mathcal L_BY)_{IJ}
=[B_I,Y_J]_R+[Y_I,B_J]_R,
\qquad
\Omega_B=(\mathcal L_B^*\mathcal L_B)^{1/2},
\]

and use the complete nine-component fluctuation space. For any \(\tau>0\) and \(L\ge0\), define

\[
\mathcal P_{\tau,L}(B)
=\inf_{\max_I\|Y_I\|_{\rm op}\le L}
\left\langle B/2+Y,
\Omega_B\tanh(\tau\Omega_B/2)(B/2+Y)\right\rangle.
\tag{12}
\]

For every two-active tuple, the vector

\[
k=(B_1/2,-B_2/2,0,\ldots,0)
\]

belongs to \(\ker\mathcal L_B\). Hence the quadratic form at \(Y=0\) is exactly its value on
\(B/2-k=(0,B_2,0,\ldots,0)\). Since \(0\le\tanh\le1\),

\[
\begin{aligned}
\mathcal P_{\tau,L}(B)
&\le\langle(0,B_2),\Omega_B(0,B_2)\rangle\\
&\le\|\mathcal L_B\|\,\|B_2\|_{\rm HS}^2\\
&\le2\sqrt2\,b^2\sqrt{a_n^2+b^2}.
\end{aligned}
\tag{13}
\]

The last bound uses the commutator norm estimate from the affine penalty calculation. For sufficiently large \(n\), it is at most \(4b^2a_n\). Therefore

\[
\boxed{0\le\mathcal P_{\tau,L}(B)\le4b^2n^{3/4}=o(n).}
\tag{14}
\]

The estimate is uniform in \(\tau\), and uses no freedom from the tube perturbation. In particular, increasing \(L\) cannot invalidate it.

## Complete vacuum

Write

\[
E_{\rm B}(B)=\frac12\operatorname{Tr}\Omega_B
=\frac12\|\mathcal L_B\|_1,
\qquad
E_{\rm F}(B)=\min\operatorname{spec}F_n(B),
\qquad E_{\rm vac}=E_{\rm B}+E_{\rm F}.
\tag{15}
\]

For a single active Hermitian matrix, the full bosonic and fermionic vacuum energies cancel exactly. Applied to \((B_1,0,\ldots,0)\), this gives

\[
E_{\rm F}(B_1,0)=-E_{\rm B}(B_1,0).
\tag{16}
\]

For the second active matrix \(bQ_n\), the adjoint commutator has singular value \(b\) on the \(2(n-1)\) real root directions joining \(\nu_n\) to its orthogonal complement, and zero elsewhere. Its full nine-component linearized commutator map has eight copies of those singular values. Consequently

\[
E_{\rm B}(0,B_2)=8(n-1)b.
\tag{17}
\]

The complete one-matrix Yukawa operator has sixteen complex fermion occupations for each such unordered root pair, with centered energy range \([-8b,8b]\). Including all original fermions therefore gives

\[
\|F_n(0,B_2)\|=8(n-1)b.
\tag{18}
\]

Linearity of \(\mathcal L_B\), the nuclear-norm triangle inequality, and linearity of the Yukawa operator imply

\[
\begin{aligned}
E_{\rm B}(B)&\le E_{\rm B}(B_1,0)+8(n-1)b,\\
E_{\rm F}(B)&\le E_{\rm F}(B_1,0)+8(n-1)b.
\end{aligned}
\]

Using (16) and the complete affine vacuum floor yields

\[
\boxed{0\le E_{\rm vac}(B)\le16(n-1)b.}
\tag{19}
\]

All original fermions and all nine bosonic coordinate blocks are retained in this estimate.

## Failed coercivity and normalization

For fixed \(w,\tau,L\), equations (11), (14), and (19) show that

\[
\frac{\mathcal P_{\tau,L}(B)+E_{\rm vac}(B)}n
\le16b+o(1),
\qquad v_w(B)\longrightarrow\infty.
\tag{20}
\]

Thus no constants \(c>0,C<\infty\), independent of rank and center, can make

\[
\mathcal P_{\tau,L}(B)+E_{\rm vac}(B)
\ge c n v_w(B)^\alpha-Cn
\tag{21}
\]

hold for all these centers, for any \(\alpha>0\). In particular, an exponent strictly greater than \(1/3\) is unavailable from this residual alone.

The actual favorable local heat weight has the normalization

\[
\mathcal W(B)=\tau E_{\rm vac}(B)
+\frac N2\mathcal P_{\tau,L}(B).
\tag{22}
\]

If \(n\le N\le\Lambda n\), the same family satisfies

\[
\boxed{
\frac{\mathcal W(B)}{n^2}
\le\frac{16\tau b}{n}
+2\Lambda b^2 n^{-1/4}
\longrightarrow0,
\qquad v_w(B)\asymp_w n^{1/2}.
}
\tag{23}
\]

This refutes a lower bound \(\mathcal W\ge c n^2v_w^\alpha-Cn^2\) for every \(\alpha>0\). It does not refute the differently normalized claim \(\mathcal W\ge c n v_w^\alpha-Cn\) for small positive \(\alpha\); the factors of \(N\) must not be suppressed when applying the example.

The pair is irreducible, so the obstruction is not produced by adjoining zero spectator blocks. Nevertheless, its noncommutativity is concentrated: the unperturbed commutator has rank two, and the noncommuting coupling costs only a rank-one defining-space buffer. A profile bound that explicitly records this concentration, or a separate low-rank-buffer treatment, remains possible. The example excludes the proposed rank-uniform curvature-floor surrogate by itself.
