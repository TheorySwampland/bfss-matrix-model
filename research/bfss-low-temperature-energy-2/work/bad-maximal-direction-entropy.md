# Bad maximal-direction entropy

A maximal-spectrum direction can have a directional inverse-gap response with ordinary entropy of order \(n^2\log D\), even when the actual tuple has curvature bounded by \(A\sqrt n\) and its Mehler displacement penalty is exactly zero. Therefore maximizing only the number of distinct eigenvalues cannot supply the ordinary-noise entropy required by [weighted directional remainder cover](weighted-directional-remainder-cover.md).

This is an obstruction to an arbitrary choice of direction. The example admits a good direction and lies within a small operator distance of a commuting tuple. A positive criterion at the end selects a good maximal-spectrum direction whenever the spatial Hilbert–Schmidt covariance is concentrated in one direction.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. All estimates below are new elementary deductions; no preceding proof was independently reviewed.

## Actual matrix family

Fix \(n\ge2\), \(A>0\), and

\[
D>0,\qquad D^2\ge A/2,\qquad
\delta=\frac{A}{2D}.
\tag{1}
\]

Take the traceless diagonal matrix

\[
H=\operatorname{diag}(h_1,\ldots,h_n),
\qquad
h_a=\frac{2a-n-1}{n-1}.
\tag{2}
\]

Its eigenvalues are distinct and \(\|H\|_{\mathrm{op}}=1\). Let

\[
\mathcal W_n=\{Y\in\operatorname{Herm}(n):Y_{aa}=0\text{ for every }a\},
\qquad
\dim_{\mathbb R}\mathcal W_n=n^2-n,
\tag{3}
\]

and let \(Y\) range over its operator ball \(\|Y\|_{\mathrm{op}}\le D\). Form

\[
C_1=\delta H,\qquad C_2=Y,\qquad C_i=0\quad(i>2).
\tag{4}
\]

All components are traceless, and \(\max_i\|C_i\|_{\mathrm{op}}\le D\). In the Hermitian commutator convention \([S,T]_R=-i[S,T]\), put \(R_{ij}=[C_i,C_j]_R\) and \(J=0\). The only nonzero component is \(R_{12}\), and

\[
\begin{aligned}
|R|_{\mathrm{HS}}
&=\delta\|[H,Y]\|_{\mathrm{HS}}\\
&\le2\delta\|Y\|_{\mathrm{HS}}
\le2\delta D\sqrt n
=A\sqrt n.
\end{aligned}
\tag{5}
\]

Thus every member is an actual common-support-rank-zero approximate-curvature tuple of the required size.

## Bad direction and entropy

Choose \(t=e_1\), so \(C_t=\delta H\). This direction has \(n\) distinct eigenvalues and therefore attains the largest possible spectral count. Its eigenbasis is already the displayed basis.

The directional response is

\[
(E_i)_{ab}
=\frac{i(R_{ti})_{ab}}{\lambda_a-\lambda_b},
\qquad a\ne b,
\qquad (E_i)_{aa}=0,
\qquad
\lambda_a=\delta h_a.
\tag{6}
\]

For \(i=2\),

\[
(R_{12})_{ab}=-i\delta(h_a-h_b)Y_{ab},
\]

so the exact cancellation in (6) gives

\[
\boxed{E_1=0,\qquad E_2=Y,\qquad E_i=0\quad(i>2).}
\tag{7}
\]

Consequently the family of responses contains an isometric copy of the whole radius-\(D\) operator ball in \(\mathcal W_n\).

For completeness, if a radius-\(D\) ball in a real normed space of dimension \(q\) is covered by \(M\) ambient radius-\(\epsilon\) balls, choose one point of the normed space from every nonempty intersection. Recentering makes their intersections subsets of intrinsic radius-\(2\epsilon\) balls. Volume comparison in that \(q\)-dimensional space gives \(M(2\epsilon)^q\ge D^q\). Applying this with \(q=n^2-n\) proves, even for external centers,

\[
\boxed{
\log\mathcal N_{\mathrm{op},\infty}(\{E\},\epsilon)
\ge(n^2-n)\log\!\left(\frac D{2\epsilon}\right).
}
\tag{8}
\]

The bound is meaningful for \(D>2\epsilon\). At fixed mesh and unbounded \(D\), this cannot be bounded by \(Cn^2\) with a constant independent of \(D\).

The same lower bound holds after restricting to \(Y\) with simple spectrum. The discriminant is a polynomial in the real coordinates of \(\mathcal W_n\), and is not identically zero there: a real symmetric tridiagonal matrix with zero diagonal and nonzero neighboring entries has simple spectrum, since an eigenvector is determined by its first entry through the three-term recurrence. The zero set of a nonzero real polynomial has Lebesgue measure zero, so removing nonsimple \(Y\) does not change the volume comparison.

## Zero displacement penalty

Use the affine linearized curvature map

\[
(\mathcal L_C Z)_{ij}
=[C_i,Z_j]_R+[Z_i,C_j]_R,
\qquad
\Omega_C=(\mathcal L_C^*\mathcal L_C)^{1/2},
\tag{9}
\]

and the displacement penalty

\[
\mathcal P_{\tau,L_0}(C)
=
\inf_{\max_i\|U_i\|_{\mathrm{op}}\le L_0}
\left\langle C/2+U,\,
\Omega_C\tanh(\tau\Omega_C/2)(C/2+U)\right\rangle,
\tag{10}
\]

where the fluctuation \(U\) is traceless Hermitian and \(\tau,L_0>0\).

If \(\delta\le L_0\), choose

\[
U=(-C_1,0,\ldots,0),
\qquad
C/2+U=(-C_1/2,C_2/2,0,\ldots,0).
\tag{11}
\]

The only possible nonzero component of \(\mathcal L_C(C/2+U)\) is

\[
[C_1,C_2/2]_R+[-C_1/2,C_2]_R=0.
\tag{12}
\]

Thus \(C/2+U\in\ker\mathcal L_C=\ker\Omega_C\). The quadratic form in (10) vanishes at this admissible fluctuation, and is nonnegative everywhere. Hence

\[
\boxed{\mathcal P_{\tau,L_0}(C)=0\quad\text{whenever }\delta\le L_0.}
\tag{13}
\]

In fact \(C\) is within operator distance \(\delta\) of the commuting tuple \((0,Y,0,\ldots,0)\). This makes explicit why (8) is not an obstruction to the target quotient entropy or to the geometry of the small-penalty class. It obstructs the chosen response representation.

## Good direction for the same family

For a simple-spectrum \(Y\), choose \(t=e_2\) and diagonalize \(Y\). This is again a maximal-spectrum direction. In that basis its response is

\[
\widetilde E_2=0,\qquad
\widetilde E_1=\operatorname{Off}_Y(\delta H),
\tag{14}
\]

where \(\operatorname{Off}_Y\) removes the spectral diagonal blocks of \(Y\). Spectral pinching is an orthogonal projection in Hilbert–Schmidt norm, so

\[
\boxed{
|\widetilde E|_{\mathrm{HS}}
\le\delta\|H\|_{\mathrm{HS}}
\le\delta\sqrt n.
}
\tag{15}
\]

The noise family in this representation therefore has the ordinary extensive cover supplied by the weak-coordinate operator-net lemma. The freedom to choose the direction is essential.

## Largest directional variance criterion

The previous repair has a general form for support rank zero. Let \(C=(C_1,\ldots,C_d)\) be any traceless Hermitian tuple, and define its real spatial Gram matrix

\[
G_{ij}=\operatorname{Tr}(C_iC_j),
\qquad
G\succeq0,
\qquad
\mathcal V(C)=\operatorname{Tr}G-\lambda_{\max}(G).
\tag{16}
\]

For a unit direction \(t\), diagonalize \(C_t=\sum_it_iC_i\). Since \(R=[C,C]_R\), the inverse-gap response on distinct spectral blocks is exactly

\[
E_i(t)=\operatorname{Off}_{C_t}(C_i).
\tag{17}
\]

The matrix \(C_t\) has no off-diagonal spectral blocks, so

\[
\begin{aligned}
\sum_i\|E_i(t)\|_{\mathrm{HS}}^2
&=
\sum_i
\|\operatorname{Off}_{C_t}(C_i-t_iC_t)\|_{\mathrm{HS}}^2\\
&\le\sum_i\|C_i-t_iC_t\|_{\mathrm{HS}}^2\\
&=\operatorname{Tr}G-t^\mathsf TGt.
\end{aligned}
\tag{18}
\]

It remains to choose \(t\) near a top eigenvector of \(G\) while retaining the scalar-compression property required by the directional reconstruction. Let \(s\) be the maximal number of distinct eigenvalues attained by a real linear combination. The polynomial

\[
\Delta_s(t)=
\det[\operatorname{Tr}(C_t^{a+b})]_{a,b=0}^{s-1}
\tag{19}
\]

is nonzero, because it is the Gram determinant of \(I,C_t,\ldots,C_t^{s-1}\) and is positive at any maximizing direction. It is homogeneous and its zero set has empty interior. Hence the directions with maximal spectral count form a dense open subset of the unit sphere. For any \(\eta>0\), one can therefore choose such a direction with

\[
t^\mathsf TGt\ge\lambda_{\max}(G)-\eta.
\tag{20}
\]

For a maximal-spectrum direction, each compression of every \(C_i\) to an eigenspace of \(C_t\) is scalar: a nonscalar compression would split that spectral cluster under an arbitrarily small perturbation \(C_t+uC_i\), increasing the spectral count. Thus the selected direction meets the reconstruction hypothesis, including at repeated eigenvalues.

Combining (18)–(20) gives the explicit selection result

\[
\boxed{
\text{For every }\eta>0,\quad
\exists\ t\text{ maximal-spectrum with }
|E(t)|_{\mathrm{HS}}^2\le\mathcal V(C)+\eta.
}
\tag{21}
\]

In particular, if \(\mathcal V(C)\le L^2n\), a maximal-spectrum direction can be selected with \(|E(t)|_{\mathrm{HS}}^2\le2L^2n\). When \(L=0\), all the \(C_i\) are scalar multiples of a single matrix and commute, so choose their common eigenbasis and obtain \(E=0\) directly.

By the established weighted-directional assembly theorem, the class

\[
\max_i\|C_i\|_{\mathrm{op}}\le D,
\qquad
\mathcal V(C)\le L^2n
\tag{22}
\]

has, at fixed mesh \(\epsilon>0\), an internal \(SU(n)\)-quotient cover with

\[
\boxed{
\log M\le C_{d,L,\epsilon}n^2+
C_dn\log(\mathrm e+D).
}
\tag{23}
\]

No curvature bound is needed for this sufficient criterion. In the family (4), \(\mathcal V(C)\le\delta^2\|H\|_{\mathrm{HS}}^2\le\delta^2n\), so (21) also repairs nonsimple choices of \(Y\).

The criterion does not control tuples with several large, spatially independent components, such as a scaled spin triple. It demonstrates a valid direction-selection mechanism and rules out drawing a general impossibility conclusion from the bad-direction family.
