# Spectator planar Cartesian matching source

Date: 2026-10-22. Batch: 078. Status: an actual lower bound for the source created by a mismatched Cartesian return collar, with its occupied-phase separation and full residual scaling; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [finite quantum map](spectator-planar-finite-quantum-map.md), [finite canonical return and momentum gap](spectator-planar-finite-canonical-map.md), and [zero planar endpoint flux](spectator-planar-endpoint-zero-flux.md), together with the new [complete coupled-port relation](spectator-planar-coupled-port.md). No old coefficient, enclosure, or finite-flight calculation is rerun.

## Result

Let \(R\ge1\) be the homogeneous scale of one of the actual covered nonlinear planar returns, and put

$$
\epsilon=\frac h{R^3}.
\tag{1}
$$

The return ends on the full Cartesian port near \(c=0,\ p_c\ne0\). Fix a small final flow box, one smooth normalized transition profile \(\chi\), and compatible physical positive-flux traces on this box. All choices are fixed in normalized variables.

Suppose the incident finite Poisson piece has return trace \(a\), and a proposed continuation on the same complete root has trace \(b\). Both traces lie in a common compact plateau of the inherited physical trace space. There is a properly localized physical source operator \(\mathcal J_{h,R}\), defined by that actual collar, such that

$$
c\|d\|
\le\|\mathcal J_{h,R}d\|
\le C\|d\|,
\qquad d=a-b,
\tag{2}
$$

and the glued Poisson field has the local source

$$
\boxed{
\Gamma_{\mathrm{ret},R}P_{h,\zeta}u_{\mathrm{glue}}
=h\sqrt R\,\mathcal J_{h,R}(a-b)
+\mathcal R_{h,R}^{(N)}(a,b),
}
\tag{3}
$$

with

$$
\|\mathcal R_{h,R}^{(N)}(a,b)\|
\le C_Nh\sqrt R\,\epsilon^N
(\|a\|+\|b\|).
\tag{4}
$$

For each prescribed finite \(N\), the parametrix order is chosen accordingly. The constants in (2) are uniform for small \(\epsilon\), bounded real \(\zeta\), and \(R\ge1\). The operator and both trace spaces retain all forty-four tangential pairs and the full Clifford coefficient space.

Thus a return mismatch has physical cost \(h\sqrt R\) times its positive-flux amplitude. This is a lower bound for an actual endpoint-current operator, rather than only the earlier upper bound of that scale.

## Actual final flow box

Use the selected later crossing of the invariant return port from the canonical-map theorem. Its Cartesian chart has a nonzero normal covector, and the whole small final collar is uniformly transverse. The earlier radial maximum is outside this chart. The normalized energy is the actual value

$$
E_\epsilon=\zeta\epsilon^{4/3}.
\tag{5}
$$

The inherited finite-bridge construction gives, on nested proper phase patches, a microlocally unitary canonical transformation and an elliptic normalizer for which the actual normalized operator is

$$
P_{\epsilon,\zeta}
=B_\epsilon^*
(\epsilon D_s-A_{\epsilon,E_\epsilon}(s))B_\epsilon
+\epsilon^{N+1}\mathcal R_{N,\epsilon}.
\tag{6}
$$

All errors in this note are pulled back through that same proper local construction. The positive elliptic factors and their inverses are bounded uniformly on the final compact normalized phase box. The complete first-order generator is selfadjoint in its auxiliary compact realization.

Let \(U_\epsilon(s,s_*)\) be its full unitary propagator. A normalized unit-flux Poisson germ is

$$
K_\epsilon a
=B_\epsilon^{-1}U_\epsilon(s,s_*)a
\tag{7}
$$

with the canonical pullback understood. The actual finite-order amplitude corrections are included in \(K_\epsilon\). Its source is \(O(\epsilon^{N+1})\) in the interior. All variables and all matrix transport remain in (7).

Choose \(\chi\) equal to one at the incoming side of this final box and zero at its outgoing side, with

$$
q_\chi=\left(\int|\chi'(s)|^2\,ds\right)^{1/2}>0.
\tag{8}
$$

The two local pieces are patched in this actual first-order representation:

$$
v_{\mathrm{glue}}
=B_\epsilon^{-1}
\left(
\chi(s)U_\epsilon(s,s_*)a
+(1-\chi(s))U_\epsilon(s,s_*)b
\right).
\tag{9}
$$

Proper pullback makes (9) a genuine field for the original differential operator. It is not a boundary condition imposed at infinity. A scalar physical cutoff with the same principal flow-time profile gives the same leading source, with its finite-order correction included in the remainder.

Since \(D_s=-i\partial_s\), the exact first-order source in (9) is

$$
(\epsilon D_s-A)
\left(\chi Ua+(1-\chi)Ub\right)
=-i\epsilon\chi'(s)U(s,s_*)(a-b).
\tag{10}
$$

Unitarity gives
\(\|\chi'Ud\|_{L^2_s}=q_\chi\|d\|\).
The elliptic \(B_\epsilon^*\) in (6) cannot annihilate this microlocal source. A proper elliptic inverse gives the two-sided bound

$$
cq_\chi\|d\|
\le
\|B_\epsilon^*(\chi'Ud)\|_{L^2}
\le Cq_\chi\|d\|
\tag{11}
$$

after decreasing the common semiclassical threshold. The finite-order realization errors are absorbed by choosing the wider phase cutoff equal to one on the complete source image. This proves the normalized lower bound underlying (2).

## Physical scaling

Use the exact unitary bulk dilation

$$
(\mathcal S_Rv)(q)=R^{-45/2}v(q/R),
\qquad
R^{-4}\mathcal S_R^*P_{h,\zeta}\mathcal S_R
=P_{\epsilon,\zeta}.
\tag{12}
$$

Physical unit flux has the extra factor \(R^{-1/2}\). Thus

$$
K_{h,R}=R^{-1/2}\mathcal S_RK_\epsilon
\mathcal V_R^*,
\tag{13}
$$

where \(\mathcal V_R\) is the unitary section half-density identification. This is the same physical normalization as in the accepted finite quantum map.

Applying \(P_{h,\zeta}\) to (13) multiplies the normalized source by \(R^{7/2}\). Its leading coefficient is

$$
R^{7/2}\epsilon=h\sqrt R.
\tag{14}
$$

Equations (10)–(14) prove (2)–(4). In particular, the interior construction error has scale
\(R^{7/2}\epsilon^{N+1}=h\sqrt R\,\epsilon^N\).
The operator \(\mathcal J_{h,R}\) includes the inherited flux and elliptic factors; replacing the trace by an unweighted Dirichlet value would give the wrong power of \(R\).

## Occupied-phase separation

The actual return patch has the fixed normalized momentum gap

$$
\frac{|p_c|}{R^2}\ge c_*>0.
\tag{15}
$$

The occupied invariant manifold has \(c=p_c=b=p_b=0\). Choose a proper normalized occupied-phase cutoff \(B_{\mathrm{occ},R}\) with momentum support separated from the whole return source image. This is possible by (15), after shrinking the return cap and its final collar once. The six free \(c_\perp\) coordinates and the full section are retained; no condition \(c=0\) is imposed on every point of the open port.

For an occupied piece \(v_{\mathrm{occ}}=B_{\mathrm{occ},R}v\), proper separated-symbol composition gives

$$
\boxed{
\|\Gamma_{\mathrm{ret},R}
P_{h,\zeta}B_{\mathrm{occ},R}v\|
\le C_N R^4\epsilon^N\|v\|.
}
\tag{16}
$$

Indeed the normalized operator times a compact phase cutoff is uniformly bounded, and the return and occupied phase supports are disjoint. The exact dilation restores the factor \(R^4\). This argument uses the full differential and Clifford coefficients. No scalar spectral projection or polarization is taken.

For an additional arbitrary continuation or rest field \(v_{\mathrm{rest}}\), keep its actual localized source
\(r_{\mathrm{rest}}=\Gamma_{\mathrm{ret},R}P_{h,\zeta}v_{\mathrm{rest}}\).
Equations (3) and (16) give

$$
\begin{aligned}
\|\Gamma_{\mathrm{ret},R}P_{h,\zeta}
(u_{\mathrm{glue}}+v_{\mathrm{occ}}+v_{\mathrm{rest}})\|
\ge{}&
ch\sqrt R\,\|a-b\|-\|r_{\mathrm{rest}}\|\\
&-C_Nh\sqrt R\,\epsilon^N(\|a\|+\|b\|)
-C_NR^4\epsilon^N\|v\|.
\end{aligned}
\tag{17}
$$

The term \(r_{\mathrm{rest}}\) is not called a negligible remainder. A genuine matched continuation can cancel the current in (3), and (17) leaves that possibility intact.

## Matching and residual budget

For the specific trial class consisting of the covered excursion, an occupied-phase piece, and no Cartesian continuation, take \(b=0\) and \(v_{\mathrm{rest}}=0\). For bounded occupied input and a return trace bounded below, (17) gives a residual of order at least \(h\sqrt R\), uniformly for \(R\ge1\). It therefore excludes an \(o(h^{4/3})\) residual for that trial class.

For example, with \(N\ge2\),
\(R^4\epsilon^N=h^N R^{4-3N}=O(h^2)\)
uniformly for \(R\ge1\). The separated occupied contribution is then smaller than \(h^{4/3}\). The remaining construction error is also smaller than the leading current for small \(\epsilon\).

More generally, when the explicit other source in (17) is controlled at the target scale, the necessary return matching precision is

$$
\boxed{
\|a-b\|
=o(h^{1/3}R^{-1/2})
}
\tag{18}
$$

for a residual \(o(h^{4/3})\), with the displayed parametrix and occupied-input errors controlled as above. This is the same physical amplitude scale as the upper Duhamel estimate, now obtained as a necessary condition on the actual glued field.

For a covered side input, the new coupled-port theorem identifies \(a\) with the actual Cartesian return of that captured component, up to its complete finite-flight source. Its complementary side output remains a separate port. A bound for the selected \(a\) does not follow by dropping that complement.

The normalized current row

$$
\mathfrak M_{h,R}d
=(h\sqrt R)^{-1}
\Gamma_{\mathrm{ret},R}
P_{h,\zeta}u_{\mathrm{glue}}(d,0)
\tag{19}
$$

therefore has a uniform lower bound \(c\|d\|\), modulo its prescribed finite-order error, on this actual covered mismatch coordinate. This is a concrete local contribution to a matching operator. It is not a lower bound for the complete global row
\([Q_\lambda;\,I-\mathcal W_\lambda T_\lambda]\):
the latter must include the true Cartesian continuation, every complementary output and incoming source, and their later return phases.

The new [certified next normal return](spectator-planar-certified-normal-return.md) supplies a concrete further finite Cartesian continuation with the full canonical and constraint data retained. Its next port is still separated from the occupied manifold. The same local current argument can be placed at the end of any fixed completely covered continuation after its actual canonical patch and Poisson germ are chosen. No third port or unrestricted repeated quantum itinerary is supplied by this note.

The result forces the new nonoccupied Cartesian port to be represented explicitly in a proposed global match. It supplies neither occupied reinjection nor an absorbing exterior channel, and it does not convert local unitary transfer into a global \(\alpha_h\) bound.
