# Spectral evacuation and bounded mean-charge hierarchy

## Result

The actual potential-charge image of an interior mass packet leaves the original mass spectral window, even though its norm remains nonzero whenever the interior observation does. A bounded polar decomposition of the sixteen charge operators then places all sixteen images over one common vector. For the global Hamiltonian this gives a full normalized Clifford relation and a common spectral Gram matrix. For either realization the unresolved centered potential variance becomes the defect of an explicit contraction on that common vector.

These are forty-fourth-batch direct derivations, pending independent review. They use the completed [interior charge transport](core-centered-transport.md) and [mean-image theorem](core-centered-curvature.md); they do not differentiate a norm-small remainder or assume that a Dirichlet charge preserves its spectral range.

Use the established normalization

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\\
q_\alpha=h\partial_x-K_\alpha,\qquad
Q_\alpha=-iC_\alpha q_\alpha,\qquad
t_\alpha=iC_\alpha b_\alpha,\qquad t_\alpha^2=b_\alpha^2=2V,\\
\mathcal C=f+2x^3V,\qquad
\Pi_\lambda=\mathbf1_{[0,\lambda]}(L),\qquad
0\le\varepsilon\le C_0h^{5/3}.
\end{gathered}
\tag{1}
$$

Here $L$ is the actual global physical Hamiltonian or the true full Dirichlet Hamiltonian on the original domain. Fix a real smooth radial cutoff $\chi$ with compact support in a fixed annulus, strictly inside the domain in the Dirichlet case. All estimates are uniform for $u\in\operatorname{Ran}\Pi_\varepsilon$ with $\|u\|=1$. Define

$$
m=\chi h\partial_xu,\qquad
z_\alpha=x\chi t_\alpha u,\qquad
A(u)=\|x\chi\sqrt V u\|^2.
\tag{2}
$$

The first new spectral statement is

$$
\boxed{
\|\Pi_\lambda z_\alpha\|
\le C\sqrt{\lambda/h}+Ch^{1/3}
\qquad(\lambda\ge0).
}
\tag{3}
$$

In particular, for every fixed $B>0$,

$$
\boxed{
\|\Pi_{B\varepsilon}\,x\chi t_\alpha\Pi_\varepsilon\|
\le C_Bh^{1/3},\qquad
\|(1-\Pi_{B\varepsilon})z_\alpha\|^2
=2A(u)+O(h^{2/3}).
}
\tag{4}
$$

The projection in (3) and (4) belongs to the same actual realization as the input. Thus (4) is also a native Dirichlet statement, rather than a comparison to an auxiliary global operator.

Let $P_+=\mathbf1_{(0,\infty)}(L)$. The charge polar isometry and common vector are

$$
\mathsf S_\alpha=\overline{Q_\alpha L^{-1/2}}\,P_+,
\qquad
v=\frac1{3h}L^{1/2}m.
\tag{5}
$$

The notation in (5) means the bounded extension supplied by $Q_\alpha^*Q_\alpha=L$ as a form identity; it does not presume that a Dirichlet charge is self-adjoint. For both realizations,

$$
\boxed{
\mathsf S_\alpha^*\mathsf S_\alpha=P_+,
\qquad
\|z_\alpha+\mathsf S_\alpha v\|\le Ch^{1/3},
\qquad
\|v\|^2=2A(u)+O(h^{1/3}).
}
\tag{6}
$$

All assertions concern the complete angular image. No relative normalization by $\|m\|$ or $\|\chi u\|$ occurs.

## Spectral evacuation

The actual mean-image theorem gives

$$
\|m\|\le C\sqrt h,\qquad
Q_\alpha m=-3hz_\alpha+e_\alpha,\qquad
\|e_\alpha\|\le Ch^{4/3},\qquad
q_L[m]=18h^2A(u)+O(h^{7/3}).
\tag{7}
$$

For either realization, compact support of $m$ and the physical charge form identity imply

$$
\begin{aligned}
\|\Pi_\lambda Q_\alpha m\|
&=\sup_{\substack{w\in\operatorname{Ran}\Pi_\lambda\\\|w\|=1}}
|\langle w,Q_\alpha m\rangle|\\
&=\sup_{\substack{w\in\operatorname{Ran}\Pi_\lambda\\\|w\|=1}}
|\langle Q_\alpha w,m\rangle|
\le\sqrt\lambda\,\|m\|.
\end{aligned}
\tag{8}
$$

Only the charge form norm of $w$ is used in the last step. The middle integration by parts is valid for the Dirichlet realization because $m$ is compactly supported in its interior. Equation (8) therefore does not use the false assertion $[Q_\alpha,\Pi_\lambda^D]=0$.

Apply $\Pi_\lambda$ to (7) and divide by $3h$. This proves (3). Since $\varepsilon/h=O(h^{2/3})$, equation (4) follows from (3) and the exact multiplier identity

$$
\|z_\alpha\|^2=2A(u).
\tag{9}
$$

The established lower potential observation gives

$$
A(u)\ge c\|\chi u\|^2-Ce^{-c\sqrt{Nd}}.
\tag{10}
$$

Consequently a nonnegligible interior observation produces a nonnegligible actual potential-charge image, almost all of which lies outside every fixed enlargement of the original mass interval.

There is also an upper energy bound on this outgoing image. The exact same-charge potential identity, with the cutoff derivative retained, is

$$
Q_\alpha z_\alpha
=2\chi\mathcal C u-x\chi t_\alpha Q_\alpha u
+h(x\chi'-\chi)b_\alpha u.
\tag{11}
$$

The simultaneous [constraint-image improvement](core-constraint-image.md) and the established weighted physical charge estimate imply

$$
q_L[z_\alpha]^{1/2}\le Ch^{7/16}.
\tag{12}
$$

This uses the form identity for $z_\alpha$ and does not claim it remains in the mass packet. Combining (3) and (12), for $0<\sigma<1/6$ one obtains

$$
\boxed{
\left\|\mathbf1_{[0,h^{1+\sigma}]}(L)z_\alpha\right\|^2
+\left\|\mathbf1_{(h^{7/8-\sigma},\infty)}(L)z_\alpha\right\|^2
\le C\bigl(h^\sigma+h^{2/3}\bigr).
}
\tag{13}
$$

Thus the nonzero potential image occupies an intermediate energy range, separated from the original mass interval. The upper endpoint includes the new constraint bound (12), improving the preceding exponent $5/6$ to $7/8$. Equation (13) is an absolute norm statement and remains valid when the original observation is small.

## Common polar image

For every physical form vector $w$, $\|Q_\alpha w\|^2=q_L[w]$. The polar decomposition therefore defines the bounded operator in (5), with initial projection $P_+$ and

$$
Q_\alpha w=\mathsf S_\alpha L^{1/2}w.
\tag{14}
$$

Equation (14), applied to $m$, proves the approximation in (6), and the final identity in (7) proves its norm assertion. In particular $\|v\|\le C$ uniformly. This construction only applies a bounded operator to the remainder in (7); no derivative of $e_\alpha$ is taken.

The vector $v$ has an exact inverse-energy estimate,

$$
\boxed{
\|L^{-1/2}v\|^2
=\frac{\|P_+m\|^2}{9h^2}\le\frac C h.
}
\tag{15}
$$

Here the inverse is its spectral inverse on the positive space. Membership of $v$ in this domain follows directly from its definition. Formula (15) describes the scale behind the lower spectral bound; in the Dirichlet case the separate duality argument (8) is still needed to transfer that scale through $\mathsf S_\alpha$.

## Global normalized Clifford relation

In this section only, take $L$ to be the actual global Hamiltonian with its physical supersymmetry realization. Its self-adjoint charges commute strongly with $L$, and on $P_+\mathcal H$ their normalized bounded versions satisfy

$$
\mathsf S_\alpha^*=\mathsf S_\alpha,\qquad
[\mathsf S_\alpha,F(L)]=0,\qquad
\{\mathsf S_\alpha,\mathsf S_\beta\}
=2\delta_{\alpha\beta}P_+.
\tag{16}
$$

The identities follow by restricting the physical superalgebra to a bounded positive spectral interval and then taking strong limits. They are not asserted for the native Dirichlet polar operators.

Combining (6) and (16) gives the new bounded transport relations

$$
\boxed{
\begin{aligned}
\|\mathsf S_\alpha z_\alpha+v\|&\le Ch^{1/3},\\
\|\mathsf S_\alpha z_\beta+\mathsf S_\beta z_\alpha
+2\delta_{\alpha\beta}v\|&\le Ch^{1/3},\\
\|\mathbf1_{\{0\}}(L)z_\alpha\|&\le Ch^{1/3}.
\end{aligned}
}
\tag{17}
$$

For any real bounded Borel function $F$, the complete spectral Gram matrix satisfies

$$
\boxed{
\operatorname{Re}\langle z_\alpha,F(L)z_\beta\rangle
=\delta_{\alpha\beta}\langle v,F(L)v\rangle
+O(h^{1/3})\|F\|_\infty.
}
\tag{18}
$$

The constants are uniform over the whole input packet and over $F$. Indeed the error in replacing each $z_\alpha$ by $-\mathsf S_\alpha v$ is bounded by (6), while the real part of the resulting product is half its anticommutator in (16). In particular all sixteen potential images have the same spectral measure up to an error of total variation $O(h^{1/3})$, and their real cross spectral measures are $O(h^{1/3})$ for distinct labels. The imaginary antisymmetric spectral Gram entries are retained.

More explicitly, if $\mu_v(E)=\|\mathbf1_E(L)v\|^2$, then

$$
\sup_{\|F\|_\infty\le1}
\left|\int F\,d\mu_{z_\alpha}-\int F\,d\mu_v\right|
\le Ch^{1/3}.
\tag{19}
$$

Bounded products of the $\mathsf S_\alpha$ can be applied to (17) without additional regularity or any loss caused by differentiating its error. They generate the corresponding higher Clifford relations. This is a bounded hierarchy for the actual images; it does not claim that an unbounded iterated charge can be applied to the error in (7).

## Bounded reduction of centered potential variance

This section again applies to both actual realizations. Define sixteen isometries on the positive spectral space and their arithmetic average by

$$
\mathsf W_\alpha=iC_\alpha\mathsf S_\alpha,
\qquad
\overline{\mathsf W}=\frac1{16}\sum_\alpha\mathsf W_\alpha,
\qquad
\mathsf D=P_+-\overline{\mathsf W}^{\,*}\overline{\mathsf W}.
\tag{20}
$$

Since $C_\alpha$ is unitary and $\mathsf S_\alpha^*\mathsf S_\alpha=P_+$, one has

$$
0\le\mathsf D\le P_+.
\tag{21}
$$

The even potential images follow from (6), with their true Clifford coefficient retained:

$$
\boxed{
\|x\chi b_\alpha u-\mathsf W_\alpha v\|\le Ch^{1/3},\qquad
\|x\chi\delta b_\alpha u
-(\mathsf W_\alpha-\overline{\mathsf W})v\|
\le Ch^{1/3}.
}
\tag{22}
$$

Here $\delta b_\alpha=b_\alpha-\overline b$. Since $b_\alpha=-iC_\alpha t_\alpha$, the sign in (22) follows from $z_\alpha\simeq-\mathsf S_\alpha v$.

Let $S_b=16^{-1}\sum_\alpha(\delta b_\alpha)^2$. The elementary variance identity for the sixteen equal-norm vectors $\mathsf W_\alpha v$ now gives

$$
\boxed{
\langle x\chi u,S_bx\chi u\rangle
=\langle v,\mathsf Dv\rangle+O(h^{1/3}).
}
\tag{23}
$$

Thus local centered-potential smallness is equivalent to the actual common vector asymptotically saturating the norm of the contraction $\overline{\mathsf W}$:

$$
\frac1{16}\sum_\alpha\|x\chi\delta b_\alpha u\|^2=o(1)
\quad\Longleftrightarrow\quad
\|v\|^2-\|\overline{\mathsf W}v\|^2=o(1),
\tag{24}
$$

with the same equivalence uniformly on the packet. No division by the possibly small $\|v\|$ is required. The operators in (20) are bounded, but neither the normalized Clifford relation alone nor the common spectral measure forces the defect in (23) to vanish. The radial Clifford multipliers remain inside $\mathsf W_\alpha$ and need not commute with spectral projections.

## Actual second-charge source

There is also a direct unbounded second-charge identity whose error is controlled by the genuine global packet. This section applies only to that global packet. Introduce the physical dilation operator

$$
\mathcal A=h(x\partial_x+\tfrac12)
\tag{25}
$$

in radial half-density coordinates. It is $h(y\cdot\nabla_y+9d/2)$ before that unitary transformation. With $T_\alpha=x^2t_\alpha$, the respective homogeneities of the free and potential charge give the exact interior differential identities

$$
\boxed{
[Q_\alpha,\mathcal A]=hQ_\alpha-3hT_\alpha,
\qquad
[L,\mathcal A]=2hL-6hx\mathcal C.
}
\tag{26}
$$

The actual global charges preserve every bounded spectral range. For $w\in\operatorname{Ran}\Pi_\varepsilon$, the established local radial estimate and scalar moments therefore give

$$
\|\chi\mathcal A w\|\le C\sqrt h\|w\|,
\qquad
\|\chi T_\alpha w\|\le C\|w\|.
\tag{27}
$$

Move $\mathcal A$ through both charges before estimating:

$$
Q_\beta Q_\alpha\mathcal A u
=(\mathcal A+2h)Q_\beta Q_\alpha u
-3hT_\beta Q_\alpha u-3hQ_\beta T_\alpha u.
\tag{28}
$$

The first source on the right has compactly observed norm at most $C\sqrt h\,\varepsilon$, and the second has norm at most $Ch\sqrt\varepsilon$. Consequently

$$
\boxed{
\begin{aligned}
\|\chi Q_\beta Q_\alpha\mathcal A u
+3h\chi Q_\beta T_\alpha u\|&\le Ch^{11/6},\\
\|\chi L\mathcal A u+6h\chi x\mathcal C u\|
&\le Ch^{13/6}.
\end{aligned}
}
\tag{29}
$$

The second line follows directly from the Hamiltonian commutator in (26), so its spectral source is $(\mathcal A+2h)Lu$. In (29), $\chi$ observes the full differentiated expression; it is not inserted between charge factors. No boundary-domain or global integrability assertion for $\mathcal A u$ is required, since every displayed norm is on a fixed compact annulus and the identities are interior differential identities.

These estimates are derived from the actual spectral sources, not by differentiating $e_\alpha$ in (7). Taking $\alpha=\beta$ in (28) uses the exact identity $\{Q_\alpha,T_\alpha\}=2x\mathcal C$ and reproduces the second line of (29). Thus the diagonal second-charge relation is consistent with the previously identified constraint; it does not independently improve its norm. For unequal labels, (28) retains the full antisymmetric potential-charge image.

## Growing joint frame

The same spectral evacuation survives the much finer joint frame of the mean-image theorem. Let $G_j$ denote its complete joint Yukawa and scalar-potential frame, with the pair of frame indices condensed to $j$, and let

$$
K_*^2=K_f^2+K_V^2,\qquad
\rho_h^2=h^{2/3}+K_*^2h^{3/4}.
\tag{30}
$$

In particular $\rho_h\to0$ for $K_f,K_V=o(h^{-3/8})$. The accepted fine-frame charge transport is

$$
\sum_j\left\|
\frac1{3h}Q_\alpha G_jm+G_jz_\alpha
\right\|^2\le C\rho_h^2,
\qquad
\sum_j\|G_jm\|^2=\|m\|^2.
\tag{31}
$$

The frame has no additional spatial cutoff, so every $G_jm$ is still compactly supported in the same interior annulus. Apply (8) in each channel, then use the triangle inequality in the Hilbert direct sum. This proves, for either native realization,

$$
\boxed{
\sum_j\|\Pi_\lambda G_jz_\alpha\|^2
\le C\left(\lambda/h+\rho_h^2\right).
}
\tag{32}
$$

The exact frame identity also gives $\sum_j\|G_jz_\alpha\|^2=2A(u)$. Consequently the fine joint labels preserve the nonzero total outgoing potential norm while its entire summed mass-window component tends to zero. There is no multiplicative loss proportional to the number of channels.

The common-vector construction also applies in the Hilbert direct sum. Put

$$
v_j=\frac1{3h}L^{1/2}G_jm.
\tag{33}
$$

Then (31) says $\sum_j\|G_jz_\alpha+\mathsf S_\alpha v_j\|^2\le C\rho_h^2$. The fine-frame energy theorem gives

$$
\sum_j\|v_j\|^2=2A(u)+O\bigl(h^{1/3}+K_*^2h^{3/4}\bigr).
\tag{34}
$$

For the global realization, the normalized Clifford relation therefore yields the summed spectral Gram formula

$$
\boxed{
\operatorname{Re}\sum_j
\langle G_jz_\alpha,F(L)G_jz_\beta\rangle
=\delta_{\alpha\beta}\sum_j\langle v_j,F(L)v_j\rangle
+O(\rho_h)\|F\|_\infty.
}
\tag{35}
$$

This is an identity for actual channel images. It does not identify a joint label with an invariant Hamiltonian spectral subspace.

## Remaining requirement

The outgoing odd potential images have nonzero norm, leave the original mass interval, and admit a common polar description. In the global realization their normalized charge transforms satisfy an actual bounded Clifford hierarchy with a common spectral measure. The even centered potential problem is reduced to the positive contraction defect (23).

These conclusions do not imply spectral invariance of a multiplier image, relative capture of a tiny mean image, separate centered-potential smallness, a bound on the coupled angular dimension, or a positive point-spectrum conclusion. A new mechanism must control $\mathsf D$ on the specific vectors $v$ in (5), or turn the spectral transition in (4) into a global exclusion argument.

## Forty-fifth-batch continuation

The [strong polar-source continuation](core-polar-variance.md) proves a form bound for the mean-charge remainder, sharpens the mass-window components of the potential-charge and constraint images to $O(h^{1/2})$ and $O(h)$, and identifies the compressed mean potential as a negative radial kinetic form. The [configuration-frequency observation](core-configuration-frequency.md) gives relative order-$h$ output capture and a fixed gap from maximal variance under a nonvanishing observed norm. Neither result proves small centered variance.
