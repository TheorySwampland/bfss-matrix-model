# Mixed charge transport in the interior core

## Result

The actual full Dirichlet packet has a stronger mixed-charge graph estimate on every fixed interior annulus. The same local estimate holds for the actual global packet, by the compact argument below. Both the physical charge image and the radial charge image retain all angular components. In particular, the radial derivative of the centered drift image is smaller than the order-$h$ scale at the original mass window. The centered potential norm remains unclosed: its exact remaining term is the centered drift acting on the main mean-drift image.

Use the notation of the [full annular equation](core-joint-variance.md):

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
I=(\rho_-,\rho_+),\quad 0<\rho_-<\rho_+<\infty,\\
a_\alpha=hA_\alpha,\qquad b_\alpha=sB_\alpha,\qquad
K_\alpha=x^{-1}a_\alpha+x^2b_\alpha,\qquad
q_\alpha=h\partial_x-K_\alpha,\\
L=-h^2\partial_x^2+R(x),\qquad
R=K_\alpha^2+hK_\alpha',\qquad
\Pi_\eta=\mathbf1_{[0,\eta]}(L),\\
V=s^2v,\qquad f=F/\sqrt{Nd},\qquad
\mathcal C=f+2x^3V,\\
r_\eta=\eta+h^{7/4},\qquad
\tau_\eta=\eta+\sqrt{h r_\eta}.
\end{gathered}
\tag{1}
$$

Fix $E_0<\infty$, $0\le\eta\le E_0$, and a compact subinterval $J\Subset I$. The physical normalized supercharge is

$$
Q_\alpha=-iC_\alpha q_\alpha,
\qquad C_\alpha^*=C_\alpha,\quad C_\alpha^2=I,
\qquad \{K_\alpha,C_\alpha\}=0.
\tag{2}
$$

The last anticommutator is the [actual polar convention](core-angular-transfer.md#convention). All labels below run through the sixteen physical charges. Uniformly in $\alpha,\beta$,

$$
\boxed{
\begin{aligned}
\|\mathbf1_J h\partial_x q_\beta\Pi_\eta\|
+\|\mathbf1_J K_\alpha q_\beta\Pi_\eta\|
+\|\mathbf1_J q_\alpha q_\beta\Pi_\eta\|
&\le C_{I,J,E_0}\tau_\eta,\\
\|\mathbf1_J h\partial_x Q_\beta\Pi_\eta\|
+\|\mathbf1_J K_\alpha Q_\beta\Pi_\eta\|
&\le C_{I,J,E_0}\tau_\eta.
\end{aligned}
}
\tag{3}
$$

At $\eta=O(h^{5/3})$, one has $\tau_\eta=O(h^{4/3})=o(h)$. In particular, if a bar denotes the arithmetic charge average and $\delta K_\alpha=K_\alpha-\overline K$, then

$$
\boxed{
\|\mathbf1_J h\partial_x(\delta K_\alpha\Pi_\eta)\|
+\|\mathbf1_J K_\beta\delta K_\alpha\Pi_\eta\|
+\|\mathbf1_J q_\beta\delta K_\alpha\Pi_\eta\|
\le C_{I,J,E_0}\tau_\eta.
}
\tag{4}
$$

The derivative in (4) acts on the entire image $\delta K_\alpha u$, not just the coefficient. The estimate is interior; it does not impose a Dirichlet condition on $q_\beta u$ or $Q_\beta u$ at the original annular boundary.

There is also a full-packet mixed transport identity for the actual odd potential-charge images, with a common diagonal multiplier and an explicit uncontrolled antisymmetric array. It is given below. These are forty-second-batch direct derivations, pending independent review. No separate centered-potential norm estimate, angular count, exact positive atom, or global exclusion follows.

## Weighted physical charge image

The [mass-order polynomial-image theorem](core-force-packet.md#mixed-image-and-joint-constraint) and its weighted force estimate give, for each fixed integer $m\ge0$ and every unit $u\in\operatorname{Ran}\Pi_\eta$,

$$
\begin{aligned}
\|V^m u\|&\le C_m,\\
\|Q_\beta(V^m u)\|&\le C_m\sqrt{r_\eta},\\
h\|x^{-1}V^{m-1}|\nabla_SV|u\|
&\le C_m h\sqrt{s^2\eta+s}\qquad(m\ge1).
\end{aligned}
\tag{5}
$$

The scalar charge product rule has the exact norm coefficient $h|\nabla(V^m)|$. Since $h^2s=O(h^{7/4})$ and $h^2s^2\eta\le C\eta$, (5) implies

$$
\boxed{
\|V^m Q_\beta u\|\le C_{m,E_0}\sqrt{r_\eta}.
}
\tag{6}
$$

This is a bound on the full charge image. It does not presume that a charge preserves the Dirichlet operator domain. Scalar $V$ commutes with the Clifford multiplier $C_\beta$, so (6) also holds with $Q_\beta u$ replaced by $q_\beta u$.

Choose a fixed real $\chi\in C_c^\infty(I)$ equal to one on a neighborhood of $J$, and put $w=\chi u$. The radial product rule adds $h\chi'u$ to a charge image. Consequently

$$
\begin{gathered}
\|Q_\beta w\|\le C(\sqrt\eta+h),\\
\|V^mQ_\beta w\|+\|V^mq_\beta w\|
\le C_m\sqrt{r_\eta}.
\end{gathered}
\tag{7}
$$

In particular, the norms with weights $V^{1/4}$ and $V^{1/2}$ are bounded by $C\sqrt{r_\eta}$, using $V^{1/4}+V^{1/2}\le C(1+V)$.

## Interior physical supercharge product

On the full physical compact core,

$$
Q_\alpha^2=L,\qquad [Q_\beta,L]=0.
\tag{8}
$$

All integrations in the next identity are over compactly supported vectors. Thus no charge-invariant boundary domain is needed:

$$
\boxed{
\begin{aligned}
\|Q_\alpha Q_\beta w\|^2
&=\langle Q_\beta w,LQ_\beta w\rangle\\
&=\langle Q_\beta w,Q_\beta Lw\rangle
=\|Lw\|^2.
\end{aligned}
}
\tag{9}
$$

The true spectral equation and the already proved [annular first derivative estimate](core-joint-variance.md#weighted-radial-first-derivative) give

$$
\begin{aligned}
Lw&=\chi Lu-2h^2\chi'u'-h^2\chi''u,\\
\|Lw\|&\le C\bigl(\eta+h\sqrt{\eta+h}+h^2\bigr)
\le C\tau_\eta.
\end{aligned}
\tag{10}
$$

Here $h\sqrt{\eta+h}\le\sqrt{h\eta}+h^{3/2}$ and $h^{3/2}+h^2\le C\sqrt{h r_\eta}$. Before this last simplification, (9) is $O(h^{3/2})$ at the mass window.

For every physical Dirichlet form vector $z$, the same-charge drift estimate is

$$
h^2\|z'\|^2+\tfrac12\|K_\alpha z\|^2
\le q_L[z]+C_Ih\|V^{1/4}z\|^2+C_Ih^2\|z\|^2.
\tag{11}
$$

Apply (11) to the actual compact vector $z=Q_\beta w$. Equations (7), (9), and (10) prove

$$
\boxed{
h\|\partial_x(Q_\beta w)\|+\|K_\alpha Q_\beta w\|
\le C\tau_\eta.
}
\tag{12}
$$

The extra term from (11) is $\sqrt{h r_\eta}$, which accounts for the mass-window rate $h^{4/3}$. Because $C_\beta$ is independent of $x$, (2) also gives

$$
h\|\partial_x(q_\beta w)\|
+\|K_\beta q_\beta w\|
\le C\tau_\eta.
\tag{13}
$$

Only the equal-label anticommutation with $C_\beta$ was used here. Replacing $K_\alpha C_\beta$ by $\pm C_\beta K_\alpha$ for unequal labels would be unjustified.

## Mixed radial drift image

The unequal-label extension of (13) uses the full angular square, rather than a false unequal-label Clifford commutation. Put $z=q_\beta w$ and abbreviate

$$
y=\|K_\alpha z\|,\qquad y_0=\|K_\beta z\|.
\tag{14}
$$

The exact angular identities are

$$
K_\alpha^2+hK_\alpha'=K_\beta^2+hK_\beta'=R,
\qquad
K_\alpha'=-x^{-1}K_\alpha+3xb_\alpha,
\qquad b_\alpha^2=2V.
\tag{15}
$$

Pair their difference with $z$, integrate in $x$, and use only the positive lower and upper radii of $I$. This yields

$$
\begin{aligned}
y^2
&\le y_0^2
+C_Ih\|z\|(y+y_0)
+C_Ih\|z\|\|V^{1/2}z\|\\
&\le C\tau_\eta^2+C h\sqrt{r_\eta}(y+\tau_\eta)+C h r_\eta.
\end{aligned}
\tag{16}
$$

Young's inequality absorbs the $y$ term. Since $h r_\eta\le\tau_\eta^2$ and $h^2r_\eta\le C\tau_\eta^2$, one obtains

$$
\boxed{
\|K_\alpha q_\beta w\|+\|q_\alpha q_\beta w\|
\le C\tau_\eta.
}
\tag{17}
$$

For the second norm, use $q_\alpha z=hz'-K_\alpha z$ and (13). Equations (12), (13), and (17) prove (3) on $J$, where $w=u$ and all derivatives of $\chi$ vanish. They prove (4) because

$$
\delta K_\alpha u=(\overline q-q_\alpha)u.
\tag{18}
$$

No finite angular compression, outgoing-column deletion, ordinary-degree cutoff, Spin(9) singlet condition, or commutation of $b_\alpha$ with $f$ occurs in this proof.

## Exact centered-potential remainder

For two labels write $Z_{\alpha\beta}=K_\alpha-K_\beta$. The difference of the full squares in (15) is the operator identity

$$
\begin{aligned}
K_\alpha Z_{\alpha\beta}+Z_{\alpha\beta}K_\beta
&=-hZ_{\alpha\beta}'\\
&=hx^{-1}Z_{\alpha\beta}
-3hx(b_\alpha-b_\beta).
\end{aligned}
\tag{19}
$$

Equation (4) controls the first product on the left by $C\tau_\eta$. The charge form controls $\|Z_{\alpha\beta}\Pi_\eta\|\le2\sqrt\eta$. Hence

$$
\boxed{
\left\|\mathbf1_J\left[
(b_\alpha-b_\beta)\Pi_\eta
+\frac1{3hx}Z_{\alpha\beta}K_\beta\Pi_\eta
\right]\right\|
\le C\frac{\tau_\eta}{h}.
}
\tag{20}
$$

There is a centered version. Set

$$
S_K=\frac1{16}\sum_\gamma(\delta K_\gamma)^2.
\tag{21}
$$

The centered square identity reads

$$
h\delta K_\alpha'
=S_K-\{\overline K,\delta K_\alpha\}-(\delta K_\alpha)^2.
\tag{22}
$$

Every term on the right except $-\delta K_\alpha\overline K\Pi_\eta$ is $O(\tau_\eta)$ locally by (4). Therefore

$$
\boxed{
\left\|\mathbf1_J\left[
\delta b_\alpha\Pi_\eta
+\frac1{3hx}\delta K_\alpha\overline K\Pi_\eta
\right]\right\|
\le C\frac{\tau_\eta}{h}.
}
\tag{23}
$$

At mass energy the remainder in (20) and (23) is $O(h^{1/3})$. In particular, local separate centered-potential smallness is equivalent to

$$
\|\mathbf1_J\delta K_\alpha\overline K\Pi_\eta\|=o(h).
\tag{24}
$$

Indeed $\delta K_\alpha\overline q\Pi_\eta=O(\tau_\eta)$ by (3), so (24) is also equivalent to $\|\mathbf1_J\delta K_\alpha h\partial_x\Pi_\eta\|=o(h)$. The first term in the earlier [necessary derivative cancellation](core-joint-variance.md#unclosed-norm-separation) is now individually $o(h)$ by (4). The second term remains $O(h)$ with the existing bounds. Similarly, $Z_{\alpha\beta}K_\beta\Pi_\eta$ differs from $[K_\alpha,K_\beta]\Pi_\eta$ by $O(\tau_\eta)$ locally, because $K_\beta Z_{\alpha\beta}\Pi_\eta=O(\tau_\eta)$.

Once $\delta b_\alpha\Pi_\eta=o(1)$ were known, $\delta a_\alpha\Pi_\eta=o(1)$ would follow from $x\delta K_\alpha=\delta a_\alpha+x^3\delta b_\alpha$. Nothing above makes the remaining product (24) smaller than $h$.

## Actual potential-charge transport array

The odd potential part of the normalized Cartesian charge is

$$
T_\alpha=x^2t_\alpha,
\qquad t_\alpha=iC_\alpha b_\alpha,
\qquad T_\alpha^*=T_\alpha,
\qquad T_\alpha^2=2x^4V.
\tag{25}
$$

Write $Q_\alpha=Q_\alpha^{\rm f}+T_\alpha$, $Y=2xf$ and $W=2x^4V$. The physical superalgebra with the potential coefficient scaled by a real parameter $\lambda$ is

$$
\{Q_\alpha^{\rm f}+\lambda T_\alpha,
Q_\beta^{\rm f}+\lambda T_\beta\}
=2\delta_{\alpha\beta}\bigl(L_{\rm f}+\lambda Y+\lambda^2W\bigr).
\tag{26}
$$

The Gauss term vanishes on the physical core. Taking the derivative in $\lambda$ at one proves the exact mixed identity

$$
\boxed{
\{Q_\alpha,T_\beta\}+\{Q_\beta,T_\alpha\}
=4\delta_{\alpha\beta}x\mathcal C.
}
\tag{27}
$$

For $M_{\alpha\beta}(u)=Q_\alpha(T_\beta u)$, this is

$$
\boxed{
\frac{M_{\alpha\beta}(u)+M_{\beta\alpha}(u)}2
-2\delta_{\alpha\beta}x\mathcal C u
=-\frac12(T_\beta Q_\alpha u+T_\alpha Q_\beta u).
}
\tag{28}
$$

The full-packet weighted image estimate (6) bounds the right side by $C\sqrt{r_\eta}$. In addition, $T_\beta u$ is a physical zero-trace form vector, and its charge form is independent of label. Taking $\alpha=\beta$ in (28) consequently gives

$$
\begin{aligned}
\|Q_\alpha T_\beta\Pi_\eta\|
&=\|Q_\beta T_\beta\Pi_\eta\|\\
&\le 2\|x\mathcal C\Pi_\eta\|+C\sqrt{r_\eta}
\le C r_\eta^{1/4}.
\end{aligned}
\tag{29}
$$

The equality of operator norms follows from equality of the form norms for each input. Thus the symmetric array after removal of its common diagonal source is $O(h^{5/6})$ at mass energy, while the available bound for each complete image is $O(h^{5/12})$. Formula (28) controls the symmetric array; it does not eliminate its antisymmetric angular part.

For clarity, write the full angular kinetic coefficient as $a_\alpha=h\nu-hC_\alpha\Gamma_\alpha\cdot\nabla_S$, where $\Gamma_{\mu\alpha}$ is the fixed Cartesian Clifford coefficient. Direct expansion gives the actual even potential-image identity

$$
\boxed{
\begin{aligned}
q_\alpha(b_\beta u)
={}&b_\beta q_\alpha u
+\frac h x\sum_\mu C_\alpha\Gamma_{\mu\alpha}
(\partial_\mu^S b_\beta)u\\
&+\frac h x\sum_\mu[C_\alpha\Gamma_{\mu\alpha},b_\beta]
\partial_\mu^S u
-x^2[b_\alpha,b_\beta]u.
\end{aligned}
}
\tag{30}
$$

The third term is an angular differential operator on the full physical space. It cannot be replaced by a bounded multiplier or dropped after centering. Nor does the valid small commutator $[b_\alpha,f]=-[a_\alpha,V]$ identify the images of this angular differential term. Equations (28)–(30) retain the actual mixed-charge transport and show where a further cancellation would have to enter.

## Actual global packet

Equations (3), (4), (20), and (23) also hold when $L$ and $\Pi_\eta$ are the actual global normalized physical Hamiltonian and its entire low spectral projection. Here $J$ is any fixed compact radial interval bounded away from zero. This includes its continuous spectral part; no outer Dirichlet equation is substituted.

The [compact global image and force theorem](core-mass-scale-resolution.md#global-polynomial-image-and-joint-constraint) supplies (5) with fixed compact cutoffs, together with the needed potential moments. Choose $\chi$ supported in an annulus and equal to one near $J$, and a larger compact annular cutoff $\zeta$ equal to one near the support of $\chi$ and its derivatives. The actual charge product rule gives

$$
q_L[\zeta u]\le C(\eta+h^2)\|u\|^2.
\tag{31}
$$

The compact moments and (11), applied to $\zeta u$, therefore imply

$$
h\|\partial_x(\zeta u)\|+\|K_\alpha\zeta u\|
\le C\sqrt{\eta+h}\,\|u\|.
\tag{32}
$$

This is exactly the localized radial derivative needed in (10). The compact polynomial image and weighted force bounds prove (7) for $w=\chi u$ by the same scalar charge product rule. Thus (9)–(23) apply unchanged to the compact vector $w$ and give the asserted local estimates. This reasoning uses the genuine global equality $Lu=L\Pi_\eta u$, with $\|Lu\|\le\eta\|u\|$; it does not assume that $w$ belongs to a low spectral interval of a Dirichlet operator.

## Domain and remaining target

At each fixed rank, the bounded Dirichlet spectral range on the smooth annulus consists of smooth physical eigenfunctions. For the global bounded spectral range, membership in every power domain of $L$ and local elliptic regularity likewise give the needed interior smoothness. Multiplication by fixed compact radial cutoffs and the actual smooth Clifford or potential coefficients leaves smooth compact physical vectors. This justifies (9) without any boundary-domain claim. The estimates used to obtain uniform constants are exactly (5), the full annular radial estimate or its compact global replacement (32), and the full same-charge identities (15).

The new mixed graph estimate makes the radial derivative and every left drift image of the centered defect $o(h)$ locally. The remaining main-mean product in (24) is a different outgoing image and is not controlled by those left images. The potential-charge symmetric array also has improved defect control, but its common diagonal source and antisymmetric differential part remain. Separate centered norms, a coupled angular count, boundary control sufficient to remove the interior cutoff, and the original increasing-rank positive point-spectrum question are still open.

The subsequent [mean-image curvature theorem](core-centered-curvature.md) identifies the actual leading charge image of $\chi h\partial_xu$ and $\chi\overline Ku$, proves a much finer joint-frame energy and charge-commutator estimate, and transfers the full centered potential variance into the mean-image channels. It retains that variance and the necessary uncertainty scale; it does not make the unresolved product in (24) $o(h)$.
