# Binary fifth-order comparison

Date: 2026-10-14. Batch: 038. Status: a finite extension of [binary Sylvester locality](binary-sylvester-locality.md) with actual generator defect $O(h^6)$, Cook error $O(h^5)$, and a local interface range comparison at the same precision. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. No previous coefficient certificate was rerun.

## Result

Keep the exact child comparison $K_h=A_h+p_y^2/2$, the actual outgoing binary construction, and its captured coefficient class. All child-energy, outer-momentum and collar margins are fixed before choosing a sufficiently large starting radius and speed. Write $R_t=1+t$, absorbing fixed speed factors into constants.

There are five actual physical reconstructions $J_0,\ldots,J_4$ and four retained source maps $r_0,\ldots,r_3$. For an exactly normalized captured coefficient $f_h$, put

$$
u_0(t)=e^{-itK_h/h}f_h,
\qquad
u_{i+1}(t)=-\frac ih\int_0^t
e^{-i(t-s)K_h/h}r_i(s)u_i(s)\,ds,
\quad 0\le i\le3.
\tag{1}
$$

The source maps include their forward-capture cutoffs. Then $\|u_i(t)\|\le Ch^i$, and

$$
v_h(t)=\sum_{i=0}^4J_i(t)u_i(t)\in D(\mathbb H_h),
\qquad
\boxed{\| (\mathbb H_h-ih\partial_t)v_h(t)\|
\le Ch^6R_t^{-3/2}.}
\tag{2}
$$

The four convergent retained source integrals give $a_{\mathrm{out},h}=f_h+O(h)$ and

$$
\boxed{W_ha_{\mathrm{out},h}=J_0(0)f_h+O(h^5).}
\tag{3}
$$

Here $W_h$ is the already constructed isometric binary wave operator. Separate normalization preserves (3), and the normalized channel vector is absolutely continuous by the existing reducing-channel argument. This is a prepared-state comparison; it assigns no new passage coefficient to an unchanged preparation.

At a fixed regular binary interface, a matched regular outer-vacuum detector can also be represented by the normalized $J_0(0)f_h$ with physical norm error $O(h^5)$. This second statement requires the local finite source and plateau choices specified below. Its regular endpoint identification must be retained through order four.

## Derivative input

Use the fixed moving-box notation $H$, $K$, $I$, $D$, and $N_t=H+c_*$ of the preceding construction. Extend its external-parameter form estimates through five derivatives:

$$
\begin{aligned}
\|(K+1)^{-1/2}E^{(j)}(K+1)^{-1/2}\|
&\le C_jh^2R^{-2-j},\\
\|D^{-1/2}C^{(j)}(K+1)^{-1/2}\|
&\le C_jhR^{-1-j},\\
\|N_t^{-1/2}H^{(j)}N_t^{-1/2}\|
&\le C_jR^{-j},\qquad 1\le j\le5.
\end{aligned}
\tag{4}
$$

This finite extension uses the same differentiated contracted residual. Its coefficients that vanish for commuting child tuples continue to vanish after every external-center derivative, retaining the child-commutator factor. Every other coefficient and fast-section contraction gains one factor $R^{-1}$ per derivative. The [covariant fast section](covariant-fast-moment.md) has the required finite parameter derivatives and oscillator moments. The child quartic multiplier is not externally differentiated, and no commutation of $p_B$ with $A_h$ is used.

The same common-form resolvent argument consequently gives the filtered defect $\mathcal R(F_i)=O(h^2R^{-2})$ through four external derivatives. Its dynamic part uses the fifth derivative of $F_i$. These are the derivative orders required for four successive reductions. Derivatives of Sylvester outputs are used in Hilbert and form norms; an $H\dot Y$ Hilbert norm is not asserted.

## Actual reduction

Choose five nested filtered inclusions

$$
F_i=\chi_i(H)I\phi_i(K),\qquad 0\le i\le4,
\qquad
\mathcal R(J)=HJ-JK-ih\dot J.
\tag{5}
$$

For each $i<4$, use the low-output cutoff $\ell_i$, high-output multiplier $q_i=1-\ell_i$, retained cutoff $\psi_{i+1}$, and fixed actual-output Sylvester inverse from [the preceding reduction](binary-sylvester-locality.md#defect-reduction). Define

$$
\begin{aligned}
Y_i(E)&=-\mathcal L^{-1}_{H,K}\bigl(q_i(H)E\bigr),\\
r_i(E)&=\psi_{i+1}(K)I^*\ell_i(H)E,\\
E_i^+(E)&=T_iE-ih\partial_tY_i(E),\\
T_i&=\ell_i(H)-F_{i+1}\psi_{i+1}(K)I^*\ell_i(H).
\end{aligned}
\tag{6}
$$

All maps in (6) are actual operators, and $Y_i(E)$ has range in $D(H)$. The exact identity is

$$
E+\mathcal R(Y_i(E))=F_{i+1}r_i(E)+E_i^+(E).
\tag{7}
$$

For a source of grade $h^mR^{-m}$, the output $Y_i(E)$ and retained source have the same grade, while $E_i^+(E)$ has grade $h^{m+1}R^{-m-1}$. The required derivatives satisfy the corresponding bounds with another $R^{-j}$. Products below are differentiated by the ordinary finite product rule.

Put $E_{i,2}=\mathcal R(F_i)$. Apply (6) in precisely this order:

| Index | Input to the reduction | Output |
| --- | --- | --- |
| $i=0,1,2,3$ | $E_{i,2}$ | $(Y_{i,2},r_{i,2},E_{i,3})$ |
| $i=0,1,2$ | $E_{i,3}$ | $(Y_{i,3},r_{i,3},E_{i,4})$ |
| $i=0,1$ | $E_{i,4}-Y_{i+1,2}r_{i,2}$ | $(Y_{i,4},r_{i,4},E_{i,5})$ |
| $i=0$ | $E_{0,5}-Y_{1,2}r_{0,3}-Y_{1,3}r_{0,2}$ | $(Y_{0,5},r_{0,5},E_{0,6})$ |

The degree-five subtraction contains both displayed products. Each product has the original right filter, and its intermediate retained range lies in the next reconstruction plateau. It is a bounded source for (6). In particular, the construction does not apply $\mathcal R$ to a product $Yr$ and never introduces a retained-child commutator $[K,r]$.

Define

$$
\begin{aligned}
J_i&=F_i+\sum_{m=2}^{5-i}Y_{i,m},&
r_i&=\sum_{m=2}^{5-i}r_{i,m},\qquad 0\le i\le3,\\
J_4&=F_4.
\end{aligned}
\tag{8}
$$

Summing (7) gives $\mathcal R(J_i)=J_{i+1}r_i+\mathcal E_i$, with the exact remainder expressions

$$
\begin{aligned}
\mathcal E_0={}&E_{0,6}
-Y_{1,2}(r_{0,4}+r_{0,5})
-Y_{1,3}(r_{0,3}+r_{0,4}+r_{0,5})-Y_{1,4}r_0,\\
\mathcal E_1={}&E_{1,5}
-Y_{2,2}(r_{1,3}+r_{1,4})-Y_{2,3}r_1,\\
\mathcal E_2={}&E_{2,4}-Y_{3,2}r_2,\\
\mathcal E_3={}&E_{3,3},\qquad
\mathcal R(J_4)=E_{4,2}.
\end{aligned}
\tag{9}
$$

Every term in (9) has the required grade:

$$
\boxed{
\|\mathcal E_i\|\le Ch^{6-i}R^{-(6-i)},\quad 0\le i\le3,
\qquad \|\mathcal R(J_4)\|\le Ch^2R^{-2}.}
\tag{10}
$$

This verifies the source matching before any propagation or output localization. All reconstructions remain in the actual operator domain by the separated actual-output contour construction.

## Physical capture

The base and fast locality classes proved in [binary Sylvester locality](binary-sylvester-locality.md#base-locality) are closed under the additional finite products, derivatives and contour operation in (6). Increase their finite collar order so that actual output cutoff, zero extension, and neighboring-box discrepancies contribute less than $h^6R^{-2}$. The physical cutoff commutator still uses the local kinetic collar graph, rather than a global estimate for $Y$.

Use four successive captured births, with five nested child-energy, child-position, outer-position and outer-momentum margins. Choose their fixed radii and windows first, and the outgoing speed afterward. The positive-margin child-supercharge and free outer-propagation arguments then apply to every source in (1), including through child collapse.

Before applying forward capture, localize $r_i u_i$ in the next fixed margins. Its norm is at most $Ch^{i+2}R^{-2}$. Arbitrary-order locality also bounds its discarded outer tail by $C_Nh^{i+N}$. Taking $N=18$ gives

$$
(h^{i+2}R^{-2})^{3/4}(h^{i+18})^{1/4}
=h^{i+6}R^{-3/2}.
\tag{11}
$$

The exact-child and base-filter tails are at least as small after increasing their finite locality order. Use the captured part as the source in (1), and retain the discarded part as a physical defect. This is the one-order extension of the earlier $N=14$ interpolation; no small but uncontrolled source is propagated as though it were captured.

Duhamel gives $\|u_i\|\le Ch^i$. After physical localization and gluing, the retained sources cancel in $\sum J_i u_i$. Each term $\mathcal E_i u_i$ and $\mathcal R(J_4)u_4$ is $O(h^6R^{-2})$. Equation (11) supplies the weaker integrable decay $O(h^6R^{-3/2})$, proving (2).

The four coefficient integrals

$$
a_{i+1,h}=-\frac ih\int_0^\infty
e^{isK_h/h}r_i(s)u_i(s)\,ds,
\qquad 0\le i\le3,
\tag{12}
$$

converge with norm $O(h^{i+1})$ and tails $O(h^{i+1}R_t^{-1})$. All five reconstructions approach the same leading binary embedding on their captured coefficients. Set $a_{\mathrm{out},h}=f_h+\sum_{j=1}^4a_{j,h}$. Integrating (2), divided by $h$, proves (3).

## Local interface

Here the comparison concerns a fixed compact regular child chart inside the binary cone, before child collapse. It does not impose a regular-chart expansion on the later exact child evolution.

Determine the finite child oscillator and slow-momentum enlargement generated by the interface source and its local jets through order five. Choose a common inner plateau of the binary windows containing every principal energy in its outer-vacuum part. Keep every outer-excited principal energy above all window supports. These choices are compatible: the retained enlargement is finite on the compact regular chart, and the starting outer radius is chosen afterward. Globally, the nested source windows remain distinct. A narrow right filter is never identified with a projection onto every later retained source.

The actual binary maps have regular finite-source jets on this local family. To prove this, first put the binary and regular descriptions in the same exact coordinate, half-density and moving frame. Taylor expansion of the actual Hamiltonian through order five has remainder $O(h^6)$ on finite oscillator sources, by the finite-source argument of [higher-pair local comparison](higher-pair-local-comparison.md#interior-reconstruction). The covariant section has finite local jets at a commuting regular child tuple: differentiating its linear fast-charge kernel equation gives polynomial oscillator sources, and the reduced fast inverse preserves a finite enlargement at every fixed order. Spinor averaging and the finite spectral projection defining the covariant section preserve those finite jets. Its accepted moment bounds control the Taylor remainder.

For nonreal $z$, recursively construct a properly supported finite-source resolvent parametrix $P_5(z)$ with

$$
(H-z)P_5(z)w=w+O(h^6)|\operatorname{Im}z|^{-m}
\tag{13}
$$

on the required normalized graphs. Multiplication by the actual resolvent transfers (13) to an actual Hilbert-norm approximation. Finite-order almost-analytic integration gives the jets of $\chi_i(H)$ and, by the same argument for the exact child, $\phi_i(K)$. For the clamped contour first expand the compact multiplier $B(H)$, then correct its parametrix with the fixed separated resolvent of $H+B(H)-z$. The right filtered contour multiplier has its fixed spectral margin. The same finite calculation treats the required external derivatives. Thus every actual operation defining $J_i,r_i$ has finite-source jets and actual norm remainders; this is not a formal expansion on arbitrary child states.

A common local child coefficient column $T$ can be inserted without changing the physical maps. The exact composition identity is

$$
\mathcal R_{K_{\rm loc}}(J_iT)
=\mathcal R_K(J_i)T
+J_i(KT-TK_{\rm loc}-ih\dot T).
\tag{14}
$$

Construct $T$ through order five on the finite enlargement, with the last defect $O(h^6)$. The retained source outputs lie in that enlargement to the required order. Equation (14) therefore preserves the triangular defect orders. The exact child $K_h$ in (1) and (3) is unchanged; $T$ is only a local calculation and preparation map. Child internal virtual components are retained in $T$ and the matched coefficient.

For clarity, let $Z_i$ denote the normalized outer-normal range graph of $J_i$ on this common local class. Its normal invariance equation has the form

$$
\mathfrak F(Z_i)
=(Z_{i+1}-Z_i)\widetilde r_i+O(h^{6-i}),\qquad
\widetilde r_i=O(h^2),\quad 0\le i\le3,
\qquad \mathfrak F(Z_4)=O(h^2).
\tag{15}
$$

The principal outer-gap Sylvester equation is invertible on every finite retained source. It determines successive normal jets uniquely; the time derivative and Weyl terms at each order involve already determined lower jets. The common leading vacuum first gives $Z_i-Z_j=O(h)$, and (15) identifies the common first graph jet. The remaining bootstrap is

$$
\begin{array}{c|ccccc}
&Z_0&Z_1&Z_2&Z_3&Z_4\\ \hline
\text{first step}&O(h^2)&O(h^2)&O(h^2)&O(h^2)&O(h^2)\\
\text{second step}&O(h^4)&O(h^4)&O(h^4)&O(h^3)&O(h^2)\\
\text{third step}&O(h^6)&O(h^5)&O(h^4)&O(h^3)&O(h^2)
\end{array}
\tag{16}
$$

Every entry is the difference from the common canonical outer-vacuum graph. The expansion and derivative bounds preceding (15) make this an actual normalized-packet estimate; rapidly varying homogeneous graph choices are not admitted.

For a regular $P=(0,0,4)$ detector, keep the retained endpoint unitary through order four,

$$
\exp(h^2S_2+h^3S_3+h^4S_4).
\tag{17}
$$

At the fixed interface $S_4$ is obtained by dividing the complete remaining fourth-order off-group residual by the fixed group gap. This residual includes the fourth coefficient, lower commutators, Weyl terms and the time/frame correction. No fourth-order transfer coefficient is set to zero. The resulting regular detector has normal defect $O(h^5)$ and lies in the common outer graph modulo $O(h^5)$. For fixed-time physical propagation at this precision use the exterior reconstruction through order five, whose generator defect is $O(h^6)$; a fourth-order exterior column suffices only for a single fixed-interface range calculation.

Let $d_h$ be such a normalized regular detector. Use the local Gram left inverse of $J_0$ through order four on the common finite source class, and restore compact prefilter support and exact child/outer smooth filters. The plateau calculation above makes these restorations cost $O(h^5)$. It gives a captured coefficient $f_h$ for which separate coefficient and physical normalization yield

$$
\boxed{\left\|\frac{J_0(0)f_h}{\|J_0(0)f_h\|}-d_h\right\|
\le Ch^5.}
\tag{18}
$$

The Gram inverse may be realized by a finite Neumann expansion; no global inverse across a vanishing right filter is used. A retained tangential gauge changes the coefficient inversely and leaves this range statement unchanged. Combining (18) with (3) gives a normalized absolutely continuous detector $O(h^5)$ from $d_h$, with the same error against any normalized complete prepared state.

## Scope

The extension removes the binary $O(h^4)$ comparison floor. Its new ingredients are the explicit fifth-degree source matching in the reduction table, one additional external derivative, a fourth captured source with (11), and the corresponding finite local range comparison. All maps remain the actual filtered/Sylvester reconstructions; no arbitrary substitute embedding is introduced.

This precision can resolve a separately established signal of size $h^{25/6}$, since $h^5=o(h^{25/6})$. The note does not establish that signal, multiply two local passage coefficients for an unchanged complete source, supply the intervening multichannel propagation, or prove a BFSS point-spectrum statement.

The [complete contact observation](complete-contact-higher-pair-observation.md) supplies that separate coherent passage for the unchanged original normalized source, using the precision established here.
