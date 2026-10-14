# Joint resolution of the actual mass packet

## Result

The mass-order image theorem extends to compact observation of the actual global low spectral packet. It also admits a growing family of simultaneous Yukawa and scalar-potential observations whose squared norms sum exactly to the original observed norm. The total image energy has no extra factor equal to the number of observations.

Put

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\delta=(Nd)^{-1/2},\\
x=r/\mathfrak s_N,\qquad
V=s^2v,\qquad f=F/\sqrt{Nd},\qquad
L=-h^2\Delta_y+2xf+2x^4V.
\end{gathered}
\tag{1}
$$

Here $L$ is either the actual global normalized physical Hamiltonian, or its true full Dirichlet realization on a fixed natural ball or annulus. Let $\Pi_\eta=\mathbf1_{[0,\eta]}(L)$, with $0\le\eta\le E_0$ for fixed $E_0$. For the global operator fix a real smooth compact radial cutoff $\chi$, $0\le\chi\le1$. For the Dirichlet realization one may take $\chi=1$. All physical rotation types, both fermion parities and, in the global case, the continuous spectral part are retained.

For fixed real phases and fixed positive scales define

$$
Z=z_0+\theta f,\qquad W=w_0+\kappa V.
\tag{2}
$$

For odd $K=2m+1$ put

$$
F_j^{K}(z)=\frac1K\sum_{\ell=-m}^{m}
e^{i\ell(z-2\pi j/K)},\qquad 0\le j<K.
\tag{3}
$$

These functions are real on the real line. For two odd integers $K_f,K_V$ define actual Hermitian multipliers

$$
G_{jk}=\chi F_j^{K_f}(Z)F_k^{K_V}(W).
\tag{4}
$$

They preserve the physical constraint. Pointwise joint functional calculus gives the exact identity

$$
\boxed{\sum_{j,k}G_{jk}^2=\chi^2I.}
\tag{5}
$$

Uniformly in the two integers and in $\eta\le E_0$,

$$
\boxed{
\begin{aligned}
\sup_{\substack{u\in\operatorname{Ran}\Pi_\eta\\\|u\|=1}}
\sum_{j,k}q_L[G_{jk}u]
\le{}&\eta\|\chi\Pi_\eta\|^2\\
&+C_{\chi,E_0,\theta,\kappa}\!
\left[
h^2+K_f^2(h^2+h\delta)
+K_V^2h^2(s^2\eta+s)
\right].
\end{aligned}
}
\tag{6}
$$

This is an operator bound into the direct sum of the actual form spaces. It is not a sum of the separate operator norms of the observation channels.

At the original mass cutoff

$$
\varepsilon=\frac b{dN^{4/3}}\asymp h^{5/3},
\tag{7}
$$

the error in (6) is $o(\varepsilon)$ whenever

$$
K_f,K_V=o(N^{1/12}).
\tag{8}
$$

Consequently, for every fixed $A>0$,

$$
\boxed{
\sup_{\substack{u\in\operatorname{Ran}\Pi_\varepsilon\\\|u\|=1}}
\sum_{j,k}
\|\mathbf1_{(A\varepsilon,\infty)}(L)G_{jk}u\|^2
\le\frac1A\left(\|\chi\Pi_\varepsilon\|^2+o(1)\right).
}
\tag{9}
$$

The number $K_fK_V$ of simultaneous observations may therefore grow with rank. A quantitative localization estimate for their circular spectral labels is given below. The theorem neither asserts invariance of the exact interval $[0,\varepsilon]$ nor bounds its dimension.

These are forty-second-batch derivations, pending independent review. They use the [actual scalar-force theorem](core-force-packet.md), the [correlated Yukawa column](core-yukawa-mass-image.md), and the earlier scalar spectral observations. The original increasing-rank positive point-spectrum question remains unresolved.

## Compact global moment

The preceding true Dirichlet moment theorem has the following compact global counterpart:

$$
\boxed{
\|\chi V^a\Pi_\eta\|
+\|x^{-1}\chi V^a\Pi_\eta\|
\le C_{a,\chi,E_0},\qquad a\ge0\ \text{fixed}.
}
\tag{10}
$$

We spell out its extension because replacing the global packet by an outer Dirichlet packet would not justify (6).

Fix a ball containing the support of $\chi$ and of its derivatives. On a sufficiently small fixed inner ball, Hardy and the pointwise Yukawa bound give a local normalized gap

$$
c_h a^{-2}-8\sqrt2a>2E_0+1,\qquad
c_h=(9-2h)^2/4.
\tag{11}
$$

The nested scalar spectral IMS argument has square-root ratio $ChJ$ there. Taking $J=c/h$ proves exponentially small norm observation on a smaller inner ball, uniformly in $\eta\le E_0$. A further fixed inner cutoff and the same IMS identity, followed by Hardy, give exponentially small inverse-radius observation on that ball.

On any fixed annulus outside it, support in $\{V\ge T_0\}$ gives the local gap

$$
2\rho_-^4T_0-8\sqrt2\rho_+.
\tag{12}
$$

Choose $T_0$ so that (12) exceeds $2E_0+1$. The original [potential observation](core-potential-observation.md#spectral-ims-absorption) uses both inner and outer radial collars and potential cutoffs. The scalar derivative bound

$$
|\nabla_SV|^2\le8s^2V
\tag{13}
$$

makes its square-root ratio at most $CJ(h+\delta)$. Taking $J=c/\delta$ gives exponentially small observation above a larger fixed $T$. Every cutoff is compact in the global calculation, and its spectral term is bounded using the norm of that cutoff on the entire global packet. The same recurrence remains valid for $\eta\le E_0$ by the chosen local gaps.

Combining the inner and annular observations yields

$$
\|\mathbf1_{\{x\le\rho\}}\mathbf1_{\{V>T\}}\Pi_\eta\|
\le Ce^{-c\sqrt{Nd}},
\tag{14}
$$

for each fixed $\rho$, with $T$ allowed to depend on $\rho,E_0$. The polynomial maximum $V\le(4/9)s^2$ and the exponentially small inverse-radius inner observation then prove (10). No global positive radius moment is used.

Scalar IMS applied to $\chi V^m$ also gives, for each fixed integer $m\ge0$,

$$
\boxed{
q_L[\chi V^m u]
\le C_{m,\chi,E_0}\left(\eta+\frac1{Nd}\right)\|u\|^2,
\qquad u\in\operatorname{Ran}\Pi_\eta.
}
\tag{15}
$$

Indeed its derivative consists of the fixed radial cutoff term and $x^{-1}\chi\nabla_SV^m$. Equations (10) and (13) bound their form costs by $Ch^2$ and $C/(Nd)$. The spectral term is bounded by $\eta\|\chi V^m\Pi_\eta\|^2\|u\|^2$.

The universal compact force inequality from [the force theorem](core-force-packet.md#force-estimate), applied to a cutoff version of $V^{m-1}u$ which vanishes in the small inner ball and equals that vector near the required support, gives

$$
\boxed{
\|x^{-1}\chi V^{m-1}|\nabla_SV|\Pi_\eta\|^2
\le C_{m,\chi,E_0}(s^2\eta+s),\qquad m\ge1.
}
\tag{16}
$$

Here (15) supplies the energy of the input. The identity
$|\nabla_y(s^2v(y))|^2=x^6(16V^2+|\nabla_SV|^2)$ converts the homogeneous force to the angular one away from zero. The remaining inner contribution is bounded by (13), the polynomial maximum of $V$ and the exponentially small inverse-radius observation. This is the same inner-domain treatment as in the true Dirichlet force proof, now using the actual global observations (11)–(14).

Finally, fixed compact scalar localization gives

$$
\|h\nabla_y(\chi_0u)\|+\|x^{-1}\chi_0u\|
\le C_{\chi_0,E_0}\|u\|
\tag{17}
$$

for a fixed larger cutoff $\chi_0$ equal to one near the support of $\chi$. Positivity of the scalar potential and boundedness of $xf$ on that support justify the ordinary gradient bound. Thus (17) makes no claim about the global ordinary kinetic energy of an unlocalized vector.

## Global polynomial image and joint constraint

For completeness, the same ingredients extend the fixed-polynomial result to the actual global packet:

$$
\boxed{
\|L^{1/2}\chi p(V,f)\Pi_\eta\|^2
\le C_{p,\chi,E_0}(\eta+h^{7/4}).
}
\tag{18}
$$

For real $p$, use the exact matrix multiplier identity. Scalar derivative terms are controlled by (16), Yukawa derivative terms by (10), and the full matrix derivative commutator by $C_p\delta$ with fixed potential weights. In its gradient pairing, place the potential weights on the input multiplier column and use (17) for the localized ordinary derivative. Thus the three costs are $C_ph^2(s^2\eta+s)$, $C_ph^2$ and $C_ph\delta$. Radial cutoff derivatives add $Ch^2$. Complex polynomials follow by separating real and imaginary parts. Fixed smooth bounded radial coefficients can also be inserted using the actual charge product rule.

The actual joint charge pairing then gives

$$
\boxed{
\|\chi p(V,f)(f+2x^3V)\Pi_\eta\|
\le C_{p,\chi,E_0}(\eta+h^{7/4})^{1/4}.
}
\tag{19}
$$

To see that its domain is genuinely global, take $w=\chi u$ and pair the anticommutator with $xp^*p(f+2x^3V)w$, exactly as in [the original joint constraint](core-packet-constraint.md#exact-charge-pairing). Both vectors have compact radial support. Equation (18) supplies the multiplier-image charge norms; scalar moments control the potential-charge factors. Radial integration cancels the two derivative terms. The usual Hardy approximation handles the origin. No Dirichlet spectral equation for $w$ is introduced.

At mass energy (19) is $O(h^{5/12})$ on compact observation of the entire global low packet, including zero and continuous spectrum. It is a necessary local multiplier relation, with no assertion of radial capture or absence of its physical realizations.

## Exact finite frame

Let $K=2m+1$ and $c_j=2\pi j/K$. Discrete Fourier orthogonality gives, for a scalar real argument,

$$
\sum_{j=0}^{K-1}F_j^K(z)^2
=\frac1K\sum_{\ell=-m}^{m}1=1.
\tag{20}
$$

One may equivalently use squared absolute values; the symmetric frequency set makes every $F_j$ real. Functional calculus proves (20) for any self-adjoint matrix. Since $f$ and $V$ commute pointwise, its tensor product proves (5).

For a differentiable matrix field $Z$, Parseval also gives

$$
\sum_j\|(\partial_aF_j^K(Z))u\|^2
=\frac1K\sum_{\ell=-m}^{m}
\|(\partial_ae^{i\ell Z})u\|^2,
\tag{21}
$$

with the coordinate sum included on both sides when appropriate. Duhamel's formula and the full Yukawa derivative column therefore imply

$$
\sum_{j,a}\|(\partial_aF_j^{K_f}(Z))u\|^2
\le C_\theta K_f^2\|x^{-1}u\|^2
\tag{22}
$$

on the relevant compact region. The right and left unitary factors in the Duhamel integral are independent of the coordinate index, so the full column estimate applies without counting coordinates.

The matrix connection has a more useful cancellation:

$$
\sum_j F_j^K(Z)\partial_aF_j^K(Z)
=\frac1K\sum_{\ell=-m}^{m}
e^{-i\ell Z}\partial_ae^{i\ell Z}.
\tag{23}
$$

Subtract $i\ell\,\partial_aZ$ inside each summand. Its sum vanishes because $\sum_\ell\ell=0$. The remaining double Duhamel integral gives the full coordinate-column bound

$$
\left\|
\left(\sum_jF_j^K(Z)\partial_aF_j^K(Z)\right)_a
\right\|
\le\frac{C}{K}\sum_{\ell=-m}^{m}\ell^2
\|([Z,\partial_aZ])_a\|.
\tag{24}
$$

For $Z=z_0+\theta f$, the correlated Yukawa estimate therefore yields

$$
\boxed{
\left\|
\left(\sum_j[F_j^{K_f}(Z),\partial_aF_j^{K_f}(Z)]\right)_a
\right\|
\le C_\theta K_f^2\delta\,x^{-1}.
}
\tag{25}
$$

The factor two between (24) and (25) follows by differentiating $\sum_jF_j^2=I$. Symmetry of the frequency set is essential: it removes the larger first-order term proportional to the mean frequency.

For the scalar field $W=w_0+\kappa V$ there is instead the exact identity

$$
\sum_k F_k^{K_V}(W)\partial_aF_k^{K_V}(W)=0,
\qquad
\sum_k|\nabla_yF_k^{K_V}(W)|^2
=\kappa^2\frac{m_V(m_V+1)}3|\nabla_yV|^2.
\tag{26}
$$

In particular its total derivative cost is $O(K_V^2)$ times the scalar force, independent of the number of channels as an additional factor.

## Total energy and domain

Sum the exact Hermitian multiplier identity

$$
\begin{aligned}
q_L[Gu]
={}&\operatorname{Re}\langle G^2u,Lu\rangle
+h^2\sum_a\|(\partial_aG)u\|^2\\
&+h^2\operatorname{Re}\sum_a
\langle\partial_au,[G,\partial_aG]u\rangle
\end{aligned}
\tag{27}
$$

over the actual multipliers (4). The sum of the spectral terms is precisely $\operatorname{Re}\langle\chi^2u,Lu\rangle$, bounded by $\eta\|\chi\Pi_\eta\|^2\|u\|^2$ on the whole packet.

All real cross terms in the differentiated squared norm cancel. Differentiation of (20) cancels the real cutoff/Yukawa cross term; (26) cancels every cross term containing a scalar-potential derivative. Consequently

$$
\begin{aligned}
\sum_{j,k,a}\|(\partial_aG_{jk})u\|^2
={}&\||\nabla\chi|u\|^2
+\sum_{j,a}\|\chi(\partial_aF_j^{K_f}(Z))u\|^2\\
&+\sum_{k,a}\|\chi(\partial_aF_k^{K_V}(W))u\|^2.
\end{aligned}
\tag{28}
$$

The sum of matrix commutators also has the exact simpler form

$$
\sum_{j,k}[G_{jk},\partial_aG_{jk}]
=\chi^2\sum_j[F_j^{K_f}(Z),\partial_aF_j^{K_f}(Z)].
\tag{29}
$$

Equations (10), (16), (17), (22), (25), and (26) now bound the two derivative terms of (27), giving (6). At fixed rank and fixed finite channel numbers all multipliers are smooth off the origin with derivative bounded by a rank-dependent constant times $x^{-1}$. Hardy and physical form closure justify (27)–(29) on a ball; compact localization justifies them for the global packet. The constants uniform in channel number are supplied by (21)–(26), rather than by that domain argument.

Since $h^2s=h\delta$ and $h^2s^2=(Nd)^{-1}$, at $\eta=\varepsilon$ the error in (6), divided by $\varepsilon$, is bounded by

$$
C\left[
N^{-2/3}
+(K_f^2+K_V^2)N^{-1/6}
+K_V^2(Nd)^{-1}
\right].
\tag{30}
$$

This proves (8). Nonnegativity of the same actual operator in every output channel gives (9).

## Resolution of the spectral label

The frame is localized in circular spectral distance, with a precise summed tail. Let $\operatorname{dist}_{2\pi}$ denote distance on the circle of length $2\pi$. The Dirichlet-kernel formula gives

$$
F_j^K(z)=
\frac{\sin(K(z-c_j)/2)}{K\sin((z-c_j)/2)}.
\tag{31}
$$

For every $0<a\le\pi$,

$$
\boxed{
\sum_{\operatorname{dist}_{2\pi}(z,c_j)>a}
|F_j^K(z)|^2
\le C\min\left(1,\frac1{Ka}\right).
}
\tag{32}
$$

Indeed each term is bounded by $C/(K^2\operatorname{dist}_{2\pi}(z,c_j)^2)$. Summing over the equally spaced grid gives $C/(Ka)$ when $Ka\ge1$; (20) handles the other case. There is no state or rank parameter in this scalar argument.

Apply the pointwise joint functional calculus of $Z,W$. If $B_{jk}$ is the multiplier projection onto
$\{\operatorname{dist}_{2\pi}(Z,c_j)>a_f\}\cup
\{\operatorname{dist}_{2\pi}(W,c_k)>a_V\}$, then

$$
\boxed{
\sum_{j,k}\|B_{jk}G_{jk}u\|^2
\le C\left(\frac1{K_fa_f}+\frac1{K_Va_V}\right)
\|\chi u\|^2.
}
\tag{33}
$$

Thus $K_f,K_V\to\infty$ with (8), and widths $a_f,a_V\to0$ satisfying $K_fa_f,K_Va_V\to\infty$, give simultaneous shrinking resolution, an asymptotically exact norm decomposition, and total mass-order image energy. For example choose odd integers of order $N^{1/24}$ and $a_f=a_V=N^{-1/48}$. The energy error is $O(\varepsilon N^{-1/12})+o(\varepsilon)$, and the summed label tail in (33) is $O(N^{-1/48})$.

The circular notation need not obscure the original observables. Since $\|f\|\le4\sqrt2$ and (14) confines the observed $V$ to a fixed interval up to exponential error, fixed choices of phases and scales in (2) put both relevant intervals strictly inside one period. On those intervals the shrinking circular labels give the corresponding ordinary real-variable resolution. Possible aliases at larger $V$ have exponentially small total observed norm by (5) and (14).

## Remaining spectral requirement

Equations (5), (9), and (33) give a simultaneous observation and capture theorem on the original packet. They are stronger than applying a fixed-polynomial estimate separately to a growing family and summing the resulting constants. Their compact global version applies directly to an exact eigenstate and to all of its superpartners, while retaining continuous spectral vectors as well.

They still do not bound the dimension of a single observed joint band. Different angular states can have the same potential and Yukawa values, and the channel images need not lie in the exact original mass interval. Neither the joint multiplier relation (19) nor this finite resolution separates the full centered kinetic and potential coefficients. The remaining task is a coupled angular estimate, an actual small-rank count, or a global dynamical exclusion; no positive point-spectrum conclusion is inferred here.

The forty-third-batch [scalar kinetic theorem](core-curl-coercivity.md) applies to this entire frame with no extra channel-count factor. The separate [mean-image frame](core-centered-curvature.md) allows $K_f,K_V=o(N^{3/4})$ on the compact radial mean, with total energy error $o(h^2)$ and charge-commutator norm $o(h)$. Its spectral capture is at radial energy $h$ and is absolute in the original packet norm; it does not strengthen (9) to that resolution at the mass scale.

## Forty-fourth-batch continuation

The [constraint-image continuation](core-constraint-image.md) uses this compact global polynomial and force theorem while retaining the small norm in its spectral term. It obtains $\|\chi p\mathcal C\Pi_\varepsilon\|=O(h^{7/16})$ and constraint-image form energy $O(h^{7/4})$. The [mean-charge hierarchy](core-mean-charge-hierarchy.md) gives aggregate spectral evacuation and bounded common polar images for the fine mean frame. These statements do not imply exact mass-window invariance.
