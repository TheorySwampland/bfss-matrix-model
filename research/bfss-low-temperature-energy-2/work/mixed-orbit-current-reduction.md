# Mixed orbit current reduction

The odd differential operator representing the mixed transverse orbital current has an exact physical-space reduction to a projected Dirac momentum minus the bounded fermionic cubic. This removes transverse position factors from that representation. Its leading kinetic symbol has no inverse-\(R\) factor, so the identity alone does not supply a mass-integrable bound.

The [entry](../ENTRY.md) was reread in full. Use the notation and the exact fermionic estimate of [regularized fermionic angular current](regularized-fermionic-angular-current.md). The full coordinate current is defined in [spectral center current](spectral-center-current.md).

## Odd mixed factor

Write \(x=X_1\), \(D_x=-i\operatorname{ad}_x\), and

\[
P_R=-D_x^2(R^2-D_x^2)^{-1},\qquad
J_R=D_x(R^2-D_x^2)^{-1},\qquad
\operatorname{div}P_R=-2B_R.
\]

For \(\zeta_\beta=v(X_1)\cdot\psi_\beta\), define

\[
\boxed{
K_\beta^{\rm tr}
=-\frac i8(J_R\psi_\beta)\cdot G^{\rm tr}.
}
\tag{1}
\]

The coefficient depends only on \(X_1\) and fermions, so it commutes with the transverse orbital generators. Since \(J_Rv=0\), the coefficient Majorana anticommutes with \(\zeta_\beta\). The mixed term in the Hermitian Gauss formula is therefore exactly

\[
\boxed{
T_R^{\rm tr}
=-\frac12\sum_{\beta=1}^{16}
[\zeta_\beta,K_\beta^{\rm tr}].
}
\tag{2}
\]

Unlike the fermionic \(K_\beta^{\rm F}\), (1) is an unbounded odd differential operator. Its appearance in (2) does not permit replacing its Duhamel norm by a bounded cubic norm.

## Projected Dirac identity

The distinguished-matrix orbital charge is

\[
G^{(1)}=D_xP_1.
\]

On physical vectors, \(G^{\rm tr}=-G^{(1)}-G^{\rm F}\), and \(J_RD_x=-P_R\). Since \(J_R^*=-J_R\), equation (1) gives, with momenta on the right,

\[
K_\beta^{\rm tr}
=\frac i8\psi_\beta\cdot P_RP_1
-\frac i8\psi_\beta\cdot J_RG^{\rm F}.
\tag{3}
\]

The fermionic odd operator is

\[
K_\beta^{\rm F}
=-\frac i{16}\sum_b
\{(J_R\psi_\beta)_b,G_b^{\rm F}\}.
\]

Its ordering correction is fixed by

\[
\sum_{b,d}(J_R)_{bd}[G_b^{\rm F},\psi_\beta^d]
=-2iB_R\cdot\psi_\beta.
\tag{4}
\]

Thus

\[
K_\beta^{\rm F}
=\frac i8\psi_\beta\cdot J_RG^{\rm F}
-\frac18B_R\cdot\psi_\beta.
\tag{5}
\]

Combining (3) and (5) proves the exact physical-space identity

\[
\boxed{
K_\beta^{\rm tr}+K_\beta^{\rm F}
=\frac i8\psi_\beta\cdot P_RP_1
-\frac18B_R\cdot\psi_\beta
=\frac i{16}\sum_a
\{P_1^a,(P_R\psi_\beta)_a\}.
}
\tag{6}
\]

The final equality uses \(\operatorname{div}P_R=-2B_R\). It retains the full divergence correction and is anti-Hermitian. Equations (2) and (6), together with the fermionic contact identity, reconstruct the full regularized angular/contact component.

For a real momentum symbol \(p\), the Hermitian principal coefficient obeys

\[
\left(\psi_\beta\cdot P_Rp\right)^2
=\frac12|P_Rp|^2I
\le\frac12|p|^2I.
\tag{7}
\]

This is a positive kinetic symbol bound without a transverse radius factor. There is no inverse-\(R\) factor in (7): \(P_R\) approaches the identity on sufficiently large root gaps. Controlling the full variable-coefficient differential square would additionally retain its lower-order terms. Neither a small projected kinetic moment nor a mass-integrable current bound follows from (6)–(7) alone.

## All-direction residual

For a coordinate \(i\), put

\[
A_i=-i\operatorname{ad}_{X_i},\qquad
J_i=A_i(R^2-A_i^2)^{-1},\qquad
G_i=A_iP_i,\qquad
\zeta_{i,\beta}=g(X_i)_0\cdot\psi_\beta.
\]

The mixed odd factor for that coordinate is

\[
K_{i,\beta}^{\rm orb}
=-\frac i8(J_i\psi_\beta)\cdot
\sum_{j\ne i}G_j.
\tag{8}
\]

Its transverse two-gamma current also has an exact ordinary-commutator representation,

\[
K_{\rm tr}^{(i)}
=-\frac12\sum_\beta[\zeta_{i,\beta},K_{i,\beta}^{\rm spin}],
\qquad
K_{i,\beta}^{\rm spin}
=\frac i8\sum_{j\ne i,\gamma}
(\Gamma^{ji})_{\gamma\beta}\,P_j\cdot\psi_\gamma.
\tag{9}
\]

Here \(P_j\) commutes with \(\zeta_{i,\beta}\) because \(j\ne i\). Using \(A_j^*=-A_j\), the two residual factors combine to

\[
\boxed{
K_{i,\beta}^{\rm res}
=K_{i,\beta}^{\rm orb}+K_{i,\beta}^{\rm spin}
=\frac i8\sum_{j\ne i}P_j\cdot
\left[
A_jJ_i\psi_\beta
+\sum_\gamma(\Gamma^{ji})_{\gamma\beta}\psi_\gamma
\right].
}
\tag{10}
\]

No ordering correction is omitted in (10). The momentum \(P_j\) does not differentiate \(J_i\), and the contracted divergence of \(A_j\) is zero by \(f_{aab}=0\). Consequently

\[
\sum_i(T_R^{{\rm tr},i}+K_{\rm tr}^{(i)})
=-\frac12\sum_{i,\beta}
[\zeta_{i,\beta},K_{i,\beta}^{\rm res}]
\tag{11}
\]

is the exact all-nine-direction residual.

The color-connection and spin-angular terms both remain in (10). This note does not claim that their sum vanishes or gains an inverse-\(R\) principal coefficient. A further actual-state estimate or a different full-configuration projection is required.
