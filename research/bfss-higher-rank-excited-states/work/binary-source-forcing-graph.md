# Binary source forcing graph

Date: 2026-10-22. Batch: 078. Status: an exact tangential compression places every component parallel to the original Gaussian in the scalar reference, leaving only orthogonal tangential return rows. The actual spectral filter supplies a semiclassical elliptic graph, whose conversion to the required Euler graph loses powers of \(h\). A test in the range of the exact physical adjoint pullback shows that the first orthogonal Hermite row cannot be absorbed by the observed row using those graph bounds alone. The test is not an eigenvector and does not exclude cancellation among the complete eigenfield forcing terms.

The unit [ENTRY](../ENTRY.md) was read in full. All original operators and filters are those of [source adjoint reduction](binary-source-adjoint-reduction.md) and [source potential return](binary-source-potential-return.md). The scalar radial closure and the uncut Hermite calculation are in [source radial closure](binary-source-radial-closure.md). No old certificate was rerun.

## Exact tangential compression

Keep the original real normalized tangential envelope \(g=g_{01,\sigma}\), with \(\sigma=h^{2/3}\) and its original fixed chart cutoff. Use

$$
G_bz(q)=\int\overline{b(R,C)}z(R,C,q)\,dR\,dC,
\qquad w=\kappa G_gz_T.
\tag{1}
$$

Here \(z\) is the actual adjoint pullback, \((A_c-\lambda)z=d_{\mathrm{src}}\), and \(\mathcal R_c=A_c-H_{\mathrm{sc}}\), exactly as in the preceding note. Introduce the actual scalar expectations

$$
\begin{aligned}
e_g&=\langle g,(K_{RC}+V_P)g\rangle,
&r_g&=(K_{RC}+V_P-e_g)g,\\
\mu_1&=\langle g,R^{-2}C^2g\rangle,
&b_1&=R^{-2}C^2g-\mu_1g,\\
\mu_2&=\langle g,R^{-2}p_C^2g\rangle,
&b_2&=R^{-2}p_C^2g-\mu_2g,\\
\mu_4&=\langle g,R^{-2}g\rangle,
&b_4&=R^{-2}g-\mu_4g,\\
b_3&=R^{-2}D_Cg.
\end{aligned}
\tag{2}
$$

All four \(b_j\) and \(r_g\) are orthogonal to \(g\). For \(b_3\), integration by parts gives \(\langle g,R^{-2}D_Cg\rangle=0\) exactly because \(g\) is real and \(R^{-2}\) is independent of \(C\). Also \(\mu_1,\mu_2,\mu_4\ge0\); in particular \(\mu_2=\|R^{-1}p_Cg\|^2\).

Absorb the exact Gaussian mean of the actual potential:

$$
\delta_g(s)=\langle g,\delta(R,C,s)g\rangle,\qquad
b_\delta(R,C;s)=(\delta(R,C,s)-\delta_g(s))g(R,C).
\tag{3}
$$

Thus \(\langle g,b_\delta(s)\rangle=0\) for each \(s\). No value of \(R\) or \(C\) has been frozen in (3).

The full equation now has the exact scalar reference

$$
\boxed{
\left[
(1+\mu_1)K_q+\delta_g(s)+\frac{\mu_2}{2}s^2
+e_g+4h^2\mu_4-\lambda
\right]w=F_\perp,
}
\tag{4}
$$

where

$$
\begin{aligned}
F_\perp={}&
\kappa G_gP_Td_{\mathrm{src}}
-\kappa G_gP_T\mathcal R_cz
+(1+\mu_1)[K_q,\kappa]G_gz_T\\
&-\kappa G_{r_g}z_T-\kappa G_{b_\delta(s)}z_T\\
&-\frac{\kappa}{2}
\left[p_q^2G_{b_1}z_T+s^2G_{b_2}z_T
-2D_qG_{b_3}z_T\right]
-4h^2\kappa G_{b_4}z_T.
\end{aligned}
\tag{5}
$$

The factor \(\kappa\) remains outside the displayed normal derivatives. The modified normal collar coefficient follows from
\(\kappa p_q^2G_gz_T=p_q^2w-[p_q^2,\kappa]G_gz_T\).
The constant \(4h^2\mu_4\) combines the original density \(6h^2/R^2\) with the ordered axis contribution \(-2h^2/R^2\).

Equation (5) retains the whole \(d_{\mathrm{src}}\), the exact endpoint and higher-occupation term \(\mathcal R_cz\), and every physical complement and nonlocal tubular-filter contribution inside them. Only the exactly parallel tangential rows have moved to the left side.

## Positive compressed potential

Let \(\mathsf T=s\partial_s\). The actual splitting satisfies

$$
s\partial_s\delta(R,C,s)
=\frac32s^2(r_+^{-1}+r_-^{-1})>0,
\qquad
r_\pm=\sqrt{(R/\sqrt2\pm\sqrt{3/2}C)^2+\frac32s^2}.
\tag{6}
$$

Consequently

$$
k_g(s)=s\delta_g'(s)+\mu_2s^2>0
\quad(s>0),\qquad
1\le\frac{\mathsf Tk_g}{k_g}\le2.
\tag{7}
$$

The logarithmic bound follows by positive averaging of the corresponding bound for each summand \(s^2/r_\pm\), and then adding the positive \(s^2\) term. On the fixed normal support, \(k_g(s)\asymp s^2\), uniformly for small \(h\).

The original kernel still gives \(\mathscr Da=0\), with \(\mathscr D=(\mathsf T-5,\mathsf T+13)\). The constant kinetic multiplier \(1+\mu_1\) preserves the exact radial intertwining. If \(f_\perp\) is the actual degree-five/degree-seven pair of (5), then

$$
\mathscr Df_\perp=k_g(a_5+a_7).
\tag{8}
$$

Thus the scalar reconstruction from the preceding batch applies with \(k_g\), and with only the orthogonal rows in (5) remaining as forcing.

## Exact row norm

The definitions in (2) give exact variance identities, for example

$$
\begin{aligned}
\|b_1\|^2&=\|R^{-2}C^2g\|^2-\mu_1^2,\\
\|b_2\|^2&=\|R^{-2}p_C^2g\|^2-\mu_2^2,\\
\|b_3\|^2&=\|R^{-2}D_Cg\|^2,\\
\|b_4\|^2&=\|R^{-2}g\|^2-\mu_4^2.
\end{aligned}
\tag{9}
$$

For the actual Gaussian/first-Hermite profile, its fixed cutoff changes the uncut moment formulas by \(O(h^N)\) for every fixed \(N\), including the explicit cutoff derivative terms. With \(R_0=\sqrt2a_0\), these identities give

| Row | Leading norm |
| --- | --- |
| \(r_g\) | \(\displaystyle \frac{3}{\sqrt2}h^{2/3}+O(h^\infty)\) |
| \(b_1\) | \(\displaystyle \sqrt{\frac32}\frac{\sigma^2}{R_0^2}(1+O(\sigma))\) |
| \(b_2\) | \(\displaystyle \sqrt{\frac32}\frac{h^2}{\sigma^2R_0^2}(1+O(\sigma))\) |
| \(b_3\) | \(\displaystyle \sqrt{\frac32}\frac{h}{R_0^2}(1+O(\sigma))\) |
| \(b_4\) | \(\displaystyle \sqrt2\frac{\sigma}{R_0^3}(1+O(\sigma))\) |

In particular

$$
e_g=4a_0+h^{2/3}+O(h^\infty),\quad
\mu_1=\frac{3\sigma^2}{2R_0^2}(1+O(\sigma^2)),\quad
\mu_2=\frac{3h^2}{2\sigma^2R_0^2}(1+O(\sigma^2)).
\tag{10}
$$

The exact \(r_g\), not merely its leading uncut combination, is used below.

For the potential row, its exact squared norm is

$$
\|b_\delta(s)\|^2
=\langle g,\delta(R,C,s)^2g\rangle-\delta_g(s)^2.
\tag{11}
$$

Write \(r_0(s)=\sqrt{a_0^2+3s^2/2}\). Taylor expansion against the actual even \(R\)-Gaussian and odd \(C\)-Hermite density gives

$$
\begin{aligned}
\delta_g(s)-\delta_0(s)
&=\frac{15}{4}\,
\frac{\sigma^2s^2}{r_0(s)^3}
+O(\sigma^4s^2)+O(h^\infty)s^2,\\
\|b_\delta(s)\|
&=\sigma\left(1-\frac{a_0}{r_0(s)}\right)
+O(\sigma^3s^2)+O(h^\infty)s^2.
\end{aligned}
\tag{12}
$$

Here \(\delta_0=2r_0-2a_0\). The first coefficient uses
\(\mathbb E(R-R_0)^2=\sigma^2/2\), \(\mathbb EC^2=3\sigma^2/2\),
\(\delta_{RR}=(3/2)s^2/r_0^3\), and \(\delta_{CC}=(9/2)s^2/r_0^3\).
The leading variance is the linear \(R\) term. These estimates hold with the finite Euler derivatives used below on the fixed regular support. In particular the orthogonal potential row has size \(O(\sigma s^2)\), while its mean correction is only \(O(\sigma^2s^2)\).

## What the filter controls

Let

$$
\mathcal K_h=\mathcal E\mathcal J_2V_h\mathfrak F_h,
\qquad z=\mathcal K_h^*\psi.
\tag{13}
$$

The actual adjoint contains
\(\phi(B_{\mathrm{eff}})W_{\mathrm{dress}}^*\chi(H_\Omega)\mathcal E^*\).
The compact retained energy filter bounds one graph of \(B_{\mathrm{eff}}\). Since
\(B_{\mathrm{eff}}=B_2+K\), with the actual bounded \(K=O(h^2)\), local semiclassical ellipticity of the finite retained differential operator \(B_2\) gives one local \(H_h^2\) graph.

The original fixed phase-space factors and \(U_{\mathrm{nf}}\) preserve this local graph. The block propagator preserves its corresponding energy graph. The shrinking endpoint also preserves this finite graph: its differentiated coefficients enter with the semiclassical factors \(h^2\rho^{-2}\) and \(h^3\rho^{-3}\), which are bounded for \(\rho=h^{5/16}\). Hence on fixed nested original interior cutoffs,

$$
\|z\|_{H_h^2,\mathrm{loc}}\le C\|\psi\|.
\tag{14}
$$

This uses retained ellipticity after the actual adjoint energy filter. It does not bound the full physical kinetic energy by the global BFSS energy, replace the tubular filter by a scalar, or omit its complementary dressing. The constants concern the fixed original tube and filter margins. The boundedness of \(K\) alone does not similarly prove arbitrarily many uniform higher retained graphs; those require their own actual operator estimates.

On \(s\asymp\rho\), normal Euler derivatives instead satisfy

$$
\|\mathsf T^j u\|
\le C_j\sum_{m\le j}
\left(\frac{\rho}{h}\right)^m\|p_q^m u\|,
\qquad j\le2,
\tag{15}
$$

with a slightly larger annular cutoff on the right. Derivatives of that cutoff are included. Thus the second Euler graph costs \((\rho/h)^2=h^{-11/8}\), even when the semiclassical graph in (14) is bounded.

This loss is already visible in the actual original normal shell. With the original radial half-density \(a_h(r)\),

$$
\begin{aligned}
\|\mathsf T_qF_h\|
&=\|(r\partial_r+9/2)a_h\|
=\frac{\nu}{\sqrt{2h}}+O(1),\\
\|\mathsf T_q^2F_h\|
&=\|(r\partial_r+9/2)^2a_h\|
=\frac{\sqrt3\,\nu^2}{2h}+O(h^{-1/2}).
\end{aligned}
\tag{16}
$$

The fixed normal-position cutoff changes these estimates by an arbitrarily high power of \(h\). Formula (16) follows directly from the exact semiclassical Fourier transform of \(q\cdot\partial_q\); no alternative normal packet has been used.

## Required forcing graph

The radial reconstruction needs
\(\|s^{-2}\mathscr Df_\perp\|+\|s^{-2}\mathsf T\mathscr Df_\perp\|\).
For a row of unweighted size \(h^{2/3}\), (15) yields on \(s\asymp\rho\)

$$
h^{2/3}\rho^{-2}
\left(\frac{\rho}{h}\right)^2
=h^{-4/3}.
\tag{17}
$$

The coefficient \(h^{1/24}=h^{2/3}\rho^{-2}\) accounts only for the zero-derivative row. It is not the coefficient of the forcing graph actually required by the reconstruction.

For precision, let \(M_j\) denote the actual local semiclassical normal graph of \(z_T\) through order \(j\), on a slightly larger annulus and with the fixed tangential support. Applying (15) to the exact orthogonal rows of (5) gives the following valid graph budgets at \(\rho=h^{5/16}\):

| Orthogonal row | Contribution to the required weighted forcing graph |
| --- | --- |
| \(G_{r_g}z_T\) | \(C h^{-4/3}M_2\) |
| \(p_q^2G_{b_1}z_T\) | \(C h^{-2/3}M_4\) |
| \(s^2G_{b_2}z_T\) | \(C h^{-17/24}M_2\) |
| \(D_qG_{b_3}z_T\) | \(C h^{-11/16}M_3\) |
| \(h^2G_{b_4}z_T\) | \(C h^{2/3}M_2\) |
| \(G_{b_\delta(s)}z_T\) | \(C h^{-17/24}M_2\) |

These are upper bounds with the actual derivative norms shown, not claims that the rows attain them on an eigenvector. In particular the first axis row requires \(M_4\), which (14) alone does not supply. The remaining part

$$
\kappa G_gP_Td_{\mathrm{src}}
-\kappa G_gP_T\mathcal R_cz
+(1+\mu_1)[K_q,\kappa]G_gz_T
\tag{18}
$$

must retain its own complete weighted Euler graph. The actual physical collar, nonlocal filter tail, higher occupation and complementary terms in (18) have not been replaced by any packet-localization estimate.

Thus even assuming bounded \(M_4\) would leave negative powers of \(h\) in the available absolute graph estimate. None of these estimates is relative to the measured pair \((a_5,a_7)\).

## Actual pullback test

There is a concrete obstruction to absorbing the first orthogonal row by the observed row using these graph bounds alone. Define

$$
c_h=\|r_g\|=\frac3{\sqrt2}h^{2/3}+O(h^\infty),
\qquad \eta_h=r_g/c_h.
\tag{19}
$$

Then \(\|\eta_h\|=1\) and \(\langle g,\eta_h\rangle=0\) exactly. The vector \(\eta_h\) is fixed by the actual shape Hamiltonian and original Gaussian, rather than chosen from an arbitrary family. It is the finite higher-Hermite combination from the preceding batch plus the retained original cutoff derivative. Its \(C\)-parity is the same odd parity as \(g\).

Use the original normal shell, angular coefficient, normal cutoff, physical type and Weyl lift to form the normalized contact coefficient

$$
f_h=\eta_h\otimes F_h^{\mathrm{orig,cut}}.
\tag{20}
$$

This is a graph test, not a replacement for the prepared source. It has the same fixed phase-space and energy margins and the same finite Cartesian graph bounds needed for the original filters. Changing the tangential factor to this fixed finite Hermite combination does not move the limiting energy.

The actual reconstruction Gram and the fixed plateau comparison give

$$
\|\mathcal K_h^*\mathcal K_hf_h-f_h\|\le Ch^2.
\tag{21}
$$

Here is the operator content of this step. The actual
\(\mathcal J_2^*\mathcal J_2=\phi(B_{\mathrm{eff}})^2+O(h^4)\).
Every original phase-space cutoff is equal to one microlocally on the finite Hermite test with the original shell. Its separated tail has arbitrarily high fixed order. For the exact retained energy filter, smooth functional calculus compares \(B_{\mathrm{eff}}\) with its differential \(B_2\) by \(O(h^2)\), retaining the complete bounded virtual correction. The strict original energy margins and the same finite source moment estimates give the plateau action on this test and its unitary endpoint images. The same argument applies in the reversed order to the adjoint fixed filters. Finally the original zero extension is isometric on the tube Hilbert space. These facts prove (21) with every factor of \(\mathcal K_h\) retained.

Take a genuine physical vector and its genuine adjoint pullback,

$$
\psi_h=\frac{\mathcal K_hf_h}{\|\mathcal K_hf_h\|},
\qquad
z_h=\mathcal K_h^*\psi_h=f_h+O(h^2).
\tag{22}
$$

All its physical symmetry conditions are the original ones. Equations (19)–(22) imply

$$
\boxed{
\|\kappa G_gz_h\|\le Ch^2,\qquad
\|\kappa G_{r_g}z_h\|
=\frac3{\sqrt2}h^{2/3}+o(h^{2/3}).
}
\tag{23}
$$

The second statement keeps the actual normal cutoff; its additional action on the original localized shell changes its norm by \(O(h^\infty)\). The selected degree-five/degree-seven pair of this second row also has a fixed nonzero fraction of its norm, because the original normal shell contains exactly those two nonzero angular lines.

Consequently a bound of this orthogonal row by the observed row, uniformly on the actual pullback graph, would require a constant at least \(c h^{-4/3}\), or would fail outright if the observed row vanished. Spectral filtering and finite graph bounds do not provide the desired relative smallness.

This test is not asserted to solve \((\mathbb H_h-\lambda)\psi_h=0\). If one writes the complete forcing equation for it, its physical residual must be retained and can cancel the orthogonal row. Therefore (23) does not rule out an additional eigenfield identity coupling the rows of (5); it shows precisely why that identity cannot be replaced by graph regularity alone.

## Scope

The exact compressed scalar reference (4) absorbs all tangential components parallel to the original Gaussian, including its full mean potential. Its derivative remains strictly positive. The remaining forcing consists of the explicit orthogonal rows and the complete physical terms (18).

The new quantitative information is the exact variance structure, the graph loss (17), and the actual-pullback test (23). Closing a relative estimate for an eigenfield still requires a relation among the orthogonal rows, the boundary/filter forcing and the observed pair. No physical complement, threshold data, or energy-dependent constant has been removed in reaching this conclusion.
