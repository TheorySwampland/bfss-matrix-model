# SU(4) opening source shell division

Date: 2026-10-23. Batch: 083. Status: a mixed child-spectral and outer-position source criterion gives uniform square-integrable shell division for the complete coarse product. For the actual selected two-slot opening kernel, every child point branch, the complete low-child block and the continuum separated from the opening already have square-integrable response. The remaining condition is an explicit dyadic norm of the continuous child spectrum near the opening. Its finiteness is not supplied by the currently established small coefficient moment. No counterexample to the actual selected kernel equation is asserted. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

## Exact selected source

Keep the original two-slot principal and coefficient realization of [nonhomogeneous interface border](su4-nonhomogeneous-interface-border.md). At its fine opening \(E=e>0\),

$$
L=H_3+T_y,\qquad T_y=-\frac12\Delta_y,\qquad y\in\mathbb R^9,
\qquad
h=Uw\,b,\qquad b=C(e)a.
\tag{1}
$$

The globally cut finite-leaf section \(U\) acts on the child variables and commutes with outer position weights. The full coarse child \(H_3\), its ground state, every positive atom and its entire continuum remain. The scalar envelope \(w=\langle x,y\rangle^{-1}\beta\) is supported on the actual comparable cone \(\langle x\rangle\asymp\langle y\rangle\), with its fixed core retained.

For an unbordered selected coefficient kernel, the exact source and reconstruction satisfy

$$
u=-R_L^\pm(e)h,\qquad
a=wU^*u,\qquad
b=C(e)a,
\qquad
\operatorname{Im}\langle h,R_L^+(e)h\rangle=0.
\tag{2}
$$

The sign in \(a=wU^*u\) agrees with \(a=-B^\pm C(e)a\). The coefficient \(C(e)\) is self-adjoint and contains the entire massive derivative feedback. It is not replaced by the positive Born multiplier.

The established [conic kernel weight](su4-conic-kernel-weight.md) gives

$$
a,b\in\mathscr F_\epsilon,\qquad 0<\epsilon<\frac14.
\tag{3}
$$

Consequently, with \(r_y=\langle y\rangle\),

$$
\boxed{\|r_y^{1+\epsilon}h\|\le C_\epsilon\|a\|_{\mathscr F_\epsilon}.}
\tag{4}
$$

Indeed \(r_y^{1+\epsilon}w\langle x,y\rangle^{-\epsilon}\) is bounded on the actual source cone, and \(U\) is a bounded Hilbert column. The optical zero in (2) is for this complete source, including the massive connection and all cross terms.

## Uniform scalar division with an energy factor

For \(1\le A\le2\), \(d\ge5\), and a Hilbert multiplicity space \(\mathscr M\), the free estimate is

$$
\boxed{
\left\|\frac{F(k)}{|k|^2-a^2}\right\|_2
\le C_{d,A}\,a^{A-2}\|F\|_{\dot H^A_k},
\qquad a>0,\quad F|_{|k|=a}=0.
}
\tag{5}
$$

The constant is independent of the radius and multiplicity. For a closed scalar fiber,

$$
\left\|\frac{F(k)}{|k|^2+b^2}\right\|_2
\le C_{d,A}\,b^{A-2}\|F\|_{\dot H^A_k},
\qquad b>0.
\tag{6}
$$

At radius zero the uniform estimate is the second-order Hardy bound

$$
\left\|\frac{F(k)}{|k|^2}\right\|_2
\le C_d\|F\|_{\dot H^2_k}.
\tag{7}
$$

Here is a proof of the new energy factor in (5). At \(a=1\), split into a fixed annulus about the unit sphere and its complement. On the annulus, the one-dimensional Hardy inequality in the normal radial coordinate gives the trace-zero bound by \(\|\nabla F\|\), including the cutoff derivative. Off that annulus, the denominator is bounded below by a constant times \(|k|\), so ordinary Hardy controls the same term. Thus the fixed-shell operator maps the trace-zero \(\dot H^1\) space to \(L^2\). At order two, the previously proved Rellich division gives the \(\dot H^2\) endpoint.

Use the same trace-killing extension \(P_1\) constructed in [complete product radiation-free division](complete-product-radiation-free-division.md), equations (16b)–(16f). The Hardy and Rellich estimates in that construction also bound \(P_1\) on \(\dot H^1\) and \(\dot H^2\). Interpolation therefore applies to one operator \((|k|^2-1-i0)^{-1}P_1\), rather than to an unspecified trace-zero subspace. It gives the \(\dot H^A\) estimate on the fixed sphere. Exact dilation supplies the factor \(a^{A-2}\). The same argument holds for Hilbert-valued functions.

For (6), the \(A=1\) endpoint follows from
\((|k|^2+b^2)^{-1}\le(2b|k|)^{-1}\) and Hardy; the \(A=2\) endpoint follows from Rellich. Interpolation and dilation give (6). Equation (7) is precisely the existing zero-radius endpoint.

The power \(a^{A-2}\) is fixed by dilation. This is a statement about the free division estimate, not a claim that an actual selected BFSS source can realize arbitrary dilated test data.

## Complete child criterion

Let \(P_e=\mathbf1_{\{e\}}(H_3)\), \(Q_e=1-P_e\), and take the full spectral representation

$$
\mathscr H_3=\int^\oplus\mathscr M_\mu\,d\nu(\mu),
\qquad
H_3=\int^\oplus\mu\,d\nu(\mu).
\tag{8}
$$

No regularity of this spectral measure is assumed. Write \(F_\mu(k)\) for the outer Fourier transform of the source. For \(h\in L^2_A(r_y)\), \(A>1\), the complete optical pairing has its positive trace formula

$$
\operatorname{Im}\langle h,R_L^+(e)h\rangle
=\pi\int_{\mu<e}
[2(e-\mu)]^{7/2}
\int_{\mathbb S^8}
\|F_\mu(\sqrt{2(e-\mu)}\,\omega)\|^2
\,d\omega\,d\nu(\mu).
\tag{9}
$$

Therefore the whole-source zero in (2) kills the shell trace on almost every open fiber. It also kills the trace on each open atomic fiber; no separate channelwise cancellation assumption is needed.

For \(1<A\le2\), a sufficient condition for the complete response to lie in \(L^2\) is

$$
\boxed{
\mathfrak n_A(h)^2:=
\bigl\||H_3-e|^{-(2-A)/2}Q_e\,r_y^A h\bigr\|^2
+\|r_y^2P_eh\|^2<\infty.
}
\tag{10}
$$

The child spectral operator commutes with the outer weight, so the order in (10) is unambiguous. Applied fiberwise, (5)–(7) give

$$
\boxed{
\|R_L^\pm(e)h\|\le C_A\mathfrak n_A(h),\qquad
R_L^+(e)h=R_L^-(e)h\in D(L).
}
\tag{11}
$$

The operator-domain statement follows from
\((L-e)R_L^\pm(e)h=h\), because the source in (1) is Hilbert-valued. Its graph norm is bounded by
\(C_e(\mathfrak n_A(h)+\|h\|)\). The factors of two from \(T_y=-\Delta_y/2\) only change \(C_A\). Equation (10) includes closed fibers approaching \(\mu=e\), where the optical pairing imposes no trace condition.

Only a neighborhood of \(\mu=e\) needs the negative child-energy power. Outside \(|\mu-e|<\delta\), the same estimate is bounded by
\(C_{\delta,A}\|r_y^Ah\|\). At high child energy the ordinary closed-fiber gap is also sufficient.

A useful exact dyadic version is obtained from

$$
P_j=\mathbf1_{\{2^{-j-1}<|H_3-e|\le2^{-j}\}}Q_e.
$$

Near the opening, the continuous part of (10) is equivalent to

$$
\boxed{
\sum_{j\ge j_0}
2^{j(2-A)}
\|r_y^AP_jP_{\rm c}h\|^2<\infty.
}
\tag{12}
$$

Here \(P_{\rm c}\) denotes the full continuous spectral projection, including any spectral multiplicity. No absolute-continuity or density estimate is used in deriving (12).

For the currently available \(A=1+\epsilon\), the missing factor is \(2^{j(1-\epsilon)}\). The ordinary source estimate (4) controls the same squared norms without that factor.

## Actual threshold atom

The threshold atom in (10) is already controlled for the source (1). Its actual extracted finite column obeys

$$
\langle x\rangle^m U^*P_e\in\mathcal B,
\qquad m<\frac52,
\tag{13}
$$

with the original physical point space and complete finite multiplicity. This is the point-column moment used in [inner-momentum selected return](su4-inner-momentum-selected-return.md), not a moment of a modified-child atom.

For each fixed \(y\), the source cone restricts the \(x\) integral to
\(\langle x\rangle\asymp r_y\). Weighted Cauchy–Schwarz and \(w=O(r_y^{-1})\) give

$$
\|P_eUw\,b(\,\cdot\,,y)\|_{\mathscr H_3}
\le C_m r_y^{-1-m}
\|b(\,\cdot\,,y)\|_{L^2_x(\operatorname{supp}w)}.
\tag{14}
$$

The fixed core has bounded \(y\) and is included. Choosing \(m=1\) yields

$$
\boxed{
\|r_y^2P_eh\|\le C\|b\|
\le C\|a\|.
}
\tag{15}
$$

Thus the coincident original child atom needs no extra coefficient moment. More generally the actual threshold-atom source has every outer weight below \(7/2+\epsilon\), by (3), (13), and (14).

All other point branches near \(e\) have a fixed nonzero energy distance after using the already established local finiteness of the original positive point spectrum. Farther point branches have the same gap bound, and high child atoms are closed. Their source is controlled by (4), because child spectral projections commute with \(r_y\). Equations (9), (11), and (15) therefore give

$$
\boxed{
P_{\rm pp}R_L^\pm(e)h\in D(L).
}
\tag{16}
$$

The ground branch is part of (16); its open outer energy is \(e>0\). The proof retains the entire point spectrum, rather than deleting the possible atom at the exact opening.

## Complete low-child response

Choose the original smooth low-child factor \(\eta(H_3)\), supported below \(e/2\), from [low-child closed-leaf estimate](su4-low-child-closed-leaf.md). Its actual section bound gives

$$
\eta(H_3)U\langle x\rangle^{3/2}:
L^2_x\longrightarrow\mathscr H_3
\quad\hbox{bounded}.
\tag{17}
$$

It acts fiberwise in the spectator variable. Keeping the conic envelope in its exact input slot,

$$
r_y^{5/2+\epsilon}\eta(H_3)h
=\bigl[\eta(H_3)U\langle x\rangle^{3/2}\bigr]
\bigl[r_y^{5/2+\epsilon}
\langle x\rangle^{-3/2}w\,b\bigr].
$$

The second bracket is bounded in Hilbert norm by \(\|b\|_{\mathscr F_\epsilon}\), by the actual comparable support. Hence

$$
\boxed{
\|r_y^{5/2+\epsilon}\eta(H_3)h\|
\le C_\epsilon\|a\|_{\mathscr F_\epsilon}.
}
\tag{18}
$$

This keeps the complete low continuum and ground state. Their optical pairing is zero because (9) is a nonnegative integral and multiplication by the real spectral factor \(\eta(\mu)\) preserves its vanishing. The two-weight complete-product division theorem consequently puts
\(R_L^\pm(e)\eta(H_3)h\) in \(D(L)\), with a bound by (18).

The same division already handles every continuous spectral region a fixed distance from \(e\), by (4), (10). Thus neither the low child endpoint nor a coincident physical atom is the remaining obstruction.

## Remaining selected condition

Let \(P_{\rm c,\delta}=P_{\rm c}\mathbf1_{\{|H_3-e|<\delta\}}\). The only source-specific condition still needed by (10) at the current moment is

$$
\boxed{
\left\|
|H_3-e|^{-(1-\epsilon)/2}
P_{\rm c,\delta}\,
r_y^{1+\epsilon}Uw\,C(e)a
\right\|<\infty.
}
\tag{19}
$$

It trades part of the second outer moment for a child-spectral weight and therefore gives an alternative sufficient condition; neither source norm is asserted to dominate the other. It correlates outer localization with actual child spectral concentration. The coefficient equation is still exactly

$$
a=-wU^*R_L^\pm(e)Uw\,C(e)a.
\tag{20}
$$

Applying a child spectral projection to the physical source leaves
\(P_jUw\,C(e)a\), not a projection on the finite coefficient \(a\). Neither \(U\) nor the original \(w\) intertwines that spectral projection with a free inner momentum. In particular the accepted estimate \(a\in\mathscr F_\epsilon\) and the optical identity control (4) and the traces in (9), but do not provide the weighted dyadic sum (12). The closed near-threshold fibers in that sum have no optical trace to remove.

This identifies a missing estimate for the actual selected source in (20). It does not show that a selected kernel violates it, and no arbitrary ambient forcing is substituted for \(UwC(e)a\). An exact child-return transformation, a positive source bootstrap, or a source-specific bound for the sequence in (12) could still establish (19). Any such argument must preserve the original section and the complete massive coefficient in (20).

The unconditional gain here is the mixed criterion (10), together with (15)–(18): the coincident atom, all other original point branches, the complete low child block and the continuum separated from the opening already have square-integrable selected response. The remaining coarse \(L^2\) question has been reduced to the continuous child spectrum near \(e\) for the one actual coupled source.
