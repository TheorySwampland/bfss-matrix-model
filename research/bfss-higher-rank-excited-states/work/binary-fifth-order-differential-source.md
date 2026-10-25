# Binary fifth-order differential source

Date: 2026-10-25. Batch: 096. The [entry](../ENTRY.md) was read in full and the current batch-095 status inspected. This note inventories the physical differential, normal, Gauss and normalization sources relevant to a child-independent static neutral Clifford-degree-four coefficient at order $m^{-5}$. It does not repeat the separate [frozen-core contraction](binary-neutral-quartic-contraction.md).

The frozen core is not, by itself, a complete physical static coefficient. Ordinary derivatives of its static graph cannot add Clifford degree four at this order, but the common child-Yukawa force in a momentum graph requires a normalized calculation. Physical Gauss reduction also trades nonzero child-current terms into quartic neutral terms. Both distinctions matter before setting $B=0$.

## Direct source count

Use the matched true Kato-normal frame and positive graph normalization of [the completed child connection](binary-child-clifford-connection.md) and [static coefficient](binary-child-static-clifford.md). A positive massive inverse costs $m^{-1}$; no child inverse is taken. The relevant bare and graph sizes are

$$
\begin{array}{c|c|c}
\text{source or column}&\text{size}&\text{maximum neutral degree}\\ \hline
V_Y&m^{-1/2}&1\\
V_g&m^{-2}&2\\
\text{fast quartic, density, scalar normal terms}&m^{-2}&0\\
X_Y&m^{-3/2}&1\\
X_{2,\mathrm{core}}&m^{-3}&2\\
-i(\nabla I_q)\cdot p&m^{-1}p&0\\
X_p&m^{-2}p&0\\
\nabla X_Y\cdot p,\ H_{pg}&m^{-5/2}p&1.
\end{array}
\tag{1}
$$

Here $H_{pg}$ is the actual mixed metric with the off-block physical Gauss generator. Its factor two and the full spin action are those of the preceding connection calculation. The normal derivative in (1) includes $C_t$; replacing it by an affine ordinary derivative would not preserve the source count's coefficients.

Four Yukawa vertices, two gauge vertices, or the three mixed placements of two Yukawa vertices and one gauge vertex can have degree four at order five. They are exactly the frozen words already included in the connected source $Z=Q(G-W^2/2)P$ and the central term $PWGWP/4$ of [the frozen ledger](binary-fifth-order-neutral-quartic-ledger.md). No value of their contraction is inferred here.

A scalar fast quartic, density or scalar normal insertion between two Yukawa vertices has degree at most two. A scalar insertion paired with the gauge vertex also has degree at most two. The next $Y$-dependent inverse-orbit-metric coefficient multiplying the off-block Gauss square has size $m^{-5}$ after Gaussian compression but still contains only two neutral generators: each off-block gauge generator has one fast and one neutral factor. None of these terms is an additional direct quartic source.

Likewise $(\nabla X_Y)^*\nabla X_Y$ is $m^{-5}$ of degree at most two. Pairing $\nabla X_{2,\mathrm{core}}$ with $\nabla I_q$ is $m^{-5}$ of degree at most two. Their mixed fast parities cannot raise that degree. This excludes these ordinary Born–Huang terms from the requested quartic coefficient; it does not exclude the force-generated graph below.

## Common child-Yukawa force

Let $F_a=\partial_{B_a}V_{F,2}$, where $a$ is a combined child spatial/color index. These are Hermitian neutral bilinears. At $B=0$ put $d_a=m\partial_{B_a}I_0$ and retain the unit-mass fast inverse $R=Qh_0^{-1}Q$. Each $d_a$ has fast energy two. The momentum graph and its force correction are

$$
X_p=i m^{-2}\sum_a Rd_ap_a,
\qquad
[V_{F,2},X_p]_{p^0}=-m^{-2}\sum_aRd_aF_a,
\qquad
X_{\partial V_F}=m^{-3}\sum_aR^2d_aF_a.
\tag{2}
$$

Thus the force correction has neutral degree two and the same size as the second static graph. Its fast-energy square and its cross with that graph superficially have degree four at order $m^{-5}$. Dropping (2) merely because the undressed derivative column has neutral degree zero is incorrect.

The square of (2) cannot be retained in isolation. For a common linear potential $V(x)=xF$, the normalized symmetric inverse expansion contains nested commutators $\operatorname{ad}_V^j(p)$; the second nested commutator is zero when $F$ commutes with itself. For several actual neutral bilinears, $[V_{F,2},[V_{F,2},p_a]]$ involves $[F_b,F_a]$, whose Clifford degree is at most two. Therefore the apparent degree-four force-square contribution cancels with its normalized higher graph. This cancellation says nothing by itself about the mixed static-core/force or odd Yukawa/gauge-force routes.

## Calculable mixed normalization term

The mixed terms can be organized without a full fast Fock matrix. In the following formula all quantities denote their unit-mass leading coefficients. Write

$$
Y=WP,\qquad X_1=-Y/2,\qquad
X_{2,\mathrm{core}}=-RZ,
\qquad c_a=[m^{5/2}H_{pg,a}],
\tag{3}
$$

and let $u_a$ be the coefficient of $m^{-5/2}$ in $\partial_{B_a}X_Y$. It includes the common neutral insertion, not only the derivative of the fast vacuum. With $H'_a$ the actual derivative of the quadratic fast Hamiltonian and $W'_a$ the true-normal derivative of the Yukawa multiplier,

$$
u_a=\frac12RH'_aY-RW'_aP-RWd_a+\frac14[F_a,Y].
\tag{4}
$$

The odd momentum graph contains $iRu_a-iRWRd_a-Rc_a$. The second term is the first Yukawa correction to its positive-fast inverse and must be kept alongside the derivative and gauge terms.

Compare a pointwise static dressing followed by a normalized momentum graph with the single positive-Gram graph over the original quadratic column. To the relevant order their coefficient-unitary difference is the anti-Hermitian part of the static–momentum cross Gram. If $I_{\rm seq}=I_{\rm can}(1+K)$, it has

$$
K=i m^{-5}\sum_a\kappa_ap_a+\cdots,
\tag{5}
$$

where the Hermitian neutral-degree-two coefficient is the explicit contraction

$$
\begin{aligned}
\kappa_a={}&\operatorname{Herm}(Z^*R^2d_a)
+\frac18(Y^*u_a+u_a^*Y)\\
&-\frac18(Y^*WRd_a+d_a^*RWY)
+\frac i8(Y^*c_a-c_a^*Y).
\end{aligned}
\tag{6}
$$

Here $\operatorname{Herm}A=(A+A^*)/2$. The first term comes from $X_{2,\mathrm{core}}$ crossed with $X_p$; the remaining terms come from $X_1$ crossed with the complete odd momentum graph. This is why the even connected-source cross alone does not complete the differential ledger.

Since $H_{\rm can}=H_{\rm seq}-[H_2,K]+\cdots$, the constant top Clifford grade introduced by this fixed positive-normalization convention is

$$
\boxed{
\Delta K_{5,\mathrm{force}}^{(4)}
=m^{-5}\left[\frac12\sum_a\{\kappa_a,F_a\}\right]_{\mathrm{Cl}\,4}.
}
\tag{7}
$$

All neutral commutators with a bilinear lower the apparent fourth grade to degree two and are retained outside (7). Formula (7) is a specified normalization contribution; it must be combined with the chosen physical representative and the current terms below. It is not a reason to change frame silently.

For implementation, with $D_c=\operatorname{ad}(q_c)|_{\mathfrak f}$ and $B_b^{(c)}=\sum_a(JD_c)_{ab}A_a$, a transverse direction $a=(i,c)$ has

$$
W'_a=-\sum_bz_{ib}\chi^T(\Gamma_e\otimes B_b^{(c)})\eta,
\quad c_a=2i\sum_{b,d}(D_c)_{bd}z_{id}g_b,
\quad H'_a=\tfrac12\chi^T(\Gamma_i\otimes D_c)\chi.
\tag{8}
$$

In a longitudinal direction, $W'_a=c_a=0$ and

$$
H'_{ec}=\sum_{I\perp e}z_I^T(JD_c)z_I
+\tfrac12\chi^T(\Gamma_e\otimes D_c)\chi.
\tag{9}
$$

These are actual body-frame matrices in the preceding connection convention. The separate force-square basis and full contraction can use the existing small-excitation arrays; this note does not rerun the frozen-core calculation.

The separate [new exact contraction](binary-neutral-force-frame.py), with its [output](binary-neutral-force-frame.json), evaluates (6) as

$$
\boxed{\kappa_{ec}=\frac14F_{ec},\qquad
\kappa_{ic}=\frac5{16}F_{ic}\quad(i\perp e).}
\tag{9a}
$$

Thus (7) is $m^{-5}[\frac14\sum_cF_{ec}^2+\frac5{16}\sum_{i\perp e,c}F_{ic}^2]_{\mathrm{Cl}\,4}$ in this normalization comparison. In the longitudinal contraction the bosonic and fermionic pieces of $Y^*H'_{ec}Y$ cancel at Clifford degree two. Explicitly $H'_{\rm bos}=-2d_{ec}$ as a multiplier on the Gaussian, so $\operatorname{Herm}(Y^*H'_{\rm bos}Y)=+4F_{ec}$; the fermionic part is $-4F_{ec}$. Keeping that cancellation prevents an incorrect longitudinal coefficient. The new [Yukawa-square calculation](binary-neutral-yukawa-square.md) provides the invariant expansion of the two sums, with lower Clifford grades retained separately.

## Physical current term

There are two further physical routes which are not constant multipliers in unreduced child Cartesian coordinates. At order five the scalar $B^2p_B^2$ tensor can contain two child orbital currents. The neutral bilinear $Bp_B$ tensor can contain one such current. On physical columns the relation is $L^c+S_N^c=0$; it trades these terms into neutral quartic expressions while retaining their other momentum components and lower Clifford grades.

The [new actual child metric formula](binary-fifth-order-child-metric.md) locates the first route, including its true normal connection and massive return. It is nonzero: with only $B_e=h$ and $p_e=u$ present, its exact coefficient is

$$
-m^{-5}\left[\tfrac12|h\times u|^2+3(h\cdot u)^2\right].
\tag{10}
$$

The complete second child jet is given there by finite matrix functions. Its transverse current-square component is also present in the numerical invariant identification. The order-five first child jet of the neutral connection is a separate actual coefficient; its abstract allowed Gauss image is not its value. The [Gauss calculation](binary-neutral-quartic-gauss.md) retains that distinction.

## Completion boundary

In the single positive-Gram Cartesian child representative, the inventory completes the child-independent $B=p_B=p_C=0$ Weyl multiplier of Clifford degree four:

$$
\boxed{
[K_{5,\mathrm{Cartesian}}]_{B=p=0,\,\mathrm{Cl}\,4}
=[K_{5,\mathrm{frozen}}]_{\mathrm{Cl}\,4}
+\left[\frac14\sum_cF_{ec}^2
+\frac5{16}\sum_{i\perp e,c}F_{ic}^2\right]_{\mathrm{Cl}\,4}.
}
\tag{11}
$$

The common overall factor is $m^{-5}$. Pure scalar fast insertions and ordinary derivatives of the static dressing do not add a fourth grade at this order. The isolated force-square norm is canceled, while every even and odd mixed force route is retained in (6). Weyl ordering of a scalar $B^2p_B^2$ symbol creates only scalar lower terms; ordering a $Bp_B$ neutral bilinear creates at most degree two. Neither is an additional Cartesian constant fourth-grade source.

The physical Gauss/current representative is a different completion question. Its noninterchangeable pieces are (11), the scalar current-square tensor, and the current/neutral-bilinear tensor. Gauss trades can move terms among those pieces and must retain the accompanying differential operators. The actual scalar second child metric jet is located and partly evaluated exactly; the connection-current coefficient and the final physical combination remain separate. Thus (11) is a complete constant coefficient in the specified Cartesian representative, not a complete physical order-five normal form or permission to delete current terms.

This inventory retains complete child output and the full physical Gauss condition. It gives no positive-point-spectrum, long-time, or unrestricted momentum conclusion. The new source organization and normalization calculation await independent review.
