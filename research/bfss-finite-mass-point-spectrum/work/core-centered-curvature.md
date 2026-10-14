# Mean-image curvature and fine potential transport

## Result

The main radial mean image of the actual mass packet has form energy of order $h^2$, and its physical charge descendants are the actual potential-charge images to an error $o(h)$. The mean image admits a substantially finer joint potential–Yukawa frame than the original mass packet. The charge commutator with that whole frame is also $o(h)$ in summed norm, so the fine channels transport the actual potential images, including their centered components.

The result applies locally to the actual global packet, including its continuous spectral part, and to the full Dirichlet packet on a fixed annulus. It retains every outgoing angular image. It does not prove that the centered potential norm vanishes or that the surviving angular space has bounded dimension.

Use the [interior mixed-charge convention](core-centered-transport.md):

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\delta=(Nd)^{-1/2}=hs,\\
K_\alpha=x^{-1}a_\alpha+x^2b_\alpha,\qquad
q_\alpha=h\partial_x-K_\alpha,\qquad
Q_\alpha=-iC_\alpha q_\alpha,\\
t_\alpha=iC_\alpha b_\alpha,\qquad t_\alpha^2=b_\alpha^2=2V,\qquad
\Phi=xf,\qquad \mathcal C=f+2x^3V,\\
\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L),\qquad
\varepsilon\le C_0h^{5/3}.
\end{gathered}
\tag{1}
$$

Fix a real smooth radial cutoff $\chi$ supported in an annulus bounded away from zero. In the Dirichlet case its support lies strictly inside the original annulus. All operator bounds below are uniform over unit $u\in\operatorname{Ran}\Pi_\varepsilon$. Work in radial half-density coordinates, and define the actual compact mean image

$$
m(u)=\chi h\partial_xu.
\tag{2}
$$

The first new identities are

$$
\boxed{
\begin{aligned}
\|m(u)\|&\le C\sqrt h,\\
\|Q_\alpha m(u)+3hx\chi t_\alpha u\|&\le Ch^{4/3},\\
q_L[m(u)]
&=18h^2\|x\sqrt V\chi u\|^2+O(h^{7/3}).
\end{aligned}
}
\tag{3}
$$

The same statements hold for $m(u)=\chi\overline K u$, with the same leading descendant and energy. Neither definition divides by the observed norm, which may be small.

For odd integers $K_f,K_V$, let $F_j^K$ be the real trigonometric frame from the [joint mass-resolution theorem](core-mass-scale-resolution.md#exact-finite-frame):

$$
\begin{gathered}
F_j^K(z)=\frac1K\sum_{\ell=-(K-1)/2}^{(K-1)/2}
e^{i\ell(z-2\pi j/K)},\\
Z=z_0+\theta f,\qquad W=w_0+\kappa V,\qquad
G_{jk}=F_j^{K_f}(Z)F_k^{K_V}(W).
\end{gathered}
\tag{4}
$$

The fixed phases and scales are real. Bounds are uniform when $|\theta|,|\kappa|$ lie in fixed bounded sets. There is no additional spatial cutoff in $G_{jk}$: the input $m(u)$ already has compact support. Write $K_*^2=K_f^2+K_V^2$. Then

$$
\boxed{
\begin{aligned}
\sum_{j,k}\|G_{jk}m(u)\|^2&=\|m(u)\|^2,\\
\left|\sum_{j,k}q_L[G_{jk}m(u)]-q_L[m(u)]\right|
&\le C K_*^2h^{11/4},\\
\sum_{j,k}\|[Q_\alpha,G_{jk}]m(u)\|^2
&\le C K_*^2h^{11/4}\qquad(K_f\le h^{-1}).
\end{aligned}
}
\tag{5}
$$

Consequently, if

$$
K_f,K_V=o(h^{-3/8})=o(N^{3/4}),
\tag{6}
$$

then the aggregate energy error is $o(h^2)$ and the summed charge-commutator norm is $o(h)$. The actual potential transport is

$$
\boxed{
\begin{aligned}
\sum_{j,k}\left\|
h^{-1}Q_\alpha G_{jk}m(u)+3x\chi G_{jk}t_\alpha u
\right\|^2
&\le C\bigl(h^{2/3}+K_*^2h^{3/4}\bigr),\\
\sum_{j,k}\left\|
h^{-1}q_\alpha G_{jk}m(u)-3x\chi G_{jk}b_\alpha u
\right\|^2
&\le C\bigl(h^{2/3}+K_*^2h^{3/4}\bigr).
\end{aligned}
}
\tag{7}
$$

In particular, with $\delta K_\alpha=K_\alpha-\overline K$ and $\delta b_\alpha=b_\alpha-\overline b$,

$$
\boxed{
\sum_{j,k}\left\|
h^{-1}\delta K_\alpha G_{jk}m(u)
+3x\chi G_{jk}\delta b_\alpha u
\right\|^2
\le C\bigl(h^{2/3}+K_*^2h^{3/4}\bigr).
}
\tag{8}
$$

This is a transport theorem on a growing family of actual full images. It does not identify the channels with invariant spectral subspaces. These are forty-third-batch direct derivations, pending independent review.

## Actual mean descendant

The accepted mixed-charge theorem gives, on every fixed interior annulus,

$$
\|h\partial_x(q_\alpha u)\|+\|K_\beta q_\alpha u\|
+\|q_\beta q_\alpha u\|\le Ch^{4/3},
\qquad
\|h u'\|+\|K_\alpha u\|\le C\sqrt h.
\tag{9}
$$

The norms in (9) may be localized by any fixed cutoff with slightly larger support. Its fixed-potential-weight version for the first radial derivative follows directly from the mass-order form bound for $\zeta V^a u$: since $V$ is independent of $x$, the form drift inequality controls $hV^au'$ after subtracting the radial cutoff derivative. Thus

$$
\|V^a m(u)\|\le C_a\sqrt h,
\qquad a\ge0\text{ fixed}.
\tag{10}
$$

For noninteger $a$, it is enough to use a larger integer moment. The compact global polynomial-image theorem supplies exactly the same argument for the genuine global packet.

The radial commutator and the full coefficient derivative give

$$
\begin{aligned}
q_\alpha(hu')&=h\partial_x(q_\alpha u)+hK_\alpha'u,\\
K_\alpha'&=-x^{-1}K_\alpha+3xb_\alpha,\\
q_\alpha m(u)
&=3hx\chi b_\alpha u+
\chi h\partial_x(q_\alpha u)
-hx^{-1}\chi K_\alpha u+h^2\chi'u'.
\end{aligned}
\tag{11}
$$

The last three terms are $O(h^{4/3})$, $O(h^{3/2})$, and $O(h^{3/2})$. Multiplication by $-iC_\alpha$ proves the middle line of (3), because $-iC_\alpha b_\alpha=-t_\alpha$. Squaring that identity and using $t_\alpha^2=2V$ and (10) for the original packet proves the energy formula in (3). The cross error is $O(h\cdot h^{4/3})$ and the squared error is smaller.

For the alternate mean $m_0=\chi\overline K u$, one has $m-m_0=\chi\overline q u$. Equation (9) and the scalar cutoff rule imply

$$
\|m-m_0\|\le Ch^{5/6},\qquad
q_L[m-m_0]^{1/2}\le Ch^{4/3}.
\tag{12}
$$

Thus (3) follows for $m_0$ as well. Its fixed $V$ moments follow from the weighted charge-image bound and (10).

## Constraint on the actual mean image

Write $n=\|m\|$ and $e=q_L[m]$. Equations (3) and (10) give

$$
n\le C\sqrt h,\qquad \sqrt e\le Ch,\qquad
\|h\nabla_y m\|\le C\sqrt h.
\tag{13}
$$

The last bound follows from physical positivity of the scalar potential and boundedness of $xf$ on the compact support. Here and below Cartesian derivatives mean derivatives after undoing the radial half-density unitary.

Insert these absolute bounds in the unnormalized [potential-frame inequality](core-potential-frame-frequency.md#result) and [scalar active-derivative inequality](core-curl-coercivity.md#physical-localization-of-the-curvature). With $X_{a,ki}=[y_k,\partial_i]_{\mathfrak g}^a$, they give

$$
\boxed{
\|\mathscr P_{A,\alpha}m\|^2
+h^2\sum_{a,k,i}\|X_{a,ki}m\|^2
\le C h s^{-1}=O(h^{5/4}).
}
\tag{14}
$$

For the potential-frame term, use the unnormalized commutator estimate followed by its explicit cubic and force remainders, whose squared norms add at most $C(s^{-2}n^2+e+s^{-1}n^2)$. These also fit the right side of (14). The use of the unnormalized inequalities matters: (13) is not an assertion that $e/n^2\le Ch$ when $n$ is anomalously small.

There is also an $o(h)$ Yukawa commutator on this image. Let $R_\alpha=[Q_\alpha,\Phi]$. The same unnormalized theorem yields

$$
\|R_\alpha m\|\le C\delta\sqrt{h/s}=O(h^{11/8}).
\tag{15}
$$

The actual coefficient identity $AE=-2b$ fixes the Clifford commutator and the polar conversion:

$$
[f,C_\alpha]=2ih t_\alpha,\qquad
[K_\alpha,\Phi]
=hf-\frac{2h}{x}T_\alpha Q_\alpha-iC_\alpha R_\alpha,
\qquad T_\alpha=x^2t_\alpha.
\tag{16}
$$

On the compact annulus $\|T_\alpha\|\le Cs$, so (13), (15), and (16) imply

$$
\boxed{
\|[K_\alpha,\Phi]m\|
+\|[\delta K_\alpha,\Phi]m\|
\le Ch^{11/8}=o(h).
}
\tag{17}
$$

The terms other than $R_\alpha m$ are $O(h^{3/2})$ and $O(h^2s)$. The fine-frame argument below needs a second commutator as well; (17) alone would not justify a growing number of channels.

## Fine frame energy

The exact identity $\sum_{j,k}G_{jk}^2=I$ gives the first line of (5). The same Hermitian multiplier identity and Fourier cancellations as in the mass-resolution theorem apply to the compact form vector $m$, without a spectral premise. The sum of the Hamiltonian pairings is now exactly $q_L[m]$.

The universal force estimate on a fixed annulus gives

$$
\|x^{-1}|\nabla_SV|m\|^2
\le C(s^2e+sn^2)
\le Csh.
\tag{18}
$$

This is the force estimate applied to the actual compact physical vector $m$, not to a normalized channel. Fixed radial lower and upper radii convert the homogeneous Cartesian force to (18).

The Yukawa derivative column and the correlated quadratic commutator column give the three aggregate errors

$$
\begin{aligned}
\text{Yukawa derivative:}&\quad CK_f^2h^2n^2,\\
\text{scalar derivative:}&\quad CK_V^2h^2(s^2e+sn^2),\\
\text{matrix commutator:}&\quad
CK_f^2h\delta\,n\|h\nabla_y m\|.
\end{aligned}
\tag{19}
$$

They are respectively $O(K_f^2h^3)$, $O(K_V^2h^3s)$, and $O(K_f^2h^2\delta)$. Since $h^3s=h^2\delta=O(h^{11/4})$, their absolute sum proves the energy statement in (5). In particular,

$$
\sum_{j,k}q_L[G_{jk}m]
=18h^2\|x\sqrt V\chi u\|^2
+O(h^{7/3}+K_*^2h^{11/4}).
\tag{20}
$$

The channel number creates no further factor.

## Charge commutator with the whole frame

For a fixed charge write

$$
\mathcal B_Q=\sum_{j,k}G_{jk}QG_{jk}-Q.
\tag{21}
$$

The scalar $V$ frame cancels from this expression exactly. Indeed $[Q,F_k(W)]$ is the scalar charge derivative, and $\sum_kF_k(W)\nabla F_k(W)=0$. Fourier orthogonality in the remaining Yukawa frame gives

$$
\boxed{
\mathcal B_Q
=\frac1{K_f}\sum_{\ell=-(K_f-1)/2}^{(K_f-1)/2}
e^{-i\ell Z}Qe^{i\ell Z}-Q.
}
\tag{22}
$$

The first conjugation derivative is odd in $\ell$ and sums to zero. We bound the complete second derivative, including its first-order part.

Let $S_\Phi=[\Phi,[Q,\Phi]]$ and $S_f=[f,[Q,f]]$. The exact expansion in the [potential-frame theorem](core-potential-frame-frequency.md#second-commutator), with its cubic anomaly retained, gives on the compact support

$$
\|S_\Phi z\|
\le C\delta^2\left(
\sqrt N\|h\nabla_yz\|+\|z\|+\|V^{1/2}z\|
\right).
\tag{23}
$$

No low-energy premise on $z$ is needed in (23): it follows from the explicit first-order row and the bounded zeroth-order terms before replacing the gradient by a form bound.

For completeness, $g=x^{-1}$ satisfies $f=g\Phi$, and the full scalar product rule is

$$
S_f=g^2S_\Phi+2g[\Phi,[Q,g]]\Phi.
\tag{24}
$$

The second term in (24) has norm at most $Ch^2s\|z\|$ on the fixed annulus. It includes the contribution from the derivative in $[Q,\Phi]$ acting on $g$; omitting that derivative would miss one of the two equal terms.

Set $z_t=e^{itZ}m$. Since $V$ commutes with $f$,

$$
\|z_t\|+\|V^{1/2}z_t\|\le C\sqrt h,\qquad
\|h\nabla_y z_t\|\le C\sqrt h(1+h|t|).
\tag{25}
$$

The latter estimate uses the full coordinate-column derivative of $f$ and the Duhamel derivative of its exponential. Equations (23)–(25) therefore prove, uniformly for $|t|\le K_f\le h^{-1}$,

$$
\|[Z,[Q,Z]]e^{itZ}m\|\le Ch^{7/4}.
\tag{26}
$$

Twice integrating the conjugation derivative in (22), and then using $K_f^{-1}\sum_\ell\ell^2=O(K_f^2)$, yields

$$
\boxed{\|\mathcal B_Qm\|\le CK_f^2h^{7/4}.}
\tag{27}
$$

Finally, expanding $QG_{jk}m=G_{jk}Qm+[Q,G_{jk}]m$ and summing gives the exact identity

$$
\sum_{j,k}\|[Q,G_{jk}]m\|^2
=\sum_{j,k}q_L[G_{jk}m]-q_L[m]
-2\operatorname{Re}\langle Qm,\mathcal B_Qm\rangle.
\tag{28}
$$

The first difference is bounded in absolute value by (19), while $\|Qm\|\le Ch$ and (27) bound the final pairing by $CK_f^2h^{11/4}$. This proves the last line of (5). In particular, the matrix multiplier is not treated as if its charge commutator were a scalar derivative.

## Potential and centered transport

Combine the descendant identity (3) with (5). The exact norm frame preserves the sum of squares of the $O(h^{4/3})$ source error. After division by $h^2$, this gives the physical-charge statement in (7).

The radial-charge conversion keeps the Clifford multiplier. From (16), the Duhamel formula and Fourier orthogonality give

$$
\sum_{j,k}\|[C_\alpha,G_{jk}]z\|^2
\le CK_f^2h^2\|V^{1/2}z\|^2.
\tag{29}
$$

The scalar $V$ frame commutes with $C_\alpha$. In the Yukawa integral the unitary factors preserve $V$, so (29) uses the actual weighted vector norm rather than the global bound $\|b_\alpha\|\le Cs$.

Apply (29) to $z=x\chi t_\alpha u$. Its weighted norm is uniformly bounded by the fixed $V$ moment of the original packet. Multiplying the physical-charge transport by $iC_\alpha$ now gives the radial-charge statement in (7), with an additional $CK_f^2h^2$ error that is smaller than the displayed one. Averaging the radial charge and subtracting its $\alpha$ row gives (8).

One useful quadratic-form consequence retains the complete angular variance. Put

$$
S_K=\frac1{16}\sum_\alpha(\delta K_\alpha)^2,\qquad
S_b=\frac1{16}\sum_\alpha(\delta b_\alpha)^2.
\tag{30}
$$

Under (6), equation (8), the finite number of charge labels, and the exact norm frame imply

$$
\boxed{
h^{-2}\sum_{j,k}\langle G_{jk}m,S_KG_{jk}m\rangle
=9\langle x\chi u,S_bx\chi u\rangle+o(1).
}
\tag{31}
$$

Both sides use full angular columns. Equation (31) transfers the original potential variance into the complete centered variance of the fine mean channels; it does not assert that either side tends to zero.

## Spectral capture and label width

Nonnegativity of the same actual physical Hamiltonian in every output channel gives, for fixed $A>0$,

$$
\boxed{
\sum_{j,k}\|\mathbf1_{(Ah,\infty)}(L)G_{jk}m\|^2
\le\frac{18h}{A}\|x\sqrt V\chi u\|^2+o(h).
}
\tag{32}
$$

This is an absolute estimate for a unit original packet vector. It does not divide by $\|m\|^2$ or claim capture in the original mass interval.

The scalar circular-distance estimate for the frame also applies without change. If $B_{jk}$ denotes the joint multiplier projection outside circular widths $a_f,a_V$ from the corresponding labels, then

$$
\sum_{j,k}\|B_{jk}G_{jk}m\|^2
\le C\left((K_fa_f)^{-1}+(K_Va_V)^{-1}\right)\|m\|^2.
\tag{33}
$$

Thus, for example, odd $K_f,K_V\asymp h^{-1/3}$ and $a_f,a_V=h^{1/6}$ give aggregate energy error $O(h^{25/12})=o(h^2)$, charge transport error tending to zero in (7), and label-tail norm squared $O(h^{7/6})$. The angular values are resolved much more finely than in the mass-packet frame, at the different capture scale $h$ appropriate to this actual mean image.

The circular statement is exact on the entire potential range. If ordinary $V$ labels are desired with asymptotically negligible aliasing, take a slowly growing period: for the displayed example let $M_h=h^{-1/12}$ and $\kappa_h=\pi/(2M_h)$, with $w_0=\pi/2$. Fixed moments in (10) give $\|\mathbf1_{\{V>M_h\}}m\|^2=O(h^{7/6})$. The interval $0\le V\le M_h$ lies strictly inside one period, and its ordinary potential width is $O(M_ha_V)=O(h^{1/12})$. The constants above stay uniform because $|\kappa_h|$ is bounded. A fixed phase and scale place the uniformly bounded spectrum of $f$ inside one period as well.

## Nonzero observation and uncertainty

The main image cannot vanish too rapidly when the original compact observation is nonnegligible. Let $w=\chi u$. Since $f$ and $V$ are independent of $x$, one has $\mathcal C'=6x^2V$. Compact radial integration by parts gives the exact identity

$$
\boxed{
2\operatorname{Re}\langle hw',\mathcal Cw\rangle
=-6h\|x\sqrt Vw\|^2.
}
\tag{34}
$$

The actual [lower potential observation](core-constraint-propagation.md#threshold-corollary) holds on the entire global mass packet and on the true Dirichlet packet. On the fixed supporting annulus it implies, for some positive constants independent of rank,

$$
\|x\sqrt Vw\|^2
\ge c\|\chi u\|^2-Ce^{-c\sqrt{Nd}}.
\tag{35}
$$

Indeed outside the exponentially small region $x^6V\le\theta_0$ one has $x^2V\ge\theta_0/\rho_+^4$, for any fixed available positive threshold $\theta_0$. The bad-region norm is controlled before any normalization of $w$.

Combining (34)–(35) with the established upper bounds $\|hw'\|\le C\sqrt h$ and $\|\mathcal Cw\|\le Ch^{5/12}$ proves

$$
\boxed{
\begin{aligned}
\|\mathcal C\chi u\|
&\ge c\sqrt h\|\chi u\|^2-Ce^{-c\sqrt{Nd}},\\
\|m(u)\|
&\ge ch^{7/12}\|\chi u\|^2-Ch-Ce^{-c\sqrt{Nd}}.
\end{aligned}
}
\tag{36}
$$

For the second line use $hw'=m+h\chi'u$. The alternate image $\chi\overline Ku$ obeys the same lower estimate up to the smaller $O(h^{5/6})$ difference in (12). Thus a fixed positive observed norm gives $\|m\|\ge ch^{7/12}$ and $\|\mathcal C\chi u\|\ge c\sqrt h$ at large rank. This still does not prove $\|m\|\asymp\sqrt h$, or turn (32) into relative capture of every normalized mean image in a fixed $Ah$ interval.

## Remaining curvature

The preceding result supplies actual charge transport and fine joint resolution for the main mean image. The earlier exact remainder still identifies separate centered-potential smallness with $\delta K_\alpha m=o(h)$ locally. Equations (8) and (31) resolve that image into controlled channels and identify its source; their bounds allow a nonzero limiting potential variance.

The new scalar active-derivative control does not by itself remove this source. One attempted further commutation has an explicit remaining term. For a scalar color-curl field $D_M=(My)\cdot\nabla$, where $M$ is its constant symmetric trace-zero coefficient matrix,

$$
\begin{aligned}
[hD_M,Q_\alpha]
&=ih^2\sum_{j,k}M_{kj}c(E_je_\alpha)\partial_k
+h\,c((D_MB)e_\alpha),\\
[hD_M,L]
&=2h^3M:\nabla^2+2hD_M\Phi+2hs^2D_Mv.
\end{aligned}
\tag{37}
$$

The anisotropic second derivative in (37) survives with the potential derivative. Moreover, an individual color-curl output is gauge-covariant rather than a physical scalar section. Charge polarization of (37) must retain $[hD_M,\mathfrak G_{\alpha\beta}]$, with $\mathfrak G_{\alpha\beta}=\{Q_\alpha,Q_\beta\}-2\delta_{\alpha\beta}L$. It need not vanish on that output. Neither term is discarded here.

All proofs begin on compact smooth physical vectors. Bounded spectral vectors have the required interior regularity, and all transformations used in (3)–(33) preserve physicality and compact support. The frequency-dependent constants are proved in (19), (26), and (27); fixed-rank domain regularity is not used as a uniform estimate. No conclusion has been drawn about the form norm of the $O(h^{4/3})$ descendant remainder beyond the separately proved bounds. Boundary control, separate centered norms, a count of the coupled channels, and the original increasing-rank positive point-spectrum problem remain open.

## Forty-fourth-batch continuation

The forty-fourth-batch [mean-charge hierarchy](core-mean-charge-hierarchy.md) shows that the actual potential-charge descendants leave every fixed mass-window enlargement and identifies their common bounded polar image and contraction defect. The simultaneous [constraint-image theorem](core-constraint-image.md) improves the upper outgoing form energy to $O(h^{7/8})$ and the radial-mean uncertainty lower power to $h^{9/16}$. The possible nonzero centered variance remains.
