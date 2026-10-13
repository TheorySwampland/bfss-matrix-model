# Full angular projection of a crossing packet

Date: 2026-10-14. Status: an exact angular-support statement and a leading norm asymptotic for the full Spin(9) projection of the explicit invariant-coefficient crossing seed. This extends the normalization calculation in [the stabilizer projection](angular-projected-crossing-packet.md). It does not give normalized projected evolution or a stationary radiation bound. The unit [ENTRY](../ENTRY.md) was reread in full. The deduction awaits independent review.

## Result

Consider a generic regular collinear SU(3) configuration. Its three center positions are distinct and are not symmetric about their center of mass. The last condition excludes an additional phase-point stabilizer coming from a color permutation combined with reversal of the long axis. Equal spacing requires a separate discrete-stabilizer calculation and is not included in the norm constant below.

Use two mass-normalized Jacobi vectors $x=(x_1,x_2)\in\mathbb R^{18}$. Fix unit orthogonal spatial vectors $e,u$, and real two-component vectors $a,b$ such that

$$
x_*=(a_1e,a_2e),\qquad
\xi_*=(b_1u,b_2u),\qquad
a\cdot b=0,
\qquad R_0=|a|>0,\quad K_0=|b|>0.
\tag{1}
$$

This is purely transverse initial motion with zero total classical angular momentum. The positions are chosen in the generic regular collinear set just specified. Unlike the equal-spacing example, individual Jacobi axes may rotate along the ensuing principal trajectory. Only contact data are being projected here.

Let $C$ be the invariant long-pair/Cartan coefficient of [the stabilizer construction](angular-projected-crossing-packet.md#invariant-coefficient), and let $v_*=J_uC$ be its unit decorated dark vector, using the corresponding normalized splitting map. The subgroup

$$
H=\{g\in\operatorname{Spin}(9):ge=e,\ gu=u\}
\cong\operatorname{Spin}(7)
\tag{2}
$$

fixes $v_*$. Prepare an $H$-equivariant local fiber extension of $v_*$ and an isotropic Gaussian coherent seed at $(x_*,\xi_*)$, with a fixed $H$-invariant cutoff. The exact oscillator and half-density embedding gives a physical gauge-singlet vector $f_h$; normalize it to one. The preparation retains all Cartan factors. It is exactly $H$-invariant, not only invariant to leading order.

For the full ordinary Spin(9) isotypic projection $P_\lambda$, one has the exact restriction

$$
\boxed{
P_\lambda f_h=0\quad\text{unless}\quad
\lambda=(n,m,0,0),\qquad n\ge m\ge0,\quad n,m\in\mathbb Z.
}
\tag{3}
$$

For each fixed allowed label, let $d_\lambda=\dim V_\lambda$. Then

$$
\boxed{
\|P_\lambda f_h\|^2
=d_\lambda(n-m+1)
\frac{322560}{\sqrt\pi\,R_0^7K_0^7\sqrt{R_0^2+K_0^2}}
\,h^{15/2}(1+o(1)).
}
\tag{4}
$$

In particular the full Spin(9) singlet projection is nonzero for small $h$, with normalization cost of order $h^{-15/4}$. This is stronger than the $h^{-7/4}$ cost of projecting only the Spin(8) stabilizer of the axis. The constants in (4) are not uniform over labels growing with $h^{-1}$.

Equation (3) also identifies a restriction beyond normalization: this particular invariant-coefficient family has no component in any ordinary type with positive third row. It cannot probe the fixed high-third-row sectors occurring in the established positive-threshold matching construction. It does not assert that a general physical packet has only two-row angular support.

## Exact preparation

The local model seed can be written

$$
f_h^{\mathrm{mod}}(x)
=c_h\chi(x)(\pi h)^{-9/2}
\exp\left[-\frac{|x-x_*|^2}{2h}
+\frac{i\xi_*\cdot(x-x_*)}{h}\right]v(x),
\tag{5}
$$

where $v(x_*)=v_*$, $\|v(x)\|=1$, and $v$ is $H$-equivariant in the actual finite-occupation bundle. Such an extension is obtained by averaging any local extension over $H$ and normalizing on a sufficiently small neighborhood; its value at the base point is unchanged. Choose $\chi=1$ near $x_*$ and $H$-invariant, with support in a regular labeled chart. Then $c_h=1+O(h^\infty)$.

The exact tube embedding, Weyl identification and gauge reconstruction are those of [the regular occupation construction](regular-occupation-chart-gluing.md). They can be chosen rotation equivariant on the compact orbit of this chart. On the overlap of a chart and a rotated chart they induce the actual unitary fiber transition. Consequently their use preserves the exact $H$-invariance of (5). Finite fast occupation makes the relevant fiber transitions smooth with bounded local derivatives.

For generic positions in (1), no nonidentity color permutation identifies the phase point with a differently rotated copy. The labeled-chart overlap calculation below therefore has a single connected stationary orbit $H$. In a physical realization with all Weyl copies written out, their identical numerator and normalization multiplicities cancel. At equal spacing this argument would miss an additional stationary component, which is why (4) excludes that case.

No energy filter or resonant endpoint dressing is being removed here. Formulae (3)–(4) concern the exactly embedded contact seed just specified. A filtered or dressed propagation theorem must retain its own preparation and errors after projection.

## Angular support

Because $f_h$ is exactly $H$-invariant, so is $P_\lambda f_h$. Hence the latter can be nonzero only if $V_\lambda$ contains an $H$-fixed vector. This is a statement about the full physical group action, including the fast and Cartan fibers; the special seed has already been made invariant under their combined action.

Use the consecutive restrictions

$$
\operatorname{Spin}(9)\supset\operatorname{Spin}(8)
\supset\operatorname{Spin}(7).
$$

The first interlacing rule is the one recorded in [the sector extension](sector-extension.md). An irreducible Spin(8) representation has a Spin(7)-fixed vector precisely when it is the degree-$k$ spherical harmonic representation of $S^7$, with highest weight $(k,0,0,0)$, $k\in\mathbb Z_{\ge0}$. Its invariant multiplicity is one. Substituting this weight into the first rule forces

$$
\lambda=(n,m,0,0),\qquad m\le k\le n.
$$

Thus

$$
\boxed{\dim V_\lambda^H=n-m+1}
\tag{6}
$$

for these integral weights and is zero for every other weight. This proves (3). Equivalently, the rotation-cyclic space generated by this seed is a quotient of the representation on ordered orthonormal two-frames.

For a general fixed-type shape state the multiplicity fiber is instead $\operatorname{Hom}_H(V_\lambda,\mathscr F_{\mathrm{fast}})$, as in [the fixed-type shape reduction](fixed-type-shape-crossing.md). Nontrivial stabilizer content in the fast/Cartan coefficient then permits higher rows. Equation (3) applies only to the selected invariant-coefficient seed.

## Coherent overlap

Let $\mathcal U_g$ be the physical rotation action. The scalar coherent-state overlap before the smooth fiber factor is

$$
\exp\left[-\frac{|x_*-gx_*|^2+|\xi_*-g\xi_*|^2}{4h}
+\frac{i}{2h}(\xi_*\cdot gx_*-x_*\cdot g\xi_*)\right].
\tag{7}
$$

The phase in (7) is identically zero, not just stationary at $H$. Indeed both cross terms contain $a\cdot b=0$. The real part is

$$
-\frac{R_0^2|e-ge|^2+K_0^2|u-gu|^2}{4h}.
\tag{8}
$$

It vanishes exactly on $H$. Away from any fixed neighborhood of $H$, Gaussian localization makes the overlap $O(h^\infty)$. Within an $O(\sqrt h)$ neighborhood, the midpoint fiber overlap tends uniformly on rescaled compact sets to one. This follows from unitarity, smoothness and $\mathcal U_hv_*=v_*$ for $h\in H$. Its absolute value is bounded; Gaussian domination therefore gives a relative $o(1)$ in the leading integral. The fixed spatial cutoff contributes only $O(h^\infty)$.

These observations justify using the scalar Gaussian (8) to compute the leading constant for the actual equivariantly embedded finite-band seed. No global choice of a constant oscillator frame is being assumed.

## Group integral

The quotient $G/H$, $G=\operatorname{Spin}(9)$, is the ordered orthonormal two-frame space. Its normalized measure is obtained by choosing $ge$ uniformly on $S^8$ and then $gu$ uniformly on the orthogonal $S^7$. Near the reference frame use one infinitesimal rotation $\alpha$ in the $(e,u)$ plane, seven rotations $\beta$ from $e$ into its orthogonal complement, and seven rotations $\gamma$ from $u$ into that complement. To quadratic order,

$$
R_0^2|e-ge|^2+K_0^2|u-gu|^2
=(R_0^2+K_0^2)\alpha^2+R_0^2|\beta|^2+K_0^2|\gamma|^2.
\tag{9}
$$

The quotient probability density at the reference point is

$$
\frac{d\alpha\,d^7\beta\,d^7\gamma}
{\operatorname{vol}(S^8)\operatorname{vol}(S^7)},
\qquad
\operatorname{vol}(S^8)=\frac{32\pi^4}{105},\quad
\operatorname{vol}(S^7)=\frac{\pi^4}{3}.
\tag{10}
$$

Gaussian integration therefore yields

$$
\begin{aligned}
\int_G\langle f_h,\mathcal U_gf_h\rangle\,dg
&=\frac{(4\pi h)^{15/2}}
{\operatorname{vol}(S^8)\operatorname{vol}(S^7)
R_0^7K_0^7\sqrt{R_0^2+K_0^2}}(1+o(1))\\
&=\frac{322560}{\sqrt\pi\,R_0^7K_0^7\sqrt{R_0^2+K_0^2}}
 h^{15/2}(1+o(1)).
\end{aligned}
\tag{11}
$$

For fixed $\lambda$, the central projection is

$$
P_\lambda=d_\lambda\int_G\overline{\chi_\lambda(g)}\mathcal U_g\,dg.
\tag{12}
$$

Disintegrate Haar measure over $G/H$. The overlap is exactly right-$H$ invariant because the seed is $H$-invariant. At the reference coset the averaged character is

$$
\int_H\overline{\chi_\lambda(h)}\,dh=\dim V_\lambda^H.
$$

It is smooth on a local quotient section. Combining (6), (11), and (12) proves (4). The leading coefficient is positive for every fixed allowed label, so no unproved nonvanishing of the full angular projection is required.

## Consequence

The explicit invariant-coefficient packet now has a nonzero full Spin(9) singlet projection with controlled normalization at generic regular collinearity. The stabilizer cancellation of its leading transverse double-pair coefficient remains an algebraic obstruction: full singlet projection factors through the stabilizer singlet projection, so it also kills any globally equivariant extension of that leading coefficient. This statement about the coefficient does not divide a propagation remainder by (11).

The old absolute $O(h^{9/10})$ error becomes unusable after normalization by $h^{15/4}$. A normalized projected evolution needs estimates adapted directly to the reduced radial/shape state. For labels with positive third row, the present seed vanishes exactly and must be replaced by one with the appropriate nontrivial stabilizer coefficient. Neither normalization control nor compact-group projection creates an eigenstate or supplies stationary mass coverage.

The later [angular crossing seed](angular-crossing-seed.md) replaces the trivial phase-point stabilizer coefficient by explicit nontrivial Spin(7) intertwiners. It obtains a normalized full $(6,6,6,0)$ multiplet from the old dark family, with the projection factor $d_\lambda/714$, and a protected double-short alternative. It also derives the required collinear harmonic orders and shows that the equal-spacing next canonical slope vanishes on the extremal dark coefficient. Thus the two-row restriction proved here belongs to this invariant seed, rather than to the complete physical band.
