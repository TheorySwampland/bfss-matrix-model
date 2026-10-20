# Binary optical forcing reduction

Date: 2026-10-20. Batch: 068. Status: an exact optical contraction for the finite physical matching problem, its preservation under the actual high-boundary elimination, and an exact source overlap test for the original completed error. The finite incoming force acquires a unitary channel rotation. The completed source has not been shown to have a controlled incoming preimage. No growing-energy matching lower bound or nonzero BFSS obstruction is claimed. The unit [ENTRY](../ENTRY.md) was reread in full; no earlier coefficient certificate was rerun.

## Finite optical identity

Use the actual finite physical matching matrix from [finite core radiation](finite-core-radiation-matrix.md), with the complete interior pole space, threshold response, and high-boundary Schur lift retained:

$$
M=A-iT^*T,\qquad A=A^*,\qquad
\mathcal K=\ker M=\ker M^*=\ker A\cap\ker T.
\tag{1}
$$

All coordinate norms and adjoints are the physical finite ones. The last equality follows by taking the imaginary part of \(\langle x,Mx\rangle\), then the real equation. Thus \(\mathcal K^\perp\) reduces \(M\). Let \(M^\dagger\) be its inverse on that complement and zero on \(\mathcal K\). Define the complete open-channel response

$$
C=TM^\dagger T^*.
\tag{2}
$$

The inverse identity on \(\mathcal K^\perp\) gives both ordered forms

$$
\begin{aligned}
M^\dagger-M^{\dagger *}
&=2iM^{\dagger *}T^*TM^\dagger\\
&=2iM^\dagger T^*TM^{\dagger *}.
\end{aligned}
\tag{3}
$$

Consequently

$$
\boxed{
C-C^*=2iC^*C=2iCC^*,\qquad
S_{\mathrm f}=I+2iC\ \text{is unitary},\qquad
\|C\|\le1.
}
\tag{4}
$$

For example, the first identity gives \(S_{\mathrm f}^*S_{\mathrm f}=I\); the other order gives \(S_{\mathrm f}S_{\mathrm f}^*=I\). The contraction follows from \(C=(S_{\mathrm f}-I)/(2i)\). This estimate is independent of the dimension, the smallest nonzero singular value of \(M\), and the presence of \(\mathcal K\).

An exact incoming force \(b=T^*\alpha\) is orthogonal to \(\mathcal K\). The equation \(Mx=b\) is solvable and every solution has the same radiation:

$$
Tx=C\alpha,\qquad \|Tx\|\le\|\alpha\|.
\tag{5}
$$

Only the forcing range is being controlled. Equation (4) is not a bound for \(TM^\dagger\) on all finite forcing vectors.

## Actual high-boundary elimination

Keep the notation and exact physical form spaces of [matched collar transmission](matched-collar-transmission.md):

$$
\begin{gathered}
\widehat M=\widehat H-iR^*R,\qquad
\Pi=P_L\oplus I_Z,\qquad Q=I-\Pi,\\
G=Q\widehat H Q>0,\qquad
D=Q\widehat M Q=G-iQR^*RQ,\\
\mathcal L_H=\Pi-G^{-1}Q\widehat H\Pi,\qquad
F=R\mathcal L_H,\qquad
K=RQG^{-1}QR^*\ge0 .
\end{gathered}
\tag{6}
$$

The entire pole space \(Z\) lies in \(\Pi\); \(Q\) contains boundary coordinates only. The high inverse acts between the actual form dual and form domain. For an inhomogeneous augmented force \(\widehat b\), the exact elimination is

$$
\begin{aligned}
\mathcal R&=\Pi-\Pi\widehat M QD^{-1}Q,\\
b&=\mathcal R\widehat b,\qquad Mx=b,\\
z&=\mathcal Lx+QD^{-1}Q\widehat b .
\end{aligned}
\tag{7}
$$

Thus the source reduction uses \(\mathcal R\), not just the low projection. The homogeneous radiation matrix is \(T=R\mathcal L=(I-iK)^{-1}F\).

The resolvent algebra gives

$$
D^{-1}QR^*=G^{-1}QR^*(I-iK)^{-1}.
\tag{8}
$$

Substituting (8) into (7) proves the source identity

$$
\boxed{
\mathcal RR^*
=F^*(I-iK)^{-1}
=T^*U_K,\qquad
U_K=(I+iK)(I-iK)^{-1}.
}
\tag{9}
$$

Because \(K\) is self-adjoint, \(U_K\) is unitary. In particular a complete incoming force remains exactly in \(\operatorname{Ran}T^*\) after elimination, with the same norm of its channel coefficient. No bound for \(K\) is needed.

The inhomogeneous high reconstruction also radiates. For \(\widehat b=R^*\alpha\), its amplitude is

$$
RQD^{-1}QR^*\alpha=K(I-iK)^{-1}\alpha.
\tag{10}
$$

Combining (5), (9), and (10), the complete response \(\widehat C\alpha=Rz\) obeys

$$
\widehat C
=CU_K+K(I-iK)^{-1},\qquad
I+2i\widehat C=S_{\mathrm f}U_K.
\tag{11}
$$

The right side is unitary, so

$$
\boxed{\|\widehat C\|\le1.}
\tag{12}
$$

This retains both the finite solution and the high particular solution. Omitting the latter would lose the exact complete scattering identity. Equations (9)–(12) are algebraic statements in the flux convention \(\widehat M=\widehat H-iR^*R\). When the physical incoming Green layer has an additional fixed factor, that factor multiplies \(\alpha\) throughout.

## Residual force

On a regular real-energy chart, or on \(\mathcal K^\perp\) for a compatible source, write an actual reduced force as

$$
b=T^*\alpha+r,\qquad r\perp\mathcal K.
\tag{13}
$$

Its finite outgoing response satisfies

$$
\begin{aligned}
TM^\dagger b&=C\alpha+TM^\dagger r,\\
\|TM^\dagger r\|^2
&=\operatorname{Im}\langle r,M^\dagger r\rangle .
\end{aligned}
\tag{14}
$$

The second equality follows directly from (3), with the inner product conjugate-linear in its first entry. It identifies the actual scalar residual response that must be estimated. A small Euclidean norm of \(r\) does not control this expression without more information about the physical matrix and source.

There is a useful exact extension: if one constructs

$$
b=T^*\alpha+Mz
\tag{15}
$$

with independently controlled \(\alpha\) and \(Tz\), then

$$
\|TM^\dagger b\|\le\|\alpha\|+\|Tz\|.
\tag{16}
$$

Choosing \(z=M^\dagger b\) formally does not provide such a construction. Equations (13)–(16) specify a sufficient source criterion; they do not assert it for the binary completed error.

## Original completed source

Keep the original preparation \(J_0(0)f_h\), all four retained histories, and the exact wave operator \(W_h\). The [static terminal position](binary-static-terminal-position.md) result concerns the actual globally filtered physical error

$$
e_{0,h}
=\chi(H_h)\bigl(W_ha_{\mathrm{out},h}-J_0(0)f_h\bigr),
\qquad
\|e_{0,h}\|+\|\rho e_{0,h}\|\le Ch^5.
\tag{17}
$$

The right hand side of the forced matching problem is obtained by applying the exact inhomogeneous reduction to this entire vector. Denote it by \(b_{e_0}(E)\). It includes the forced interior regular solution, all pole coordinates, the forced exterior solution, and the high source reduction (7). It is not replaced by the spectral jump of an exterior-only source.

There is a coordinate-independent exact test at an actual matching kernel. Let \(n\in\ker M(E)\), and let \(\psi_n=\Psi_E n\) be its square-integrable physical reconstruction. For any admissible physical source \(q\), the complete Green identity for the forced reduction gives

$$
\boxed{
\langle n,b_q(E)\rangle=\langle\psi_n,q\rangle .
}
\tag{18}
$$

One way to verify (18) is to retain the forced Dirichlet particular solutions before Schur elimination. Their conormal sources pair with the homogeneous kernel field by Green's identity; their interior pole row supplies the pole-space pairing. After elimination the left high lift equals the right one on \(\ker M\), since that lift has zero radiation. Thus the high-boundary source term in (7) is retained in precisely the same pairing. Equivalently, in the exact source reconstruction \(R^+q=K_{\mathrm{reg}}q+\Psi M^{-1}b_q\), the finite residual of \(K_{\mathrm{reg}}q\) is \(q-\mathcal J^*b_q\); testing against \(\psi_n\) yields (18).

The range of the exact channel wave operator is absolutely continuous and hence orthogonal to every \(\psi_n\). Functional calculus then gives, for this unchanged completed source,

$$
\boxed{
\langle n,b_{e_0}(E)\rangle
=-\chi(E)\langle\psi_n,J_0(0)f_h\rangle.
}
\tag{19}
$$

The known error estimate implies the quantitative upper bound

$$
\bigl|\chi(E)\langle\psi_n,J_0(0)f_h\rangle\bigr|
\le Ch^5\|\psi_n\|.
\tag{20}
$$

It does not imply zero overlap. An exact representation of either form (13) with \(r=0\), or (15), would require the left side of (19) to vanish for every actual kernel vector. The coherent terminal completion does not establish this: the wave part is already orthogonal to the kernel, so the original prepared endpoint remains in (19).

No existence of a positive-energy BFSS eigenstate, or nonzero overlap with one, is asserted here. Equation (19) is an actual source identity and an exact obstruction test, not an evaluated obstruction. Even a nonzero value would obstruct this particular compatible incoming-force representation; it would not by itself obstruct the radiating boundary value, whose genuine point-state residue is nonradiating.

## Compact response and scope

The [compact response factor](binary-compact-response-factor.md) retains the whole source in (17) and gives

$$
\Gamma_W^\Pi(E)e_{0,h}
=\Gamma_{\mathrm{ext}}^\Pi(E)(\eta_\infty e_{0,h})
-C_h(E)^*R_{H_h}^+(E)e_{0,h},
\qquad
\|\Gamma_{\mathrm{ext}}^\Pi(E)(\eta_\infty e_{0,h})\|
\le Ch^{9/2}.
\tag{21}
$$

At an actual point-state pole the complete last product is retained; the separate resolvent is not bounded there. Replacing it by \(M^\dagger b_{e_0}\) without deriving the regular part and the pole cancellation would not follow from (4). In particular an unproved weighted bound for a separately projected source cannot be inserted into (21).

The complete-boundary version of the incoming-range test, its shared principal-value conormal remainder, and its temporal endpoint identity already appear in [source return dwell](binary-source-return-dwell.md), equations (21a)–(21h) and (20)–(21). The new source algebra here shows exactly how that complete incoming range survives finite high-boundary elimination, including its unitary channel rotation and high particular radiation. The completed-source overlap (19) shows why the optical hypothesis does not follow merely from the terminal replacement or the weighted norm in (17).

The estimate (4) is uniform under arbitrary changes in the finite dimension and therefore remains available at the physical energies corresponding to the original semiclassical scaling. To obtain a growing-energy conclusion for the original source still requires a controlled construction of (15), a quantitative bound for the actual residual response in (14), or another bound for the compact product in (21). None is supplied by the optical identity alone. The source, cap, and wave operator have not been changed.
