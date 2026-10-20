# Binary compact response factor

Date: 2026-10-20. Batch: 067. Status: a new quantitative reduction of the actual completed comparison error to a response on one fixed compact physical annulus. The direct exterior contribution is uniformly \(O(h^{9/2})\) at each admitted energy. The remaining factor uses the full physical resolvent on the unchanged error. Its smallness is not proved here. The unit [ENTRY](../ENTRY.md) was reread in full; no old coefficient calculation or independent review was run.

## Result

Keep the exact original preparation, four source histories, channel wave operator \(W_h\), and outgoing coefficient \(a_{{\rm out},h}\). Put

$$
e_h=W_ha_{{\rm out},h}-J_0(0)f_h,
\qquad
e_{0,h}=\chi(H_h)e_h.
\tag{1}
$$

The fixed global physical energy function \(\chi\) equals one on the original admitted channel window. The [static terminal position estimate](binary-static-terminal-position.md) proves

$$
\|e_{0,h}\|+\|\rho e_{0,h}\|\le Ch^5,
\qquad \rho=\langle x\rangle.
\tag{2}
$$

Let \(\Pi(E)\) be the original smooth output-channel cutoff, whose outer momentum has a fixed positive lower bound \(k\ge a>0\). No other channels are removed from an exterior inverse or from the physical matching problem. Denote the corresponding coarea-normalized wave-operator transform by

$$
\Gamma_W^\Pi(E)=\Pi(E)(\mathscr F_KW_h^*)_E.
\tag{3}
$$

There is one fixed sufficiently large physical exterior, a scalar cutoff \(\eta_\infty\) which is zero near its inner boundary and one farther out, and an actual physical source-column map \(C_h(E)\), supported in one fixed compact annulus \(\mathcal A\), such that

$$
\boxed{
\Gamma_W^\Pi(E)e_{0,h}
=\Gamma_{\rm ext}^\Pi(E)(\eta_\infty e_{0,h})
-C_h(E)^*R_H^+(E)e_{0,h}.
}
\tag{4}
$$

Here \(R_H^+(E)\) is the full physical outgoing resolvent boundary value and \(\Gamma_{\rm ext}^\Pi\) is the transform for the exact physical Dirichlet exterior. The identity holds on a fixed-\(h\) regular nonthreshold patch, or in its limiting stationary sense with the complete radiation product retained at a nonradiating pole. It identifies the original almost-everywhere channel coefficient; it does not choose a new incoming field.

The two external factors obey the uniform estimates

$$
\boxed{
\|\Gamma_{\rm ext}^\Pi(E)F\|
\le Ch^{-1/2}\|\rho F\|,
\qquad
\|C_h(E)\|_{\mathcal C_\Pi(E)\to L^2(\mathcal A)}
\le Ch^{1/2}.
}
\tag{5}
$$

The constants are uniform over every retained child threshold and multiplicity. They may depend on the fixed original momentum plateau, scaled energy ceiling, and chosen exterior radius. Consequently

$$
\boxed{
\Gamma_W^\Pi(E)e_{0,h}
=O_{\mathcal C_\Pi(E)}(h^{9/2})
-C_h(E)^*R_H^+(E)e_{0,h}.
}
\tag{6}
$$

All uncontrolled physical return is now contained in the displayed compact-annulus response. The source of that response remains the entire \(e_{0,h}\), including its exact completed-wave component. No continued capture of the physical evolution is assumed.

## Asymmetric exterior inverse

Use the complete fixed scaled child window, normalized physical projection, and actual complementary inverse of [scaled exterior interaction](binary-scaled-exterior-interaction.md). Write

$$
R_Q(E)=(D-E)^{-1},
\qquad
V_h(E)=E_{\rm raw}-b^*R_Q(E)b.
\tag{7}
$$

The complement contains every omitted child, fast, off-tube, and regular component. Its fixed gap and all cutoff and Gram estimates are those of that construction. In the retained weighted natural form spaces,

$$
\|V_h(E)\|_{X_{h,q}\to Y_{h,q+5/2}}\le C_qh^2.
\tag{8}
$$

The free radial kernel used there satisfies

$$
|G_{0,h}(r,t;E)|\le 2h^{-2}\min(r,t)
\tag{9}
$$

uniformly in every retained angular degree, open channel, closed channel, and threshold. Its source is [uniform free radial derivative](uniform-free-radial-derivative.md), equations (16)–(24), with the semiclassical scaling already recorded in the scaled exterior note.

The same kernel yields a useful asymmetric bound. For \(p,q>1/2\) and \(p+q>2\), integration over \(r<t\) and \(t<r\) gives

$$
\begin{aligned}
\|G_{0,h}(E)\|_{L^2_q\to L^2_{-p}}
&\le C_{p,q}h^{-2}R_0^{2-p-q},\\
C_{p,q}^2
&=
\frac{4}{2(p+q)-4}
\left(\frac1{2q-1}+\frac1{2p-1}\right).
\end{aligned}
\tag{10}
$$

This is a direct weighted Hilbert-Schmidt majorant. It is an operator norm on the orthogonal direct sum, so no factor counting channels occurs.

The massive-inverse form lift in the same free note applies on the two unequal weighted sides. It inserts the bounded-energy massive resolvent once on each side, retains the nonnegative child and angular forms, and gives

$$
\|G_{0,h}(E)\|_{Y_{h,q}\to X_{h,-p}}
\le C_{p,q,I_*}h^{-2}R_0^{2-p-q}.
\tag{11}
$$

The lift uses \(h\partial_r\), not an unscaled derivative or a normal derivative commuted through the Dirichlet boundary. In particular,

$$
\|G_{0,h}^{\pm}(E)\|_{Y_{h,3/2}\to X_{h,-1}}
\le Ch^{-2}R_0^{-1/2}.
\tag{12}
$$

Combining (8) at \(q=-1\) with (12), choose the fixed radius so that

$$
\|G_{0,h}^{\pm}(E)V_h(E)\|_{X_{h,-1}\to X_{h,-1}}
\le CR_0^{-1/2}<\frac12.
\tag{13}
$$

This extends the actual exterior Neumann inverse to the weight needed by one physical position moment. It uses the same complete nonlocal interaction and includes all repeated transitions.

## Exterior generalized wave

Use precisely the coarea normalization of the original comparison transform. The free generalized wave in an admitted output channel has the radial normalization factor of size
\(h^{-1/2}k^{-1/2}\). Its angular and child vectors are orthonormal.

The original selected shell has \(k\ge a\), and the complete ordinary-sector angular estimate is \(h\ell\le C\). Thus one fixed \(R_0\) places every selected free radial wave beyond its turning region. More explicitly, for \(n=\ell+3\), enlarge \(R_0\) so that \(kr/h\ge4n\). The positive polynomial for the squared modulus of the half-integer Hankel wave is then bounded by a uniform geometric series. Its derivative recurrence also bounds \(h\partial_r\) uniformly. The real Dirichlet reflection coefficient has modulus one. These give, for the actual free incoming generalized-wave column,

$$
\|\Phi_{0,h}^-(E)\|_{\mathcal C_\Pi(E)\to X_{h,-1}}
\le Ch^{-1/2}.
\tag{14}
$$

This argument uses the orthogonal direct-sum norm, not a sum over the growing child window.

The exact distorted retained column is

$$
\Phi_{{\rm ret},h}^-(E)
=\bigl(I+G_{0,h}^-(E)V_h(E)\bigr)^{-1}
\Phi_{0,h}^-(E).
\tag{15}
$$

Equation (13) therefore gives the same bound as (14). Its full physical reconstruction is

$$
\Phi_{{\rm ext},h}^-(E)
=\mathcal I\Phi_{{\rm ret},h}^-(E)
-R_Q(E)b\Phi_{{\rm ret},h}^-(E).
\tag{16}
$$

The actual complementary weighted inverse and extraction estimates imply

$$
\|\Phi_{{\rm ext},h}^-(E)\|
_{\mathcal C_\Pi(E)\to\mathcal D_{H_{\rm ext},-1}}
\le Ch^{-1/2}.
\tag{17}
$$

The weighted charge form graph controls its weighted Hilbert norm. Taking the adjoint pairing with a physical \(F\) proves the first bound in (5):

$$
\Gamma_{\rm ext}^\Pi(E)F
=\Phi_{{\rm ext},h}^-(E)^*F.
\tag{18}
$$

For clarity, the exact forced exterior inverse still has the form

$$
R_{\rm ext}^+(E)F
=R_Q(E)QF+
\bigl(\mathcal I-R_Q(E)b\bigr)G_h^+(E)
\bigl(\mathcal I^*F-b^*R_Q(E)QF\bigr).
\tag{19}
$$

The independent high-output term in (19) remains in the physical solution. Its influence on the radiating coefficient is included by the effective source in parentheses, equivalently by the complementary part of the test (16). Neither it nor the repeated-interaction part of \(G_h^+\) is omitted in (18).

## Compact physical column

Choose \(\eta_\infty(\widetilde r)\) with its derivative supported in a fixed compact annulus \(\mathcal A\Subset\Omega_{R_0}\). Here \(\widetilde r\asymp\rho\) is the invariant exterior radius. Define

$$
C_h(E)=[H_h,\eta_\infty]\Phi_{{\rm ext},h}^-(E).
\tag{20}
$$

This is an actual full physical column. The local homogeneous equation and scalar IMS identity give, on a slightly larger fixed annulus,

$$
\|p_x\,\zeta\Phi_{{\rm ext},h}^-(E)\|
\le C\|\zeta_1\Phi_{{\rm ext},h}^-(E)\|
\le Ch^{-1/2}.
\tag{21}
$$

The constant may depend on the fixed annulus. The fermionic potential is bounded there by \(C R_0\), and the quartic part is nonnegative; hence the local kinetic estimate follows from the local physical form. It is not a global claim that kinetic energy is bounded by \(H_h\).

The exact scalar commutator is first order:

$$
[H_h,\eta_\infty]
=-h^2\nabla\eta_\infty\cdot\nabla
-\frac{h^2}{2}\Delta\eta_\infty.
\tag{22}
$$

Equations (17), (21), and (22) prove the second estimate in (5), with support in \(\mathcal A\). Every fast and child component of the generalized wave has participated in this calculation.

## Full resolvent identity

Let \(F\) be a physical source with one position moment, and set \(u=R_H^+(E)F\) on a regular nonthreshold patch. Since \(\eta_\infty u\) vanishes near the artificial inner boundary, the exact exterior Dirichlet identity is

$$
\eta_\infty u
=R_{\rm ext}^+(E)
\bigl(\eta_\infty F+[H_h,\eta_\infty]u\bigr).
\tag{23}
$$

Both sides have the same outgoing amplitudes as the full physical solution at infinity. The free spectral-to-radiation normalization is identical for the full and exterior problems because their admitted comparison channel is the same. Thus stationary extraction of (23) gives

$$
\Gamma_W^\Pi(E)F
=\Gamma_{\rm ext}^\Pi(E)(\eta_\infty F)
+\Phi_{{\rm ext},h}^-(E)^*[H_h,\eta_\infty]u.
\tag{24}
$$

The scalar commutator is skew-adjoint on the compact annulus. Its last pairing is therefore \(-C_h(E)^*u\), proving (4). Initially this follows on compact physical sources and regular resolvent heights; the weighted boundary limit and source approximation extend it to (2).

The source need not vanish near the core, and no split into an assumed exterior birth and an early omitted interval occurs. In particular (24) applies to the whole completed error in (1), including its coherent backward Cook integral.

At a genuine point-state pole, one must retain the full radiation product in (24). Its nonradiating residue is annihilated, as in [source return dwell](binary-source-return-dwell.md). A norm estimate for a separate singular resolvent factor is not justified there. No weighted bound for a newly projected source is assumed.

## Prescribed-energy implication and limitation

Because \(\chi=1\) on the admitted channel, \(\Gamma_W^\Pi e_{0,h}=\Gamma_W^\Pi e_h\). Thus (6) is a reduction of the actual original channel error.

Away from a pole, choose a compact scalar \(\zeta_{\mathcal A}=1\) on \(\mathcal A\). Equations (5)–(6) give the explicit bound

$$
\|\Gamma_W^\Pi(E)e_h\|
\le Ch^{9/2}
+Ch^{1/2}\|\zeta_{\mathcal A}R_H^+(E)e_{0,h}\|.
\tag{25}
$$

The source-specific product in (6) is sharper and remains the correct object when pole cancellations matter.

For a target energy-fiber signal of size \(h^\alpha\), with \(\alpha<9/2\), it is enough to bound that actual compact product by \(o(h^\alpha)\). A sufficient compact-field estimate is

$$
\|\zeta_{\mathcal A}R_H^+(E)e_{0,h}\|
=o(h^{\alpha-1/2}).
\tag{26}
$$

For example, an \(h^{9/4}\) signal would require \(o(h^{7/4})\) in (26). An independently proved localized resolvent bound
\(\|\zeta_{\mathcal A}R_H^+(E)\chi_1(H_h)\rho^{-1}\|\le Ch^{-m}\),
where \(\chi_1=1\) on \(\operatorname{supp}\chi\),
with \(m<11/2-\alpha\) would suffice by (2), on a patch where that separate bound is meaningful. Such a uniform bound is not proved here.

The genuine advance is the exact compact response factor (4), the uniform external estimates (5), and the \(h^{9/2}\) controlled term for the actual error. A first energy derivative of the exterior transform requires its own argument; one position moment alone does not bound a fixed-energy differentiated Fourier trace. This note therefore does not claim the strong \(T_KW_h^*\) graph or prescribe the value of the remaining core response.
