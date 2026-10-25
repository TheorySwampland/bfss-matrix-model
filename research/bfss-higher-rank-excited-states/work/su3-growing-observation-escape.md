# SU(3) growing observation escape

Date: 2026-10-25. Batch: 100. The physical compact-band escape estimate has an explicit linear dependence on observation radius. For a fixed radial profile scaled to radius \(a\ge1\),
\(\|\chi_a\mathbf1_{[E-w,E+w]}(H)\|^2\le\min\{1,C_*a(E^{-1/4}+w/\sqrt E)\}\), with \(C_*\) independent of \(a,E,w\). Thus radii \(a=o(E^{1/4})\) still have vanishing observed mass on bands of width \(E^{1/4}\), including every possible point state. The accepted complete capture radius is much larger and receives only the trivial bound. The radius law also bounds actual growing-cutoff point residues and separate-volume resolvents.

The research [entry](../ENTRY.md) was read fully. The argument tracks the previously unspecified spatial dependence in [compact volume escape](su3-compact-volume-escape.md), using the same full physical Hamiltonian. The established growing capture scale is quoted from [linear energy capture](su3-linear-energy-capture.md); no capture lemma is rechecked. These new deductions await independent review.

## Scaled physical observation

Use the complete SU(3) physical operator

\[
H=-\tfrac12\Delta+V+F,\qquad
0\le V\le r^4,\qquad \|F\|\le28r,
\qquad
X\cdot\nabla V=4V,\quad X\cdot\nabla F=F,
\quad X\in\mathbb R^{72}.
\tag{1}
\]

Fix real smooth radial profiles \(\chi,\sigma,\theta,\eta\), all valued in \([0,1]\). Let \(\chi=1\) below one and vanish above two; let \(\sigma=1\) below four and vanish above eight; let \(\theta=1\) below one and vanish above two; let \(\eta=1\) below two and vanish above three. Define the fixed profile constant

\[
\mathcal D
=1+\max_{\substack{g\in\{\chi,\sigma,\theta,\eta\}\\0\le j\le3}}
\|g^{(j)}\|_\infty,
\qquad
C_*=2^{20}\mathcal D^4,
\qquad
\chi_a(X)=\chi(r/a),\quad a\ge1.
\tag{2}
\]

The profiles can be chosen once. No derivative bound in \(\mathcal D\) depends on the observation radius. The cutoff \(\chi_a\) equals one on the ball of radius \(a\) and is supported in the ball of radius \(2a\).

Let

\[
P_{E,w}=\mathbf1_{[E-w,E+w]}(H),
\qquad
u=P_{E,w}u,\qquad f=(H-E)u,
\qquad
0\le w\le E/2.
\tag{3}
\]

Then \(\|f\|\le w\|u\|\). This is the full physical spectral band, with all point and continuous branches retained.

## Radius dependence of the escape field

Put \(\beta(s)=\int_0^s\sigma(t)\,dt\). Thus \(\beta(s)=s\) below four, \(0\le\beta'\le1\), and \(\beta\) is constant, between four and eight, above eight. For \(R\ge16a\), define

\[
v_{a,R}(X)
=a\beta(r/a)\theta(r/R)\frac{X}{r},
\qquad
A_{a,R}=\tfrac12(v_{a,R}\cdot p+p\cdot v_{a,R}),
\quad p=-i\nabla.
\tag{4}
\]

The field equals \(X\) through radius \(4a\) and has magnitude at most \(8a\). Its radial and tangential derivatives are nonnegative before the final taper. The explicit bounds needed below are

\[
\begin{aligned}
Dv_{a,R}
&\ge\mathbf1_{\{r\le4a\}}I
-\frac{8\mathcal D a}{R}\mathbf1_{\{R\le r\le2R\}}I,\\
\|\operatorname{div}v_{a,R}\|_\infty&\le2^7\mathcal D,\\
\|\Delta\operatorname{div}v_{a,R}\|_\infty
&\le2^{16}\mathcal D\,a^{-2}.
\end{aligned}
\tag{5}
\]

The transition from \(4a\) to \(8a\) contributes \(O(a^{-2})\) to the last line; the disjoint outer transition contributes \(O(aR^{-3})\), which is smaller when \(R\ge16a\). The dimension is the actual value \(72\).

Radial homogeneity keeps the full force term explicit:

\[
0\le v_{a,R}\cdot\nabla V\le256aR^3,
\qquad
\|v_{a,R}\cdot\nabla F\|\le224a.
\tag{6}
\]

The quartic force and Yukawa force therefore both acquire the same linear factor \(a\); neither is placed in a radius-dependent hidden constant.

## Growing-radius kinetic bound

The physical localized energy identity with \(\eta(r/R)\), using \(V\ge0\) and \(F\ge-84R\) on its support, gives

\[
\|\nabla u\|_{r\le2R}^2
\le\left[2(E+w+84R)+\mathcal D^2R^{-2}\right]\|u\|^2.
\tag{7}
\]

For the nontrivial regime take

\[
E\ge2^{16}a^4,
\qquad R=E^{1/4}\ge16a.
\tag{8}
\]

Then (7) is at most \(6\mathcal D^2E\|u\|^2\), and
\(\|A_{a,R}u\|\le2^7\mathcal D a\sqrt E\,\|u\|\).
The full physical commutator identity is

\[
\langle u,i[H,A_{a,R}]u\rangle
=\langle\nabla u,Dv_{a,R}\nabla u\rangle
-\tfrac14\langle u,\Delta\operatorname{div}v_{a,R}\,u\rangle
-\langle u,(v_{a,R}\cdot\nabla V+v_{a,R}\cdot\nabla F)u\rangle.
\tag{9}
\]

Its absolute value is at most
\(2\|f\|\|A_{a,R}u\|\le2^8\mathcal D a w\sqrt E\,\|u\|^2\).
Equations (5)--(9), with ample numerical room, give

\[
\boxed{
\|\nabla u\|_{r\le4a}^2
\le2^{12}\mathcal D^3a
\bigl(E^{3/4}+w\sqrt E\bigr)\|u\|^2.
}
\tag{10}
\]

The two radius-sensitive errors are \(aE/R\) from the outer kinetic taper and \(aR^3\) from the actual quartic force. Their balance remains \(R=E^{1/4}\), while their common prefactor is now explicit.

All derivative estimates are local. The identities extend from smooth physical vectors to the full spectral band by the same local elliptic and form approximation used for the fixed-cutoff calculation.

## Actual growing-band observation

Apply the physical localized energy identity to \(\chi_a u\). On its support,
\(V+F\le16a^4+56a\le72a^4\le E/2\), by (8). The cutoff derivative is at most \(\mathcal D/a\). Consequently

\[
\frac E2\|\chi_a u\|^2
\le\|\nabla u\|_{r\le2a}^2
+\left(\mathcal D^2a^{-2}+w\right)\|u\|^2.
\tag{11}
\]

Inserting (10) proves, in regime (8),
\(\|\chi_aP_{E,w}\|^2\le C_*a(E^{-1/4}+w/\sqrt E)\).
For \(E\ge2^{16}\) outside regime (8), \(aE^{-1/4}>1/16\), and the same right side is at least one. The trivial contraction bound therefore extends the result to every radius:

\[
\boxed{
\|\chi_aP_{E,w}\|^2
\le\min\!\left\{1,\,
C_*a\left(E^{-1/4}+\frac w{\sqrt E}\right)\right\},
\quad a\ge1,\ E\ge2^{16},\ 0\le w\le E/2.
}
\tag{12}
\]

The constant \(C_*\) in (2) is fixed once the four profiles are fixed. In particular it contains no angular multiplicity, child count or radius dependence.

For \(w=E^{1/4}\), any \(a(E)=E^\alpha\) with \(0\le\alpha<1/4\) has observed squared norm at most \(2C_*E^{\alpha-1/4}\). More generally \(a=o(E^{1/4})\) gives vanishing observation on this band. A sufficiently small fixed multiple of \(E^{1/4}\) still gives a constant bound below one, but not decay. This is the radius range supplied by this multiplier estimate, not a proof that no stronger estimate is possible.

## Growing point residue and volume response

For any actual physical point energy \(E\), if present, take \(w=0\). The complete point residue obeys

\[
\boxed{
\|\chi_a\mathbf1_{\{E\}}(H)\chi_a\|
=\|\chi_a\mathbf1_{\{E\}}(H)\|^2
\le\min\{1,C_*aE^{-1/4}\}.
}
\tag{13}
\]

This bounds the operator norm on the entire possibly degenerate physical eigenspace. It does not require selecting an individual channel or eigenvector.

For \(z=E+i\zeta\), \(0<\zeta\le1\), split the full physical resolvent into the band of halfwidth \(E^{1/4}\) and its complement. Equation (12), the actual nonreal resolvent bound and the far-band distance give

\[
\boxed{
\|\chi_a(H-E-i\zeta)^{-1}\chi_a\|
\le\frac{4C_*}{\zeta}\min\{1,aE^{-1/4}\}.
}
\tag{14}
\]

The physical optical identity then yields the complete bulk column

\[
\boxed{
\|(H-E-i\zeta)^{-1}\chi_a\|
\le\frac{2\sqrt{C_*}}{\zeta}
\min\{1,\sqrt a\,E^{-1/8}\}.
}
\tag{15}
\]

Thus the fixed compact-residue and separate-volume gains persist on an explicitly growing observation region, with their actual radius cost. Both estimates still allow a physical pole and retain the inverse-height loss.

## Comparison with complete capture

The accepted complete point observation in \(E\in[M/2,M]\) uses the scale

\[
\widehat R_M=2^{4835}(1+M).
\tag{16}
\]

An observation cutoff containing that full region needs \(a\) of this order or larger. In particular,
\(\widehat R_M/E^{1/4}\ge2^{4835}E^{3/4}\).
Equations (12)--(15) then reduce to their trivial mass or resolvent bounds. No fixed-cutoff constant can be substituted at that radius.

The new conclusion is therefore a uniform growing-ball escape and residue estimate up to the \(E^{1/4}\) scale, with vanishing mass below that scale. It does not reach the established linear-energy capture radius, change the full captured point-state residue, or exclude a physical eigenstate. Extending the observation to that region still requires structure beyond this radial quartic-force bound.
