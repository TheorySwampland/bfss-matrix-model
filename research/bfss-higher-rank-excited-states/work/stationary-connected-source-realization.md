# Stationary connected source realization

Date: 2026-10-16. Batch: 045. Status: a connected exact-correction estimate, a finite-order construction of one full stationary source family, and its comparison with the original incoming coefficient convention. The comparison selects a realization of that coefficient family; it does not identify every nonunique exact field obtainable from the earlier order-two jet. The unit [ENTRY](../ENTRY.md) was reread in full.

The source remains the original dark $T111$ family in the fixed ordinary type and physical sign, with its odd shape profile, both reflected supports, original $G_\rho=\exp(hS_\rho)$, and both physical Cauchy rows. No independently launched $D220$ source is introduced. Every occupation produced by the physical reconstruction or by retained propagation remains in the source column.

## Connected corridor

Use the regular body variables $R,C,q$, with conjugate momenta $P,Q,p$. The corridor joins the collinear contact to a section just after the two ordered long-pair crossings. It has fixed bounds

$$
0<R_-\le R\le R_+,
\qquad |q|\le q_+,
\qquad |C|\le\varepsilon R_-,
\tag{1}
$$

and all three root lengths have a fixed positive lower bound. The width $\varepsilon$ is chosen after the fixed ratios in (1). The source lobes themselves avoid $C=0$; including $C=0$ in the exact-correction neighborhood causes no problem. Keep Cartesian $q$ through the focus.

The principal kinetic energy in this fixed-type body coefficient is

$$
K=\frac12\left(P^2+Q^2+|p|^2+R^{-2}|Cp-qQ|^2\right).
\tag{2}
$$

The finite ordinary representation contributes subprincipal connection and angular terms. Formula (2), not a flat radial replacement, is used below. Each principal fast occupation potential has the form $\lambda_n=\sum_j n_j r_j\ge0$, with the neutral fermionic ground energy already canceled. On (1), the individual root lengths obey

$$
R_-\partial_R r_j\ge c_1r_j,
\qquad R_-|\partial_Cr_j|\le c_2r_j,
\qquad R\partial_Rr_j+C\partial_Cr_j+q\cdot\partial_qr_j=r_j.
\tag{3}
$$

For example the long root is a positive multiple of $R$, and a short root is the norm of a vector whose longitudinal component is a positive multiple of $R$ plus a small multiple of $C$, and whose transverse component is a fixed multiple of $q$. Its $R$ derivative is therefore positive with the bound (3) on this fixed compact corridor. Summing with $n_j\ge0$ makes the constants in (3) independent of the occupation.

## Common escape

Choose $R_c>R_+$ and then $\alpha>2R_c/R_-$. Set

$$
g=(R-R_c)P+\alpha C Q+q\cdot p,
\qquad X=(R-R_c)\partial_R+\alpha C\partial_C+q\cdot\partial_q.
\tag{4}
$$

Use the convention $H_pg=\partial_\xi p\cdot\partial_xg-\partial_xp\cdot\partial_\xi g$. Direct differentiation gives

$$
\begin{aligned}
H_Kg={}&P^2+
\left[1+\frac{C^2}{R^2}\left(2-\alpha-\frac{R_c}{R}\right)\right]|p|^2\\
&+\left[\alpha+\left(\alpha-\frac{R_c}{R}\right)\frac{|q|^2}{R^2}\right]Q^2
-\frac{2CQ}{R^2}\left(1-\frac{R_c}{R}\right)q\cdot p.
\end{aligned}
\tag{5}
$$

At $C=0$ this is uniformly positive in every momentum. After the fixed choices of $R_c,\alpha$, taking the $C$ width sufficiently small absorbs the cross term and gives $H_Kg\ge cK$. This estimate includes arbitrary $Q,p$; it is not restricted to the central ray.

Homogeneity and (3) give

$$
-X\lambda_n
=R_c\partial_R\lambda_n-\lambda_n-(\alpha-1)C\partial_C\lambda_n.
\tag{6}
$$

Choose $R_c$ so that its first term dominates $2\lambda_n$, then shrink $\varepsilon$ to absorb the last term. Equations (5)--(6) imply

$$
\boxed{H_{K+\lambda_n}g\ge c(K+\lambda_n).}
\tag{7}
$$

In particular the bound is positive on every retained characteristic set $K+\lambda_n=E>0$, including crossings and normal glancing. The zero occupation is covered by $H_Kg$.

This escape respects the physical rotation action. In unreduced Euclidean Jacobi vectors $x=Re$, $y=Ce+q$, its vector field is

$$
X_x=\left(1-\frac{R_c}{|x|}\right)x,
\qquad
X_y=y+(\alpha-1)\frac{x\cdot y}{|x|^2}x.
\tag{8}
$$

It is smooth for $R>0$ and rotation equivariant. Its body expression is (4). Quantize the scalar symbol using an invariant connection that preserves the principal occupation bundles. Thus a connection correction to the commutant commutes with the diagonal principal fast energy. An arbitrary full oscillator connection must not be silently substituted: its off-occupation order-$h$ part could have an order-one commutator with the fast energy after division by $h$. The block-preserving choice leaves only the usual lower-order error. The compact stabilizer, fixed ordinary type, and compensated finite action are preserved.

## Exact inverse on one tube

Take a sufficiently large finite fast band so that the actual Dirichlet high-fast block satisfies $D\ge d>E$. This band is used for the exact correction, and need not be a common positive-root band. With the notation of [the local Schur construction](local-stationary-schur-correction.md),

$$
P_h=\mathbb H_h-E=
\begin{pmatrix}A-E&C^*\\C&D-E\end{pmatrix},
\qquad
\|C\|_{\mathcal V_A\to\mathcal V_D^*}\le Ch.
\tag{9}
$$

The common escape (7), a compact momentum cutoff, and the off-characteristic elliptic term give the same estimate as in that construction, now on the whole connected corridor:

$$
\|v\|_{H_h^1}\le Ch^{-1}\|(A-E)v\|_{H_h^{-1}},
\qquad v\in C_c^\infty(\text{corridor}).
\tag{10}
$$

Only finitely many principal occupation bundles enter $A$. The lower-order matrix terms are absorbed for small $h$. Hilbert-space duality provides an exact interior right inverse of $A-E$ with the same bound. With $R_D=(D-E)^{-1}$, the exact Schur correction $C^*R_DC$ has form norm $O(h^2)$, so its product with the retained inverse has norm $O(h)$. The identical convergent form-space Neumann construction gives one actual right inverse $\mathcal R_h$ on a smaller connected tube. No patching of exact inverses and no one-way assertion is used.

For an actual $L^2$ residual $f$ supported in the larger tube,

$$
P_h\mathcal R_hf=f,
\qquad
\|\mathcal R_hf\|_{H_h^2}\le Ch^{-1}\|f\|,
\qquad
\|\mathcal C_s\mathcal R_hf\|\le Ch^{-3/2}\|f\|.
\tag{11}
$$

Here $\mathcal C_s$ is the complete physical value and scaled conormal pair, with all fast components. The physical Cartesian graph and trace proof is the one in the cited local construction. The constants are uniform for the contact sections $s=\pm\rho$, $\rho=h^{5/16}$, and for the fixed regular handoff sections: an $h$-width trace collar fits inside the common buffered tube, and $h/\rho\to0$. The inverse may add components of either normal sign. Its full trace bound, rather than a claimed wavefront property, will control that addition.

## One finite-order forward jet

The forward construction and the exact inverse use different finite enlargements. A globally gapped finite *fiber* band is not assumed along the whole corridor. At a phase point one may instead eliminate an off-window fast row using the full fixed-energy symbol

$$
p_n(x,\xi)=K(x,\xi)+\lambda_n(x)-E.
\tag{12}
$$

This distinction is necessary: completing the contact energy cluster and completing the later occupation-four cluster need not produce one fiber-spectral band with a uniform gap on every intervening point.

Fix the construction order, here five, before choosing the sufficiently large fixed speed. Use a compact forward phase cover containing every characteristic occupation and every branch-switched history needed at that order. The normal velocity has a common positive lower bound on this cover. The geometric input is the actual high-speed corridor and force, not a frozen-shape path. It can be checked by a finite enlargement at the prescribed order. A useful bound for this check is

$$
\left|\frac{d}{dt}\lambda_n(x(t))\right|
\le C\lambda_n(x(t))|\dot x(t)|.
\tag{13}
$$

At a characteristic switch the two potentials agree. Hence any switched forward path with bounded geometric length has $\lambda_n\le\lambda_{\rm in}e^{C\ell}$, independently of the number of equal-energy switches. On a regular compact corridor this bounds the characteristic occupations. The large fixed speed keeps the required normal velocities positive. A turning or returning branch cannot be dropped if it violates this condition; the present construction requires the stated forward cover. No all-orders completion at an already fixed arbitrary energy is inferred from finite polynomial degree alone.

Choose a finite occupation cutoff above the energy range of that cover. On its complement, (12) is uniformly elliptic *on the cover*, even if a fiber eigenvalue elsewhere crosses an included one. The fixed-energy Schur symbol recursion then divides by (12), not by a retained fiber-energy difference. Include all equal-energy characteristic rows in each patch. Smooth elliptic patch transitions and the full physical Cauchy transitions identify the overlapping constructions.

The positive-root recursion on a patch divides only sums of positive normal roots. Performing the physical reconstruction, factorization, normal on-shell reduction, and flux normalization through order five gives actual compact-fast fields $\mathcal P_{5,h}a$ with

$$
\|\chi P_h\mathcal P_{5,h}\|_{\mathscr B_h\to L^2}\le Ch^6.
\tag{14}
$$

The exact Hilbert source space $\mathscr B_h$ is the filtered source space of [incoming coefficient normalization](incoming-coefficient-schur-normalization.md#hilbert-source); its rank may grow. All required fixed semiclassical graphs are bounded there. The same original incoming source is propagated through the cover. At an overlap, using the complete value/conormal transition gives fields agreeing in $H_h^1$ to $O(h^5)$. A spatial partition creates a commutator of size $h$ times that difference, hence still an $O(h^6)$ residual. Equivalently one can continue the one positive Poisson family across the cover. This gluing does not replace the field by separately prepared contact and secondary families.

The source convention is the actual original order-two stationary column, not the earlier time-dependent pair with its normal row left uncorrected. Let

$$
S_{2,h}=\mathcal C_-\mathcal P_{2,h},
\qquad S_{5,h}=\mathcal C_-\mathcal P_{5,h},
\qquad \delta S_h=S_{5,h}-S_{2,h}.
\tag{15}
$$

Use identical physical jets through order two and the identical exact $G_\rho$ in the two constructions. Then

$$
\boxed{\|\delta S_h\|\le Ch^3.}
\tag{16}
$$

Both rows are included. Indeed the new physical and positive-root coefficients begin at order three; on-shell differentiation of a smooth coefficient or of $G_\rho$ uses semiclassical derivatives. The original bounds $\partial^kS_\rho=O(\rho^{-1-k})$, $h/\rho\to0$, keep the fixed graphs of $G_\rho$ bounded. Thus multiplying the new order-three terms by this same endpoint map introduces no negative power of $h$. The larger original order-$h^2\rho^{-2}$ endpoint graph correction is already common to the two stationary source columns; it is not omitted and then reclassified as an $h^3$ error.

One can also see (16) directly from the inhomogeneous correction of the order-two Poisson defect. That defect has uniformly bounded normal-slice semiclassical graphs, with size $h^3\|a\|$, because it is the actual differential remainder of the controlled Poisson family. After positive factorization, write $q=E_+^{-1}(-P_h\mathcal P_2a)$ and solve the forward retained equation by

$$
u(s)=\frac{i}{h}\int_{s_-}^{s}U_+(s,t)q(t)\,dt,
\qquad
u(s_-)=0,\qquad hD_su(s_-)=q(s_-).
\tag{16a}
$$

Thus $u=O(h^2)\|a\|$ in the propagated graphs but its incoming scaled conormal is $O(h^3)\|a\|$. The phase-elliptic retained and fast lifts also have both incoming rows of order $h^3$. Finite iteration gives (14), retaining every resonant row. A bare bulk $L^2$ bound on an arbitrary defect would not imply this trace estimate; the uniform slice graphs of this particular Poisson defect are essential. This proves a selected source family indexed by $a$, without claiming that its correction depends only on $P_h\mathcal P_2a$ through an abstract inverse satisfying an unproved kernel compatibility.

The operator $\delta S_h$ is properly source-microlocal. In particular all of its virtual occupation rows carry the same incoming tangential phase support as the original column. They are correlated parts of a physical column, not independently launched waves. Although (16) holds at the anchor, $\mathcal P_5-\mathcal P_2$ may be $O(h^2)$ after a fixed propagation interval, since a Hamiltonian order-three term acts for time of order one with a factor $h^{-1}$. No $O(h^3)$ bulk comparison of the entire evolutions is claimed.

## Exact original coefficient

Correct this single jet by the connected inverse:

$$
\mathcal Z_{5,h}=\mathcal P_{5,h}
-\mathcal R_h\chi P_h\mathcal P_{5,h},
\qquad P_h\mathcal Z_{5,h}=0.
\tag{17}
$$

Equations (11) and (14) give

$$
\|\mathcal Z_{5,h}-\mathcal P_{5,h}\|_{H_h^2}\le Ch^5,
\qquad
\|\mathcal C_s(\mathcal Z_{5,h}-\mathcal P_{5,h})\|\le Ch^{9/2}.
\tag{18}
$$

Let $J$ be the actual bounded Green matrix for the scaled pair, and retain the original reference extractor

$$
G_{2,h}=S_{2,h}^*JS_{2,h},
\qquad \Gamma_{2,h}=G_{2,h}^{-1}S_{2,h}^*J,
\qquad \Gamma_{2,h}S_{2,h}=I.
\tag{19}
$$

It acts on the complete original retained source coefficient space, with all its decorations. If only a smaller reference coefficient was originally specified, (19) is read on that stated space; unmeasured columns below must still be kept. Define the full matrices

$$
\begin{aligned}
\Delta_h&=\mathcal C_-\mathcal Z_{5,h}-S_{2,h},\\
A_h&=I+\Gamma_{2,h}\Delta_h,\\
\widehat{\mathcal P}_{5,h}&=\mathcal Z_{5,h}A_h^{-1}.
\end{aligned}
\tag{20}
$$

Here $\|\Delta_h\|=O(h^3)$, so the Neumann inverse is genuine on $\mathscr B_h$. It is not replaced by a scalar $T$ normalization or by separate normalizations of emitted occupations. In particular its off-occupation entries remain in the physical input. Exactly,

$$
P_h\widehat{\mathcal P}_{5,h}=0,
\qquad \Gamma_{2,h}\mathcal C_-\widehat{\mathcal P}_{5,h}=I,
\tag{21}
$$

and

$$
\boxed{
\mathcal C_-\widehat{\mathcal P}_{5,h}=S_{2,h}+e_h,
\qquad
e_h=(I-S_{2,h}\Gamma_{2,h})\Delta_h A_h^{-1},
\qquad \Gamma_{2,h}e_h=0.
}
\tag{22}
$$

To separate the controlled phase part, put

$$
A_h^0=I+\Gamma_{2,h}\delta S_h,
\qquad
e_h^{\rm src}=(I-S_{2,h}\Gamma_{2,h})\delta S_h(A_h^0)^{-1}.
\tag{23}
$$

The difference of the two inverses in (20) and (23) is $O(h^{9/2})$. Therefore

$$
\boxed{
e_h=e_h^{\rm src}+e_h^{\rm rem},
\quad \|e_h^{\rm src}\|\le Ch^3,
\quad \|e_h^{\rm rem}\|\le Ch^{9/2}.
}
\tag{24}
$$

The first term has the original source phase support, including all physical virtual rows. The exact filtered source space in (19) preserves that compact support to arbitrary prescribed algebraic accuracy; the reference Gram and its microlocal inverse are taken in the same source box. The second term needs no wavefront claim. Its full norm already suffices at the observation scale. The formulas apply to the original input $i_Tg_\varepsilon J$, with every other original incoming coefficient zero.

This is an exact realization of the original *coefficient* family with an improved, correlated full-pair comparison. It does not prove equality to a previously fixed arbitrary duality correction. If $Z_2=(I-\mathcal R_hP_h)\mathcal P_2$ was fixed using the same inverse, then

$$
Z_5-Z_2=(I-\mathcal R_hP_h)(\mathcal P_5-\mathcal P_2).
\tag{25}
$$

No estimate in the earlier construction makes (25) vanish. Its former $O(h^{3/2})$ Cauchy bound cannot by itself be paired below the new observation scale. Selecting (20) is legitimate for the previous existence statement and must be recorded as that selection.

## Physical detector pairing

Construct the backward physical detector to the same order on its complete finite phase cover, and correct its residual with (11). Its full Cauchy correction is also $O(h^{9/2})$. A bounded exact local detector therefore pairs the unlocalized remainder in (24) at $O(h^{9/2})$.

For the source part, [the full backward detector](stationary-full-backward-detector.md#complementary-phase-input) supplies two distinct facts: the entire dressed reverse $P004$ contact cluster is separated from the original incoming phase, and the genuinely emitted backward remainder has norm at most $Ch^{3/2}$. The reverse ray can cross collinearity and mix the occupation ladder $(4-k,4-k,k)$, $0\le k\le4$. The common source-covector mismatch excludes this whole cluster; excluding only a bare $P004$ row would not suffice. Consequently

$$
\boxed{
|\langle\mathbf d_-,J e_h\rangle|
\le Ch^{9/2}+O(h^N),
\qquad \frac92>\frac{13}{3}.
}
\tag{26}
$$

The estimate includes any order-three $P$, $M$, other-occupation, or high-fast row of the incoming reconstruction. In particular an order-$h$ virtual component of the original $S_2$ is part of the dressed branch comparison; it is not counted as an independent emitted input. The exact coefficient matrix in (20) is needed for this interpretation.

Equation (26) replaces the otherwise unspecified physical-comparison term in the full backward reduction, for the selected realization (20) and the stated forward phase cover. It does not determine the same-phase contraction of the complete $D$ contact fiber with the two-switch detector. That full contraction, including the complement of the selected Cartan component, remains in the actual source amplitude.

## Incoming pair compatibility

If the literal old full pair $S_{2,h}a$ is required, rather than its reference coefficient, (22) must satisfy $e_ha=0$. The construction does not assert this range identity. The minimal missing datum is a two-row interface source, not a new freely chosen outgoing occupation.

In the actual high-fast decomposition across the cut, retain the half-domain Dirichlet inverses, Poisson maps, and mixed conormal of [the Schur interface identity](stationary-schur-interface-source.md). For a desired high value $\phi_{\rm old}$ and desired future complete high conormal $g_{Q,\rm old}^+$, the necessary high interface residual is

$$
j_Q=g_{Q,\rm old}^++M_-\phi_{\rm old}+\Lambda_-u_-.
\tag{27}
$$

The retained residual is the full conormal sum

$$
j_P=\sum_\pm\left(N_A^\pm u_\pm+N_{C^*}^\pm w_\pm\right).
\tag{28}
$$

If the values also jump, retain the double-layer datum $j_D$. In the physical real Green convention the surface forcing is specified by its action

$$
\langle d,f_\Sigma\rangle
=\langle\gamma d,j_N\rangle-\langle N d,j_D\rangle.
\tag{29}
$$

The signs of $j_D,j_N$ are fixed by this definition and the chosen interface normals. Both rows and all fast components of the difference (22) enter; a coefficient equality cannot determine (29). Converting to the unit-current convention uses the same factor $2/(ih)$ relating real conormal to the scaled momentum row. Equation (26) bounds the corresponding local detector pairing when the defect is precisely (24), but does not claim that the interface source is zero.

## Global scope

All conclusions above are local stationary statements on one connected physical corridor. They supply neither a global outgoing condition nor a nonzero global transmission minor. For any compact physical cutoff $\chi$ of the selected exact field, the complete source remains

$$
f_\chi=P_h(\chi\widehat{\mathcal P}_{5,h}a).
\tag{30}
$$

The exact global matching operator and its matching-zero solvability row in [global transmission](stationary-contact-global-transmission.md) annihilate the complete source (30). Its incoming cap, outgoing cap, lateral collar, fast collar, and every interface term sum to that cancellation. The local detector estimate cannot discard those sources or turn a nonzero local contact coefficient into outgoing radiation.
