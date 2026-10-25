# Current near the irreducible fiber family

## Result

A fixed native-cap neighborhood of the entire Spin(9)-saturated good four-unitary family carries $o(q)$ actual stopped hard current for child ranks $n\ge\lceil(\log N)^{3/4}\rceil$. Its localized Ward flux obeys the same bound. The complete original source contributes $O(N^{-10/3})$ relative to the parent charge under the existing external floor.

This removes a specific family-supported part of the previously retained stiff current. Every other scalar weight, physical zero sector and spectator remains in the actual coefficient and decomposition. The family does not exhaust the surviving interacting geometry, and the finite-mass point-spectrum question remains unresolved. These batch-100 conclusions await independent review.

## Actual family gap

Use the scaling and compact hard projection of the [preceding current theorem](stopped-polynomial-radius-current.md):

$$
\begin{gathered}
d_n=n^2-1,\qquad h_n=d_n^{-1},\qquad
s_n=\sqrt{d_n}\,n^{-1/6},\qquad y=X/s_n,\\
\alpha_n=\frac{2}{d_nn^{1/3}},\qquad
\mathscr L_n=\alpha_nH_n=-h_n^2\Delta_y+2U_n^{\mathrm{bos}}+2\Phi_n,
\qquad\|\Phi_n(y)\|\le4\sqrt2|y|,\\
P_n=P_{n,\tau_n},\qquad C_n=1-P_n,
\qquad0\le\tau_n\le\frac12.
\end{gathered}
\tag{1}
$$

Let $\mathcal Y_n^{\mathrm{rot}}$ be the entire rotated good four-unitary family of the [physical family-gap theorem](core-fiber-family-source.md), with its fixed radius parameter $9/5$. Define

$$
\begin{gathered}
\varepsilon=10^{-3},\qquad
\rho_n(y)=\inf_{z\in\mathcal Y_n^{\mathrm{rot}}}
\sqrt n\left\|\sum_{i=1}^9(y_i-z_i)^2\right\|_{\mathrm{op}}^{1/2},\\
\operatorname{Lip}_y(\rho_n)\le\sqrt n,\qquad
\mathcal E_n=\{\rho_n<\varepsilon\}\subset\{|y|<2\},\qquad
\mathscr L_{n,\mathcal E_n}^{D}>500I.
\end{gathered}
\tag{2}
$$

The last two statements hold for sufficiently large $n$. The input proves this gap on the whole neighborhood by paying the cover of every unitary parameter and spatial rotation. It is an actual physical Dirichlet gap, with the complete Clifford space. Gauge and Spin(9) invariance of the family and its distance make every cutoff below a physical scalar observation.

Choose $b=1$ on $(-\infty,1/4]$ and $b=0$ on $[1/2,\infty)$, with values in $[0,1]$ and bounded derivative. Then

$$
\begin{gathered}
\chi_n=b(\rho_n/\varepsilon),\qquad
S_n=\{\rho_n\le\varepsilon/2\},\\
\operatorname{dist}(S_n,\mathcal E_n^c)
\ge\frac{\varepsilon}{2\sqrt n},\qquad
\|\nabla_y\chi_n\|_\infty\le C_\varepsilon\sqrt n.
\end{gathered}
\tag{3}
$$

Both $\chi_n$ and its gradient are supported in $S_n$. The original coefficient is unchanged; the cutoff is used only in the observable.

## Hard mass and gradient

Apply the accepted right-intertwining localization proof to (2). The compact response family $\mathcal V_n=U_nE_{n,\tau_n}$ satisfies $\mathscr L_n\mathcal V_n=(\alpha_nV_n)\mathcal V_n\mu_n$, with right-action norm at most one for large $n$. Its upper norm $CR_n$ and lower range norm $cR_n$ cancel in passing to the ordinary soft projection. The true total low projection $\Pi_\Lambda$ has child right-action norm at most $\alpha_n\Lambda$.

When $\alpha_n\Lambda\le1$, the local gap minus either right-action bound exceeds $400$. Squared mass therefore contracts by a factor at least four at distance steps $h_n/10$. A fixed fraction of the margin (3) contains $c\varepsilon d_n/\sqrt n$ steps. Local Caccioppoli has bounded native Yukawa cost on $|y|<2$, and its extra cutoff cost is $O_\varepsilon(h_n^2n)=o(1)$. Subtracting the controlled compact and spectral families yields

$$
\boxed{
\|\mathbf1_{S_n}C_n\Pi_\Lambda\|^2
+(s_nh_n)^2
\|\mathbf1_{S_n}\nabla_XC_n\Pi_\Lambda\|^2
\le C_\varepsilon e^{-c_\varepsilon n^{3/2}}.
}
\tag{4}
$$

The estimate is uniform in $\tau_n\le1/2$, the selected dimension, intrinsic onset $R_n$ and spectators. It retains the whole zero kernel in the two families being subtracted and never commutes $C_n$ through $\Pi_\Lambda$. For a general child form vector, the same local cutoff instead gives

$$
\|\mathbf1_{S_n}\nabla_Xu\|^2
\le C_\varepsilon q_n[u]+C_\varepsilon n^{7/3}\|u\|^2.
\tag{5}
$$

The local physical Yukawa multiplier is $O(n^{7/3})$. The inverse-square physical cutoff cost is only $O_\varepsilon(n/s_n^2)=O_\varepsilon(n^{-2/3})$, so scalar IMS and nonnegativity of the complementary physical form pay it in (5).

## Current and Ward flux

Retain $B_\alpha=i[Q_\alpha,r^2/2]$, $B_\alpha^2=r^2/2$, and the exact Lipschitz Ward form

$$
R_{\chi,\alpha}[u,v]
=\frac i2\int\left[
(\nabla u)^*\!\cdot\nabla\chi\,B_\alpha v
-u^*B_\alpha\nabla\chi\!\cdot\nabla v
\right].
\tag{6}
$$

On $S_n$, the physical radius is at most $2s_n$, so $\|B_\alpha\nabla_X\chi_n\|\le C_\varepsilon\sqrt n$. For any previously retained real scalar weight $0\le w_n\le1$, curvature and Young's inequality give

$$
\begin{aligned}
|\langle u\Gamma_\alpha,w_n\chi_nM_{n,\alpha}u\rangle|
&\le Cn^{5/3}\|\mathbf1_{S_n}u\|^2,\\
|R_{\chi_n,\alpha}[u\Gamma_\alpha,u]|
&\le C_\varepsilon\left[
n^{5/3}\|\mathbf1_{S_n}u\|^2
+n^{-2/3}\|\mathbf1_{S_n}\nabla_Xu\|^2\right].
\end{aligned}
\tag{7}
$$

The curvature estimate uses $M_{n,\alpha}^2=V_{\mathrm{bos}}I$ and $V_{\mathrm{bos}}\le Cr^4$. No derivative of $w_n$ enters that estimate. The Ward estimate is for $\chi_n$ itself; it does not assert a derivative bound for the possibly steep product $w_n\chi_n$.

Keep the original forced multiplet and its complete first-order residual:

$$
\begin{gathered}
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
\|\eta\|\le1,\quad\|e_\alpha\|\le r_N,
\qquad q^2\in[A/(2N),B/(2N)],\\
\Lambda_N=2B/N,\qquad
\|\eta_{\mathrm{hi}}\|\le C_B\sqrt N\,r_N,\qquad
\|T_\alpha\eta_{\mathrm{hi}}\|\le2r_N,\\
\sum_{\pi,j}\|Q_jC_j\eta_{\mathrm{hi},\pi}\|^2
\le C_BN^2r_N^2.
\end{gathered}
\tag{8}
$$

Here $0<A<B<\infty$. The last line includes the noncommuting hard-projection energy debit. Every original connection and discarded-vector feedback term remains in $e_\alpha$, with no derivative of that residual used.

Sum (7) over children $n_j\ge m$ with their actual pattern and continuous-label weights. Denote the curvature sum by $\mathcal M_{w\chi,\alpha}$ and the unweighted family Ward sum by $\mathcal R_{\chi,\alpha}$. Equations (4)--(5), rank conservation and (8) give

$$
\boxed{
\frac1q\left[
|\operatorname{Re}\langle\eta\Gamma_\alpha,
\mathcal M_{w\chi,\alpha}\eta\rangle|
+|\operatorname{Re}\mathcal R_{\chi,\alpha}[\eta\Gamma_\alpha,\eta]|
\right]
\le C_{A,B,\varepsilon}\left[
N^{3/2}m^{2/3}e^{-c_\varepsilon m^{3/2}}
+N^{19/6}r_N^2\right].
}
\tag{9}
$$

For the low part, $n^{-2/3}(s_nh_n)^{-2}=O(n^{5/3})$, so the gradient has the same rank weight as curvature. For the high part, the mass contribution before division by $q$ is at most $CN^{5/3}\|\eta_{\mathrm{hi}}\|^2\le CN^{8/3}r_N^2$; the gradient-energy contribution is at most $CN^2r_N^2$ and is smaller. The quadratic bound on their low/high sum retains both mixed orientations.

The established external floor, including the all-rank soft-primitive payment, supplies

$$
r_N=O_B(N^{-13/4}),\qquad
N^{19/6}r_N^2=O_B(N^{-10/3}),\qquad
m=\left\lceil(\log N)^{3/4}\right\rceil.
\tag{10}
$$

Since $m^{3/2}=(\log N)^{9/8}[1+o(1)]$, both terms in (9) tend to zero. Any already required larger floor only improves this bound.

## Remaining weight

In the preceding logarithmic- or polynomial-radius remaining-current decomposition, collect the scalar terms for one child into their weight $w_{N,n}\in[0,1]$. For $n\ge m$ use the exact split

$$
C_nw_{N,n}M_nC_n
=C_nw_{N,n}\chi_nM_nC_n
+C_nw_{N,n}(1-\chi_n)M_nC_n.
\tag{11}
$$

The first sum is $o(q)$ by (9), regardless of the derivatives of the previous weight. Keep all weights for $n<m$ and multiply only those for $n\ge m$ by $1-\chi_n$. With the previous soft-leg choice $\tau_j=N^{-3}$ and its paid floor, the resulting actual current still satisfies

$$
\operatorname{Re}\langle\eta\Gamma_\alpha,
\mathcal M_{\mathrm{rem},\alpha}^{\mathrm{fiber}}\eta\rangle
=\frac q3+o(q).
\tag{12}
$$

The new weights vanish throughout $\rho_n\le\varepsilon/4$ and interpolate only inside $\rho_n\le\varepsilon/2$. Previously retained logarithmic-radius almost-full blocks, polynomial-radius majority blocks and exterior terms otherwise keep their weights. This is a restriction of the actual current, with no projection onto a model fiber or replacement of the physical source. Other stiff configurations and the exterior current remain uncontrolled.

## Wider neighborhood

The second calibration of the physical family-gap theorem allows $\varepsilon_{\mathrm{wide}}=10^{-2}$. Its entire neighborhood $\{\rho_n<\varepsilon_{\mathrm{wide}}\}$ still lies in $|y|<2$ and has actual native Dirichlet gap greater than $25$. Both right-action norms used above are at most one, so their gap separation exceeds $24$. The localization step can therefore be $2h_n/\sqrt{24}$; the number of steps across a fixed fraction of the buffer remains of order $\varepsilon_{\mathrm{wide}}d_n/\sqrt n$.

Use the same cutoff profile with the wider width:

$$
\chi_n^{\mathrm{wide}}=b(\rho_n/\varepsilon_{\mathrm{wide}}),\qquad
\chi_n^{\mathrm{wide}}=1\ \text{on }\rho_n\le\frac1{400},\qquad
\operatorname{supp}\chi_n^{\mathrm{wide}}\subset
\left\{\rho_n\le\frac1{200}\right\}.
$$

Every current and gradient estimate (4)--(12) consequently holds with this cutoff and new fixed positive constants. In particular the same child threshold $\lceil(\log N)^{3/4}\rceil$, relative source debit $O(N^{-10/3})$ and replacement $w\mapsto w(1-\chi_n^{\mathrm{wide}})$ remove a neighborhood ten times wider. The Ward assertion remains for the family cutoff itself. This current proof uses only the local gap and actual first-order source; the wider spectral and heat calibration is supplied separately by the input theorem.

## Provenance

The unit entry was reread in full. The new input is the batch-100 physical gap for the entire rotated family neighborhood. The accepted right-intertwining localization, compact-response cancellation, Lipschitz Ward form and complete source are used at their proved scope. The new derivation pays the family-distance gradient and transfers that gap into the current with arbitrary previous scalar weights. The Markdown style skill remains applied. No helper was used, and only this new own-unit note is written; no older file, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted.
