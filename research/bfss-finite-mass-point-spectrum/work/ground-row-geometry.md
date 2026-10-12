# Ground row of the retained connection

## Result

Two different parts of the actual adaptive frame have different ground-projection behavior.

* The newly stopped-core row of its local connection has a genuine extra decay factor. For an arbitrary coefficient input, projecting that row onto the accepted core ground state gives a three-halves weighted source. The proof uses the transition-shell support and the accepted fixed-rank ground moment, without any moment of the input.
* The existing dyadic root partition has an actual Coulomb-order ground-to-excited row. Already in the rank-three $2+1$ channel, two adjacent dyadic labels for the same chart give $\|P_0K_{jk}(1-P_0)\|\ge c/|c|$ on a cone at large center separation. This remains true after the rank-two child is adaptively stopped. Consequently, ground-state moment bounds do not turn the complete existing connection into an unweighted-input, three-halves weighted row.

The second statement concerns the specific partition in [Ordered root partition](root-partition.md), with the dyadic factors from [Spectral tree localization](tree-localization.md#scalar-spectral-partition). It does not rule out a different partition or an exact cancellation on the compatible physical coefficient range. The new obstruction is an explicit block of the actual compressed connection, rather than an arbitrary Coulomb potential. Written 2026-10-12, fifteenth batch; the derivation has not received a separate independent review.

## Local stopping row

Use the notation of [Ancestor-adapted child frame](ancestor-adapted-frame.md). The chosen rank-$n$ child has coordinate $x$, radius $r=|x|$, and spectators $z$. Set

$$
R(z)=\sqrt{R_0^2+\delta^2|z|^2},\qquad
s(z)=\sqrt{R_0^2+|z|^2},\qquad 0<\delta\le1.
\tag{1}
$$

The scalar frame is $a_0=\rho_0(r/R(z))$, $a_j=\rho_1(r/R(z))\chi_j(x)$, and its connection is

$$
\mathcal C_\alpha=L_\alpha V^*+VL_\alpha^*,\qquad
K^{\rm loc}_\alpha=\mathcal A\mathcal C_\alpha\mathcal A^*.
\tag{2}
$$

Here $\mathcal A$ is the identity on the stopped-core component. Let $\Omega_n$ be the normalized accepted child zero mode, and let $E_n$ insert $\Omega_n\otimes v(z)$ into that component. Thus $P_n=E_nE_n^*$ is the ground projection in that core row and zero on the exterior rows. The [accepted ground-moment consequence](ground-measure.md) gives

$$
M_{n,p}:=\int r^p|\Omega_n(x)|^2\,dx<\infty,
\qquad 0<p<5.
\tag{3}
$$

Every constant below involving $M_{n,p}$ is at fixed rank. No uniform rank estimate for these moments is assumed.

Write $\ell_j=[Q_{{\rm prod},\alpha},a_j]$. Since the scalar multipliers are real,

$$
(\mathcal C_\alpha)_{j0}=a_0\ell_j-a_j\ell_0,
\qquad (\mathcal C_\alpha)_{00}=0.
\tag{4}
$$

All entries in (4) vanish outside

$$
R(z)\le r\le2R(z).
\tag{5}
$$

For $r<R(z)$, all exterior factors and their derivatives vanish; for $r>2R(z)$, $a_0$ and its derivative vanish. This support statement includes the spectator derivative of the moving cutoff.

The canonical charge symbol obeys $\sigma_\alpha(\xi)^2=|\xi|^2I/2$. Using $\sum_ja_j^2=1$ and $\sum_ja_j\nabla a_j=0$ gives the exact column identity

$$
\sum_j(\mathcal C_\alpha)_{j0}^*(\mathcal C_\alpha)_{j0}
=\frac12\left(a_0^2\sum_j|\nabla a_j|^2+|\nabla a_0|^2\right)I.
\tag{6}
$$

The complete derivative budget in the ancestor theorem and contraction of $\mathcal A$ therefore prove, fiberwise in $z$,

$$
\boxed{
\|E_n^*K^{\rm loc}_\alpha(z)\|
\le C(n^2+\delta)R(z)^{-1}
\|\mathbf1_{\{R(z)\le r\le2R(z)\}}\Omega_n\|
\le C(n^2+\delta)M_{n,p}^{1/2}R(z)^{-1-p/2}.
}
\tag{7}
$$

The adjoint column is used to estimate the row: $K^{\rm loc}_\alpha E_n=\mathcal A\mathcal C_\alpha E_n$. There is no chart-count factor. In particular, $p=4$ gives an actual $R(z)^{-3}$ operator row, stronger than the $R(z)^{-3/2}$ needed to produce a weighted source.

Since $R(z)\ge\delta s(z)$, for $1\le p<5$ equation (7) gives

$$
\boxed{
\|s^{3/2}E_n^*K^{\rm loc}_\alpha\|
\le C(n^2+\delta)\delta^{-3/2}
M_{n,p}^{1/2}R_0^{(1-p)/2}.
}
\tag{8}
$$

This is an operator bound on the entire coefficient Hilbert space. Its input needs neither a charge-form norm nor a spatial moment.

For the total output weight $W(x,z)=\sqrt{s(z)^2+r^2}$, ground projection removes the support property (5). Its replacement is the actual third ground moment. Indeed,

$$
\begin{aligned}
\|W^{3/2}E_nv\|^2
&=\int h(z)^2|v(z)|^2\,dz,\\
h(z)^2
&=\int(s(z)^2+r^2)^{3/2}|\Omega_n(x)|^2\,dx\\
&\le\sqrt2\,s(z)^3\left(1+M_{n,3}/R_0^3\right).
\end{aligned}
\tag{9}
$$

Consequently,

$$
\boxed{
\|W^{3/2}P_nK^{\rm loc}_\alpha\|
\le C(n^2+\delta)\delta^{-3/2}
M_{n,p}^{1/2}R_0^{(1-p)/2}
\left(1+M_{n,3}/R_0^3\right)^{1/2}.
}
\tag{10}
$$

At $p=4$ this decays as $R_0^{-3/2}$ for fixed rank. Taking $p=5-\epsilon$ gives $R_0^{-2+\epsilon/2}$; the endpoint $p=5$ is not available. Equations (7)--(10) concern the new local stopping row. An older connection compressed through this stopping map is a different term in the forest recurrence and has no transition-shell support of the form (5).

## Actual dyadic root block

Consider rank $N=3$ and the binary split $2+1$. In the ordered chart for axis $e$, write its block-diagonal slow coordinate as

$$
b_i=\begin{pmatrix}
x_i-c_iI_2/\sqrt6&0\\
0&2c_i/\sqrt6
\end{pmatrix},
\qquad x_i\in\mathfrak{su}(2),\qquad
B^2=|x|^2+|c|^2.
\tag{11}
$$

The relative center $c\in\mathbb R^9$ is canonically normalized. Put

$$
\lambda(x_e)=\lambda_{\max}(x_e)=\|x_e\|_{\rm HS}/\sqrt2,
\qquad \kappa=\sqrt{3/2}.
\tag{12}
$$

When $c_e>0$ is large and $x$ is fixed, the adjacent eigenvalue gaps of $b_e$ are

$$
g_1=2\lambda(x_e),\qquad
g_2=\kappa c_e-\lambda(x_e).
\tag{13}
$$

The actual root scale is $s_{\rm rt}=r/(16\,3^{3/2})$, with $r^2=B^2+|t|^2$ before fast extraction. The first gap is in its collision plateau for large $|c|$ on every bounded set of $x,t$.

Choose two adjacent noncollision dyadic bins $m,m+1$ on the second gap, and call the corresponding chart labels $j,k$. They have the same axis, selected boundary, ordered binary chart, slice map, and common fast section. Their exterior multipliers, on the first-gap plateau and the radial exterior plateau, are

$$
a_j=\omega_e\cos a(v),\qquad
a_k=\omega_e\sin a(v),\qquad
v=\log_2(g_2/s_{\rm rt})-m.
\tag{14}
$$

The interpolation function $a$ is exactly the one in the scalar spectral partition, with $a(0)=0$ and $a(1)=\pi/2$.

All derivatives of the common prefactor cancel from their connection entry. Equation (12) of [Common frame connection](common-frame-connection.md) gives the exact local identity

$$
(\mathcal C_\alpha)_{jk}
=-\frac{\omega_e^2a'(v)}{\ln2}
[Q_{3,\alpha},\log(g_2/s_{\rm rt})].
\tag{15}
$$

This identity exhibits why the dyadic choice matters. Its noncollision factors continue to change with the gap even far above the collision scale.

Choose a unit vector $u\in\mathbb R^9$ with $u_e>1/3$ and set $c=Lu$. As $L\to\infty$ with $x,t$ bounded,

$$
\frac{g_2}{s_{\rm rt}}\longrightarrow
t_0=72\sqrt2\,u_e,
\qquad
\omega_e\longrightarrow\omega_e^\infty(u)>0.
\tag{16}
$$

One can choose $u$ and the dyadic interval so that

$$
v_0=\log_2t_0-m\in(0,1),\qquad a'(v_0)>0.
\tag{17}
$$

Indeed, $u_e\in(1/3,1)$ allows an interval of $t_0$ with multiplicative width three, which represents every dyadic phase, while $a'$ is positive somewhere in $(0,1)$. Such a choice can be made away from every endpoint and then varied in an open angular neighborhood.

The internal differential of the logarithm in (15) satisfies

$$
L\,d_x\log(g_2/s_{\rm rt})
\longrightarrow-\frac{d\lambda}{\kappa u_e}.
\tag{18}
$$

The internal derivative of $\log r$ is $O(|x|/L^2)$, whereas the derivative of the spectral edge in $g_2$ is of order $L^{-1}$. Thus the scalar partition is not quadratically flat in the internal coordinates at the collapsed rank-two block.

## Survival of fast extraction

Identify the two identical ordered chart copies by their canonical $2+1$ product coordinates. Their compressed entry is

$$
(K_{\alpha})_{jk}
=\vartheta^2\sigma^2J^*U\zeta
(\mathcal C_\alpha)_{jk}
\zeta U^*J.
\tag{19}
$$

It is a multiplication operator in the slow coordinates $(x,c)$. Formula (19) has no change of slow chart between its two ends.

For fixed bounded $x$ and $c=Lu$ as above, the slow collar and common-band cutoff are both one for sufficiently large $L$. For the band cutoff this follows from $\delta_b=O_x(1)$ and the actual estimate $e_0\le C\delta_b^2/B^3$, while the gap scale $\delta_0$ is of order $B$. The [common fast Gaussian moment](common-fast-band.md#parameter-estimate) gives

$$
\langle\chi,\zeta^2\chi\rangle\longrightarrow1,
\qquad \langle\chi,|t|^2\chi\rangle=O_x(L^{-1}).
\tag{20}
$$

The common section has even fast parity. In the commutator of a scalar function of $g_2,r$, the block-diagonal Clifford symbol acts on the slow fermions, while the off-block Clifford symbol is odd in fast parity. The latter has zero expectation in (19). The slow symbol is the canonical block-diagonal one: $g_2$ has only a block-diagonal gradient at $X_e=b_e$, and $\nabla r=(b+t)/r$ splits into its block-diagonal and off-block parts. Thus the internal term in (18) passes through the normalized common fast line; it is not removed by fast compression.

It follows that on the canonical internal Hilbert space and its center-fermion factor,

$$
L(K_\alpha)_{jk}(x,Lu)
\longrightarrow
\beta(u)[Q_{2,\alpha},\lambda](x)+T_\alpha(u),
\qquad
\beta(u)=\frac{(\omega_e^\infty(u))^2a'(v_0)}{\ln2\,\kappa u_e}>0.
\tag{21}
$$

Here $T_\alpha(u)$ is the limiting center Clifford symbol. It preserves every internal ground/excited spectral subspace; its possible internal parity factor has the same property. The convergence is pointwise almost everywhere in $x$, and strong on the internal Hilbert space. To justify the latter, the actual root bound and $B\ge|c|=L$ give the uniform domination

$$
\|L(K_\alpha)_{jk}(x,Lu)\|\le C
\tag{22}
$$

at fixed rank, including all collars and zero extensions. Pointwise convergence on bounded internal sets, followed by this bound, proves strong convergence on arbitrary internal $L^2$ vectors. It requires no decay rate of the ground state.

## Nonzero ground-to-excited row

Let $P_0=|\Omega_2\rangle\langle\Omega_2|\otimes I$ on the $2+1$ product space. Uniqueness of the zero mode implies that $\Omega_2$ has definite internal fermion parity. Define the bounded gauge-invariant internal multiplier

$$
A_\alpha=[Q_{2,\alpha},\lambda].
\tag{23}
$$

It is odd in internal parity. Since $|d\lambda|^2=1/2$ almost everywhere, the accepted symbol identity gives

$$
A_\alpha^*=-A_\alpha,\qquad
A_\alpha^*A_\alpha=\frac14I,\qquad
P_0A_\alpha P_0=0.
\tag{24}
$$

In particular, $w_\alpha=2A_\alpha\Omega_2$ is a normalized, physical, ground-orthogonal internal vector, and

$$
P_0A_\alpha w_\alpha=-\frac12\Omega_2.
\tag{25}
$$

Apply (21) to $w_\alpha$ tensored with any normalized center-fermion vector. The $T_\alpha$ term has zero ground projection, so

$$
\boxed{
\liminf_{L\to\infty}
L\,\|P_0(K_\alpha)_{jk}(Lu)(1-P_0)\|
\ge\frac{\beta(u)}2>0.
}
\tag{26}
$$

This lower bound is local in an open center cone, rather than only at a single measure-zero ray. The convergence and positive coefficient are uniform after restricting $u$ to a sufficiently small compact angular neighborhood; bounded internal truncation followed by (22) gives the corresponding uniform projected-vector statement.

Now perform the actual adaptive stopping operation on the rank-two child. On its stopped branch the map is multiplication by

$$
b_0(x,c)=\rho_0\!\left(
\frac{|x|}{\sqrt{R_0^2+\delta^2|c|^2}}
\right).
\tag{27}
$$

In the forest recurrence, the inherited connection block between the two stopped copies is exactly $b_0(K_\alpha)_{jk}b_0$. The new local child connection has no entry between these distinct parent chart labels. For bounded $x$ and $c=Lu$, $b_0\to1$. Domination (22) therefore shows that the limit (21), and hence the lower bound (26), remain valid for the final stopped-forest block.

Consequently, no bound of the form

$$
\big\||c|^{3/2}P_0\mathfrak K_\alpha(1-P_0)\big\|<\infty
\tag{28}
$$

holds on the arbitrary coefficient Hilbert space for this existing frame, even at fixed rank three. A normalized center packet supported in $L<|c|<2L$ in the above cone, with internal vector $w_\alpha$ and only the input label $k$ occupied, has projected weighted output at least $cL^{1/2}$. The same argument rules out an operator-row bound $O(|c|^{-3/2})$ or $O(|c|^{-2})$ for that block.

## Scope of the obstruction

The packet used in (28) is an arbitrary ambient coefficient, not an asserted analyzed physical eigenvector. Compatibility among duplicate chart labels can still cancel the leading row on an appropriate synthesized or adapted frame. Equation (28) therefore does not prove a failure of first-moment propagation for actual BFSS eigenvectors. It disproves the proposed shortcut of treating every projected retained row as a short-range source using ground moments alone.

The local stopping estimate (10) and the inherited-row obstruction (26) are consistent. The former forces the ground-state coordinate into $|x|\gtrsim\delta|c|$, where its known tail pays the weight. The latter is already nonzero at bounded $x$ and arbitrarily large $|c|$, where that tail mechanism has no effect.

A saturated noncollision factor, constant once $g/s\ge2$, removes the specific dyadic derivative in (15) on a pure, well-separated two-cluster tube. The stopping estimate (10) continues to hold for any replacement satisfying the same quadratic partition and derivative budget. A complete replacement still needs to account for every active interface: with three or more centers, an adjacent center gap may stay in the transition $s<g<2s$ while another center supplies most of the total radius. At such an interface the spectral-edge term in (18) remains unless another construction or exact cancellation removes it. No claim about the success or failure of that replacement is made here.

The later [saturated root construction](saturated-root-frame.md) proves the stated two-core repair. The [smooth spectral-cut construction](spectral-cut-frame.md) then avoids individual spectral-edge derivatives and proves the ground-row scalar comparison for arbitrary fixed ground-core partitions, including hierarchical centers. These replacements leave (26) valid for the original dyadic frame. They do not by themselves identify the fast-extracted cross-tree kernels with a free scalar frame.
