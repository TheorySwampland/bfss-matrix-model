# Binary crossing exit

Date: 2026-10-14. Status: an exact-child exit construction for a specified normalized long-pair packet, an angular-tail estimate for that family, and a quantitative conditional composition with an actual BFSS wave operator. The new results remove internal binary collapse and the generic large-angular-channel turning barrier from this particular comparison. They do not supply the remaining SU(3) Hamiltonian intertwining estimate or promote the scalar-ray conversion coefficient to a normalized physical packet theorem. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

The nonzero coefficients in [short-sector coherent passage](short-sector-coherent-passage.md) and [symmetric next passage](symmetric-next-passage.md) use the **symmetric** contact. Its outgoing long-pair ray is not the unequal-spacing ray of [collision-free pair geometry](collision-free-pair-geometry.md). The symmetric pair collapses internally at normalized time $1$.

There is nevertheless a concrete exact-child continuation. Take the bend speed $|\nu|$ sufficiently large, but fixed as $h\downarrow0$. At $T_0=1/2$, identify the long-root oscillator excitation with a local physical SU(2) child packet, retain both its point and continuous spectral components, and propagate by

$$
K_h=A_h+\frac12p_y^2,
\qquad A_h=H_{2,h},\qquad p_y=-ih\nabla_y.
\tag{1}
$$

The normalized packet constructed below has the following properties.

* The actual nested binary embedding and the regular long-pair embedding differ by $O(h)$ on this packet.
* Its exact evolution under (1) stays in a thin outgoing binary cone, up to $O(h^\infty)$ norm error, for every later time. This uses a bound on **physical child position**, not a substitution of free scattering position for the child.
* Its exact product-channel outgoing amplitude has norm $1$. No child eigenfunction approximation or discrete-spectrum restriction occurs.
* For each fixed $\delta>0$, relative harmonics above $h^{-1/2-\delta}$ have $O(h^\infty)$ norm. The entire growing angular tower remains in (1); the much larger $\ell\asymp h^{-1}$ tower of [high-energy radiation scale](high-energy-radiation-scale.md) is negligibly occupied by this packet.

These statements apply directly to the specified channel packet. To apply them to the small component produced by a physical crossing requires the packet and background hypotheses stated in the final section. The actual BFSS scattering conclusion is conditional on an explicitly quantified Hamiltonian defect, rather than inferred from the outgoing classical ray.

## Specified packet

Use physical scale $X=Lx$ and divide energy by $L$, with

$$
h=L^{-3/2}.
\tag{2}
$$

In the Jacobi convention $q=(c_1-c_3)/\sqrt2$, $y=\sqrt6(c_1+c_3)/2$, the symmetric long-pair Hamiltonian is

$$
\mathcal H_P=\frac12|p_q|^2+2\sqrt2|q|+\frac12|p_y|^2.
\tag{3}
$$

The ray issuing from the two cited symmetric contact calculations is, for $0\le t<1$,

$$
q(t)=-\sqrt2(1-t^2)e,\qquad p_q(t)=2\sqrt2t e,
\qquad y(t)=vt n,\qquad p_y(t)=vn,
\tag{4}
$$

where $n=-\operatorname{sgn}(\nu)u$ and $v=\sqrt{2/3}|\nu|$. Its internal energy is exactly $4$, its external energy is $v^2/2=\nu^2/3$, and both separate classical angular tensors vanish. At $T_0=1/2$,

$$
q_*=-\frac{3\sqrt2}{4}e,\quad p_{q,*}=\sqrt2e,
\qquad y_*=\frac v2n,\quad p_{y,*}=vn.
\tag{5}
$$

All three color distances are positive on $[0,T_0]$. The pair separation is $2(1-t^2)$; the other separations have orthogonal axial and transverse components. This only certifies the regular geometry needed for local packet transport, not that transport itself.

At (5), take the standard width-$\sqrt h$ slow coherent profile. In the internal SU(2) factor retain the long-root decoration selected by the relevant conversion: one long fermion and one oppositely charged boson for the short-sector witness, or the two oppositely charged bosons for the selected $BB$ next-passage output. Retain the complete Cartan coefficient, including any entanglement between internal and outer Clifford factors. The two roots connecting the pair to center $2$ are in their vacuum. Include the SU(2) Weyl copy, exact gauge reconstruction, and positive slice density. A compact cutoff inside the regular internal chart changes the coherent seed by $O(h^\infty)$.

This defines a normalized compactly supported physical internal coefficient $\eta_h^{\rm pre}$, with values in the finite outer Clifford factor if necessary. It is an SU(2) vector, not an eigenvector of $A_h$. Its fixed-occupation expansion gives

$$
\|(A_h-4)\eta_h^{\rm pre}\|=O(h^{1/2}),
\qquad \|(A_h-4)^2\eta_h^{\rm pre}\|=O(h).
\tag{6}
$$

Indeed, after scaling the finite Hermite variables, the leading internal oscillator is exactly diagonal on the specified occupation, its slow scalar symbol is (3), and the remaining coefficients are smooth on the fixed regular support. Each action of the centered scalar symbol on the coherent profile costs $h^{1/2}$; commutators and the first off-occupation terms cost at least $h$. A second action preserves a finite sum of polynomial-Gaussian profiles with norm $O(h)$. Higher centered moments need not gain further powers: the first $O(h)$ off-occupation component can have an order-one principal energy difference. No expansion through $q=0$ is used in (6).

Choose $0\le\chi\le1$, equal to $1$ near $4$, with support in $[0,\Lambda]$, for a fixed $\Lambda>4$. The spectral theorem and (6) show

$$
\|(1-\chi(A_h))\eta_h^{\rm pre}\|=O(h).
\tag{7}
$$

Define $\eta_h=\chi(A_h)\eta_h^{\rm pre}/\|\chi(A_h)\eta_h^{\rm pre}\|$; keep the compactly supported prefilter seed when applying the estimate below. This is an exact energy-filtered preparation, differing from the local fixed-Hermite seed by $O(h)$, rather than a claim of superpolynomial spectral localization of a bare occupation. The external packet is

$$
g_h(y)=(\pi h)^{-9/4}
\exp\left[-\frac{|y-y_*|^2}{2h}
+\frac{i p_{y,*}\cdot(y-y_*)}{h}\right].
\tag{8}
$$

A smooth momentum cutoff equal to one near $vn$, supported in $|p-vn|<a<v/4$, changes (8) by $O(h^\infty)$ and can be included. The normalized exact product datum is $f_h=\eta_h g_h$, with the displayed finite Clifford coefficients understood. The energy cutoff is on the full child operator. It does not choose its spectral type.

## Physical overlap

The scalar nested-overlap estimate in [regular chart graph comparison](regular-chart-graph-comparison.md) extends to this fixed internal Hermite occupation. Here is the additional step needed for this use.

At a commuting internal tuple, perform the exact linear quotient-coordinate change between the regular root slice and the binary slice, including its positive half-density. The external vacuum is then the same product of the two cross-block root vacua. The long-root Hermite polynomial belongs to the remaining internal variable. Each finite internal creator is transformed with that same linear map; no projection onto the internal vacuum is taken.

On a fixed normalized regular overlap, the nonlinear changes of commuting and normal coordinates are $O(|Z|^2/L)$, while the remaining fermionic frame and density changes are $O(|Z|/L)$. Every fixed Hermite level satisfies $\||Z|^m\varphi\|\le C_mL^{-m/2}$, including the finitely many derivatives used here. The cross-block section's dependence on the internal normal coordinate adds $O(L^{-3/2})$. The fundamental theorem of calculus for the coordinate change therefore gives the same bound as in the scalar proof, with a constant depending on the fixed occupation:

$$
\|\psi^{\rm reg}_{P,h}-J_{{\rm bin},h}f_h\|
\le C\left(L^{-3/2}+L^{-2}\|\nabla\psi^{\rm reg}_{P,h}\|\right)
=O(h).
\tag{9}
$$

The final equality uses $\|\nabla\psi^{\rm reg}_{P,h}\|=O(L^{1/2})$, in physical coordinates. The slow carrier momentum and the fixed fast Hermite derivatives both obey this bound. Constants can depend on fixed $\nu$, $T_0$ and the chosen regular chart. Smooth energy filtering in (7) adds another $O(h)$ term, so the displayed conclusion remains unchanged.

Equation (9) is an actual identification of the specified normalized packet with the binary coefficient space. It is not a dynamical intertwining estimate. Its covariance preserves physical gauge, ordinary rotation and conjugation conventions. In particular the neutral long-root decoration is retained as an internal excitation of the full SU(2) Hamiltonian; it is not an occupied cross-block mode.

## Exact child capture

The detailed proof is in [binary phase space capture](binary-phase-space-capture.md). For clarity, the estimate and its physical normalization are recorded here.

Let $Q_h$ be one exact physical SU(2) supercharge, so $Q_h^2=A_h$. Under (2), it has the form $hD+h^{-1}M(B)$, where $M$ is the quadratic multiplication term. The CAR and the trace-metric convention give

$$
\|[Q_h,b(B)]\|\le\frac h{\sqrt2}\|\nabla b\|_\infty
\tag{10}
$$

for gauge-invariant scalar cutoffs. Thus $e^{isQ_h/h}$ has propagation distance at most $|s|/\sqrt2$ on the physical Gauss space. Its large multiplication coefficient contributes no propagation flux.

For $V>\sqrt{2\Lambda}$, $d>0$, every $N$, and every $t\ge0$,

$$
\boxed{
\left\|\mathbf1_{|B|>R_0+Vt+d}
e^{-itA_h/h}\chi(A_h)\mathbf1_{|B|\le R_0}\right\|
\le C_N\left(\frac h{d+t}\right)^N.
}
\tag{11}
$$

Write the filtered Schrödinger group as the Fourier integral of $e^{isQ_h/h}$ with scalar kernel

$$
\frac1{2\pi h}\int e^{-i(t\lambda^2+s\lambda)/h}\chi(\lambda^2)\,d\lambda.
\tag{12}
$$

The wave group cannot connect the two supports unless $|s|>\sqrt2(Vt+d)$. On that remaining region the phase derivative $s+2t\lambda$ is bounded away from zero by a constant times $|s|+t$. Repeated integration by parts gives an integrable bound $C_kh^{k-1}(|s|+t)^{-k}$. Its $s$-integral proves (11), uniformly in the zero-order potential. The physical radius, cutoffs and supercharge preserve the Gauss constraint, so this proof does not leave the physical Hilbert space.

Apply (11) to the compact prefilter seed of (7). The internal radius is at most $R_0+Vt+d$ except for the indicated tail, even after the scalar pair orbit would have reached $q=0$. No estimate $T_B\le C A_h$ is needed; such an estimate would fail on the unrestricted continuous child.

The freely propagated Gaussian has center $(v/2+vt)n$ and width of order $\sqrt{h(1+t^2)}$. For fixed $0<\delta<1/4$, it is outside

$$
|y-(v/2+vt)n|\le\delta(v/2+vt)
\tag{13}
$$

with norm $O(e^{-c/h})$, uniformly for $t\ge0$. Its outgoing phase-space neighborhood has $\widehat y\cdot p_y\ge v/2$ after decreasing the momentum neighborhood if necessary. Quadratic free evolution transports its Weyl cutoffs exactly.

For any prescribed small binary cone ratio $\epsilon>0$, choose the fixed speed $v$ so that

$$
R_0+d<\epsilon(1-\delta)\frac v2,
\qquad V<\epsilon(1-\delta)v.
\tag{14}
$$

Equations (11)–(14) give permanent capture in $|B|<\epsilon|y|$ under the exact product evolution, with $O(h^\infty)$ error. Both the point child and the continuous child are included. The outer center outruns every part in the chosen internal energy window; internal binary collapse has ceased to be an issue for the comparison dynamics.

The uniform Gaussian tail in (13) is a norm statement. It is not, by itself, an integrable-in-time error for a Cook estimate. A Cook argument must retain its actual defect bound, or use the smooth momentum cutoff and a separate nonstationary-phase time-decay estimate.

## Exact outgoing amplitude

Take any spectral representation of the exact child,

$$
\mathcal H_2=\bigoplus_{e\in\sigma_{\rm p}(A_h)}\mathcal H_e
\ \oplus\int^{\oplus}\mathfrak h_\varepsilon\,d\mu_{\rm c}(\varepsilon).
\tag{15}
$$

Apply this unitary representation and the semiclassical Fourier transform in $y$ to $f_h$. Retain every summand and the complete direct integral. Writing $k=\sqrt{2(\mathcal E-\varepsilon)}$, the energy-angle amplitude is

$$
\mathfrak a_h(\varepsilon,\mathcal E,\omega)
=k^{7/2}\widehat f_h(\varepsilon,k\omega),
\qquad \mathcal E>\varepsilon.
\tag{16}
$$

For a point energy $e$, the same formula is valued in $\mathcal H_e$. The factor $k^{7/2}$ follows from $dp=k^7d\mathcal E\,d\omega$ in nine dimensions. Plancherel and the exact child spectral theorem give

$$
\sum_e\int_e^\infty\!\int_{S^8}|\mathfrak a_h(e,\mathcal E,\omega)|^2\,d\omega\,d\mathcal E
+\int d\mu_{\rm c}(\varepsilon)\int_\varepsilon^\infty\!\int_{S^8}
|\mathfrak a_h(\varepsilon,\mathcal E,\omega)|^2\,d\omega\,d\mathcal E
=1.
\tag{17}
$$

This is a nonzero exact product-channel amplitude. The asymptotic velocity is the outer momentum: the identity $y(t)=y+tp_y$ yields the usual strong asymptotic-velocity statement on these localized packets, and hence the momentum support in (8) is outgoing at future infinity. Child evolution factors out exactly. Equation (17) is a wavepacket amplitude over a small energy band, not a nonzero statement at each prescribed sharp energy.

The physical BFSS outgoing amplitude equals this one only after an actual comparison map has been established. Equation (9) and a classical escaping ray do not imply that comparison.

## Growing angular tower

Let $\mathcal C_y=-\Delta_{S^8}$ be the relative orbital Casimir, with eigenvalues $\ell(\ell+7)$. For the radial coherent center $y_*\parallel p_{y,*}$ in (8),

$$
\langle g_h,\mathcal C_y g_h\rangle
=\frac4h\bigl(|y_*|^2+|p_{y,*}|^2\bigr).
\tag{18}
$$

To see this, apply $-i(y_i\partial_j-y_j\partial_i)$ to the Gaussian. The constant classical angular term is zero. Every remaining term is a coefficient of size $h^{-1}$ times $y-y_*$, whose variance is $h/2$. Summing over $i<j$ gives (18).

Repeated application gives, for every fixed integer $m$,

$$
\|(1+\mathcal C_y)^{m/2}g_h\|\le C_m h^{-m/2}.
\tag{19}
$$

This follows equally by rescaling $y-y_*=\sqrt h\,z$: each angular generator is a linear creation/annihilation operator of size $h^{-1/2}$ plus a bounded quadratic operator on fixed polynomial-Gaussian vectors. Finite smooth fiber factors add only bounded angular derivatives. Therefore

$$
\boxed{
\|\mathbf1_{\ell\ge h^{-1/2-\delta}}f_h\|=O(h^N)
\quad\text{for every }N,\ \delta>0.
}
\tag{20}
$$

The proof chooses $m$ sufficiently large in the spectral Markov inequality. Both factors of (1) commute with $\mathcal C_y$, so (20) is preserved for all time. Smooth fixed momentum localization in (8) changes it only by $O(h^\infty)$ in each required angular graph.

The largest channel family in [high-energy radiation scale](high-energy-radiation-scale.md) has $\ell\asymp E^{3/2}\asymp h^{-1}$ at physical energy $E\asymp L$. It remains a real family of allowed channels, but (20) gives negligible overlap with it. For the populated upper range $\ell\le h^{-1/2-\delta}$, the free centrifugal turning radius in the present normalized coordinate is

$$
r_{\rm turn}=\frac{h\sqrt{(\ell+3)(\ell+4)}}{|p_y|}
=O(h^{1/2-\delta}),
\tag{21}
$$

where $|p_y|$ stays bounded below. Thus for $0<\delta<1/2$ these harmonics have already passed their turning radius at the fixed interface (5). This resolves the generic angular turning obstruction for the specified family; it does not give a fixed-dimensional angular reduction or eliminate the independent high-energy fast-complement obstruction.

## Physical type and sign

Ordinary Spin(9) and physical conjugation projectors commute with (1), $\mathcal C_y$, the radial child cutoff, and the invariant cone detector. Let $\Pi_{\lambda,\chi}$ be such a projector. If its norm on the rotational family of the specified packet has a polynomial lower bound, then all $O(h^\infty)$ tails above remain $O(h^\infty)$ after exact normalization. The finite occupation overlap (9) can be applied directly to a normalized projected packet when its physical kinetic graph is $O(L^{1/2})$. That additional graph bound follows from a normalized $O(L)$ full energy bound and the stated radial support, but is not inferred solely from the polynomial projection norm. One must not divide a previously obtained absolute $O(h)$ error by an arbitrarily small projection norm and silently retain its size. In particular (7) must be established on the normalized projected preparation, or its exact filter must be included from the start.

The amplitude (16) is then taken in exactly the same physical type and sign. The exact superspin recoupling of [low-rank superspin channel](low-rank-superspin-channel.md) gives the admitted scalar-harmonic description, including its $(-1)^\ell$ sign convention. It is permitted after forming the physical coefficient. A nonlocal exact-superspin projector cannot instead be commuted through the physical child-position cutoff without a separate localization estimate.

There is a sharper restriction for the explicit extremal Cartan witness in symmetric next passage. Let $H=\operatorname{Spin}(7)$ fix $e,u$. The vacuum of the annihilators built from $E$ and $\gamma_u\zeta/\sqrt3$ is $H$-invariant: $H$ transforms the annihilators among themselves, so their unique vacuum transforms by a one-dimensional character, which is trivial for connected Spin(7). The selected bosonic coefficient therefore has stabilizer representation

$$
(1\oplus7)\otimes(1\oplus7)=2\cdot1\oplus2\cdot7\oplus21\oplus27.
\tag{22}
$$

The dark inclusion is $H$-equivariant, so the same support bound holds for its full decorated source. Consecutive Spin(9), Spin(8), Spin(7) interlacing gives $\lambda_3\le\beta_1$ and $\lambda_4\le\beta_2$ for a Spin(7) constituent $\beta$. Equation (22) consequently forces

$$
\boxed{\lambda_3\le2,\qquad\lambda_4\le1,\qquad
\lambda_3=2\Longrightarrow\lambda_4=0.}
\tag{23}
$$

For $w_+=w_-=u$, the source is $H$-invariant and only $\lambda_3=\lambda_4=0$ occurs. Color/Weyl and sign projections can further remove support; they cannot enlarge (23). Thus the largest explicit $BB$ coefficient, obtained with the extremal Cartan vacuum, does not test the ordinary $\lambda_3>4$ positive-threshold sectors. Other Cartan eigenvectors with $k\ne8$ still have a nonzero coefficient and need their own stabilizer calculation. No restriction (23) is asserted for every nonzero Cartan eigenvector or for the short-sector source.

## Conditional BFSS composition

Here is a sufficient comparison statement with a directly checkable quantitative conclusion. It isolates the still missing input.

Let $\mathbb H_h$ be the full physical scaled SU(3) Hamiltonian. Let $J_h(t)$ be a physical, possibly time-dependent binary reconstruction, defined on the orbit $U_K(t)f_h$, taking it into the actual operator domain. Include all cutoff, density, virtual dressing and phase-space factors in $J_h$. Define

$$
D_h(t)=\mathbb H_hJ_h(t)-J_h(t)K_h-ih\dot J_h(t),
\qquad
\varepsilon_h=\frac1h\int_0^\infty
\|D_h(t)U_K(t)f_h\|\,dt.
\tag{24}
$$

Assume $\varepsilon_h<\infty$ and $\|J_h(t)U_K(t)f_h\|\to1$. Direct differentiation and unitarity prove the existence of

$$
W_hf_h=\lim_{t\to\infty}e^{it\mathbb H_h/h}J_h(t)U_K(t)f_h,
\quad \|W_hf_h\|=1,
\quad \|W_hf_h-J_h(0)f_h\|\le\varepsilon_h.
\tag{25}
$$

For the normalized physical packet $\psi_{P,h}$ with $\|\psi_{P,h}-J_h(0)f_h\|\le\delta_h$, this gives the actual outgoing overlap

$$
\boxed{\bigl|\langle W_hf_h,\psi_{P,h}\rangle\bigr|
\ge1-\varepsilon_h-\delta_h.}
\tag{26}
$$

Equation (9) supplies $\delta_h=O(h)$ for the local undressed overlap; a proposed $J_h$ must also bound its dressing change at $t=0$. An integrated defect $o(h)$ gives $\varepsilon_h=o(1)$ and hence a nonzero actual BFSS channel overlap. Even a fixed $\varepsilon_h<1$ with a margin suffices for nonvanishing. The limiting map need only be constructed on this vector for (26); no asymptotic completeness claim is required.

To connect to a complete crossing state, suppose its appropriately transported and reconstructed output is

$$
\psi_h=\alpha_h\psi_{P,h}+b_h+r_h,
\qquad \alpha_h=c h^\gamma+o(h^\gamma),\quad c\ne0,
\quad\gamma\in\{4/3,5/3\}.
\tag{27}
$$

The required background isolation is explicit:

$$
|\langle W_hf_h,b_h\rangle|+\|r_h\|=o(h^\gamma).
\tag{28}
$$

Then (26)–(28) prove a nonzero outgoing amplitude of magnitude at least $|c|h^\gamma(1-\varepsilon_h-o(1))$. The complete signed coefficients $c$ are those of the cited passage notes, with their prescribed endpoint preparation and their fixed nonzero $\nu$. Increasing $\nu$ as a fixed constant decreases those coefficients but does not annul them.

The hypotheses newly supplied here are the explicit local exact-child datum, its overlap (9), physical-child cone capture (11)–(14), exact outgoing spectral norm (17), and the family-specific angular estimate (20). What remains is an actual operator-domain reconstruction with the integrable defect (24), together with the normalized physical crossing and background estimate (27)–(28). The known covariant **charge** estimates do not prove (24): squaring a charge produces the mixed Hamiltonian terms emphasized in [covariant channel diagonal form](covariant-channel-diagonal-form.md). The finite-time $O(h^2)$ [second-order band dressing](second-order-band-dressing.md) is sufficiently precise for $\gamma<2$ on its stated fixed regular region, but does not supply an infinite-time binary comparison after internal collapse.

There is a specific reason that theorem cannot simply be reused with the scalar cross-block vacuum at the early interface. For the large fixed speed used in (14), the first cross-block fast excitation there has normalized energy of order $vT_0$, whereas the total energy is $4+v^2/2$. Thus a complementary gap above the **total** energy cutoff is not supplied by making this packet move faster. A suitable binary construction must use its phase-space localization and cancel the common center kinetic energy, retain a sufficiently large cross-block occupation space, or establish propagation to a more remote radius. The exact child capture result makes the latter comparison geometrically possible through collapse; it does not provide the missing actual propagation.

In particular, an absolute $O(h)$ estimate on the complete unit source is larger than either local conversion amplitude. An $o(1)$ comparison of its isolated normalized $P$ component is useful only together with (28). Neither the packet construction nor the conditional criterion implies radiation injectivity on all stationary states or settles the existence of higher-rank positive point spectrum.

## Batch 031 continuation

The [finite binary overlap](short-packet-binary-overlap.md) supplies a normalized nested detector for the complete protected-source crossing state. Its transported joint child–outer profile need not be the product Gaussian specified above. The [actual Hamiltonian reconstruction](binary-hamiltonian-intertwining.md) derives an integrable $O(h^2(1+t)^{-2})$ defect on the outgoing normalized class, using the exact child through collapse. The resulting Cook $O(h)$ bound still needs the additional complete-state background estimate stated in the finite-overlap note before it gives an $h^{4/3}$ radiation observation.
