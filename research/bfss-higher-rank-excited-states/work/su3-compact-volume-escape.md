# SU(3) compact volume escape

Date: 2026-10-25. Batch: 099. A radial positive-commutator estimate for the full physical Hamiltonian gives a new bound on its compact spectral measure. In a physical energy band of width \(E^{1/4}\), the squared norm observed by any fixed compact cutoff is \(O(E^{-1/4})\). Consequently the actual separate compact-volume resolvent is \(O(E^{-1/4}/\zeta)\), and its trace on the unit sphere is \(O(E^{1/4}/\zeta)\). The same mechanism bounds the full normalized boundary matching inverse, hence every completed low inverse, by \(O(E^{3/4}/\zeta)\). These bounds include every physical point and continuous branch and retain the inverse-height loss.

The research [entry](../ENTRY.md) was read fully, together with the current section of [status](../STATUS.md). The physical normalization and polynomial bounds are those of [core residue](su3-retained-core-residue.md). The exact full boundary inverse is the one used in [completed pole column](su3-completed-pole-column.md). The companion [sector volume response](su3-sector-volume-response.md) applies the new separate-volume estimate to the existing propagating and turning sources. The constants below depend on the fixed spatial cutoffs and are not numerically evaluated. These new deductions await independent review.

## Full physical spectral band

Use the complete nonnegative SU(3) physical Hamiltonian in its ambient Cartesian realization,

\[
H=-\frac12\Delta+V+F,\qquad
V\ge0,\quad V(X)\le\rho^4,\quad \|F(X)\|\le28\rho,
\qquad \rho=|X|,\quad X\in\mathbb R^{72}.
\tag{1}
\]

The scalar potential is homogeneous of degree four and the Hermitian Clifford potential is homogeneous of degree one:

\[
X\cdot\nabla V=4V,\qquad X\cdot\nabla F=F.
\tag{2}
\]

All operations below preserve the physical gauge constraint and the complete Clifford carrier.

Fix a real smooth compact gauge-invariant cutoff \(0\le\chi\le1\), with support in a ball of fixed radius \(a\). Radial cutoffs suffice for every application below. Let

\[
P_{E,w}=\mathbf1_{[E-w,E+w]}(H),\qquad
0\le w\le E/2,\qquad
u=P_{E,w}u,\qquad f=(H-E)u.
\tag{3}
\]

This is a spectral band of the full physical Hamiltonian, not a core Dirichlet band or a selected radiation channel. In particular \(\|f\|\le w\|u\|\), and all possible physical atoms in that interval remain.

## A bounded radial escape field

Choose a fixed smooth radial function \(b(r)\), equal to \(r\) on \(r\le2a+2\), nondecreasing, and constant outside a larger fixed ball. Let \(\theta\) be a nonnegative cutoff equal to one below one and zero above two. For \(R\) larger than this fixed ball, define

\[
v_R(X)=b(\rho)\theta(\rho/R)\frac{X}{\rho},
\qquad
A_R=\frac12(v_R\cdot p+p\cdot v_R),
\quad p=-i\nabla.
\tag{4}
\]

The field is smooth at the origin because \(b(r)=r\) there. Its magnitude and the magnitude of its divergence are bounded independently of \(R\). Its symmetric derivative obeys

\[
Dv_R\ge
\mathbf1_{\{\rho\le2a+2\}}I
-\frac{C_a}{R}\mathbf1_{\{R\le\rho\le2R\}}I,
\qquad
\|\Delta\operatorname{div}v_R\|_\infty\le C_a.
\tag{5}
\]

Inside the outer cutoff, the radial and tangential eigenvalues are \(b'(\rho)\) and \(b(\rho)/\rho\), both nonnegative. The only negative derivative comes from the final taper at radius \(R\).

The actual commutator identity is

\[
\langle u,i[H,A_R]u\rangle
=\int\langle\nabla u,Dv_R\nabla u\rangle
-\frac14\langle u,\Delta\operatorname{div}v_R\,u\rangle
-\langle u,(v_R\cdot\nabla V+v_R\cdot\nabla F)u\rangle.
\tag{6}
\]

Equation (2) is useful because the vector field is radial. On its support, \(|v_R\cdot\nabla V|\le C_aR^3\) and \(\|v_R\cdot\nabla F\|\le C_a\). Thus

\[
\begin{aligned}
\langle u,i[H,A_R]u\rangle
\ge {}&\|\nabla u\|_{\rho\le2a+2}^2\\
&-\frac{C_a}{R}\|\nabla u\|_{R\le\rho\le2R}^2
-C_a(1+R^3)\|u\|^2.
\end{aligned}
\tag{7}
\]

The quartic force and the entire Yukawa force are retained in this lower bound.

## Local kinetic control without a global kinetic assumption

Let \(\eta_R\) equal one on \(\rho\le2R\), vanish outside \(\rho\le3R\), and satisfy \(|\nabla\eta_R|\le C/R\). The physical localized energy identity gives

\[
q_H[\eta_Ru]
=E\|\eta_Ru\|^2+
\operatorname{Re}\langle\eta_R^2u,f\rangle
+\frac12\|\nabla\eta_R\,u\|^2.
\tag{8}
\]

Using \(V\ge0\) and \(F\ge-28\rho\), rather than assuming that \(H\) controls the global kinetic energy, yields

\[
\|\nabla u\|_{\rho\le2R}^2
\le C(E+w+R+R^{-2})\|u\|^2.
\tag{9}
\]

Take \(R=E^{1/4}\), with \(E\) large enough that \(R\) contains the fixed ball used in (4). Since \(w\le E/2\), equations (4) and (9) imply \(\|A_Ru\|\le C_a\sqrt E\,\|u\|\). The scalar \(E\langle u,A_Ru\rangle\) is real, so

\[
|\langle u,i[H,A_R]u\rangle|
\le2\|f\|\,\|A_Ru\|
\le C_aw\sqrt E\,\|u\|^2.
\tag{10}
\]

Combining (7), (9) and (10) proves

\[
\boxed{
\|\nabla u\|_{\rho\le2a+2}^2
\le C_a(E^{3/4}+w\sqrt E)\|u\|^2.
}
\tag{11}
\]

The two exterior error scales are \(E/R\) and \(R^3\); the choice \(R=E^{1/4}\) balances them. No behavior of the field outside the compact multiplier support is prescribed.

The calculation is first an integration-by-parts identity for smooth physical vectors. Spectral-band vectors lie in \(D(H)\), and local elliptic regularity and compactly supported approximation extend it to (3). Every derivative in (6)--(11) is localized before being estimated.

## Actual compact spectral measure

Apply the fixed-cutoff version of (8) to \(\chi u\). The physical matrix potential is bounded on its fixed support, and (11) controls its kinetic term. Consequently

\[
E\|\chi u\|^2
\le C_\chi\|\nabla u\|_{\rho\le2a+2}^2
+C_\chi(1+w)\|u\|^2.
\tag{12}
\]

This proves the new full physical observation estimate

\[
\boxed{
\|\chi P_{E,w}\|^2
\le C_\chi\left(E^{-1/4}+\frac w{\sqrt E}\right).
}
\tag{13}
\]

In particular, for the physical band

\[
P_E=\mathbf1_{[E-E^{1/4},E+E^{1/4}]}(H),
\qquad
\|\chi P_E\|^2\le C_\chi E^{-1/4}.
\tag{14}
\]

This is an operator norm bound for arbitrary coherent vectors in the full band. Its constant does not count physical eigenvalues, child channels, angular multiplicities or Clifford components. An actual point eigenspace at \(E\), if present, satisfies the same compact-mass bound. Its existence is not excluded.

## Separate compact-volume resolvent

Let \(R_H(z)=(H-z)^{-1}\), with \(z=E+i\zeta\), \(0<\zeta\le1\). For any two fixed compact physical cutoffs \(\chi_1,\chi_2\), split the actual resolvent with \(P_E\) from (14). The near-band and far-band pieces obey

\[
\begin{aligned}
\|\chi_1R_H(z)P_E\chi_2\|
&\le\frac1\zeta\|\chi_1P_E\|\,\|P_E\chi_2\|
\le C_{\chi_1,\chi_2}\frac{E^{-1/4}}{\zeta},\\
\|\chi_1R_H(z)(1-P_E)\chi_2\|
&\le C_{\chi_1,\chi_2}E^{-1/4}.
\end{aligned}
\tag{15}
\]

The second line only uses the distance \(E^{1/4}\) from the actual spectral parameter to the complementary physical spectral band. There is no assumption that the near band contains no atom.

Thus the literal separate-volume response satisfies

\[
\boxed{
\|\chi_1R_H(E+i\zeta)\chi_2\|
\le C_{\chi_1,\chi_2}\frac{E^{-1/4}}{\zeta}.
}
\tag{16}
\]

For a single real compact cutoff, the exact optical identity \((R_H\chi)^*(R_H\chi)=\zeta^{-1}\chi\,\operatorname{Im}R_H\,\chi\) also gives the complete bulk response bound

\[
\boxed{
\|R_H(E+i\zeta)\chi\|
\le C_\chi\frac{E^{-1/8}}{\zeta}.
}
\tag{17}
\]

Equation (16) is not a statement about a cancelling sum of boundary and volume sources. It estimates every \(L^2\) volume source in the stated fixed support by its own norm.

## Unit-sphere trace of the separate response

Let \(\tau\) be the physical trace on \(\Sigma=S^{71}\), and write \(\Gamma=A_\Sigma^{1/2}\tau\), where \(A_\Sigma=(1-\Delta_\Sigma)^{1/2}\). Choose fixed nested cutoffs around \(\Sigma\), with the outer one denoted by \(\chi_0\). For \(u=R_H(z)\chi f\), equation (16) gives \(\|\chi_0u\|\le C_\chi E^{-1/4}\zeta^{-1}\|f\|\). The fixed local energy identity and the ordinary \(H^1\)-to-\(H^{1/2}\) trace estimate imply

\[
\|\Gamma u\|^2
\le C\left[E\|\chi_0u\|^2+\|\chi_0u\|\,\|f\|\right].
\tag{18}
\]

The matrix potential and every cutoff derivative are bounded on these fixed collars. Therefore

\[
\boxed{
\|\Gamma R_H(E+i\zeta)\chi\|
\le C_\chi\frac{E^{1/4}}{\zeta}.
}
\tag{19}
\]

This controls all boundary degrees of the actual response to the compact source, including every return from the full exterior.

## Entire completed boundary inverse

The same compact-band argument controls the full boundary observation of \(P_E\). For \(u=P_Eu\), equation (14) and a fixed local energy identity near \(\Sigma\) give

\[
\boxed{\|\Gamma P_E\|^2\le CE^{3/4}.}
\tag{20}
\]

Indeed the local \(L^2\) mass contributes \(E\cdot E^{-1/4}\), while the band residual has norm at most \(E^{1/4}\|u\|\) and gives a lower-order term.

The full physical matching map and its normalized inverse are

\[
\mathcal M(z)=\Lambda_\Omega(z)+\Lambda_{\rm ext}(z),
\qquad
\mathsf M(z)=A_\Sigma^{-1/2}\mathcal M(z)A_\Sigma^{-1/2},
\qquad
\mathsf M(z)^{-1}=\Gamma R_H(z)\Gamma^*.
\tag{21}
\]

The last identity is in the actual physical form-dual sense. The fixed trace bound makes \(\Gamma(H+1)^{-1/2}\) bounded.

For the near physical band, equation (20) gives \(\|\Gamma R_H(z)P_E\Gamma^*\|\le CE^{3/4}/\zeta\). For the complementary band,

\[
\sup_{\substack{t\ge0\\ |t-E|\ge E^{1/4}}}
\frac{1+t}{|t-E-i\zeta|}
\le1+\frac{E+1}{E^{1/4}}
\le CE^{3/4}.
\tag{22}
\]

Factoring through the fixed physical form trace on both sides proves

\[
\boxed{
\|\mathsf M(E+i\zeta)^{-1}\|
\le C\frac{E^{3/4}}{\zeta}.
}
\tag{23}
\]

This estimates the whole normalized boundary inverse, including the low residue complement.

For any accepted high-degree cut with invertible high block, let \(S_L(z)\) be the exact completed low Schur operator. The physical block inverse identity gives

\[
\boxed{
S_L(z)^{-1}=P_L\mathsf M(z)^{-1}P_L,
\qquad
\|S_L(E+i\zeta)^{-1}\|
\le C\frac{E^{3/4}}{\zeta}.
}
\tag{24}
\]

The constant is independent of \(L\). In particular this applies to the cut near the turning point established in batch 098, with all its high-mediated and exterior returns retained.

## Scope at the active height

For \(E\in[M/2,M]\) and the unchanged active height \(\zeta_M=2^{-19500}\sqrt M(1+M)^{-5}\), equation (16) is \(O(M^{17/4})\), and the entire completed low inverse in (24) is \(O(M^{21/4})\), with fixed-cutoff constants. The energy gain is real, but these estimates still allow a physical pole with a compact residue of size \(O(E^{-1/4})\).

The compact source norms in (16)--(19) do not require derivative bounds on the source. They therefore apply to the existing fixed-support propagating and shrinking turning sources; their consequences are recorded in the companion note.

All spatial cutoffs in the spectral observation are fixed as \(E\) grows. Their constants do not justify replacing them by the energy-growing radius used in complete point-state capture. The proof supplies no radiation lower bound, no point-spectrum exclusion, and no real-axis inverse. Its new controlled quantities are the separate physical compact-volume response, its full boundary trace, and the entire nonreal completed low matching inverse with the improved energy power.
