# Binary continuous spectral Gram

Date: 2026-10-20. Batch: 067. Status: the actual completed detector has a canonical continuous scalar spectral pairing with every fixed weighted physical source on the nonthreshold axis. Its physical completion error has an every-energy Stone-Gram bound. Combined with the existing mesoscopic observation, this gives an open interval with positive continuous physical source density inside every original mesoscopic window. The channel density lower bound on that interval is still an almost-everywhere assertion. Neither the prescribed window center nor the source-exhaustive cap current is identified pointwise. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no earlier coefficient certificate was rerun.

The inputs are the unchanged [static terminal position estimate](binary-static-terminal-position.md), the scaled pole-subtracted boundary theorem in [completed-source real boundary](binary-completed-source-real-boundary.md#actual-scaled-nonthreshold-window), and the original [mesoscopic radiation window](binary-mesoscopic-radiation-window.md). The new conclusion concerns scalar physical spectral densities. It does not construct an energy derivative or a continuous fiber frame for the binary wave operator.

## Energy range

The new [fixed-rank physical current regularity](fixed-rank-physical-current-regularity.md#zero-energy-resolvent) is a low-energy theorem for the unscaled physical Hamiltonian. The exact dilation is

$$
L=h^{-2/3},\qquad
H_h=L^{-1}U_LH_3U_L^*,\qquad
(U_Lf)(x)=L^{36}f(Lx).
\tag{1}
$$

Thus its fixed physical interval \(|E_{\rm phys}|\le\delta\) becomes \(|E|\le\delta h^{2/3}\). The binary Gaussian core is centered at \(E_0=\nu^2/2+4a_0\), with fixed positive \(a_0\) and fixed large \(\nu\). These intervals are disjoint for small \(h\). A moving-frame subtraction in a local binary chart does not change the spectral parameter in (1).

The appropriate input here is instead the existing fixed-energy [SU(3) nonthreshold continuous resolvent](su3-nonthreshold-continuous-resolvent.md). Its constants may grow without a known rate under (1). Write

$$
\Sigma_{2,h}^+
=h^{2/3}\bigl(\sigma_{\rm p}(H_2)\cap(0,\infty)\bigr),
\qquad
\Omega_h=(0,\infty)\setminus\Sigma_{2,h}^+,
\qquad
\rho=\langle x\rangle.
\tag{2}
$$

At each fixed \(h\), the threshold set has only finitely many points in a compact positive interval. Fix \(1/2<\theta<1\). For \(I\Subset\Omega_h\), choose the slightly larger nonthreshold neighborhood used in the boundary theorem, and let \(Q_I\) remove all actual parent eigenprojections in that neighborhood. Then

$$
\begin{aligned}
B_{I,\pm}(E)
&=\lim_{\eta\downarrow0}
\rho^{-\theta}Q_I(H_h-E\mp i\eta)^{-1}Q_I\rho^{-\theta},
\\
C_{h,I,\theta}
&=\sup_{\substack{E\in I\\0<\eta\le1}}
\left\|\rho^{-\theta}Q_I(H_h-E-i\eta)^{-1}Q_I\rho^{-\theta}\right\|
<\infty .
\end{aligned}
\tag{3}
$$

The limits are norm continuous on \(I\), with norm at most \(C_{h,I,\theta}\). No polynomial bound on this constant is used below.

## Continuous physical density

Define the positive Stone jump

$$
\mathcal D_h(E)
=\frac{B_{I,+}(E)-B_{I,-}(E)}{2\pi i},
\qquad E\in I.
\tag{4}
$$

It is a norm-continuous positive bounded operator, and

$$
\|\mathcal D_h(E)\|
\le\frac{C_{h,I,\theta}}{\pi}.
\tag{5}
$$

These definitions agree on overlapping nonthreshold intervals. Indeed, the difference between the two removed pole sets is a finite sum of eigenprojections whose eigenvalues lie outside the overlap. Each such resolvent term has equal upper and lower boundary values there. Any eigenvalue in the overlap is removed by both choices. Thus (4) defines one norm-continuous operator field on \(\Omega_h\), locally in operator norm.

For \(f,g\in D(\rho^\theta)\), put

$$
k_{fg}(E)
=\left\langle\rho^\theta f,
\mathcal D_h(E)\rho^\theta g\right\rangle,
\qquad
z_f(E)=\mathcal D_h(E)^{1/2}\rho^\theta f.
\tag{6}
$$

Both \(k_{fg}\) and \(z_f\) are continuous on \(\Omega_h\). Continuity of the positive square root is in operator norm. The vector \(z_f(E)\) belongs to the fixed physical Hilbert space; it is a realization of the pole-subtracted physical spectral Gram form, not a chosen binary channel coefficient.

The finite matrix \((k_{f_i f_j}(E))\) is positive for every \(E\in\Omega_h\). In particular,

$$
|k_{fg}(E)|^2\le k_{ff}(E)k_{gg}(E).
\tag{7}
$$

Stone's formula identifies \(k_{fg}(E)\,dE\) with the continuous physical cross-spectral measure locally on \(\Omega_h\). The actual parent point masses are separate; they are not discarded from the physical source itself. This local identification and the overlap argument fix the continuous representative uniquely.

## Completed detector

Let \(f_h\) be any one of the admitted captured seeds, with its original finite seed seminorm bounded, and retain all four terminal histories in \(a_{{\rm out},h}\). Define

$$
\xi_h=W_ha_{{\rm out},h},
\qquad
d_{0,h}=\chi(H_h)J_0(0)f_h,
\qquad
e_h=\xi_h-d_{0,h}.
\tag{8}
$$

The same fixed global energy factor \(\chi\) equals one on the admitted channel rectangle. Exact intertwining gives \(\chi(H_h)\xi_h=\xi_h\). Equation (5) of the static terminal position note proves

$$
\|\rho e_h\|\le Ch^5.
\tag{9}
$$

The initial physical reconstruction has its fixed output cutoff and prescribed captured graphs. Hence \(\|\rho J_0(0)f_h\|\le C\). The global filter preserves \(D(\rho)\), by the established commutator bound \(\|[\rho,\chi(H_h)]\|\le Ch\). Consequently

$$
\|\rho d_{0,h}\|+\|\rho\xi_h\|\le C.
\tag{10}
$$

Any original bounded normalization factor may be included on both sides of (8)–(10). These statements are on the original seed class and do not replace its seminorm by the norm of a cancelling sum.

For every fixed \(s\in D(\rho^\theta)\), (5), (6), and (9) give, at every \(E\in I\),

$$
\boxed{
\begin{aligned}
|k_{\xi_hs}(E)-k_{d_{0,h}s}(E)|
&\le C\,C_{h,I,\theta}h^5\|\rho^\theta s\|,
\\
\|z_{\xi_h}(E)-z_{d_{0,h}}(E)\|
&\le C\,C_{h,I,\theta}^{1/2}h^5,
\\
|k_{\xi_h\xi_h}(E)-k_{d_{0,h}d_{0,h}}(E)|
&\le C\,C_{h,I,\theta}h^5.
\end{aligned}}
\tag{11}
$$

The last line also uses (10). These are bounds for canonical continuous quantities. They do not differentiate \(W_h\), and they require no continuous channel frame. Their constants may still overwhelm the desired radiation signal as \(h\to0\).

To relate them to the original channel representation, write

$$
\alpha_h=\mathscr U_Ka_{{\rm out},h},
\qquad
a_s=\mathscr U_KW_h^*s.
\tag{12}
$$

Since \(W_h\) is isometric with reducing absolutely continuous range, spectral intertwining yields

$$
k_{\xi_hs}(E)=\langle\alpha_h(E),a_s(E)\rangle,
\qquad
k_{\xi_h\xi_h}(E)=\|\alpha_h(E)\|^2
\quad\text{for almost every }E.
\tag{13}
$$

Thus the scalar expressions on the right have canonical continuous representatives, although the separate channel vectors in (12) have only the previously established measurable realization.

## Same mesoscopic detector

For the following consequence, use exactly the detector \(\xi_h=W\alpha_h\) in equation (7) of [mesoscopic radiation](binary-mesoscopic-radiation-window.md#completed-detector). Its seed is the original late \(P004\) detector, with the odd squeezed tangential profile, switched action, physical half-density, and transported bright coefficient. The four histories used to define its \(\alpha_h\) are the ones in (8); no new channel vector is substituted.

The static estimate is an operator estimate on this original captured seed class. It therefore supplies (10) for this \(\xi_h\). The local identification of \(J_0(0)f_h\) with the regular detector is unnecessary for this membership conclusion. For the window estimates below, use separately the already proved unweighted comparison \(\|\xi_h-d_h\|\le Ch^5\) to the original regular detector \(d_h\).

The original contact source \(s_h\) is compactly supported in its physical scaled chart and belongs to \(D(\rho^\theta)\). Let \(t_f\) be the same bounded final time and put

$$
F_h(E)=e^{-it_fE/h}k_{\xi_hs_h}(E),
\qquad
G_h(E)=k_{\xi_h\xi_h}(E).
\tag{14}
$$

These functions are continuous on \(\Omega_h\). The time phase is exact; no global weighted propagation of the unfiltered source is needed to define (14).

Take the original window parameters

$$
\begin{aligned}
E_0&=\frac{\nu^2}{2}+4a_0,
&
|E_c-E_0|&\le L_0\nu\sqrt h,
\\
\delta_h&=h^a,\quad \frac12<a<1,
&
I_{c,h}&=[E_c-\delta_h,E_c+\delta_h],
\\
\psi_{c,h}(E)&=\psi((E-E_c)/\delta_h),
&
0&\le\psi\in C_c^\infty(-1/2,1/2),\quad \psi\ne0 .
\end{aligned}
\tag{15}
$$

The existing window observation, equations (15)–(16) of the mesoscopic note, is exactly

$$
\operatorname{Re}\int\psi_{c,h}(E)F_h(E)\,dE
\ge c h^2\delta_h.
\tag{16}
$$

The accompanying upper detector mass is

$$
\int\psi_{c,h}(E)G_h(E)\,dE
=\langle\xi_h,\psi_{c,h}(H_h)\xi_h\rangle
\le C h^{-1/2}\delta_h.
\tag{17}
$$

For clarity, (17) uses the local flowbox only in the way already established for the window theorem. Its equations (9) and (13) give
\(\langle d_h,\psi_{c,h}(H_h)d_h\rangle
=\int\psi_{c,h}(E)\|D_h(E)\|^2\,dE+O(h^5)\),
with \(\|D_h(E)\|^2\le Ch^{-1/2}\) on the fixed Gaussian core. Replacing \(d_h\) by \(\xi_h\) costs \(O(h^5)\). Since \(h^5=o(h^{-1/2}\delta_h)\), (17) follows. It uses no pointwise bound on the global spectral density and no estimate of \(C_{h,I,\theta}\).

The integrals (16)–(17) run over the entire original window. Child thresholds in that window form a finite set at fixed \(h\), so omitting them does not change these absolutely continuous channel integrals. No uniform distance from those thresholds is assumed.

## Open positive interval

On \(\Omega_h\), define

$$
\ell_h(E)=
\begin{cases}
\displaystyle\frac{|F_h(E)|^2}{G_h(E)},&G_h(E)>0,\\[6pt]
0,&G_h(E)=0.
\end{cases}
\tag{18}
$$

Positivity of the physical Gram matrix implies \(F_h(E)=0\) whenever \(G_h(E)=0\). The function \(\ell_h\) is continuous on the open set \(\{G_h>0\}\) and is lower semicontinuous on \(\Omega_h\). Moreover,

$$
\ell_h(E)\le k_{s_hs_h}(E)
\quad\text{at every }E\in\Omega_h,
\qquad
\ell_h(E)\le\|\mathscr F_{\rm ch}s_h(E)\|^2
\quad\text{for almost every }E.
\tag{19}
$$

The first inequality is the pointwise physical Gram inequality. The second uses (13), so its channel statement retains the almost-everywhere qualification.

Cauchy–Schwarz in the scalar weighted integral, followed by (16)–(17), gives

$$
\begin{aligned}
\left|\int\psi_{c,h}F_h\right|^2
&\le
\left(\int\psi_{c,h}G_h\right)
\left(\int\psi_{c,h}\ell_h\right),
\\
\boxed{\int\psi_{c,h}(E)\ell_h(E)\,dE
&\ge c h^{9/2}\delta_h.}
\end{aligned}
\tag{20}
$$

Since \(\int\psi_{c,h}=C_\psi\delta_h\), there is a point in
\(\{\psi_{c,h}>0\}\cap\Omega_h\cap\{G_h>0\}\)
where \(\ell_h\) exceeds a fixed positive multiple of \(h^{9/2}\). Choose a smaller fixed multiple. Continuity there gives a nonempty open interval

$$
J_{c,h}\subset I_{c,h}\cap\Omega_h
\tag{21}
$$

on which

$$
\boxed{
\begin{aligned}
\ell_h(E)&\ge c_*h^{9/2},
&
k_{s_hs_h}(E)&\ge c_*h^{9/2}
&&\text{for every }E\in J_{c,h},
\\
\|\mathscr F_{\rm ch}s_h(E)\|
&\ge \sqrt{c_*}\,h^{9/4}
&&&&\text{for almost every }E\in J_{c,h}.
\end{aligned}}
\tag{22}
$$

The constant \(c_*>0\) is uniform over the admitted centers for fixed \(L_0,a,\nu\) and sufficiently small \(h\). This conclusion requires no semiclassical estimate for the continuous-resolvent constant. That constant and its unknown continuity modulus affect the location and possible width of \(J_{c,h}\), which are not controlled here.

## Open-set current

The same open set can retain the unchanged cap's positive integrated current. Choose a fixed \(\kappa>0\) smaller than half the mean constant in (20), and put

$$
O_{c,h}
=\{E\in\Omega_h:\psi_{c,h}(E)>0,\ G_h(E)>0,\
\ell_h(E)>\kappa h^{9/2}\}.
\tag{23}
$$

The complement within the weighted window contributes at most
\(\kappa h^{9/2}\int\psi_{c,h}\) to the integral of \(\ell_h\). Equations (19)–(20) therefore imply

$$
\int_{O_{c,h}}\psi_{c,h}(E)
\|\mathscr F_{\rm ch}s_h(E)\|^2\,dE
\ge c h^{9/2}\delta_h.
\tag{24}
$$

Retain the original source-exhaustive cap relations
\(\widehat\beta_h=i\sqrt{h/(2\pi)}\,\mathscr F_{\rm ch}s_h+\epsilon_h\),
\(\gamma_h=\widehat\beta_h+r_h\),
\(\|\epsilon_h\|_2\le Ch^{11/2}\), and
\(\|r_h\|_2\le Ch^{7/2}\).
Multiplication by \(\mathbf1_{O_{c,h}}\sqrt{\psi_{c,h}}\) in these established \(L^2\) identities is legitimate. In particular, for
\(B_O=\|\mathbf1_{O_{c,h}}\sqrt{\psi_{c,h}}\,\widehat\beta_h\|_2\),

$$
\begin{aligned}
B_O&\ge c h^{11/4}\sqrt{\delta_h},\\
\int_{O_{c,h}}\psi_{c,h}(E)j_h(E)\,dE
&\ge h^{-1}\bigl(B_O^2-Ch^{7/2}B_O\bigr)
\ge c h^{9/2}\delta_h.
\end{aligned}
\tag{25}
$$

The relative current error is again \(O(h^{3/4-a/2})\). Thus the cap current has a positive aggregate on an open set where the continuous detector-tested source density has the pointwise lower bound. No continuity of \(j_h\) is used.

One may also choose the interval in (21) to have positive average unweighted current. Equation (25) and \(\int\psi_{c,h}\le C_\psi\delta_h\) give a positive-measure set in \(O_{c,h}\) where \(j_h(E)\ge c h^{9/2}\). Choose a Lebesgue point of \(j_h\) in this set. Since \(O_{c,h}\) is open, a sufficiently small interval \(J_{c,h}\) around that point lies in \(O_{c,h}\) and obeys

$$
\int_{J_{c,h}}j_h(E)\,dE
\ge c h^{9/2}|J_{c,h}|,
\tag{26}
$$

while retaining (22), after decreasing its fixed constant if necessary. The width remains uncontrolled, and (26) does not assert pointwise positivity of the current on that interval.

## Scope

The weighted completed detector removes a specific ambiguity: its scalar spectral pairing with the unchanged source has a canonical continuous value at every nonthreshold energy. The existing window observation then selects an open interval on which the canonical physical continuous density is quantitatively positive. The same interval carries the quantitative binary channel lower bound almost everywhere.

The result does not place the prescribed center \(E_c\) in that interval. It gives no lower bound for the interval's width, no threshold boundary value, and no \(h\)-uniform global resolvent estimate. Equation (11) does not identify the global physical Gram pairing with a local stationary flowbox profile. The source-exhaustive cap and its ordered incoming current remain the unchanged objects of the mesoscopic theorem; (25)–(26) are integrated statements and give neither continuity nor pointwise positivity of that current. No full matching-kernel conclusion or positive-energy point-spectrum conclusion follows.
