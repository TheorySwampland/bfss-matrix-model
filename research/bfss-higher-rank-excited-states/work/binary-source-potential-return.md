# Binary source potential return

Date: 2026-10-22. Batch: 077. Status: the actual normal scalar potential does not preserve the degree-five/degree-seven radial kernel fiberwise. The full eigenfield equation supplies a forced second weighted observation, with an exact formula for its Gaussian average, endpoint conjugation, axis term, filter and Cauchy contributions. The observed pair can be reconstructed from two Euler derivatives of that forcing. No vanishing or relative absorption of the forcing is proved.

The unit [ENTRY](../ENTRY.md) was read in full. The source and pullback are exactly those of [source adjoint reduction](binary-source-adjoint-reduction.md). The scalar potential and ordered kinetic expression are equations (22)–(26) of [fixed-type crossing packet](fixed-type-crossing-packet.md#actual-shape-kinetic-energy). The companion [source radial closure](binary-source-radial-closure.md) derives the scalar radial intertwining and the flat tangential Hermite row. This note supplies their exact physical forcing, endpoint and axis terms. No old coefficient certificate was rerun.

## Actual normal potential

Use the original \(R,C,q\) shape coordinates, with \(s=|q|\), \(R_0=\sqrt2a_0\), and \(\chi=3/2\). Put

$$
a=R/\sqrt2,\qquad x=\sqrt{3/2}\,C,\qquad
r_\pm=\sqrt{(a\pm x)^2+\chi s^2}.
\tag{1}
$$

On the original regular chart \(a\pm x\) are bounded away from zero. The exact scalar potentials are

$$
V_P=2\sqrt2R,\qquad V_T=V_P+\delta,\qquad
V_D=V_P+2\delta,\qquad
\delta(R,C,s)=r_++r_--2a.
\tag{2}
$$

Thus

$$
\boxed{
s\partial_s\delta(R,C,s)
=\chi s^2(r_+^{-1}+r_-^{-1})>0
\quad(s>0).
}
\tag{3}
$$

There is a quadratic zero at \(s=0\). On fixed compact regular charts, \(s\partial_s\delta\) is comparable to \(s^2\).

Let \(\mathcal T=s\partial_s\) and define the actual radial constraint

$$
\mathscr D(a_5,a_7)=(\mathcal T-5)a_5+(\mathcal T+13)a_7.
\tag{4}
$$

For any scalar radial multiplier \(v\),

$$
\mathscr D(va_5,va_7)
=v\,\mathscr D(a_5,a_7)
+s v'(s)(a_5+a_7).
\tag{5}
$$

At each fixed \(R,C\), (3)–(5) show that simultaneous vanishing of \(\mathscr D a\) and \(\mathscr D(\delta a)\) forces \(a_5+a_7=0\), and then \(\mathscr D a=-18a_5=0\). Thus the fiberwise scalar potential does not preserve this kernel except at its zero pair. The original source, however, observes a fixed tangential Gaussian average, not a separate field at every \(R,C\). That distinction remains in the exact forcing below.

## Exact pulled-back equation

Retain the notation and original filter order of [the adjoint reduction](binary-source-adjoint-reduction.md#source-conditioned-return):

$$
A_c=V_h^*B_{\mathrm{eff}}V_h,\qquad
z=\mathfrak F_h^*V_h^*\mathcal J_2^*\mathcal E^*\psi,
\qquad
(A_c-\lambda)z=d_{\mathrm{src}}(\psi).
\tag{6}
$$

Here \(V_h=U_{\mathrm{nf}}T_\rho D_h(-\rho,0)\). The complete \(d_{\mathrm{src}}\) contains the actual tubular-filter/Cauchy source, the adjoint intertwining defect, the fixed-filter commutator and the nonlocal boundary pullback. In particular \(\chi(H_\Omega)\) is still the tubular Dirichlet filter; it has not been replaced by \(\chi(\lambda)\).

Equation (6) may first be read distributionally. When an \(L^2\) or differentiated estimate below is used, require the actual corresponding graph regularity of \(z\) and \(d_{\mathrm{src}}\). No \(L^2\) projection is applied to an arbitrary form-dual distribution.

Let \(H_{\mathrm{sc}}\) be the actual diagonal scalar expression on the retained occupations. Its \(T\) block is

$$
\begin{aligned}
H_{T,\mathrm{sc}}
&=K_q+K_{RC}+K_{\mathrm{ax}}
+\frac{6h^2}{R^2}+V_P+\delta,\\
K_q&=-\frac{h^2}{2}\Delta_q,\qquad
K_{RC}=\frac{p_R^2+p_C^2}{2},\\
K_{\mathrm{ax}}
&=\frac1{2R^2}\sum_{a=1}^{8}(Cp_{q_a}-q_ap_C)^2.
\end{aligned}
\tag{7}
$$

Define, without truncating it,

$$
\mathcal R_c=A_c-H_{\mathrm{sc}},
\qquad z_T=P_Tz.
\tag{8}
$$

The projection \(P_T\) here is the full original \(T\) occupation, with both orientations and all decorations, in the original fixed bundle identification. Connection terms of that identification remain in \(\mathcal R_c\). Consequently

$$
(H_{T,\mathrm{sc}}-\lambda)z_T
=P_Td_{\mathrm{src}}-P_T\mathcal R_c z.
\tag{9}
$$

Every coupling to another retained occupation remains in the second term. The actual physical fast complement remains in \(\mathcal J_2^*\), its exact Sylvester dressing and \(d_{\mathrm{src}}\), as specified in the preceding note.

## Endpoint conjugation

An exact decomposition of (8) avoids introducing a spurious time-\(\rho\) drift of the scalar generator. Let \(B_d\) be the exact generator of the original block-diagonal propagator \(D_h\), write \(D_-=D_h(-\rho,0)\), and put \(B_{\mathrm{nf}}=U_{\mathrm{nf}}^*B_{\mathrm{eff}}U_{\mathrm{nf}}\). Since \(D_-\) commutes with \(B_d\),

$$
\boxed{
\begin{aligned}
\mathcal R_c={}&B_d-H_{\mathrm{sc}}\\
&+D_-^*\left\{
T_\rho^*(B_{\mathrm{nf}}-B_d)T_\rho
+T_\rho^*B_dT_\rho-B_d
\right\}D_-.
\end{aligned}
}
\tag{10}
$$

All entries of \(B_{\mathrm{nf}}-B_d\), including higher occupations and the actual normal-form residual, remain in (10). The endpoint term itself is

$$
T_\rho^*B_dT_\rho-B_d
=\int_0^h e^{-tS_\rho}[B_d,S_\rho]e^{tS_\rho}\,dt.
\tag{11}
$$

On the original localized Cartesian graph class, \(S_\rho=O(\rho^{-1})\), its first two normal derivatives are \(O(\rho^{-2})\), \(O(\rho^{-3})\), and its support has \(s\asymp\rho\). The actual potential commutator in (11) uses the inverse-gap identity, so its scalar contribution is \(O(h\rho)\). The ordered kinetic contributions have sizes

$$
h^2\rho^{-2}p+h^3\rho^{-3};
\tag{12}
$$

matrix subprincipal commutators remain part of (11), with their original finite graph bounds. These estimates apply on that specified filtered graph class. They are not norm estimates for an arbitrary unfiltered physical eigenfield. In particular neither (10) nor (12) removes the term \(P_T\mathcal R_c z\) in (9). The block-diagonal evolution itself has produced no additional \(O(\rho)\) scalar-potential replacement.

## Forced weighted observation

For a fixed tangential test \(b(R,C)\), write

$$
G_bu(q)=\int\overline{b(R,C)}\,u(R,C,q)\,dR\,dC.
\tag{13}
$$

All contractions use the original fixed-type normalization and frame. Let \(g=g_{01,\sigma}\) be the original normalized even \(R\), odd \(C\) envelope, including its fixed chart cutoff, and \(\sigma=h^{2/3}\). Define

$$
w(q)=\kappa(q)G_gz_T(q),\quad
E_*=4a_0,\quad
\delta_0(s)=2\sqrt{a_0^2+\chi s^2}-2a_0.
\tag{14}
$$

Applying this exact average to (9) gives

$$
\boxed{
(K_q+\delta_0+E_*-\lambda)w
=F_\psi,
}
\tag{15}
$$

where the complete forcing is

$$
\begin{aligned}
F_\psi={}&
\kappa G_gP_Td_{\mathrm{src}}
-\kappa G_gP_T\mathcal R_c z
+[K_q,\kappa]G_gz_T\\
&-\kappa G_g\left\{
K_{RC}+K_{\mathrm{ax}}+\frac{6h^2}{R^2}
+V_P-E_*+\delta-\delta_0
\right\}z_T .
\end{aligned}
\tag{16}
$$

For example, \(G_gK_{RC}z_T=G_{K_{RC}g}z_T\) with the actual cutoff commutator included in \(K_{RC}g\). Also

$$
[K_q,\kappa]
=-h^2\nabla_q\kappa\cdot\nabla_q
-\frac{h^2}{2}\Delta_q\kappa.
\tag{17}
$$

This is a genuine normal collar term, not zero because the original packet was concentrated near the focus.

Let \(\mathcal O\) denote the original normal Fourier-angular radial extractor. Source-family invisibility gives \(\mathcal Ow=0\) at every radial momentum by the compact-support continuation already proved. The free normal kinetic term is multiplication by \(r^2/2\) under this extractor. Therefore (15) gives the exact second weighted row

$$
\boxed{\mathcal O(\delta_0w)=\mathcal O(F_\psi).}
\tag{18}
$$

The eigenvalue equation supplies the right side of (18); it does not make it vanish.

## Tangential potential spread

The actual potential is \(\delta(R,C,s)\), not \(\delta_0(s)\). Its Gaussian-average correction in (16) is

$$
E_\delta(q)=\kappa(q)G_g[(\delta-\delta_0)z_T](q).
\tag{19}
$$

On the original regular chart, the exact \(\delta\) is even in \(C\), vanishes at \(s=0\), and has

$$
\delta(R,C,s)-\delta_0(s)
=s^2\,O(|R-R_0|+C^2),
\tag{20}
$$

with the corresponding finitely differentiated Euler bounds. The original Gaussian/Hermite moments give

$$
\boxed{
\|s^{-2}E_\delta\|_{L^2(dq)}
\le C(\sigma+\sigma^2)\|z_T\|
\le Ch^{2/3}\|z_T\|.
}
\tag{21}
$$

The quotient at \(s=0\) is interpreted by the smooth extension in (20). For \(j\le2\), the same source-side estimate yields

$$
\|\mathcal T^j(s^{-2}E_\delta)\|
\le C_jh^{2/3}\sum_{m\le j}\|\mathcal T^m z_T\|,
\tag{22}
$$

on the actual common graph and fixed support. Derivatives of the original \(\kappa\) remain in its fixed constant.

Equivalently, the weighted observation for the actual potential satisfies

$$
\mathcal O\{\kappa G_g(\delta z_T)\}
=\mathcal O(F_\psi+E_\delta).
\tag{23}
$$

This records the noncommutation of Gaussian averaging with multiplication by the true \(R,C\)-dependent potential. Bounds (21)–(22) are operator bounds for this specific source test; they do not assert that an eigenfield has the localization of the prepared packet.

## Ordered axis contribution

The axis term in (16) also generates explicit unobserved Gaussian moments. Put

$$
D_C=\frac{Cp_C+p_CC}{2},\qquad
D_q=\frac{q\cdot p_q+p_q\cdot q}{2}.
\tag{24}
$$

Keeping all differential ordering in eight normal dimensions gives

$$
\boxed{
\sum_a(Cp_{q_a}-q_ap_C)^2
=C^2p_q^2+s^2p_C^2-2D_CD_q-4h^2.
}
\tag{25}
$$

Hence the exact contribution is

$$
\begin{aligned}
\kappa G_gK_{\mathrm{ax}}z_T
=\frac{\kappa}{2}\bigl\{&
p_q^2G_{R^{-2}C^2g}z_T
+s^2G_{R^{-2}p_C^2g}z_T\\
&-2D_qG_{R^{-2}D_Cg}z_T
-4h^2G_{R^{-2}g}z_T
\bigr\}.
\end{aligned}
\tag{26}
$$

The factor \(\kappa\) is outside the displayed normal derivatives, as it is in (16). The fixed source-side norms of the four tangential weights have respective sizes

$$
O(\sigma^2),\qquad O(h^2/\sigma^2),\qquad O(h),\qquad O(1).
\tag{27}
$$

Thus, on the common graph,

$$
\|\kappa G_gK_{\mathrm{ax}}z_T\|
\le C\left\{
\sigma^2\|p_q^2z_T\|
+\frac{h^2}{\sigma^2}\|s^2z_T\|
+h\|D_qz_T\|+h^2\|z_T\|
\right\}.
\tag{28}
$$

These terms are actual higher tangential moments and normal derivatives. In particular the \(s^2p_C^2\) row carries \(h^2/\sigma^2=h^{2/3}\), rather than vanishing under the original odd \(C\)-Hermite average. The flat tangential shape row \(G_{(K_{RC}+V_P-E_*)g}z_T\) contains the actual higher Hermite tests derived in [source radial closure](binary-source-radial-closure.md), including its original chart-cutoff commutator. That entire row is retained in (16).

## Observed pair reconstruction

Let

$$
a_l(s)=\int_{S^7}T_l(\omega)^*w(s\omega)\,d\omega,\qquad
f_l(s)=\int_{S^7}T_l(\omega)^*F_\psi(s\omega)\,d\omega,
\quad l=5,7.
\tag{29}
$$

The actual source kernel gives \(\mathscr D a=0\). Use the scalar closure proved in [the companion note](binary-source-radial-closure.md):

$$
L_l=s^{-2}(\mathcal T-l)(\mathcal T+l+6),
\qquad
\mathscr D\,\operatorname{diag}(L_5,L_7)
=s^{-2}(\mathcal T-7)(\mathcal T+11)\mathscr D.
\tag{30}
$$

Applying this scalar closure to (15), while retaining its actual forcing, yields

$$
\boxed{
\mathscr D(f_5,f_7)=k(s)(a_5+a_7),\qquad
k(s)=s\delta_0'(s)
=\frac{3s^2}{\sqrt{a_0^2+3s^2/2}}.
}
\tag{31}
$$

Thus the exact forced reconstruction is

$$
\begin{aligned}
b(s)&=k(s)^{-1}\mathscr D(f_5,f_7),\\
a_5(s)&=\frac1{18}(\mathcal T+13)b(s),\\
a_7(s)&=\frac1{18}(5-\mathcal T)b(s).
\end{aligned}
\tag{32}
$$

These formulas hold distributionally on \(s>0\) and in the corresponding graph norms when those derivatives are square integrable. They concern the two observed angular components only.

For a quantitative statement, define the Euler norm with radial measure \(s^7ds\),

$$
\|(f_5,f_7)\|_{H_{\mathcal T}^2}
=\sum_{l=5,7}\sum_{j=0}^2\|\mathcal T^jf_l\|_{L^2(s^7ds)}.
\tag{33}
$$

Since \(1\le\mathcal T\log k\le2\), (32) gives

$$
\boxed{
\|ka_5\|+\|ka_7\|
\le C\|(f_5,f_7)\|_{H_{\mathcal T}^2}.
}
\tag{34}
$$

On an annulus \(s_-\le s\le s_+\), the unweighted estimate costs at most \(C/k(s_-)\). Near the focus \(k(s)\asymp s^2\); that loss is explicit and is not replaced by a packet localization assertion for the unknown eigenfield.

If the complete forcing has \(\mathscr D(f_5,f_7)=0\), equations (31)–(32) force \(a_5=a_7=0\). The physical equation has not established this additional weighted annihilation. It instead identifies its exact right side through (16), including the unobserved higher Hermite moments, the complete \(\mathcal R_c z\), all original filter terms and the Cauchy pullback.

## Scope

The scalar normal potential breaks the radial kernel fiberwise, and the actual eigenfield equation produces the forced weighted row (18). The Gaussian average of the true potential contributes the explicit \(h^{2/3}s^2\) source-side row (19)–(22); the ordered axis term contributes (26). Equation (32) is a quantitative reconstruction of the observed pair from this complete forcing.

No relative estimate of the forcing by the observed pair, and no full local reconstruction of \(\psi\), is claimed. The complete physical complement and global threshold data remain in the exact pullback. Any further absorption argument must carry their actual energy- and \(h\)-dependent constants, together with the radial loss in (34).
