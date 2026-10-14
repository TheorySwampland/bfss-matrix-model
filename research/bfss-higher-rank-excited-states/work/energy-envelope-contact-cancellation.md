# Energy envelope contact cancellation

Date: 2026-10-14. Batch: 040. Status: an exact energy-coordinate calculation for the full frozen contact Yukawa matrix, and cancellation of the known radial-envelope coefficient under a specified change of source. The derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full. No unchanged certificate was rerun and no passage precision was increased.

The $h^{7/6}$ contact coefficient in [the fixed-type packet](fixed-type-crossing-packet.md) differentiates the incoming normal momentum radius. That radius is, to first order at contact, an energy coordinate. A source that is pure in each frozen total-energy fiber differs from the original bare momentum-shell source by a full-Clifford bright correction of order $\sqrt h$. Its bright passage cancels the known radial derivative. This changes the preparation in the same physical endpoint gauge; it does not cancel the radiation of the original packet merely by projecting that packet onto energy.

## Contact energy coordinate

Keep $\Lambda=(6,6,6,0)$, physical conjugation sign $-1$, all retained Clifford factors, the normalized angular coefficient $T(\omega)$ and the original tangential envelope. Write $r=|p|$ for the normal momentum radius, with $r$ in a fixed annulus about $\nu>0$. At the central contact the diagonal matrix symbol in the triangle occupation is

$$
K_T(r)=\frac{r^2}{2}+hY_T+V_0,
\qquad V_0=2\sqrt2R_0.
\tag{1}
$$

Here $Y_T$ is the complete collinear Yukawa matrix, not a scalar expectation. The scalar shape variables are frozen only in (1); the distinction from the full operator is stated below.

Use the flattened radial measure $dr$. With the finite spectral resolution $Y_T=\sum_y y\Pi_y$, define

$$
k_y(r)=\sqrt{r^2+2hy},
\qquad
(W_{T,h}a)(r)
=\sum_y\Pi_y\sqrt{\frac{r}{k_y(r)}}\,a(k_y(r)).
\tag{2}
$$

For small $h$, this is well defined on the fixed annulus. It is an exact isometry between the corresponding energy windows because $dk_y/dr=r/k_y$. Its inverse uses $r_y(k)=\sqrt{k^2-2hy}$. Moreover,

$$
\boxed{
K_TW_{T,h}
=W_{T,h}\left(\frac{r^2}{2}+V_0\right).
}
\tag{3}
$$

Thus $W_{T,h}$ is an exact change from the common total-energy coordinate to the physical momentum coordinate for (1). No inverse of a finite-ray transition matrix enters this construction.

For a fixed Schwartz profile, or a fixed finite profile space, set

$$
a_{h,f}(r)=h^{-1/4}\zeta(r)
f\left(\frac{r-\nu}{\sqrt h}\right).
\tag{4}
$$

The unchanged cutoff $\zeta$ equals one near $\nu$. Taylor expansion of the explicit exact map (2) gives, in every fixed scaled radial graph norm used in the packet proof,

$$
W_{T,h}(a_{h,f}T)
=a_{h,f}T
+hY_T\left(\frac1r\partial_r-\frac1{2r^2}\right)(a_{h,f}T)
+O_f(h).
\tag{5}
$$

The term containing $a_{h,f}'$ has norm $O_f(\sqrt h)$; the Jacobian term has norm $O_f(h)$. The remainder bound follows from $h^2\|\partial_r^2a_{h,f}\|=O_f(h)$ and bounded matrix powers of $Y_T$. The first-order radial differential operator in (5) is skew-adjoint in $dr$, as required by the exact isometry. Restoring $r^{-7/2}$ gives the original eight-dimensional normal half-density; it does not change the leading derivative coefficient.

## Bright passage sign

Put

$$
\mathcal K(r)=\sqrt\chi\,c_1(\alpha r^2)^{-2/3},
\qquad
\beta(\omega)=L_{D,\omega}Y_TT(\omega),
\qquad L_{D,p}=rL_{D,\omega}.
\tag{6}
$$

The source satisfies $L_{D,p}T(\omega)=0$, and $\|\beta(\omega)\|_{\mathrm{HS}}=b_Y$. The accepted dark packet coefficient, written before replacing its smooth radial multiplier by its central value, is

$$
-h^{5/3}\mathcal K(r)a_{h,f}'(r)\beta(\omega)
+O_f(h^{19/16}).
\tag{7}
$$

The common normal half-density $\Omega_7^{-1/2}r^{-7/2}$ and tangential envelope are implicit in (7). Its norm scale is $h^{7/6}$. The sign follows from the product of the displayed $i h^{2/3}$ contact coefficient and $q=ih\partial_p$ in the fixed-type calculation.

The required bright coefficient follows directly from the same packet Born integral. Its leading interaction is

$$
-i\sqrt\chi\int_{-\rho}^{\rho}
e^{i\alpha r^2t^3/(3h)}\,tL_{D,p}\,dt,
\qquad \rho=h^{5/16}.
\tag{8}
$$

The linear cubic moment is

$$
I_1=i c_1h^{2/3}(\alpha r^2)^{-2/3}+O(h/\rho).
\tag{9}
$$

Consequently the bright row has the positive sign

$$
h^{2/3}\mathcal K(r)L_{D,p}.
\tag{10}
$$

This is a packet coefficient obtained from the actual normal kinetic reference and its normalized moments; it is not inferred from a finite-dimensional right inverse.

For the specific correction

$$
X_{h,f}(p)
=\Omega_7^{-1/2}r^{-7/2}
\frac h r a_{h,f}'(r)Y_TT(\omega),
\tag{11}
$$

the same dressed local passage obeys

$$
\boxed{
P_D\mathscr S_{\Lambda,h}^{d}(g_{\sigma_h}X_{h,f})
=h^{5/3}\mathcal K(r)a_{h,f}'(r)\beta(\omega)
+O_f(h^{19/16}),
}
\tag{12}
$$

where the unchanged radial half-density and tangential factor on the right are again implicit.

Here is the remainder argument at the existing precision. The correction has norm $O_f(\sqrt h)$ and the same scaled Cartesian moments as the original shell. The tail of (9), multiplied by that norm, is $h^{3/2}/\rho=h^{19/16}$. Each annular endpoint rotation has the same bound $h\rho^{-1}\|X_{h,f}\|$, so its contribution may be included directly in this remainder. The $q$ part of the vertex costs $O_f(h\rho)$, and expanding internal transport once costs at most $O_f(h\rho^2+\sqrt h\rho^3)$.

For the relative quadratic propagator, use (27) of [angular radial dynamics](angular-radial-crossing-dynamics.md). Its first dilation term on $L_{D,p}X_{h,f}$ has norm bounded by $Ct^2$: the factor $t^2/h$ acts on a dilation moment of size $O_f(h)$. The leading vertex adds $t$, giving $O_f(\rho^4)$. The remainder in that same estimate, multiplied by $t\sqrt h$ and integrated, is
$O_f(\sqrt h\rho^3+h^{-1/2}\rho^6)$. The harmonic Heisenberg correction costs $O_f(h\rho^3+\sqrt h\rho^4)$. Every displayed power is smaller than $h^{19/16}$.

For comparison with the actual scalar shape operator, bound (34) of the fixed-type packet is $O(\rho^4)$ on the existing window. Weighted Duhamel for the first bright action, including one position insertion, therefore costs at most $O_f(h^{-1/2}\rho^7)$. The actual vertex remainder contributes
$O_f(\sqrt h[\sigma_h\rho^2+\pi_h\rho^3+\rho^4])$, where $\sigma_h=h^{2/3}$ and $\pi_h=h^{1/3}$. Smooth within-block corrections cost at most the already sufficient $O_f(\sqrt h\rho^3)$; graph-bounded order-$h^2$ Hamiltonian corrections cost $O_f(h^{3/2}\rho)$. The second Dyson term from $T$ to $D$ vanishes by the retained first-order star graph. Subsequent terms cost at most $O_f(\sqrt h\rho^4)$ with fixed local vertex cutoffs and the same weighted first-action bound. Extra occupations start at the retained second order and satisfy the preceding smaller bound.

These estimates use the actual scalar and matrix operators; no singular compensated angular term is extracted as a small multiplier. They prove (12) on this inserted family without requiring a uniform bright estimate on arbitrary source data.

## Cancellation in the original gauge

Define the new contact coefficient by applying $W_{T,h}$ to its flattened radial part and leaving the tangential envelope unchanged. Equations (5), (7) and (12) give

$$
\boxed{
P_D\mathscr S_{\Lambda,h}^{d}
\bigl(g_{\sigma_h}W_{T,h}F_{h,f}\bigr)
=O_f(h^{19/16}).
}
\tag{13}
$$

Here $W_{T,h}F_{h,f}$ includes flattening and restoration of $r^{-7/2}$. Call the remaining input after subtraction of $F_{h,f}+X_{h,f}$ by $R_{h,f}$. The integral Taylor remainder is a sum of $h^2a_{h,f}''(r+O(h))$ terms with smooth bounded matrix coefficients, lower differentiated terms, and the Jacobian term of size $h a_{h,f}$. Consequently every fixed normal moment satisfies

$$
\|q^\mu p^\gamma R_{h,f}\|
\le C_{\mu\gamma,f}h^{1+|\mu|/2}.
\tag{13a}
$$

The normalized tangential graph bounds retain the same factor $h$, since their envelope is unchanged. These bounds propagate under the block-diagonal reference, giving $\|qD_T(t)R_{h,f}\|\le C_fh(\sqrt h+|t|)$. Its first off-diagonal action is therefore at most $C_f(h^{3/2}\rho+h\rho^2)=O_f(h\rho^2)$, and subsequent bounded-cutoff Dyson terms preserve this bound. The endpoint terms cost $O_f(h^2/\rho)$. This proves the stated negligible contribution of the Taylor remainder, not merely its unweighted norm. The conclusion removes the previously computed $h^{7/6}$ term; it does not determine the next coefficient or give an exact dark source.

The physical incoming map remains exactly

$$
\mathcal J_2U_{\mathrm{nf}}T_\rho D_h(-\rho,0),
\tag{14}
$$

with its original filters, density convention and angular/Weyl lift. Apply this whole map to the modified contact coefficient, and use the same reconstructed outgoing occupation. Exact normalization changes no coefficient in (13).

The precise physical comparison is (10) of [second-order band dressing](second-order-band-dressing.md): its actual filtered operator defect is $O(h^3)$ and its tube propagation error is $Ch^2|\tau|$. Its full-space statement (43) gives $C_T h^2$ on bounded fixed-interior seeds, retaining the nonlocal dressing and filters. The inserted family $X_{h,f}/\sqrt h$ satisfies the same bounded Cartesian graphs and interior localization, so homogeneity gives $O_f(h^{5/2})$ full-space comparison error on $X_{h,f}$; the tube part is $O_f(h^{5/2}\rho)$ here. Similarly (13a) gives $O_f(h^3)$ on $R_{h,f}$. For the complete unit source the unchanged $O_f(h^2)$ estimate suffices. The [physical preparation statement](actual-radial-crossing-packet.md#physical-preparation) also retains the reconstruction Gram error $O(h^4)$ and the fixed filters explicitly. These powers are smaller than the remainder in (13).

Thus the cancellation concerns a new physical local preparation in the original source gauge; an endpoint factor or its virtual component has not been discarded.

Because $Y_T$ is the full equivariant contact matrix and $W_{T,h}$ is a function of it and the scalar radius, the modification preserves the ordinary type, physical conjugation sign and disconnected Weyl condition. The odd tangential asymmetry profile remains present. The modified preparation includes the explicit $O(\sqrt h)$ bright triangle component (11), outside the unmodified radial source family.

## What energy restriction means

The original source is $a_{h,f}(r)T(\omega)$, without the correction (11). Its coefficient in the exact energy coordinates of (1) is instead

$$
W_{T,h}^*(a_{h,f}T)
=a_{h,f}T
-hY_T\left(\frac1r\partial_r-\frac1{2r^2}\right)(a_{h,f}T)
+O_f(h).
\tag{15}
$$

Thus a sharp-energy restriction of that original source contains a bright coefficient proportional to $-h a_{h,f}'Y_TT/r$. Its passage has the same negative radial-derivative sign as (7). The original packet observation is consistent with this energy-fiber description and is not invalidated by (13).

In contrast, $W_{T,h}(a_{h,f}T)$ is the preparation that has pure coefficient $T$ at each common frozen total energy. Its derivative of the common energy envelope cancels. Stationarity alone does not require arbitrary incoming data to be pure in that coefficient. Formula (13) therefore identifies a preparation issue, not a universal stationary darkness theorem.

A conditional check is the energy intertwining identity. Suppose a matched stationary contact map, expressed in bare radial coordinates, has

$$
A_h=h^{2/3}B(r)+h^{5/3}[D(r)\partial_r+C(r)]+\cdots
\tag{16}
$$

and intertwines $r^2/2+hY_T$ with $r^2/2+hY_D$ through this order. Its derivative coefficient must satisfy

$$
rD=Y_DB-BY_T.
\tag{17}
$$

For $B=\mathcal K L_{D,p}$ and $BT=0$, this forces $DT=-\mathcal K\beta$, exactly the derivative in (7). Conjugating (16) by $W_{D,h}^*$ and $W_{T,h}$ removes the energy derivative by (17). This explains the cancellation algebraically. It is a necessary condition for such a stationary map, not a construction of the actual stationary map.

## Scalar shape and stationary scope

The full principal energy at the central phase point is

$$
e_0=\frac12(r^2+p_R^2+p_C^2)+2\sqrt2R,
\qquad de_0=\nu\,dr+2\sqrt2\,dR.
\tag{18}
$$

In a local contact direction $\omega$, write $q=s\omega+y$ and $p=\varrho\omega+\eta$. At the central section $s=0$, the positive normal momentum is determined by the scalar energy as

$$
\varrho_E
=\sqrt{2(E-2\sqrt2R)-p_R^2-p_C^2-|\eta|^2}
\tag{19}
$$

at the contact point, with the actual scalar potential and metric corrections retained away from it. The Hamilton field there is $\nu\partial_s-2\sqrt2\partial_{p_R}$. Consequently $\partial_r$ at fixed $R$ is energy-normal, while $\partial_R-(2\sqrt2/\nu)\partial_r$ is tangent to the energy surface. A genuinely transverse fixed-energy profile may vary in that combination; its observation coefficient has not been calculated here.

For the existing squeezed tangential family, $R-R_0,C=O(h^{2/3})$ and $p_R,p_C=O(h^{1/3})$. At fixed energy these allow radial changes of order $h^{2/3}$, whereas the old variable $x=(r-\nu)/\sqrt h$ varies on the larger energy-envelope scale. The old independent Hermite profiles in $x$ therefore cannot simply be reinterpreted as an arbitrary on-shell transverse family.

The scalar shape energy also differs from (1) by $2\sqrt2(R-R_0)$, tangential kinetic terms, the normal quadratic potential and actual metric terms. These are differential operators, and some of their variations are larger than $hY_T$ on the chosen squeezed family. Equation (2) does not flatten them or construct their Poisson solution. At the symbol level a positive on-shell normal root has the Clifford shift $-hY_T/\varrho_E$; the actual Cauchy identification must additionally retain scalar transport, half-density, connection, source reconstruction and conormal trace. No finite-ray inverse supplies those maps.

The achieved result is the controlled cancellation (13) under an exactly defined frozen-energy source correction, in the original physical local gauge. To obtain a nonzero stationary radiation theorem one still needs the actual energy-dependent Poisson input, its on-shell transverse observation, and the exterior radiation comparison at that energy. Neither universal cancellation nor a positive fixed-energy Gram follows from the packet coefficient alone.
