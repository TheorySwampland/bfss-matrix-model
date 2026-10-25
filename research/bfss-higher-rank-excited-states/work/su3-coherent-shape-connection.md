# SU(3) coherent shape connection

Date: 2026-10-25. Batch: 103. Status: the exact full-chart shape-current identity on the single physical valley, its explicit remaining connection, and a derivative-free dual source requirement for incompatible chart data. The [entry](../ENTRY.md) was read fully. The [shrinking chart join](su3-shrinking-valley-chart-join.md) is used as an accepted geometric input. No inverse or radiation estimate is claimed.

## Physical field and chart compatibility

Keep the [shrinking valley source](su3-shrinking-valley-source.md), including its unchanged active height:

\[
\begin{gathered}
R=2^{800}p,\qquad
a=2^{-388}\sqrt{\log(2p)/p},\qquad
\Omega_{\rm v}=\{\rho<3R\}\cup\{q<3a\},\\
z=E+i\zeta_M,\qquad
u=r_{\rm v}bR_H(z)f,\qquad
(H_{\rm v}^D-z)u=f_{\rm v}
:=r_{\rm v}\bigl(b+[H,b]R_H(z)\bigr)f .
\end{gathered}
\tag{1}
\]

The identities below are first proved on the compact physical differential core and extend in the indicated form or distribution sense. The physical Dirichlet domain is unchanged. No self-adjoint first-order boundary realization is selected.

On the exterior part \(\rho>3R\), the accepted chart join makes all fixed fast and potential gates constant. Only the original normalized binary and regular shape weights remain. Write

\[
e=\binom{\chi_b}{\chi_r}
=\binom{\cos\theta}{\sin\theta},\qquad
n=\binom{-\sin\theta}{\cos\theta},\qquad
0\le\theta\le\pi/2.
\tag{2}
\]

Let \(U_b,U_r\) be the complete local physical coordinate unitaries, including their exact positive density and full Clifford gauge action. Their transition is \(\mathcal T_{br}=U_bU_r^{-1}\). They retain every fast variable and the complete child. For compatible chart data \(w_j=U_j(\chi_j u)\), pull both rows to one physical representation; the resulting vector is exactly \(eu\). In a binary coordinate representation the same condition is
\(\mathcal T_{br}w_r=\chi_rU_bu\), \(w_b=\chi_bU_bu\), with each physical multiplier in its actual coordinate placement. The transition is not replaced by the identity.

The existing raw-weight bounds and denominator floor from the [physical cover](su3-numerical-physical-cover.md) give

\[
|D\theta|\le2^{35}\rho^{-1},\qquad
\|D^2\theta\|_{\rm F}\le2^{74}\rho^{-2},\qquad
|\Delta\theta|\le2^{78}\rho^{-2}.
\tag{3}
\]

Indeed \(\theta=\operatorname{atan2}(\phi_r,\phi_b)\), the raw vector has norm at least \(1/4\), its first and second collective derivative bounds are \(2^{33}/\rho\) and \(2^{71}/\rho^2\), and the first two derivative norms of the angle are \(D^{-1}\) and \(D^{-2}\). These are consequences of the accepted cover constants, with no new denominator construction. There is no factor \(q\) in (3): the shape weights already vary on commuting tuples.

## Exact current and connection

Define the scalar differential operator and multiplier

\[
T_\theta=D\theta\cdot\nabla+\tfrac12\Delta\theta,
\qquad
W_\theta=\tfrac12|D\theta|^2,
\qquad T_\theta^*=-T_\theta .
\tag{4}
\]

The adjoint identity holds on compactly supported physical fields, and then distributionally. Since the potential is a multiplication operator, direct differentiation gives the complete Hamiltonian shape-source vector

\[
\boxed{
\binom{[H,\chi_b]u}{[H,\chi_r]u}
=eW_\theta u-nT_\theta u,
\qquad
e^{\mathsf T}\binom{[H,\chi_b]u}{[H,\chi_r]u}
=W_\theta u .
}
\tag{5}
\]

Thus the first-derivative terms cancel exactly after compatible reconstruction. The positive IMS multiplier \(W_\theta\) remains. It cannot be discarded from the diagonal chart equation. The complete first-order term has become the normal row component \(-T_\theta u\); estimating its two original entries separately loses this identity.

For any physical supercharge \(Q\), put \(c_\theta=[Q,\theta]\). Its actual symbol satisfies \(c_\theta^2=-W_\theta\), and the charge-source version is

\[
\binom{[Q,\chi_b]u}{[Q,\chi_r]u}=n c_\theta u,
\qquad
e^{\mathsf T}\binom{[Q,\chi_b]u}{[Q,\chi_r]u}=0,
\qquad
\{Q,c_\theta\}=[H,\theta]=-T_\theta .
\tag{6}
\]

All Clifford factors are retained in (6). The last equality uses \(Q^2=H\) on the physical differential core.

Let \(\mathsf J=\begin{psmallmatrix}0&-1\\1&0\end{psmallmatrix}\). The explicit row connection is

\[
\begin{aligned}
\mathcal D_i&=\partial_i-\mathsf J\,\partial_i\theta,
&\mathcal D_i(eu)&=e\,\partial_i u,\\
Q_{\rm conn}&=QI_2-\mathsf Jc_\theta,
&Q_{\rm conn}(eu)&=eQu,\\
H_{\rm conn}
&=HI_2+\mathsf JT_\theta+W_\theta I_2
=-\tfrac12\sum_i\mathcal D_i^2+(V+F)I_2,
&H_{\rm conn}(eu)&=eHu .
\end{aligned}
\tag{7}
\]

This is an exact local differential identity for the complete coordinate rows. It retains both the first-order connection and its scalar square. Conjugating (7) by the actual block coordinate unitaries gives the same identity in the binary and regular charts. The full child does not need to be commuting outside the overlap, since the connection is supported where the two weights change.

Equivalently, rotate the ordinary diagonal physical expression into the adapted row basis \((e,n)\). Its exact matrix is

\[
\boxed{
(e,n)^{\mathsf T}(HI_2-z)(e,n)
=
\begin{pmatrix}
H-z+W_\theta&T_\theta\\
-T_\theta&H-z+W_\theta
\end{pmatrix}.
}
\tag{8}
\]

For the compatible solution in (1), the adapted source is
\((f_{\rm v}+W_\theta u,-T_\theta u)\). These two companion terms are exactly what (7) transports into the single physical source \(f_{\rm v}\). The cancellation therefore requires the connection or, equivalently, these compatible source companions.

## Reduced source for incompatible data

Now allow arbitrary complete chart fields \(w_b,w_r\), pull them to the common physical representation, and write
\[
\widehat w=\binom{U_b^{-1}w_b}{U_r^{-1}w_r}
=e u_{\rm rec}+n v,\qquad
u_{\rm rec}=e^{\mathsf T}\widehat w,\quad
v=n^{\mathsf T}\widehat w .
\]
The field \(v\) is the exact compatibility defect. If their pulled-back row equations have residual \(\mathfrak r\),
\((HI_2-z)\widehat w=e f_{\rm v}+\mathfrak r\), then (8) gives the useful reduced source identity

\[
\boxed{
(H-z)u_{\rm rec}
=f_{\rm v}
+\underbrace{e^{\mathsf T}\mathfrak r-W_\theta u_{\rm rec}}_{\mathfrak r_{\rm coh}}
-T_\theta v .
}
\tag{9}
\]

It is the coherent residual \(\mathfrak r_{\rm coh}\), together with the connection applied to the compatibility defect, that must be controlled. For the actual field in (1), \(v=0\) and \(\mathfrak r_{\rm coh}=0\) exactly. Neither conclusion follows for independently chosen binary and regular responses.

On an overlap annulus with \(\rho\ge L\), (3) gives the literal strong source bounds

\[
\|T_\theta v\|
\le2^{35}L^{-1}\|\nabla v\|
+2^{77}L^{-2}\|v\|,
\qquad
\|W_\theta u_{\rm rec}\|
\le2^{69}L^{-2}\|u_{\rm rec}\|.
\tag{10}
\]

There is also a derivative-free requirement for a weak source. On the padded annular patch define the test norm
\(\|\varphi\|_{\mathcal Y_L}^2=\|\nabla\varphi\|^2+L^{-2}\|\varphi\|^2\), with compact physical tests and its closure. By \(T_\theta^*=-T_\theta\),

\[
\boxed{
\|T_\theta v\|_{\mathcal Y_L^*}
\le2^{78}L^{-1}\|v\|,
\qquad
\|(H-z)u_{\rm rec}-f_{\rm v}\|_{\mathcal Y_L^*}
\le\|\mathfrak r_{\rm coh}\|_{\mathcal Y_L^*}
+2^{78}L^{-1}\|v\|.
}
\tag{11}
\]

No derivative of the mismatch field is required in (11). This identifies a concrete source space; an estimate for the physical response in the corresponding spaces is still required. A small coefficient in (10) or (11) alone does not estimate a resolvent at the very small height in (1).

The accepted chart comparison can pay the error caused by an approximate coordinate identification in a local weak source norm. In a padded overlap \(\mathcal P\) with \(L<r<5L\), let \(\mathcal P_{L,q_0}=\mathcal P\cap\{q<q_0\}\), where \(0<q_0\le3a\). Define \(\mathcal Y_{L,q_0}\) as the closure of compact physical tests supported in \(\mathcal P_{L,q_0}\), using the same test norm as \(\mathcal Y_L\). Replacing only \(\mathcal T_{br}\) by the common coordinate identity changes \(v\) locally by \(\delta v=\chi_b(\mathcal T_{br}-I)w_r\). The complete-coordinate estimate and the adjoint argument of (11), now using only these local tests, give

\[
\begin{aligned}
\|\delta v\|_{L^2(\mathcal P_{L,q_0})}
&\le2^{84}q_0^2
\bigl(L^{-1}\|\nabla w_r\|+L^{-2}\|w_r\|\bigr),\\
\|T_\theta\delta v\|_{\mathcal Y_{L,q_0}^*}
&\le2^{162}q_0^2
\bigl(L^{-2}\|\nabla w_r\|+L^{-3}\|w_r\|\bigr).
\end{aligned}
\tag{12}
\]

The norms on the right of (12) are taken on the full padded input patch. The first derivative is the full flat-coordinate derivative from the accepted chart estimate; it can be replaced by its stated physical form bound. The second line is a local distributional source estimate against tests compactly supported where \(q<q_0\). No sharp \(q\)-cut is inserted, and no boundary commutator is omitted. It does not assume a second derivative or an unrestricted \(L^2\) translation estimate. Actual weights remain in their physical placement. This only controls the coordinate-identification part of a mismatch; the mismatch between two independently propagated chart fields remains in (9).

## Single physical valley

The core and all other original rows are retained in the single valley. For the unchanged complete partition \(\tau\), \(\tau^{\mathsf T}\tau=1\), the same algebra reads

\[
\tau^{\mathsf T}[Q,\tau]=0,\qquad
\tau^{\mathsf T}[H,\tau]=\tfrac12|D\tau|^2,\qquad
\mathcal K_i=(\partial_i\tau)\tau^{\mathsf T}
-\tau(\partial_i\tau)^{\mathsf T},\qquad
(\partial_i-\mathcal K_i)(\tau u)=\tau\,\partial_i u .
\tag{13}
\]

This preserves the full core, all ordinary labels, the entire child and the physical Dirichlet domain. The two-row formula (7) supplies the explicit regular/binary shape part of this connection on the exterior. No normal-boundary source estimate is repeated, and no separate product-channel inverse is inserted. The contribution here is the exact compatible cancellation and the residual source requirement (9)–(12); the complete joined valley response remains to be estimated.
