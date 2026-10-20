# Binary energy-resolved radiation

Date: 2026-10-20. Batch: 062. Status: two distinct energy-resolved consequences of the actual bright coefficient. Globally, almost all of the original source's channel spectral mass lies on a positive-current measurable set inside a specified shrinking energy interval. Locally, the actual finite-time stationary reconstruction has a nonzero outgoing trace at every energy in its Gaussian core. The local statement is not promoted to a prescribed-energy lower bound for the global channel transform. The deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no forum, partner unit, or unchanged coefficient certificate was used.

## Global result

Use the unchanged original source $s_h$, exact reducing channel $W$, source-exhaustive cap $\widehat\beta_h$, incoming coefficient $g_h$ and ordered observation $\mathfrak A_h$ from [principal radiation](binary-principal-radiation-tensor.md). Write

$$
a_h(E)=(\mathscr F_{\rm ch}s_h)(E),\qquad
d_h=i\sqrt{\frac h{2\pi}},\qquad
\delta_h=\widehat\beta_h-d_ha_h,\qquad
r_h=\gamma_h-\widehat\beta_h.
\tag{1}
$$

The accepted actual estimates are

$$
\begin{aligned}
\|a_h\|_2&=\|P_{\rm ch}s_h\|\ge c_vh^{5/2},&
\|\widehat\beta_h\|_2&\ge c_vh^3,\\
\|\delta_h\|_2&\le C_vh^{11/2},&
\|r_h\|_2&\le C_vh^{7/2}.
\end{aligned}
\tag{2}
$$

All channel labels, child spectral components and multiplicities remain in these norms. The speed is fixed after the finite source graph closure, as in the source-exhaustive cap construction.

Let $\nu$ be the original normal momentum radius and $a_0$ the original outer half-spacing. For every fixed $0<\varepsilon<1/2$, set

$$
E_0=\frac{\nu^2}{2}+4a_0,\qquad
\ell_h=h^{1/2-\varepsilon},\qquad
I_h=[E_0-\ell_h,E_0+\ell_h].
\tag{3}
$$

There is a measurable $G_h\subset I_h$ on which the actual source-weighted on-shell current is positive. More precisely, if $\nu_h^{\rm cap}$ and $\nu_h^{\rm src}$ are the probability measures with densities

$$
\frac{\|\widehat\beta_h(E)\|^2}{\|\widehat\beta_h\|_2^2},
\qquad
\frac{\|a_h(E)\|^2}{\|a_h\|_2^2},
\tag{4}
$$

then

$$
\boxed{
\nu_h^{\rm cap}(G_h)\ge1-C_{\varepsilon,v}h,\qquad
\nu_h^{\rm src}(G_h)\ge1-C_{\varepsilon,v}h.
}
\tag{5}
$$

On a positive-Lebesgue-measure subset $D_h\subset G_h$, almost everywhere,

$$
\boxed{
\begin{aligned}
\|a_h(E)\|&\ge c_{\varepsilon,v}h^{9/4+\varepsilon/2},\\
\|\widehat\beta_h(E)\|&\ge c_{\varepsilon,v}h^{11/4+\varepsilon/2},\\
j_h(E)&\ge c_{\varepsilon,v}h^{9/2+\varepsilon}.
\end{aligned}
}
\tag{6}
$$

The set can retain a fixed positive fraction of both measures in (4). The first line is a genuine global channel-fiber lower bound for the original physical source. It does not replace its energy dependence by a chosen scalar profile. Neither the location of a particular point in $D_h$ nor a lower bound for the Lebesgue measure of $D_h$ is asserted.

## Spectral localization of the original source

The source remains its original second-order filtered preparation, with the original endpoint $T_\rho$, where $\rho=h^{5/16}$. A higher finite reconstruction is used only for an estimate. For each required finite moment order, choose $J_N$ with the same actual first two jets. The accepted physical preparation comparison gives

$$
s_h=J_Nf_h+e_{N,h},\qquad
\|e_{N,h}\|\le C_Nh^3.
\tag{7}
$$

Here $f_h$ includes the original propagated seed and exact $T_\rho$. Increasing $N$ does not change $s_h$ or improve the displayed order-three difference by assumption.

The original radial shell has width $\sqrt h$ in $|p|-\nu$. Its tangential position and momentum widths are $h^{2/3}$ and $h^{1/3}$. At the shrinking incoming section, the finite normalized moment algebra gives

$$
\begin{aligned}
q&=O(\rho),&
p_q^2-\nu^2&=O(\sqrt h+\rho^2),\\
R-R_0,\ C
&=O(h^{2/3}+\rho h^{1/3}+\rho^2),&
p_R,\ p_C&=O(h^{1/3}+\rho).
\end{aligned}
\tag{8}
$$

These are bounds on every fixed finite inserted normalized moment family. All retained contact-cluster potentials agree at the central collinear energy $4a_0$. Their deviations in (8), the tangential kinetic energy, and their order-$h$ internal matrices are at most $O(\sqrt h)$. In particular $\rho^2=h^{5/8}$ is smaller than $\sqrt h$.

The exact scalar propagation preserves its energy moments. Commuting through the actual endpoint costs $h/\rho$, which is also smaller than $\sqrt h$, with its already controlled source jets retained. Use the actual Cartesian kinetic operator and the complete compensated angular term; splitting singular radial pieces is unnecessary. The finite reconstruction can therefore be chosen so that

$$
\|(H-E_0)^mJ_Nf_h\|
\le C_mh^{m/2}+C_{m,N}h^N
\tag{9}
$$

for any fixed $m$, with $N$ chosen afterward. This follows by expanding the ordered powers in the same closed finite moment algebra and choosing the physical intertwining residual past the required order.

The spectral theorem, (7) and (9) imply

$$
\begin{aligned}
\|\mathbf1_{I_h^c}(H)s_h\|
&\le C_Nh^3+\ell_h^{-m}
\|(H-E_0)^mJ_Nf_h\|\\
&\le C_Nh^3+C_mh^{m\varepsilon}
+C_{m,N}h^{N-m(1/2-\varepsilon)}.
\end{aligned}
\tag{10}
$$

Choose $m\varepsilon>3$ and $N-m(1/2-\varepsilon)>3$. Both choices are fixed before $h\to0$. Then

$$
\boxed{
\|\mathbf1_{I_h^c}(H)s_h\|\le C_{\varepsilon,v}h^3,\qquad
\|\mathbf1_{I_h^c}\widehat\beta_h\|_2
\le C_{\varepsilon,v}h^{7/2}.
}
\tag{11}
$$

The second bound uses the exact intertwining of $W$ and the source-exhaustive comparison in (1). The full physical spectral projection in the first bound retains atoms. Only the subsequent reducing channel transform removes their contribution. No cap residue is set to zero separately.

## The actual current density

The ordered source map in [stationary matching](binary-stationary-matching-product.md#ordered-adjoint-source) is

$$
\mathcal K_hg=\mathfrak d_{\rm ch}[T_h^*\Gamma^*g],
\qquad
\gamma_h=ih\mathcal K_hg_h,\qquad
[g,\mathfrak A_hf]=\langle\mathcal K_hg,f\rangle.
\tag{12}
$$

For a scalar smooth energy multiplier $\mu$, the ordered diagonal is a module map:

$$
\mathfrak d_{\rm ch}[\mu p]=\mu\,\mathfrak d_{\rm ch}[p],
\qquad
\mathcal K_h(\mu g)=\mu\,\mathcal K_hg.
\tag{13}
$$

Indeed the physical ordered synthesis satisfies $\mathcal S_h[\mu p]=\mu(H)\mathcal S_h[p]$ on finite sums, by the spectral theorem. Its source-graph bound extends that identity to the actual family. The exact channel transform then gives (13). No differentiation of the global wave operator is used.

Consequently the fixed-source observation has the genuine integrable density

$$
\boxed{
j_h(E)=\frac1h\operatorname{Re}
\langle\gamma_h(E),\widehat\beta_h(E)\rangle,
\qquad
\operatorname{Im}[\mu g_h,\mathfrak A_h\widehat\beta_h]
=\int\mu(E)j_h(E)\,dE
}
\tag{14}
$$

for every real smooth test $\mu$. Integrability follows from (2). Energy testing in (14) changes only the observation; the preparation, cap and original source family remain unchanged.

This signed measure extends to Borel sets through its $L^1$ density. It is not necessary to assert that $\mathbf1_Bg_h$ lies in the energy graph domain. In a regular stationary chart, (14) is the source-weighted physical incoming current. Globally it is defined by the exact ordered map, without asserting an $L^2$ operator bound for the whole stationary row $A(E)$.

## Positive energy set

Discard zero cap fibers and define

$$
G_h=\left\{E\in I_h:
\|\widehat\beta_h(E)\|>0,\quad
\|r_h(E)\|\le\tfrac12\|\widehat\beta_h(E)\|,\quad
\|\delta_h(E)\|\le\tfrac12\|\widehat\beta_h(E)\|
\right\}.
\tag{15}
$$

All statements concern almost-everywhere representatives of the exact channel transforms. On this set,

$$
j_h(E)\ge\frac{\|\widehat\beta_h(E)\|^2}{2h}>0,
\qquad
\|a_h(E)\|\ge
\frac{\|\widehat\beta_h(E)\|}{2|d_h|}.
\tag{16}
$$

The excluded cap mass satisfies

$$
\int_{G_h^c}\|\widehat\beta_h(E)\|^2\,dE
\le
\|\mathbf1_{I_h^c}\widehat\beta_h\|_2^2
+4\|r_h\|_2^2+4\|\delta_h\|_2^2
\le C_{\varepsilon,v}h^7.
\tag{17}
$$

Dividing by $\|\widehat\beta_h\|_2^2\ge c_vh^6$ proves the first inequality in (5). Also

$$
\int_{G_h^c}\|a_h(E)\|^2\,dE
\le \frac{2}{|d_h|^2}
\left(\int_{G_h^c}\|\widehat\beta_h(E)\|^2\,dE
+\|\delta_h\|_2^2\right)
\le C_{\varepsilon,v}h^6.
\tag{18}
$$

Since $\|a_h\|_2^2\ge c_vh^5$, this proves the second inequality in (5).

For an explicit amplitude threshold, fix $b_v>0$ with $\|\widehat\beta_h\|_2^2\ge b_vh^6$ and put

$$
D_h=\left\{E\in G_h:
\|\widehat\beta_h(E)\|^2
\ge\frac{b_vh^6}{8\ell_h}\right\}.
\tag{19}
$$

The discarded mass below this threshold is at most
$(2\ell_h)b_vh^6/(8\ell_h)=b_vh^6/4$. Combining this with (17) shows that $D_h$ carries at least half the total cap mass for small $h$. The same comparison through (1) gives a fixed positive fraction of the original source channel mass. In particular $D_h$ has positive Lebesgue measure. Equations (16) and (19) prove all three lower bounds in (6).

This is a quantified disintegration of the actual radiation, with an explicit energy window and pointwise thresholds on an identified measurable set. It does not make packet positivity a pointwise assertion at every energy.

## Local stationary core

A stronger pointwise statement holds for a different object: the actual locally homogeneous field $U_h(E)$ obtained by finite-time Fourier synthesis and the smooth local inverse in [global diagonal transfer](binary-global-diagonal-transfer.md#smooth-local-correction).

Choose a fixed outgoing section just beyond the late triangle crossing, within the source-exhaustive cap's plateau. Let $\mathcal Z_h(E)$ be the complete positive-current $P004$ coefficient of $U_h(E)$ on that section, localized to the late ray and tested in the physical bright output from [principal radiation](binary-principal-radiation-tensor.md). Its conormal, density, Gram and internal endpoint transport are included.

For every fixed $L>0$, this local coefficient satisfies

$$
\boxed{
\|\mathcal Z_h(E)\|\ge c_{L,v}h^{9/4}
\quad\text{for every}\quad
|E-E_0|\le L\nu\sqrt h,
}
\tag{20}
$$

once $h$ is sufficiently small. The following source, stationary-phase and error estimates justify the assertion on every energy.

### Original conditional energy profile

Flatten the original radial momentum measure. Its intact triangle shell is
$a_h^{\rm rad}(r)=h^{-1/4}\phi_0((r-\nu)/\sqrt h)$, up to the original exact normalization, where $\phi_0(x)=\pi^{-1/4}e^{-x^2/2}$. It is the Gaussian intact-$T$ profile. The derivative profile $\phi_1$ of the emitted double-short branch is not used.

Let $F_h$ be the original normalized squeezed tangential and full Clifford coefficient. On the reference contact section, retain the tangential energy operator

$$
B_h=
\tfrac12(p_R^2+p_C^2)+2\sqrt2(R-R_0)+hY_T(0).
\tag{21}
$$

All the original odd asymmetry and angular factors remain in $F_h$. After tangential dilation, its scalar part is $h^{2/3}$ times a fixed differential operator on a Schwartz profile, while the displayed internal matrix is $O(h)$. Thus
$\|B_h^mF_h\|\le C_mh^{2m/3}$ for every fixed $m$.

With a fixed cutoff to the open positive root, define the conditional profile by functional calculus:

$$
\begin{aligned}
k_h(E)&=\sqrt{2(E-4a_0-B_h)},\\
A_h^0(E)&=
k_h(E)^{-1/2}h^{-1/4}
\phi_0\!\left(\frac{k_h(E)-\nu}{\sqrt h}\right)F_h.
\end{aligned}
\tag{22}
$$

This keeps the tangential energy operator and its noncommuting position and momentum contributions. It is not conditioning on simultaneously fixed values of those variables.

For $E=E_0+\nu\sqrt h\,x$, $|x|\le L$, functional calculus and the preceding moment bound give, uniformly with every fixed number of $x$ derivatives,

$$
h^{1/4}A_h^0(E)
=\nu^{-1/2}\phi_0(x)F_h+O_{L,v}(h^{1/6}).
\tag{23}
$$

The order $h^{1/6}$ comes from $h^{2/3}/\sqrt h$. The root Jacobian $k_h^{-1/2}$ is the positive-flux normalization: $dE=r\,dr$, so it preserves the radial $L^2$ norm.

The actual normal potential is quadratic at the contact and has size $O(h)$ on the normal shell. Choose the microlocally unitary flow-box comparison to be the identity on the reference section $q=0$. Its scalar generating correction then begins cubically, so $q^3/h=O(\sqrt h)$ on the original shell. The internal transport correction over that focus time is also $O(\sqrt h)$. Mechanical and higher subprincipal terms are no larger. A finite eikonal/transport expansion on the original Schwartz moment class makes these bounds uniform with every fixed number of rescaled energy derivatives. The exact normal Fourier/Bessel transform, scalar action, and incoming $T_\rho$ are retained in that construction. In particular the endpoint value $q^2=O(\rho^2)$ is not added as an independent shift of the energy profile after exact scalar back-propagation.

Thus the actual incoming positive-flux triangle coefficient has norm at least $c_{L,v}h^{-1/4}$ throughout the stated core, with its exact conditional profile and transported phase kept. The strict positive minimum of $\phi_0$ on $[-L,L]$ supplies the lower bound; no division by a Hermite profile is used.

### Fixed-energy passage normalization

The positive-root stationary reduction gives a coupling $h^3b_{3,PT}/\nu_\ell$ at the crossing, where $\nu_\ell$ is the local normal speed. The difference of the two normal phases has second derivative $\beta_\ell/\nu_\ell^2$, with $\beta_\ell=H_T(V_P-V_T)<0$. Stationary phase therefore gives

$$
h^2\frac{b_{3,PT}}{\nu_\ell}
\,e^{-i\pi/4}
\sqrt{\frac{2\pi h\,\nu_\ell^2}{|\beta_\ell|}}
=h^{5/2}e^{-i\pi/4}
\sqrt{\frac{2\pi}{|\beta_\ell|}}\,b_{3,PT},
\tag{24}
$$

with the common $-i$ evolution factor restored in the passage operator. This is exactly the dynamical coefficient, including its flux normalization. The normal root and slope stay uniformly nonzero on the fixed phase box.

The bright projection has norm bounded below on the original transported line by (1) of the principal-radiation note. Continuity preserves that bound in a fixed smaller phase box. Its canonical graph, exact switched action and unitary half-density define a local stationary Fourier integral map whose leading output on the original conditional profile has norm at least $c_{L,v}h^{9/4}$. The physical conjugation and Weyl companions are included, as in the preceding coefficient proof.

### Pointwise control of the actual remainder

Use the scaled energy graph

$$
\|e\|_{X_h(\mathcal B)}
=\|e\|_{L^2_E\mathcal B}
+\|h\partial_Ee\|_{L^2_E\mathcal B},
\qquad
\|e\|_{L^\infty_E\mathcal B}
\le Ch^{-1/2}\|e\|_{X_h(\mathcal B)}.
\tag{25}
$$

The last inequality is the one-dimensional Hilbert-valued Sobolev estimate. It concerns the actual output-energy variable of a finite-time Fourier transform.

The error estimates used in the late-passage construction persist in this graph. Multiplying the time-domain error by $t$ before Fourier transformation proves the derivative bound, since the time interval is fixed and bounded. For a finite retained phase, the positive-current section estimate transfers the time-domain amplitude to its complete section coefficient without a power of $h$: its normal root is nonglancing. The same estimate holds with the bounded weight $t$. Derivatives of the normalized root, Gram and propagated action satisfy bounded $h\partial_E$ graph estimates. This argument applies to the actual filtered jets, not to an assumed derivative of the global spectral transform.

The resulting local ledger is

| Local error | Bound in $X_h$ | Bound in $L^\infty_E$ |
| --- | ---: | ---: |
| Freezing the bright coefficient on the original width-$h^{1/3}$ phase packet | $O(h^{17/6})$ | $O(h^{7/3})$ |
| Other finite histories and original second-order preparation discrepancy | $O(h^3)$ | $O(h^{5/2})$ |
| Intact-triangle contact remainder after the late passage | $O(h^{25/8})$ | $O(h^{21/8})$ |
| Smooth local inverse correction, complete trace | $O(h^{9/2})$ | $O(h^4)$ |

The exact conditional source profile from (22) remains in the leading term. Its $O(h^{1/6})$ relative expansion in (23) is a direct uniform core estimate; it is not inserted into the first row of this ledger and then subjected to an unnecessary Sobolev loss.

For the last row, the actual endcap residual has $X_h(L^2)$ norm $O(h^6)$. The smooth $O(h^{-1})$ local inverse and its derivative $\partial_E\mathcal R_h=O(h^{-2})$ give an $X_h(H_h^2)$ correction $O(h^5)$. The generic complete trace costs $h^{-1/2}$, producing the stated row. Unrestricted high-fast remainders use that generic trace bound; only the finite nonglancing histories use the sharper section estimate.

Equivalently, put $k_0(E)=\sqrt{2(E-4a_0)}$ and $q_h(E)=k_0(E)^{-1/2}a_h^{\rm rad}(k_0(E))$. With the exact source and late action $\mathcal V_E$, isometric on the chosen input line,

$$
\mathcal Z_h(E)
=h^{5/2}q_h(E)\kappa_v(E)\mathcal V_EF_h
+O_{L,v}(h^{7/3}),\qquad
\inf_{|E-E_0|\le L\nu\sqrt h}|\kappa_v(E)|>0.
\tag{26}
$$

The conditional-profile expansion contributes $O(h^{29/12})$ pointwise, already smaller than the error displayed in (26). There is no additional $(2\pi h)^{-1/2}$ in this equation: the semiclassical time Fourier normalization has already converted the radial shell into the unit-current coefficient $k^{-1/2}a_h^{\rm rad}(k)$.

Every error in the table is smaller than $h^{9/4}$. The smallest displayed margin is $7/3-9/4=1/12$. This proves (20) for the actual local stationary reconstruction, including its source jets and correction.

## Local source line

There is a local operator consequence beyond this one envelope. Place the incoming section immediately before the late crossing. Let $j_E(\zeta)$ be the smooth unit input line given by the actual transported source polarization, with its physical angular, conjugation and Weyl extension. Restrict to a fixed smaller phase box on which the bright coefficient stays bounded below. This is a statement for data on that section; it does not transport arbitrary coefficients through the earlier contact.

Let $\mathscr R_{\ell,h}(E)$ denote the matched local radiation map through the late crossing, restricted to this line and its compatible scalar coefficients. Its leading term is $h^{5/2}\mathcal F_E\operatorname{Op}_h(j_E)$. The graph Fourier integral operator has vector amplitude $\alpha_E(\zeta)$ with $\|\alpha_E(\zeta)\|\ge c_v$. On an inner phase cutoff $Q$, the reverse graph with principal row $\alpha_E^*/\|\alpha_E\|^2$ gives a bounded left inverse to leading order. Composition and the actual $O(h^3)$ local remainder yield

$$
h^{-5/2}\mathcal L_E\mathscr R_{\ell,h}(E)Q
=Q+O_{2\to2}(h^{1/2}),
\qquad
\|\mathscr R_{\ell,h}(E)Qf\|^2
\ge c_vh^5\|Qf\|^2
\tag{27}
$$

for microlocally supported data, up to the arbitrarily small cutoff tail. The constants are uniform for $E$ in a fixed sufficiently small neighborhood of $E_0$. Thus the local map has a left parametrix of size $h^{-5/2}$ on this complete scalar-envelope family. This does not supply such a left inverse on the whole decorated fiber or on an exact global core matching kernel.

## Remaining global obstruction

Equation (20) is a pointwise theorem for a locally homogeneous field and its physical outgoing trace. Equations (5)–(6) are almost-everywhere theorems for the exact global channel spectral transform and the actual cap diagonal. Their objects and quantifiers differ.

The existing terminal comparison and source-exhaustive cap identity control the global error in $L^2_E$. The finite-time derivative argument above does not differentiate $\mathscr F_{\rm ch}$, the exact wave operator, or its output-energy dependence. A uniform global output-energy graph estimate, or a genuine decomposable stationary terminal comparison, would be needed to carry the local every-energy lower bound to the global channel on the whole Gaussian core.

Accordingly, the result does not identify radiation at an arbitrarily prescribed energy, does not make $D_h$ contain $E_0$, and does not cover the full physical matching kernel. It gives actual global radiation fibers on a quantitatively located positive-measure set and a separate local every-energy coefficient. The BFSS eigenvalue question remains open.
