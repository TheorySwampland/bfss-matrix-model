# Saturated root frame

## Result

The ordered root partition can use one collision factor and one saturated noncollision factor for each adjacent eigenvalue gap. A dyadic label for the size of an already large gap is unnecessary for the subsequent ordered-block estimates. The replacement retains the complete cover, the same gap lower bound, and the same polynomial square-summed derivative bound.

This change matters for propagation. On a canonical two-block product whose internal coordinates are small compared with its relative center, every gap factor is constant. The only surviving scalar partition is the axis partition, whose internal dependence starts quadratically. Projecting onto the actual product of the two zero states then makes the difference from a free scalar-frame connection decay at least as the inverse square of the center radius. The finite second and fourth ground moments suffice; no input coefficient moment and no rank-uniform ground-moment bound are assumed.

This note proves the scalar geometry statement on a fixed canonical product. It does not identify a general fast-extracted forest with that product, or remove every critical connection between different forest labels. The [actual dyadic obstruction](ground-row-geometry.md) concerns the previous partition and motivates this replacement. Written 2026-10-12, fifteenth batch; these are new derivations, without a separate independent review.

## Saturated spectral partition

Use the notation of [Ordered root partition](root-partition.md): initial rank $N$, physical radius $r$, axis weights $\omega_e$, and

$$
s=\frac{r}{16N^{3/2}},\qquad
g_j=\lambda_{j+1}(X_e)-\lambda_j(X_e),\quad 1\le j<N.
\tag{1}
$$

Choose a fixed smooth function $\vartheta:[0,\infty)\to[0,\pi/2]$ which is zero on $[0,1]$ and equal to $\pi/2$ on $[2,\infty)$. Put

$$
v_0(t)=\cos\vartheta(t),\qquad
v_1(t)=\sin\vartheta(t).
\tag{2}
$$

For $\sigma\in\{0,1\}^{N-1}$ define

$$
U_{e,\sigma}=\prod_{j=1}^{N-1}v_{\sigma_j}(g_j/s),
\qquad
a_{e,\sigma}=\omega_e U_{e,\sigma}.
\tag{3}
$$

As before, select the first gap with $\sigma_j=1$ as the binary boundary and merge the remaining intervals into its two sides. The all-collision pattern vanishes on the support of $\omega_e$: if all $g_j\le2s$, the interval variance bound gives $\|X_e\|\le r/16$, contrary to $\|X_e\|\ge r/4$. Thus the retained family is finite and satisfies

$$
\boxed{
\sum_{e,\sigma}a_{e,\sigma}^2=1,
\qquad g_{j(e,\sigma)}\ge s
\quad\text{on the support of each branch}.
}
\tag{4}
$$

The scalar tensor identity gives

$$
\sum_\sigma|\nabla U_{e,\sigma}|^2
=\sum_{j=1}^{N-1}
|\vartheta'(g_j/s)|^2|\nabla(g_j/s)|^2.
\tag{5}
$$

Every term on the right is supported in $s\le g_j\le2s$. Ordered gaps are $\sqrt2$-Lipschitz, and $|\nabla s|/s=1/r$. Consequently

$$
\boxed{
\sum_{e,\sigma}|\nabla a_{e,\sigma}|^2
\le\frac{CN^4}{r^2}.
}
\tag{6}
$$

Both factors in (3) are homogeneous of degree zero. Their weak radial derivative therefore vanishes. They are gauge invariant and locally Lipschitz on $r>0$. Internal eigenvalue collisions need not be resolved: the selected boundary has a positive gap, so its total spectral projector is smooth on the corresponding open ordered chart. Lipschitz scalar multipliers are sufficient for the charge product rule and form closure used here.

The pinching estimate $s^2|t|^2\le\delta_X^2$, affine block leaves, physical slice density, and ordered fast gap depend on the selected boundary and (4), not on a dyadic upper bound for that gap. The scalar source and capture estimates use (6), quadratic normalization, and the radial support. Replacing the earlier scalar partition by (3) therefore leaves those estimates unchanged, including their rank powers. The [common-frame construction](common-frame-connection.md), [ancestor-adapted operation](ancestor-adapted-frame.md), and [adaptive forest](adaptive-forest-frame.md) may all be formed with these new scalar factors. This is a new choice of those maps; it is not an assertion that the old dyadic connection has changed.

## Two-block plateau

Fix a canonical split $N=n+m$, with $n,m\ge1$. Use orthonormal relative-center coordinates $c\in\mathbb R^9$ and traceless child coordinates $x=(x^{(n)},x^{(m)})$. The block-diagonal matrices are

$$
b_i(c,x)=
\begin{pmatrix}
\sqrt{\frac{m}{nN}}c_iI_n+x_i^{(n)}&0\\
0&-\sqrt{\frac{n}{mN}}c_iI_m+x_i^{(m)}
\end{pmatrix}.
\tag{7}
$$

Write $\rho=|c|$, $u=|x|$, so $|b|^2=\rho^2+u^2$. The two scalar centers in axis $e$ differ by $\sqrt{N/(nm)}\,c_e$, whose coefficient is at least $2/\sqrt N$.

Choose, for definiteness,

$$
\eta_N=\frac1{1024N^{3/2}}.
\tag{8}
$$

On $u\le\eta_N\rho$, any axis with nonzero weight has $|c_e|\ge\rho/5$. The two child spectra in that axis are then ordered and disjoint. Every gap inside one child is at most $2u<s$, whereas their single cross gap is at least

$$
\frac{2\rho}{5\sqrt N}-2u>2s.
\tag{9}
$$

Thus precisely one pattern in (3) survives on that axis: all internal gap factors equal one in the collision branch, and the cross gap factor equals one in the noncollision branch. All derivatives of these gap factors vanish throughout this region. The nonzero scalar weight is exactly

$$
\omega_e(c,x)
=\frac{f\!\left(\sqrt{c_e^2+\|x_e\|^2}/\sqrt{\rho^2+u^2}\right)}
{\left[\sum_i f\!\left(\sqrt{c_i^2+\|x_i\|^2}/\sqrt{\rho^2+u^2}\right)^2\right]^{1/2}}.
\tag{10}
$$

Here $f$ is the fixed axis function from the original root partition. If $n\ne m$, the label of the cross boundary changes with the sign of $c_e$. This causes no singularity: the corresponding axis multiplier is identically zero near $c_e=0$ on the stated cone.

Let $a^\infty_\beta(c)$ be (3) evaluated at $x=0$, with this label convention; $\beta$ abbreviates $(e,\sigma)$. Then

$$
\sum_\beta(a^\infty_\beta)^2=1,
\qquad
\sum_\beta|\nabla_ca^\infty_\beta|^2\le C/\rho^2.
\tag{11}
$$

The same $f$ has a fixed positive normalization denominator in (10). Taylor's theorem in the squared internal variables, together with the vanishing of $f$ near a zero axis, gives the square-summed estimates

$$
\boxed{
\begin{aligned}
\sum_\beta|a_\beta(c,x)-a^\infty_\beta(c)|^2
&\le C\frac{u^4}{\rho^4},\\
\sum_\beta|\nabla_xa_\beta(c,x)|^2
&\le C\frac{u^2}{\rho^4},\\
\sum_\beta|\nabla_ca_\beta(c,x)-\nabla_ca^\infty_\beta(c)|^2
&\le C\frac{u^4}{\rho^6},
\qquad u\le\eta_N\rho.
\end{aligned}
}
\tag{12}
$$

Only the nine axis weights remain in this region, so no number of spectral patterns enters (12). Outside it, quadratic normalization gives a bound of four for the first sum; (6) and (11) give $C_N/\rho^2$ for either derivative sum. These global bounds are enough to control the complementary region using ground-state moments.

## Projection onto the actual child ground product

Let $\Omega=\Omega_n\widehat\otimes\Omega_m$ be the normalized physical zero product, taking the rank-one internal factor to be scalar. Its definite parity fixes the induced center charge convention. Put

$$
M_p=\int |x|^p\|\Omega(x)\|^2\,dx,
\qquad A_2=M_2^{1/2},\qquad A_4=M_4^{1/2}.
\tag{13}
$$

The accepted fixed-rank moments recorded in [Ground measure](ground-measure.md) imply $M_2,M_4<\infty$. No bound uniform in $n,m$ is used. If both ranks are one, these quantities are zero.

Split the integral at $u=\eta_N\rho$. Equations (12), the global derivative bound, and Chebyshev's inequality yield

$$
\boxed{
\begin{aligned}
\sum_\beta\|(a_\beta-a^\infty_\beta)\Omega\|^2
&\le C_N A_4^2\rho^{-4},\\
\int\sum_\beta|\nabla_xa_\beta|^2\|\Omega\|^2
&\le C_N A_2^2\rho^{-4},\\
\int\sum_\beta|\nabla_ca_\beta-\nabla_ca^\infty_\beta|^2\|\Omega\|^2
&\le C_N A_4^2\rho^{-6}.
\end{aligned}
}
\tag{14}
$$

For example, the far contribution to the second line is bounded by
$C_N\rho^{-2}\Pr\{u>\eta_N\rho\}\le C_NM_2\rho^{-4}$.
The first and third lines use $M_4$ in the same way. Thus these are operator-row bounds derived from a moment of the fixed ground product, not a moment of the arbitrary input coefficient.

Write $J$ for insertion of $\Omega$ into the internal factor, and $J_\oplus$ for its direct sum over scalar-frame labels. Define

$$
Vu=(a_\beta u)_\beta,
\qquad Iw=(a^\infty_\beta w)_\beta.
\tag{15}
$$

At each nonzero $c$, both $V$ and $I$ are isometries on their respective internal fibers. The first line of (14) bounds all of

$$
VJ-J_\oplus I,
\quad V^*J_\oplus-JI^*,
\quad J_\oplus^*V-IJ^*,
\tag{16}
$$

by $C_N A_4\rho^{-2}$. The row estimate follows from Cauchy--Schwarz in the frame label and the same summed column integral. In particular, leakage of arbitrary internally excited input into the ground rows of this scalar frame is $O(\rho^{-2})$.

## Charge and connection comparison

On the fixed canonical product let

$$
D_\alpha=D_{c,\alpha}+M_\alpha,
\qquad M_\alpha\Omega=0,
\qquad D_\alpha J=JD_{c,\alpha}.
\tag{17}
$$

The products are graded; the last equality includes the constant ground parity in the center Clifford convention. Define commutator columns

$$
L_\alpha=([D_\alpha,a_\beta])_\beta,
\qquad
l_\alpha=([D_{c,\alpha},a^\infty_\beta])_\beta,
\tag{18}
$$

and exact symmetric connections

$$
\mathcal C_\alpha=L_\alpha V^*+VL_\alpha^*,
\qquad
C^\infty_\alpha=l_\alpha I^*+Il_\alpha^*.
\tag{19}
$$

All entries are multiplication operators. Outside $\rho=0$, their bounds are $\|L_\alpha\|\le C_N/\rho$ and $\|l_\alpha\|\le C/\rho$. For real scalar multipliers each commutator entry is skew-adjoint. The CAR bound for a scalar charge symbol and (14) imply

$$
\left(\sum_\beta
\|[D_\alpha,a_\beta]J-J[D_{c,\alpha},a^\infty_\beta]\|_{\rm op}^2
\right)^{1/2}
\le C_N\left(A_2\rho^{-2}+A_4\rho^{-3}\right).
\tag{20}
$$

No derivative of $\Omega$ occurs: the internal potential commutes with the scalar partition, and the commutator differentiates only that partition. The internal part uses the second line of (14); the center part uses the third. The same bound controls the row formed from these entries, by Cauchy--Schwarz. It therefore applies to $L_\alpha^*J_\oplus-Jl_\alpha^*$ as well as $L_\alpha J-J_\oplus l_\alpha$.

Expand (19), inserting (16) and (20):

$$
\begin{aligned}
\mathcal C_\alpha J_\oplus-J_\oplus C^\infty_\alpha
={}&L_\alpha(V^*J_\oplus-JI^*)
+(L_\alpha J-J_\oplus l_\alpha)I^*\\
&+V(L_\alpha^*J_\oplus-Jl_\alpha^*)
+(VJ-J_\oplus I)l_\alpha^*.
\end{aligned}
\tag{21}
$$

Both connections are self-adjoint, so taking adjoints gives the corresponding ground-output row. Consequently

$$
\boxed{
\begin{aligned}
\|\mathcal C_\alpha J_\oplus-J_\oplus C^\infty_\alpha\|
&\le C_N(A_2\rho^{-2}+A_4\rho^{-3}),\\
\|J_\oplus^*\mathcal C_\alpha-C^\infty_\alpha J_\oplus^*\|
&\le C_N(A_2\rho^{-2}+A_4\rho^{-3}).
\end{aligned}
}
\tag{22}
$$

In particular, for an arbitrary coefficient vector $\eta$ supported in $\rho\ge R>0$,

$$
\boxed{
\|\rho^{3/2}(J_\oplus^*\mathcal C_\alpha
-C^\infty_\alpha J_\oplus^*)\eta\|
\le C_N(A_2R^{-1/2}+A_4R^{-3/2})\|\eta\|.
}
\tag{23}
$$

The critical part which survives is the exact free scalar-frame connection $C^\infty_\alpha$. Its off-ground remainder is a genuine weighted source without an excited-coefficient moment. This is the point at which saturation changes the conclusion from that of the dyadic example.

## Ground-row propagation in the revised product frame

For clarity, take a radial exterior cutoff and extend the scalar frames across a fixed center ball by adding a core index. This makes both connections bounded and defines self-adjoint corrected charges on the ordinary product or free domains. Their exterior expressions remain (18)--(19). Such an extension has no effect on the following finiteness assertion.

Suppose a canonical product-frame coefficient satisfies

$$
(\operatorname{diag}D_\alpha-\mathcal C_\alpha)\eta
=q\eta\Gamma_\alpha+e_\alpha,
\qquad q>0,
\qquad \rho^{3/2}e_\alpha\in L^2,
\tag{24}
$$

with the ordinary product charge domain. Assume also that

$$
z=(I-VV^*)\eta,
\qquad \rho^{1/2}z\in L^2.
\tag{25}
$$

For the actual scalar-frame range, $z=0$. Put $\eta_0=J_\oplus^*\eta$. Projection of (24) is legitimate on the actual domains: the canonical form controls the free-center derivative and $M_\alpha$, and $J^*M_\alpha=0$. Its exterior equation is

$$
(\operatorname{diag}D_{c,\alpha}-C^\infty_\alpha)\eta_0
=q\eta_0\Gamma_\alpha+J_\oplus^*e_\alpha
+(J_\oplus^*\mathcal C_\alpha-C^\infty_\alpha J_\oplus^*)\eta.
\tag{26}
$$

The last term has the required source weight by (23). A fixed smooth center cutoff adds only an annular source of finite weighted norm.

The free frame defect is also controlled. Since $\eta=V(V^*\eta)+z$, (16) yields

$$
\begin{aligned}
(I-II^*)\eta_0
={}&(I-II^*)(J_\oplus^*V-IJ^*)V^*\eta
+(I-II^*)J_\oplus^*z.
\end{aligned}
\tag{27}
$$

The first term has a first center moment by its $C_NA_4\rho^{-2}$ operator bound; the second has that moment by (25). The free exact-frame propagation theorem from [Frame propagation stability](frame-propagation-stability.md) now applies to (26). Equivalently, synthesize by $I^*$, apply the free Fourier division in nine dimensions, and reconstruct with the finite defect (27). This proves

$$
\boxed{
\rho^{1/2}J_\oplus^*\eta\in L^2.
}
\tag{28}
$$

There is no assumption on the first moment of the internally excited coefficient. Unlike an estimate through the gap $\varepsilon=q^2$ in [Recursive channel propagation](recursive-channel-propagation.md), the exterior remainder in (23) has no inverse power of $q$. Its constants instead contain the actual fixed-rank moments $M_2,M_4$. The free division constant is uniform for $q>0$. Neither formulation supplies a rank-uniform moment bound for the child zero states.

## Scope for the full forest

Equation (6) makes the new partition admissible for the previously proved physical extraction and adaptive recursion. Equations (14)--(28) concern its scalar frame pulled back to one fixed canonical two-child product, before comparing different fast-extracted output spaces. In that setting the reference connection is explicitly free and its remainder has the correct source weight.

For rank two both internal factors are rank one. Then $A_2=A_4=0$, and the block-diagonal scalar comparison is exact outside the center ball. Fast-fiber overlaps and the constant Weyl action still need their own comparison; they are not scalar partition estimates.

For a general final forest with several distinct center scales, not every adjacent gap need be on a plateau. A small center gap can remain in the transition interval $(s,2s)$ while a distant cluster supplies most of the parent radius. Projecting each terminal core to its ground state then does not force the gap's derivative to vanish. Moreover, the actual fast extraction changes the internal factors and coordinate charts. The theorem above does not convert every inherited forest connection into (19), and (28) is not asserted for the entire adaptive coefficient.

The local stopped-core row bound in [Ground-row geometry](ground-row-geometry.md) remains applicable to the saturated partition because it uses only transition support and the square-summed derivative budget. Together these results identify two genuine improvements and the remaining interface: local stop rows are weighted sources, and a separated two-core scalar connection is an exact free frame up to a weighted source; the coordinate and fast-line comparison across the full forest still requires proof. Neither fact supplies an exact positive atom or the uniform massive-window exclusion required by #70.

The subsequent [smooth spectral-cut frame](spectral-cut-frame.md) removes the scalar limitation for any fixed number of ground cores, including hierarchical or coincident centers: its first internal derivative vanishes at every block-scalar configuration, and its ground-row remainder is again of inverse-square order. The physical chart comparison is still separate. At rank two it is completed in [Rank-two channel propagation](forest-channel-propagation.md), proving a first moment for actual positive eigenstates.
