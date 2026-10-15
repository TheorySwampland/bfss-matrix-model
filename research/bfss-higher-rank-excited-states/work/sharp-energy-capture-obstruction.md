# Sharp-energy capture obstruction

Date: 2026-10-16. Batch: 047. Status: a quantitative interpolation criterion, an exact radial capture bound, and an identification of the missing energy estimate in the existing BFSS comparison. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full. No previous coefficient certificate was rerun.

## Result

The [fifth-order binary comparison](binary-fifth-order-comparison.md) supplies a physical packet error $O(h^5)$. The [original stationary higher-pair observation](stationary-original-higher-pair-observation.md) has size $h^{13/3}$. Their exponents alone do not give the required comparison with a prescribed-energy incoming channel test.

A precise sufficient additional estimate is an $O(h^4)$ energy derivative of the **comparison error**, in the same norm and normalization as its energy-$L^2$ bound. It would give a pointwise error $O(h^{14/3})$ using an energy window of width $h^{2/3}$. This window is compatible with the actual radial capture uncertainty. Neither the existing packet proof nor the separately established $C^1$ compact-source response proves that small error derivative.

## Interpolation scale

Let $E_0$ be the prescribed scaled energy and let $r_h>0$ be the available energy margin on each side. In one fixed energy-fiber trivialization, suppose a Hilbert-valued comparison error satisfies

$$
\|e_h\|_{L^2(E_0-r_h,E_0+r_h)}\le C_hh^5,
\qquad
\|e_h(E)-e_h(E')\|\le M_h|E-E'|.
\tag{1}
$$

The target norm must be specified. It may be the channel coefficient norm, or the complete local Cauchy norm if the corresponding stationary identification and bounded realization have also been established. In particular, the actual packet estimate $\|d_h-W_ha_h\|\le C_hh^5$ implies $\|\mathscr F_h(W_h^*d_h-a_h)\|_{L^2(dE)}\le C_hh^5$ by the isometry and the [exact channel spectral transform](energy-resolved-contact-observation.md#actual-energy-fiber). This is a genuine consequence of the established physical comparison. It supplies no prescribed-energy bound and does not identify this channel error with the desired incoming-test Cauchy error. The derivative hypothesis in (1) is additional.

Average over $[E_0-\delta,E_0+\delta]$, where $0<\delta\le r_h$. Cauchy--Schwarz and the Lipschitz estimate give

$$
\boxed{
\|e_h(E_0)\|
\le \frac{C_hh^5}{\sqrt{2\delta}}+\frac{M_h\delta}{2}.
}
\tag{2}
$$

Consequently an $o(h^{13/3})$ guarantee from (2) is possible exactly when a window can satisfy

$$
\boxed{
C_h^2h^{4/3}\ll\delta\le r_h,
\qquad
M_h\delta=o(h^{13/3}).
}
\tag{3}
$$

Here $a_h\ll b_h$ means $a_h/b_h\to0$. Existence of such a window is equivalent to

$$
\boxed{
C_h^2h^{4/3}=o(r_h),
\qquad C_h^2M_h=o(h^3).
}
\tag{4}
$$

These are conditions for a guarantee using the stated bounds, not necessary conditions for the actual error itself to be small: a particular error can have cancellations or vanish at $E_0$.

When the optimizing window fits inside the interval, (2) gives

$$
\|e_h(E_0)\|
\le C C_h^{2/3}M_h^{1/3}h^{10/3}.
\tag{5}
$$

In general one may add $C C_hh^5r_h^{-1/2}$ to its right side. Thus $C_h=O(1)$ and $M_h=O(1)$ give only $O(h^{10/3})$. In contrast, $M_h=O(h^4)$ permits $\delta\asymp h^{2/3}$ and gives $O(h^{14/3})=o(h^{13/3})$. If a further realization map has norm $Q_h$, its loss must also be retained: a channel-norm estimate is multiplied by $Q_h$ before it becomes a local Cauchy estimate.

The scale is sharp for the Lipschitz class. For a unit fiber vector $v$, put

$$
e_h(E)=A_h\left(1-\frac{|E-E_0|}{w_h}\right)_+v,
\quad
A_h=h^{13/3},
\quad
w_h=\frac32C_h^2h^{4/3}.
\tag{6}
$$

If its support fits in the available interval, then

$$
\|e_h\|_2=C_hh^5,
\qquad
\operatorname{Lip}(e_h)=\frac{2}{3C_h^2}h^3,
\qquad
\|e_h(E_0)\|=h^{13/3}.
\tag{7}
$$

Smooth approximations have the same powers and show the same obstruction with $C^1$ profiles. The profile can be placed in one actually admitted, strictly open binary fiber and lifted by the isometric physical wave operator. It is therefore compatible with the actual channel Hilbert space and the prescribed physical sector. This proves sharpness of the inference from (1), not saturation by the BFSS comparison error. The narrow test profile is not asserted to belong to the fixed-position captured input class.

## Actual response constant

The batch-046 theorem proves differentiability of the full compact or rapidly decreasing exterior source response

$$
\mathcal B(z)=\mathcal E(z)+S(\bar z)^*G_zS(z).
\tag{8}
$$

Its [explicit derivative bound](positive-threshold-compact-response-c1.md#reflected-varying-source) is

$$
\begin{aligned}
C_{\mathrm{ext},h}
&=M_{\mathcal E'}+2M_{S'}M_u
+C_{R'}M_j^2+C_{V'}M_u^2,\\
M_u&=M_GM_{S,s_0},\qquad
M_j=M_{S,q}+C_{V,4}M_u,
\end{aligned}
\tag{9}
$$

with $1<s_0<5/4$, $q=4-s_0$, and the suprema on both reflected physical sides. Here $M_G$ bounds the actual effective inverse, $M_{S,a}$ the transformed source in $Y_a$, $C_{V,4}$ its four-weight interaction, and $C_{R'}$, $C_{V'}$ the indicated free and interaction derivatives. The elliptic source term and both source derivatives remain in (9).

This is a bound for an individual response, not for the derivative of the error in (1). Even separate $O(1)$ derivative bounds for two responses would give only an $O(1)$ difference bound unless a further cancellation were proved. Moreover, a compact response is a source-sandwiched resolvent; it is not itself a phase-fixed, unit-current incoming channel test.

The exact BFSS scaling is recorded in [stationary contact global transmission](stationary-contact-global-transmission.md#scale). With its unitary dilation $U_L$,

$$
L=h^{-2/3},\qquad
\mathbb H_h=L^{-1}U_LH_3U_L^*,\qquad
\mathcal E_h=LE.
\tag{10}
$$

For energy-independent dilated source columns, the exact resolvent relation gives

$$
\mathcal B_h(z)=L\mathcal B_{\mathrm{phys},h}(Lz),
\qquad
\boxed{\mathcal B_h'(z)=h^{-4/3}
\mathcal B_{\mathrm{phys},h}'(Lz).}
\tag{11}
$$

The physical source may depend on $h$. Energy-dependent columns require their product derivatives as in (9). The theorem's physical constant depends on its fixed energy neighborhood, complete finite child and angular window, complementary gap, source norms and inner collar. At $LE\to\infty$ those data need not remain fixed. Thus (11) supplies an exact scaling factor, but (9) supplies no further uniform power of $h$ for this growing family.

Other retained channel thresholds need not be excluded from (8): the [free radial derivative](free-radial-energy-regularity.md) is continuous through them because the radial indices are $\nu=\ell+7/2\ge7/2$. A chosen incoming channel must itself remain strictly open for unit-current normalization, and the eliminated complementary and filter gaps must remain positive. A full global comparison also retains the actual core matching inverse. Its derivative contains

$$
\partial_E M_{\mathrm{match},h}^{-1}
=-M_{\mathrm{match},h}^{-1}M_{\mathrm{match},h}'
M_{\mathrm{match},h}^{-1}.
\tag{12}
$$

Hence its smallest singular value and the associated source and trace constants enter any claimed uniform bound. Genuine eigenpoles require exclusion or a separately proved regular absolutely continuous chart. Artificial interior Dirichlet poles can instead be retained in the existing augmented matching chart; they are not automatically exclusions from the physical problem.

## Cook time moment

The actual fifth-order reconstruction has residual

$$
\|\mathcal R_h(t)\|\le Ch^6(1+t)^{-3/2}.
\tag{13}
$$

Its Cook integral is bounded by $h^{-1}\int\|\mathcal R_h(t)\|dt=O(h^5)$. A formal energy differentiation of the Fourier phase inserts $t/h$. The corresponding norm majorant would be

$$
Ch^4\int_0^\infty t(1+t)^{-3/2}\,dt,
\tag{14}
$$

which diverges. Even before the weakening caused by capture tails, the final $h^6(1+t)^{-2}$ term has a logarithmically divergent first time moment. The retained source integrals likewise have only the established $(1+t)^{-1}$ tail bounds.

Thus the five external-frame derivatives in the construction do not prove one total-energy derivative of its final comparison error. Formula (14) identifies a missing weighted-time estimate; it does not prove that the actual derivative fails to exist. Oscillatory cancellation or a new stationary construction could supply a stronger estimate.

## Exact postfilter

There is a useful way to narrow a window without replacing the fixed smooth filters inside the reconstruction. Write the normalized comparison as

$$
\|d_h-W_ha_h\|\le\epsilon_h=C_hh^5,
\qquad \|d_h\|=\|a_h\|=1.
\tag{15}
$$

For every bounded Borel $\Phi_\delta$ with $\|\Phi_\delta\|_\infty\le1$, the exact intertwining gives

$$
\|\Phi_\delta(\mathbb H_h)d_h
-W_h\Phi_\delta(K_h)a_h\|\le\epsilon_h.
\tag{16}
$$

The constant is unchanged; no derivative of the narrow filter is used. Put $m_\delta=\|\Phi_\delta(K_h)a_h\|$. If $m_\delta>\epsilon_h$, separate normalization gives

$$
\boxed{
\left\|
\frac{\Phi_\delta(\mathbb H_h)d_h}
{\|\Phi_\delta(\mathbb H_h)d_h\|}
-\frac{W_h\Phi_\delta(K_h)a_h}{m_\delta}
\right\|
\le\frac{2\epsilon_h}{m_\delta}.
}
\tag{17}
$$

A separate lower bound $m_\delta^2\ge c\delta$ would give $O(h^5\delta^{-1/2})$. The packet theorem does not supply that lower bound at a prescribed energy. Filtering also changes the detector's local profile and position spread. Thus (17) neither preserves the original local Cauchy row automatically nor constructs the stationary incoming comparison required in (1).

## Radial capture uncertainty

The exact binary comparison operator is $K_h=A_h+p_y^2/2$ on the relative $\mathbb R^9$ coordinate. Use $r=|y|$, which preserves the fixed ordinary type, and the physical radial momentum before the $r^4$ half-density conjugation,

$$
p_r=-ih\left(\partial_r+\frac4r\right).
\tag{18}
$$

On the captured smooth domain away from $r=0$, the child Hamiltonian and the angular centrifugal operator commute with $r$. Direct calculation gives

$$
[r,K_h]=ihp_r.
\tag{19}
$$

For a normalized outgoing captured state with $\langle p_r\rangle\ge p_*>0$ and $\Delta r\le L_0$ independent of $h$, the Robertson inequality therefore yields

$$
\boxed{\Delta K_h\ge\frac{hp_*}{2L_0}.}
\tag{20}
$$

Quantified microlocal errors can be subtracted from $p_*$ before applying the same inequality. No Cartesian momentum expectation is used; it can vanish after angular projection.

An exact energy band $|K_h-E_0|\le\delta$ has $\Delta K_h\le\delta$. Remaining in the same outgoing, bounded-position-spread capture class consequently requires $\delta\ge ch$. Postfiltering in (16) is still a valid bounded operation when it leaves that class, but the local normalized comparison then requires a new mass and shape estimate. This is an obstruction to reusing the old capture theorem with arbitrarily narrow bands, not to the existence of sharp-energy scattering states.

In particular, the sufficient interpolation window $\delta\asymp h^{2/3}$ associated with an $O(h^4)$ error derivative is larger than $h$ and is allowed by (20). Establishing that derivative, the actual incoming stationary identification, and its local Cauchy normalization remains the concrete next estimate. No nonzero global radiation conclusion follows from the present scale calculation alone.
