# SU(3) propagating boundary frame

Date: 2026-10-25. Batch: 097. An explicit physical Cauchy lift gives a surjective core-conormal frame on every spherical boundary degree satisfying \(\ell+35\le\sqrt E\), uniformly at all sufficiently high real energies. The actual core spectral band of halfwidth \(2^{16}\sqrt E\) covers this entire boundary sector, with a controlled right inverse and a Lorentzian-weighted frame lower bound. Its full residue complement has at most one tenth of its squared norm in that sector. The same lift also bounds the completed matching inverse on pure sources in this whole sector, including every exterior branch and the full high return. The inverse-height loss remains.

The research [entry](../ENTRY.md) was read fully, together with the current section of [status](../STATUS.md). The actual physical normalization and the quasimode Rellich identity are those of [neighboring conormal band](su3-neighboring-conormal-band.md). The completed matching operator is that of [completed pole column](su3-completed-pole-column.md). The companion [Cauchy source flux](su3-cauchy-source-flux.md) identifies the literal volume source and its incoming/outgoing cancellation. The estimates below concern actual boundary coverage and actual completed inverse components. They do not assume core level spacing or absence of any physical point branch. These new deductions await independent review.

## An actual compact Cauchy lift

On the physical unit ball let

\[
H_{\Omega,D}=H_0+W,\qquad H_0=-\Delta/2,\qquad
W=V+F,\quad 0\le V\le1,\quad \|F\|\le28.
\tag{1}
\]

Let \(\Pi_E\) be the boundary projection onto all full spherical degrees \(\ell+35\le\sqrt E\), with the complete physical gauge and Clifford constraints retained. Initially take \(E\ge2^{16}\). For each admitted degree, put

\[
c_\ell=(\ell+35)^2-\frac14,\qquad
k_\ell(r)^2=2E-\frac{c_\ell}{r^2},
\qquad \frac34\le r\le1.
\tag{2}
\]

The radial unitary transformation is \(u(r,\omega)=r^{-71/2}v(r)h_\ell(\omega)\). On this collar \(k_\ell(r)^2\ge2E/9\). Solve the real scalar equation

\[
v_\ell''+k_\ell^2v_\ell=0,\qquad
v_\ell(1)=0,\quad v_\ell'(1)=2.
\tag{3}
\]

Its energy satisfies \((|v_\ell'|^2+k_\ell^2|v_\ell|^2)'=(k_\ell^2)'|v_\ell|^2\ge0\). Consequently, throughout the collar,

\[
|v_\ell'|\le2,\qquad |v_\ell|\le\frac{3\sqrt2}{\sqrt E}.
\tag{4}
\]

Choose a real cutoff \(\chi\) that vanishes below \(3/4\), equals one above \(7/8\), and has \(|\chi'|\le16\), \(|\chi''|\le512\). A rescaled quintic cutoff supplies these bounds. Define the actual core map

\[
\mathcal J_Eh
=r^{-71/2}\chi(r)\sum_{\ell+35\le\sqrt E}
v_\ell(r)h_\ell(\omega),
\qquad
f_E=(H_{\Omega,D}-E)\mathcal J_E.
\tag{5}
\]

The cutoff is flat at the inner end and the trace at \(r=1\) is zero, so this map takes values in the actual Dirichlet operator domain. Its conormal is exactly \(B\mathcal J_Eh=h\), with \(B=\partial_n/2\).

Orthogonality of the angular components and (4) give

\[
\boxed{
\|\mathcal J_E\|\le\frac3{\sqrt E},\qquad
\|f_E\|\le32,\qquad
B\mathcal J_E=\Pi_E,\qquad
q_{H_{\Omega,D}}[\mathcal J_Eh]\le10\|h\|^2.
}
\tag{6}
\]

For the source bound, the transformed free residual is \(-\chi'v_\ell'-\chi''v_\ell/2\), supported in an interval of length \(1/8\). Its norm is below \(13\) when \(E\ge2^{16}\). The actual matrix potential contributes \(W\mathcal J_E\), with norm below one. The constant \(32\) is a convenient envelope. Finally \(q_{H_{\Omega,D}}[\mathcal J_Eh]=E\|\mathcal J_Eh\|^2+\operatorname{Re}\langle\mathcal J_Eh,f_Eh\rangle\le10\|h\|^2\). Thus the full physical potential is kept in the source; the free radial equation has not replaced the physical operator.

## Projection into an actual core interval

Set

\[
A_0=2^{16},\qquad E\ge2^{34},\qquad
I_E=[E-A_0\sqrt E,E+A_0\sqrt E],\qquad
\mathsf P_I=\mathbf1_{I_E}(H_{\Omega,D}).
\tag{7}
\]

This interval lies in \([E/2,3E/2]\). The spectral theorem applied to the actual residual in (6) gives, for \(w=(1-\mathsf P_I)\mathcal J_Eh\),

\[
\|w\|\le\frac{32}{A_0\sqrt E}\|h\|,\qquad
\|(H_{\Omega,D}-E)w\|\le32\|h\|.
\tag{8}
\]

These estimates require no information about the locations or multiplicities of the core levels.

Write \(n=\|w\|\), \(b=\|(H_{\Omega,D}-E)w\|\). The actual energy identity and the quasimode Rellich identity imply

\[
\begin{aligned}
\|\nabla w\|^2&\le2(E+28)n^2+2nb,\\
\|Bw\|^2&\le(E+42)n^2+37nb+b\|\nabla w\|.
\end{aligned}
\tag{9}
\]

Since \(\sqrt E\ge2A_0\), equations (8)--(9) yield \(\|\nabla w\|\le72A_0^{-1}\|h\|\), and hence

\[
\boxed{
\|B(1-\mathsf P_I)\mathcal J_E\|^2
\le\frac{20992}{A_0^2}+\frac{2304}{A_0}
<\frac1{16}.
}
\tag{10}
\]

The conormal error is controlled on the whole boundary, including its component outside \(\Pi_E\).

The actual finite-dimensional map

\[
\mathcal T_E=\Pi_EB\mathsf P_I\mathcal J_E\big|_{\operatorname{Ran}\Pi_E}
\tag{11}
\]

therefore satisfies \(\|\mathcal T_E-1\|\le1/4\) and \(\|\mathcal T_E^{-1}\|\le4/3\). Define

\[
\mathcal R_E^{\,0}
=\mathsf P_I\mathcal J_E\mathcal T_E^{-1}.
\tag{12}
\]

It is a right inverse of the projected actual conormal map, with

\[
\boxed{\begin{aligned}
\Pi_EB\mathcal R_E^{\,0}&=\Pi_E,\\
\|\mathcal R_E^{\,0}\|&\le4E^{-1/2},\\
\|(H_{\Omega,D}-E)\mathcal R_E^{\,0}\|&\le128/3,\\
\|(1-\Pi_E)B\mathcal R_E^{\,0}\|&\le1/3.
\end{aligned}}
\tag{13}
\]

This proves actual coverage of every admitted boundary component by the stated core interval. It is a quantitative surjectivity result obtained from the physical Cauchy source, rather than from a count of eigenvalues.

## A complete frame on the boundary sector

Use the normalized trace space generated by \(A_\Sigma=(1-\Delta_\Sigma)^{1/2}\). Let \(P_L\) be the low boundary degree cut of the completed matching construction, with \(L>\sqrt E\), and put

\[
C_I=P_LA_\Sigma^{-1/2}B|_{\operatorname{Ran}\mathsf P_I},
\qquad
\Lambda_I=H_{\Omega,D}|_{\operatorname{Ran}\mathsf P_I},
\qquad
\mathcal R_E=\mathcal R_E^{\,0}A_\Sigma^{1/2}\Pi_E.
\tag{14}
\]

On \(\Pi_E\), the frequency of \(A_\Sigma\) is at most \(\sqrt E\). Equations (13)--(14) give

\[
\boxed{\begin{aligned}
\Pi_EC_I\mathcal R_E&=\Pi_E,\\
\|\mathcal R_E\|&\le4E^{-1/4},\\
\|(\Lambda_I-E)\mathcal R_E\|&\le(128/3)E^{1/4}.
\end{aligned}}
\tag{15}
\]

Moreover,

\[
C_I\mathcal R_E=\Pi_E+\mathcal G_E,\qquad
\Pi_E\mathcal G_E=0,\qquad
\|\mathcal G_E\|\le1/3.
\tag{16}
\]

For the last bound, the factor \(A_\Sigma^{-1/2}\) on an output degree outside \(\Pi_E\), combined with \(A_\Sigma^{1/2}\) on an input inside it, has norm ratio at most one. The physical conormal error in (13) therefore remains bounded by \(1/3\) after normalization.

The actual boundary-space frame consequently obeys

\[
\boxed{
\Pi_E C_IC_I^*\Pi_E\ge\frac{\sqrt E}{16}\Pi_E.
}
\tag{17}
\]

In particular this covers all physical multiplicities in the specified boundary sector. The source space may be redundant; no injectivity of the broad band is needed.

There is also a Lorentzian-weighted completeness estimate. Let \(Z_{E,\zeta}=[1+(\Lambda_I-E)^2/\zeta^2]^{-1/2}\), \(0<\zeta\le1\). The two concrete bounds in (15) imply

\[
\|Z_{E,\zeta}^{-1}\mathcal R_E\|^2
\le16E^{-1/2}+\left(\frac{128}{3}\right)^2\frac{\sqrt E}{\zeta^2}
\le\frac{2^{12}\sqrt E}{\zeta^2}.
\tag{18}
\]

Since \(\Pi_EC_IZ_{E,\zeta}(Z_{E,\zeta}^{-1}\mathcal R_E)=\Pi_E\), it follows that

\[
\boxed{
\Pi_E\left[
\sum_{\lambda\in I_E}
\frac{\zeta^2}{(\lambda-E)^2+\zeta^2}C_\lambda C_\lambda^*
\right]\Pi_E
\ge\frac{\zeta^2}{2^{12}\sqrt E}\Pi_E.
}
\tag{19}
\]

The sum contains the full actual degenerate eigenspace at each level. The estimate has no level-spacing premise and no factor involving the number of levels.

For a vector \(x\) in the full low boundary space that is orthogonal to \(\operatorname{Ran}C_I\), equation (16) gives \(\Pi_Ex=-\mathcal G_E^*(1-\Pi_E)x\). Thus

\[
\boxed{
C_I^*x=0
\quad\Longrightarrow\quad
\|\Pi_Ex\|^2\le\frac1{10}\|x\|^2.
}
\tag{20}
\]

The broad core conormal band therefore controls a definite part of the previous residue complement. Its remaining complement is concentrated outside the stated strictly propagating sector.

## A pure boundary source in the completed inverse

The original Cauchy lift, before spectral projection, also controls an actual inverse component on pure boundary sources. Let \(H\) be the full physical Hamiltonian, let \(R_H(z)=(H-z)^{-1}\), and set \(z=E+i\zeta\). Define bulk maps by zero extension:

\[
G_E=\operatorname{ext}_0\mathcal J_EA_\Sigma^{1/2}\Pi_E,
\qquad
F_E=\operatorname{ext}_0 f_EA_\Sigma^{1/2}\Pi_E,
\qquad
\mathcal B_E=\tau^*A_\Sigma^{1/2}\Pi_E.
\tag{21}
\]

The literal physical identity is

\[
(H-E)G_E=F_E+\mathcal B_E\quad\text{in }\mathcal V^*,
\qquad \mathcal V=D((H+1)^{1/2}).
\tag{22}
\]

In particular \(G_E\) has zero boundary trace. The maps \(F_E\) and \(G_E\) are genuine bulk \(L^2\) maps; \(\mathcal B_E\) is a surface form-dual map. Equations (6) and (21) give

\[
\|G_E\|\le3E^{-1/4},\qquad
q_H[G_E]\le10\sqrt E,\qquad
\|G_E\|_{\mathcal V}\le5E^{1/4},\qquad
\|F_E\|\le32E^{1/4}.
\tag{23}
\]

Let \(S_L(z)\) be the completed low matching operator, with every high-frequency return retained. Choose its accepted cutoff with \(M=2E\); then all sources in \(\Pi_E\) lie in its low space. The exact complete physical response is

\[
R_H(z)\mathcal B_E
=\frac{H-E}{H-E-i\zeta}G_E-R_H(z)F_E.
\tag{24}
\]

The first term is a physical form contraction. With \(T\ge1\) the fixed trace constant, the actual \(L^2\)-to-form spectral estimate gives

\[
\boxed{
\|S_L(E+i\zeta)^{-1}\Pi_E\|
\le2^8T\,\frac{E^{3/4}}{\zeta}.
}
\tag{25}
\]

This is the entire low boundary output of a pure source in \(\Pi_E\). There is no residual source in another boundary sector to be estimated separately. Equation (24) uses the full physical resolvent, so all exterior point and continuous branches and every complementary output remain present.

The corresponding genuine range Schur inverse has a stronger energy power. Since \(G_E\) has zero trace, \(G_E^*F_E=G_E^*(H-E)G_E\) is Hermitian. Expanding (22) in form pairings gives the exact compact-source identity

\[
\begin{aligned}
\Pi_E S_L(z)^{-1}\Pi_E
&=-G_E^*F_E+i\zeta G_E^*G_E\\
&\quad +(F_E^*-i\zeta G_E^*)R_H(z)(F_E-i\zeta G_E).
\end{aligned}
\tag{26}
\]

The two analytic factors in the last line have the displayed signs; they are not an adjoint pair at the same \(z\). From (23), \(\|G_E^*F_E\|\le96\) and \(\|F_E-i\zeta G_E\|\le35E^{1/4}\), with the same bound for the left factor. Hence

\[
\boxed{
\|\Pi_E S_L(E+i\zeta)^{-1}\Pi_E\|
\le2^{11}\frac{\sqrt E}{\zeta}.
}
\tag{27}
\]

If \(\mathfrak S_{\Pi_E}\) denotes the actual Schur operator obtained by eliminating the entire low complement of \(\Pi_E\), after the high space has already been eliminated, its inverse is exactly the compression in (27). The complementary compression is invertible at nonreal energy by strict dissipation; no quantitative estimate for its inverse is assumed.

## Active height and remaining physical return

All estimates above hold at every real \(E\ge2^{34}\), including energies strictly between core levels. At the unchanged active height for \(M=2E\), equations (25)--(27) give a pure-sector full-column bound \(O(E^{21/4})\) and a genuine sector Schur-inverse bound \(O(E^5)\). They retain their explicit \(1/\zeta\) loss and do not provide the required full small-height matching estimate.

The new conclusions are actual boundary-sector completeness, its Lorentzian-weighted form (19), the complement localization (20), and inverse bounds for pure sources throughout that sector. The remaining boundary frequencies include the part approaching glancing and all higher directions. No assertion identifies their response with the already controlled sector.

The companion flux calculation explains a further limitation of the source construction. The lift is a standing radial field with equal opposite flux. Its boundary source and its literal compact volume residual have opposite on-shell coefficients. Their combined response is small, but the separate physical volume response in (24) can still carry a point or continuous spectral contribution. Thus the complete conormal frame supplies actual observability with the stated Lorentzian weights, while a height-independent exterior radiation estimate remains unresolved.
