# Spectator planar coupled port

Date: 2026-10-22. Batch: 078. Status: an actual planar-to-Cartesian coupled observation estimate and a phase-sensitive downstream compatibility condition, with all complementary ports retained. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The accepted inputs are [zero planar endpoint flux](spectator-planar-endpoint-zero-flux.md), the [finite quantum map](spectator-planar-finite-quantum-map.md), and the fixed transverse-face identification in [forced lateral flux](spectator-planar-forced-lateral-flux.md). Their endpoint theorem, geometry, and finite propagation estimates are not reproved.

The construction acts on actual physical domain vectors. It does not require a planar scattering operator defined on every abstract incoming datum. It retains all forty-four tangential pairs, the complete Clifford coefficient, and every independent incoming side component.

## Actual boundary datum

Write \(P=P_{h,\zeta}\), with real \(\zeta\) in a fixed compact interval. Start with

$$
u\in D(P_{\min}),\qquad J_{\rm in}(u)<\infty.
\tag{1}
$$

Fix the complete planar aperture and its entry radius \(R_0\), with \(T=c/R_0\). Use the positive-flux trace spaces of the accepted construction and set

$$
x(u)=\bigl(a_{\rm ent}(u),a_{\rm in}(u)\bigr)
\in\mathcal H_{\rm ent}\oplus\mathcal H_{\rm in},
\qquad
c(u)=a_{\rm out}(u)\in\mathcal H_{\rm out}.
\tag{2}
$$

The incoming column contains every stable and rest inflow of this complete aperture. Its squared norm is \(J_{\rm in}\); it is not identified with a selected earlier outgoing history. The outgoing column contains the complete positive outgoing current. Thus

$$
\|x(u)\|^2=E_{\rm ent}(u)+J_{\rm in}(u),
\qquad \|c(u)\|^2=J_{\rm out}(u).
\tag{3}
$$

The accepted endpoint-zero theorem gives the actual amplitude relation

$$
\bigl|\|c(u)\|-\|x(u)\|\bigr|
\le \Delta_{\rm pl}(u),
\tag{4}
$$

$$
\Delta_{\rm pl}(u)
=C\left(\frac{\sqrt T}{h}\|Pu\|
+\sqrt h\,T\|u\|\right)+O_N(h^N)\|u\|.
\tag{5}
$$

The notation in (2) is a trace relation on the class (1). Neither existence for arbitrary prescribed \(x\) nor uniqueness from \(x\) is asserted. Equation (4) is the input used below; no further endpoint propagation argument is needed.

## Covered side extraction

Choose the compact inner source patch of the accepted finite planar side-to-Cartesian map, dilated by \(R\). Its parameter is

$$
\varepsilon=h/R^3.
\tag{6}
$$

The source patch is contained in a strictly transverse outgoing side face. Use its full padded finite flow box, with the source cutoff transported through that box. The outgoing integrated-current observation can be expressed there in the corresponding positive-flux coordinates. This is the fixed-face trace identification already required by the accepted finite map; it is not an identification through a glancing or shrinking window.

Here is a concrete way to extract a section datum from that observation. In the normalized face flow box, let \(s\) be the crossing coordinate and choose a nonnegative crossing weight \(\omega\) with

$$
\int\omega(s)\,ds=1.
\tag{7}
$$

Let \(U(s,s_0)\) be the complete unitary transport of its Hermitian first-order model. On the weighted observation space define

$$
(\mathcal K a)(s)=U(s,s_0)a,\qquad
\mathcal T v=\int\omega(s)U(s_0,s)v(s)\,ds.
\tag{8}
$$

Then

$$
\mathcal T=\mathcal K^*,\qquad
\mathcal T\mathcal K=I,\qquad
\|\mathcal T\|=1.
\tag{9}
$$

An inner source contraction is transported by this same \(U\). Composing it, the proper face identification, and \(\mathcal T\) gives a contraction

$$
E_R:\mathcal H_{\rm out}\longrightarrow\mathcal H_{\rm side,R}.
\tag{10}
$$

A polar normalization of a microlocally unitary face identification makes (10) a genuine contraction; its first-order correction is retained in the error below. Only first-order accuracy in \(\varepsilon\) is needed in this note. Thus no arbitrary-order equality between a principal square-root current and an exact sharp trace is assumed.

For an actual forced wave, variation of constants in the same box shows that

$$
d(u):=E_Rc(u)
=a_{\rm side,R}(u)+e_{\rm face}(u),
\tag{11}
$$

where \(a_{\rm side,R}\) is the compact positive-flux source trace used by the finite map. Let \(\mathfrak F_R(u)\) contain the actual residual tested in the face box and the subsequent covered finite tube, together with every genuine extra cutoff source. The physical normalization of the finite-map note then gives

$$
\|e_{\rm face}(u)\|
\le \frac{C}{h\sqrt R}\mathfrak F_R(u)
+C\sqrt R\,\varepsilon\|u\|.
\tag{12}
$$

To see the scaling, the normalized source estimate has coefficient \(\varepsilon^{-1}\). The physical residual is \(R^4\) times the normalized one, and a physical flux amplitude is \(\sqrt R\) times its normalized amplitude. Their product is
\(\sqrt R\,\varepsilon^{-1}R^{-4}=1/(h\sqrt R)\).

For a completely covered transported tube,
\(\mathfrak F_R(u)\le C\|Pu\|\).
An independently imposed nontransported cutoff contributes its actual commutator norm. An uncovered incoming branch remains an independent datum. Neither is assigned to the displayed symbolic remainder.

The exact complementary observation is

$$
S_R=(I-E_R^*E_R)^{1/2},\qquad
c_\perp(u)=S_Rc(u).
\tag{13}
$$

Hence

$$
\|d(u)\|^2+\|c_\perp(u)\|^2=\|c(u)\|^2.
\tag{14}
$$

The complement includes all unselected side output and any part discarded by the coherent face extraction. It need not be a sharp geometric restriction to the set-theoretic complement of the source patch. It is a specified positive observation of actual data and is never dropped.

## Cartesian composition

Use first-order symbolic accuracy in the accepted finite map and denote its physical transfer by \(U_R\). On the complete image of the inner source patch,

$$
\|(U_R^*U_R-I)E_R\|\le C\varepsilon,\qquad
\|U_R\|\le 1+C\varepsilon.
\tag{15}
$$

Let \(a_{\rm car,R}(u)\) be the actual positive-flux trace at its Cartesian return port. The eikonal includes the real energy
\(E_\varepsilon=\zeta\varepsilon^{4/3}\).
The full Hermitian Clifford transport and every Maslov transition are included in \(U_R\).

Composing the finite-map source estimate with (11) gives

$$
a_{\rm car,R}(u)=U_Rd(u)+e_R(u),
\tag{16}
$$

$$
\|e_R(u)\|
\le \Delta_R(u):=
\frac{C}{h\sqrt R}\mathfrak F_R(u)
+C\sqrt R\,\varepsilon\|u\|.
\tag{17}
$$

All fixed face and bridge lengths are absorbed into the constants. The target is the later nonoccupied Cartesian port of the accepted map, after the radial turn. It is not an occupied trace at a glancing radial root.

There is also a useful compact-trace bound with the same source. On a fixed normalized subinterval of the actual face box, pull the first-order equation back by \(U(s_0,s)\). Its derivative is the tested source divided by \(\varepsilon\). Integrating its difference from its section value and then integrating over that subinterval yields

$$
\|a_{\rm side,\varepsilon}\|
\le C\|v\|+C\varepsilon^{-1}\mathfrak f_\varepsilon(v).
\tag{18}
$$

The proper elliptic and canonical identifications have bounded bulk norms on this fixed box. Dilating (18) and using (11) proves

$$
\boxed{
\|d(u)\|
\le C\sqrt R\,\|u\|
+\frac{C}{h\sqrt R}\mathfrak F_R(u).
}
\tag{19}
$$

Thus a symbolic error on the selected trace does not require a uniform bound on the complete \(J_{\rm in}\) as \(h\to0\). Equation (19) is a finite-box estimate on actual data, not a trace bound on arbitrary abstract incoming states.

## Complete output estimate

Define

$$
y(u)=\bigl(a_{\rm car,R}(u),c_\perp(u)\bigr),
\qquad
J_Rc=(U_RE_Rc,S_Rc).
\tag{20}
$$

Its second component is essential. From (13) and (15),

$$
J_R^*J_R=I+D_R,\qquad
D_R=E_R^*(U_R^*U_R-I)E_R,\qquad
\|D_R\|\le C\varepsilon.
\tag{21}
$$

Moreover

$$
\bigl|\|J_Rc\|-\|c\|\bigr|
\le C\varepsilon\|E_Rc\|.
\tag{22}
$$

Indeed the squared-norm difference is bounded by
\(C\varepsilon\|E_Rc\|^2\); divide by
\(\|J_Rc\|+\|c\|\), using
\(\|E_Rc\|\le\|c\|\) and the lower bound from (21).

Equations (4), (16), (19), and (22) now give the coupled observation theorem

$$
\boxed{
\bigl|\|y(u)\|-\|x(u)\|\bigr|
\le \mathcal E_R(u),
}
\tag{23}
$$

$$
\boxed{
\mathcal E_R(u)
=\Delta_{\rm pl}(u)
+\frac{C}{h\sqrt R}\mathfrak F_R(u)
+ChR^{-5/2}\|u\|.
}
\tag{24}
$$

Here \(\sqrt R\,\varepsilon=hR^{-5/2}\); the additional
\(\varepsilon\|d\|\) term was absorbed using (19). This estimate keeps the physical residual coefficient and does not multiply an uncontrolled complete side norm by a symbolic error.

In particular,

$$
\left(\|a_{\rm car,R}(u)\|^2+\|c_\perp(u)\|^2\right)^{1/2}
\ge \|x(u)\|-\mathcal E_R(u).
\tag{25}
$$

Every independent incoming side component increases the squared norm on the right through (3). No cancellation of incoming phases was assumed to obtain (25).

If the complementary observation is separately bounded, the selected return obeys the conditional lower bound

$$
\|a_{\rm car,R}(u)\|
\ge
\left[
\bigl(\|x(u)\|-\mathcal E_R(u)\bigr)_+^2
-\|c_\perp(u)\|^2
\right]_+^{1/2}.
\tag{26}
$$

Without such a complementary bound, (25) is a lower bound on the complete output column, not on its Cartesian component alone. A covered launch bridge may be substituted for the entry component using the accepted launch estimate, with its own actual residual and interface sources appended to (24).

## Phase-sensitive compatibility

The same composition gives more than a norm condition. For sufficiently small \(\varepsilon\), define the bounded polar correction

$$
K_R=J_R(I+D_R)^{-1/2},\qquad
\Pi_R=K_RK_R^*.
\tag{27}
$$

Then \(K_R^*K_R=I\), so \(\Pi_R\) is the orthogonal projection onto its closed range. This is an isometric embedding of the complete outgoing observation space into the coupled output space. It is not a claim that the finite map is onto an unrelated target space.

Functional calculus in (21) gives

$$
\|(K_R-J_R)c\|
\le C\varepsilon\|E_Rc\|.
\tag{28}
$$

For example, write
\((I+D_R)^{-1/2}-I=D_R f(D_R)\),
where \(f\) is uniformly bounded on the spectrum of \(D_R\), and use
\(\|D_Rc\|\le C\varepsilon\|E_Rc\|\).
Equations (16), (19), and (28) imply the actual range estimate

$$
\boxed{
\|(I-\Pi_R)y(u)\|
\le \mathcal B_R(u):=
\frac{C}{h\sqrt R}\mathfrak F_R(u)
+ChR^{-5/2}\|u\|.
}
\tag{29}
$$

The projection \(\Pi_R\) depends on the actual finite eikonal, full matrix transport, source extraction, and complementary observation. It therefore retains their phase information. Replacing \(U_R\) by an unspecified norm-preserving map would lose this compatibility condition.

Let \(y_{\rm tar}=(z_{\rm car},z_\perp)\) be a downstream datum supplied by any proposed global matching construction, including all its independent rest inputs. Its actual mismatch with this module is

$$
m_R(u;y_{\rm tar})=\|y(u)-y_{\rm tar}\|.
\tag{30}
$$

The triangle inequality gives two concrete necessary mismatch bounds:

$$
\boxed{
m_R(u;y_{\rm tar})
\ge
\left[
\bigl|\|y_{\rm tar}\|-\|x(u)\|\bigr|
-\mathcal E_R(u)
\right]_+,
}
\tag{31}
$$

$$
\boxed{
m_R(u;y_{\rm tar})
\ge
\left[
\|(I-\Pi_R)y_{\rm tar}\|-\mathcal B_R(u)
\right]_+.
}
\tag{32}
$$

Thus an exactly matched global candidate must satisfy both the complete norm condition and the actual phase/range condition. A target imposed only on the Cartesian component must retain \(z_\perp\) as an unknown; setting it to zero would be an additional boundary condition.

The construction of \(\Pi_R\) uses the accepted local transfer and a bounded polar correction. It does not create a missing exterior return operator, determine a later itinerary, or remove independent inputs in another region.

## Spectral scale

For \(R\ge1\), normalized \(u_h\), a completely covered transported bridge, and

$$
\|P_{h,\zeta}u_h\|=o(h^{4/3}),
\tag{33}
$$

the bridge error satisfies

$$
\mathcal B_R(u_h)
=o(h^{1/3}R^{-1/2})+O(hR^{-5/2}).
\tag{34}
$$

For the fixed planar entry geometry in (5), the full coupled error is
\(o(h^{1/3})\), and hence also \(o(h^{1/3}\log(1/h))\).
These assertions apply only when the extra actual source terms in \(\mathfrak F_R\) have the stated size. They are not consequences of a small interior Poisson residual alone.

There is an exact homogeneous version useful when the whole module, including its planar entry, is dilated together. Start with fixed compatible normalized entry and side patches and dilate both by \(R\). The planar amplitude scales by \(\sqrt R\), while the normalized parameter is \(h/R^3\). Equation (5) then becomes

$$
\Delta_{{\rm pl},R}(u)
\le
\frac{C}{h\sqrt R}\|Pu\|
+\frac{C\sqrt h}{R}\|u\|
+ChR^{-5/2}\|u\|,
\tag{35}
$$

where harmless higher symbolic terms have been included in the last term. Consequently the complete module obeys

$$
\boxed{
\mathcal E_{{\rm mod},R}(u)
\le
\frac{C}{h\sqrt R}
\bigl(\|Pu\|+\mathfrak F_R(u)\bigr)
+C\left(\frac{\sqrt h}{R}+hR^{-5/2}\right)\|u\|.
}
\tag{36}
$$

Under (33) with covered source, this is
\(o(h^{1/3}R^{-1/2})\), uniformly for \(R\ge1\).
The ratio of the first harmless term in (36) to that scale is
\(h^{1/6}R^{-1/2}\); the ratio of the second is
\(h^{2/3}R^{-2}\).
The exact dilation retains
\(\zeta h^{4/3}/R^4=\zeta(h/R^3)^{4/3}\)
and the full Clifford coefficient.

## Scope

The completed result is (23) and the phase-sensitive condition (29), with the downstream mismatch bounds (31)–(32). It composes an actual endpoint-free planar boundary relation with one actual finite side-return branch. It is valid on the actual minimal-domain class (1), with the complete physical source budget. The raw finiteness of \(J_{\rm in}\) remains a hypothesis; no equality with an auxiliary observation completion is used.

The Cartesian return remains separated from the occupied invariant manifold. Its subsequent motion, possible additional planar passages, independent rest inputs, and any occupied reinjection belong to a larger matching problem. Local flux conservation does not supply the global matching constant. The useful output here is the explicitly coupled norm and phase constraint that such a larger construction must satisfy.
