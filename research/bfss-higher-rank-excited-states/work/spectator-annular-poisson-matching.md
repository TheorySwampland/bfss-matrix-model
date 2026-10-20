# Spectator annular Poisson matching

Date: 2026-10-20. Batch: 069. Status: an actual quantum partial exterior return with its full source, transported boundary masks, and precise identification with the earlier common-section return; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the new [annular partial return](spectator-annular-partial-return.md), the accepted [full thin-section quantization](spectator-thin-section-quantum-return.md), [complete exterior scattering](spectator-exterior-flux-scattering.md), and [physical energy comparison](spectator-exterior-scattering-energy-window.md). No earlier coefficient calculation or certificate is rerun.

## Result

Fix a compact positive occupied-energy band and the scale

$$
r=\epsilon h^{1/6},\qquad
\theta=h/r^2,\qquad
L=\log(K_0^2r^2/h).
\tag{1}
$$

The actual scalar annular branch gives two open, transverse phase caps
\(\mathcal D_{\mathrm{out},r}\) and
\(\mathcal D_{\mathrm{in},r}\) on the same normal-radius boundary. Its exact image relation is

$$
\kappa_{\mathrm{ann},r}:
\mathcal D_{\mathrm{out},r}
\longrightarrow
\mathcal D_{\mathrm{in},r},
\qquad
\mathcal D_{\mathrm{in},r}
=\kappa_{\mathrm{ann},r}(\mathcal D_{\mathrm{out},r}).
\tag{2}
$$

Every flight in smaller compact caps remains in

$$
r\le\rho\le\frac53r,\qquad
0<T_-\le T_{\mathrm{ann}}\le T_+<\infty.
\tag{3}
$$

The constants in (3) are independent of \(h\). Each energy section has eighty-eight dimensions and forty-four canonical pairs. Generic regular \(H=J=0\) points occur in the caps.

There is an actual full-fiber flux-normalized Poisson transfer
\(W_{\mathrm{ann},h}\) between these sections. It is microlocally unitary, and suitable smaller plateau cutoffs satisfy

$$
\boxed{
\|\Pi_{\mathrm{in}}W_{\mathrm{ann},h}\Pi_{\mathrm{out}}\|
\ge1-o(1).
}
\tag{4}
$$

For a properly localized minimal-domain vector, its covered traces obey the stronger source statement

$$
\boxed{
b_{\mathrm{in}}
=W_{\mathrm{ann},h}b_{\mathrm{out}}+g_{\mathrm{ann}},
\qquad
\|g_{\mathrm{ann}}\|
\le\frac C h\|f_{\mathrm{ann}}\|
+O(\theta^N)\bigl(\|u\|+h^{-1}\|P_{h,\zeta}u\|\bigr).
}
\tag{5}
$$

Here \(N\) is arbitrary after choosing the construction order, and \(f_{\mathrm{ann}}\) is the actual physical source, including every nontransported cutoff commutator specified below.

This constructs a nonzero physical part of an exterior boundary relation. It does not construct a return map on the complete discarded space used in the earlier common-section matching row. In particular, the caps in (2) are not asserted to map to themselves or to support an indefinitely returning open component.

## Actual section and quantization

The classical construction selects a regular intermediate radius between the equal-radius endpoints and the strictly larger apex of the accepted tetrahedral flight. Its outgoing and incoming crossings lie strictly between those endpoints. The new geometry note proves the stronger shell bound (3), thickens the orbit to all normal variables, and imposes the actual moment and energy constraints at regular generic perpendicular configurations.

The boundary is a phase-space section, not a configuration hypersurface. Its positive flux is defined using a transition of \(\rho/r\) with the sign appropriate to the crossing. On the compact caps,

$$
|H_p(\rho/r)|\ge c>0.
\tag{6}
$$

The normalized trace includes this flux density. A configuration normal derivative without its inherited metric would not give the norm in (4)–(5).

Use a canonical flow box for this real, transverse principal flow. All thirty-seven normal pairs scale by \(r\); occupied momenta relative to the occupied reference scale by \(r^2\), while occupied positions keep fixed scales. The resulting semiclassical parameter is \(\theta\), and the full principal symbol has the accepted uniform structure

$$
p/r^2=I+Q_2(z,Y)+r^2R_4(z,Y).
\tag{7}
$$

The actual quartic term is retained in the flow and Poisson construction. At (1), replacing the propagator by a quadratic one would in general introduce a phase of order \(Tr^4/h\), which need not tend to zero.

On a nested wider tube covering the complete finite preimage of the chosen output cap, the normalized equation has a finite first-order model with a selfadjoint tangential generator. All forty-four tangential variables, the complete Clifford space, and the inherited intertwiner coefficient space remain present. Hermiticity gives

$$
W_{\mathrm{ann},h}^*W_{\mathrm{ann},h}
=I+O(\theta^N)
\tag{8}
$$

on a smaller input cap. The corresponding inverse is the backward finite-flight map. An exact compact auxiliary first-order model can be used to make (8) exact before microlocal pullback; this does not select a global selfadjoint extension of the original minimal operator.

A coherent section packet centered at a regular physical point of (2) stays in the output plateau under finite-time propagation. The normal width is \(O(\sqrt h)=o(r)\). Compatible orbit-translated charts, equivariant averaging with a nonzero intertwiner coefficient, and the inherited finite identifications give the same construction in the physical coefficient space. The full Clifford transport is unitary. Normalizing the packet proves (4).

Thus the covered exterior branch has no fixed positive loss of flux. This assertion concerns the complete local transfer, not a selected stable-to-unstable subblock.

## Source and transported boundary mask

Let \(B_{\mathrm{ann}}\) be a proper wider-flight localization. Before the bounded canonical transfer, its source is exactly

$$
f_{\mathrm{ann}}
=B_{\mathrm{ann}}P_{h,\zeta}u
+[P_{h,\zeta},B_{\mathrm{ann}}]u.
\tag{9}
$$

In the finite first-order model, Duhamel and (3) give the factor \(C/h\) in (5). Dividing the rescaled source by \(r^2\) and dividing by \(\theta=h/r^2\) produces precisely \(h^{-1}\); no additional inverse normal radius occurs.

If the wider cutoff is transported along the actual flight, its commutator vanishes in the model, and its proper pullback contributes only the prescribed separated-support remainder. An additional real interface or an uncovered preimage is instead kept as an additional incoming source. It is not absorbed into the arbitrary-order remainder.

The identities are first obtained on the inherited compact smooth physical core. Proper phase localization supplies graph-continuous traces. Approximation in the minimal graph norm then proves (5) for the actual localized minimal-domain vector. No raw trace or boundary condition is assigned to an arbitrary unlocalized vector.

There is a useful exact way to complete the covered boundary masks. In the compact model, choose a selfadjoint contraction \(E_{\mathrm{out}}\) on the outgoing cap and set

$$
E_{\mathrm{in}}
=W_{\mathrm{ann}}E_{\mathrm{out}}W_{\mathrm{ann}}^*,
\qquad
F_{\mathrm{out}}=(I-E_{\mathrm{out}}^2)^{1/2},
\quad
F_{\mathrm{in}}=(I-E_{\mathrm{in}}^2)^{1/2}.
\tag{10}
$$

Then

$$
E_{\mathrm{in}}W_{\mathrm{ann}}
=W_{\mathrm{ann}}E_{\mathrm{out}},
\qquad
E_\pm^2+F_\pm^2=I.
\tag{11}
$$

The captured traces

$$
a_{\mathrm{out}}=E_{\mathrm{out}}b_{\mathrm{out}},
\qquad
a_{\mathrm{in}}=E_{\mathrm{in}}b_{\mathrm{in}}
\tag{12}
$$

therefore satisfy

$$
a_{\mathrm{in}}
=W_{\mathrm{ann}}a_{\mathrm{out}}
+E_{\mathrm{in}}g_{\mathrm{ann}}.
\tag{13}
$$

This does not require the smooth masks to be orthogonal projections. Their complements in (10) remain explicit input and output observations.

The exact covered flux defect is

$$
\boxed{
\begin{aligned}
\|a_{\mathrm{in}}\|^2-\|a_{\mathrm{out}}\|^2
={}&2\operatorname{Re}
\langle W_{\mathrm{ann}}a_{\mathrm{out}},
E_{\mathrm{in}}g_{\mathrm{ann}}\rangle\\
&+\|E_{\mathrm{in}}g_{\mathrm{ann}}\|^2.
\end{aligned}
}
\tag{14}
$$

For zero source it vanishes. The norm defect has the strong finite-flight bound

$$
\bigl|\|a_{\mathrm{in}}\|-\|a_{\mathrm{out}}\|\bigr|
\le\|E_{\mathrm{in}}g_{\mathrm{ann}}\|.
\tag{15}
$$

The actual microlocal formulas add the same arbitrary-order construction error as (5). Neither (14) nor (15) removes the complementary traces \(F_{\mathrm{in}}b_{\mathrm{in}}\) and \(F_{\mathrm{out}}b_{\mathrm{out}}\).

## Radial enlargement

The classical branch exists at every sufficiently small boundary radius. For any fixed \(C>1\), replace \(r\) by \(Cr\) and choose the initial constant in (1) small enough for the enlarged tube to remain within the permitted region. The same construction gives a branch in

$$
Cr\le\rho\le\frac53Cr
\tag{16}
$$

and an analogue of (4). Consequently no fixed enlargement of this radial tube can establish a uniform strict contraction for every exterior return solely by its enlarged radial location.

This is a concrete geometric and quantum obstruction to that particular loss argument. It does not rule out loss after a complete long excursion, a bound using other observed channels, or a different boundary adapted to an actual action. It also does not produce a normalized global approximate eigenvector.

## Identification with the common section

The endpoints of the accepted symmetric tetrahedral flight have opposite signs of \(p_v\). The first endpoint is on

$$
\Sigma^+=\{v=0,\ p_v<0,\ p=0\},
\tag{17}
$$

and the second is on the negative-orientation section. The annular interval in (2) lies between these endpoints. It is therefore not itself a first positive return to (17).

Use the accepted bounded continuation to the next positive crossing, and restrict to nested compact caps where all involved crossings are transverse. Let \(B_{\mathrm{out}}\) denote the actual Poisson bridge from the first common section to the outgoing annular cap. Let \(B_{\mathrm{in}}\) denote the bridge from the incoming annular cap to the next common positive section. The latter may contain another thin excursion. Both bridges retain all variables and have uniformly bounded flight time on these caps.

The actual homogeneous common-section branch factors as

$$
\boxed{
U_{\mathrm{branch}}
=B_{\mathrm{in}}W_{\mathrm{ann}}B_{\mathrm{out}}
+O(\theta^N).
}
\tag{18}
$$

This is composition of the actual canonical maps and their complete Hermitian Poisson transports. The intermediate flux metrics cancel because the same normalized trace is used on each shared section.

For inhomogeneous propagation, the corresponding source is

$$
g_{\mathrm{branch}}
=g_{\mathrm{in}}
+B_{\mathrm{in}}g_{\mathrm{ann}}
+B_{\mathrm{in}}W_{\mathrm{ann}}g_{\mathrm{out}}
+O(\theta^N)\mathcal N(u),
\tag{19}
$$

where each source is controlled by its actual covered flight as in (5) and \(\mathcal N(u)\) is the local graph norm. The bridge factors have bounded flux norm.

If the two common-section caps in (18) lie in the retained mask \(E=1\), then this annular return is already a segment of the retained \(EUE\) dynamics. Inserting its two artificial section cuts does not create an additional exterior return for the discarded scattering map. If one endpoint lies in a discarded transition, the corresponding masks and preimages must be tracked explicitly before assigning (18) to an exterior column.

This distinction is essential for the previous global matching row

$$
\mathcal G_\lambda=
\begin{pmatrix}Q_\lambda\\ I-\mathcal W_\lambda T_\lambda\end{pmatrix}.
\tag{20}
$$

The operator \(W_{\mathrm{ann}}\) in (2)–(19) acts between annular trace caps. It cannot replace \(\mathcal W_\lambda\), which must act between the complete discarded output and input spaces of the common-section scattering construction, without the appropriate bridge, mask, and complete-preimage identification. Equation (18) supplies an actual identification on its covered caps; it does not supply the missing complete cover.

## Global boundary source budget

The new [annular current balance](spectator-annular-current-balance.md) treats all rest boundary directions, including glancing directions, without assuming a canonical return map. Its positive current decomposition has quantum error of order

$$
\theta=h/r^2=\epsilon^{-2}h^{2/3}.
\tag{21}
$$

On the covered transverse caps, (13)–(15) provide the stronger Duhamel source relation and allow their equal homogeneous flux to be removed from that global balance. The complementary incoming and outgoing currents remain.

The global weak current identity has a source of the form

$$
\frac C h\|P_{h,\zeta}u\|\,\|A_{\mathrm{ann}}u\|,
\tag{22}
$$

with the actual occupied and selected currents retained. Without a flight-time or local-mass bound for the uncovered region, (22) cannot be replaced by \(C h^{-2}\|P_{h,\zeta}u\|^2\).

For normalized vectors, a residual \(o(h^{4/3})\) only makes (22) \(o(h^{1/3})\). Taking a square root does not yield the desired \(h^{1/3}L\) amplitude budget. The weak balance can meet that budget only after the full source current and the remaining observed currents have the stronger size

$$
o(h^{2/3}L^2).
\tag{23}
$$

The pure quantum error (21) already meets (23). The unknown incoming source and uncontrolled residence mass do not follow that bound from the residual alone.

The new [asinh return current](spectator-asinh-return-current.md) supplies a complementary physical obstruction: actual interior negative-cone packets can have negligible transformed collars while retaining an order-one signed drift in the \(h/L\) identity. Transporting a cutoff cancels its own commutator; removing the shift by an integrating factor introduces a comparable endpoint mismatch. Neither operation supplies the missing estimate in (23).

The completed physical part is the actual partial Poisson map (5), its transported mask and flux balance, and its precise common-section factorization (18). A complete exterior return, an indefinitely lossless open component, and a quantitative lower bound for (20) remain unproved.
