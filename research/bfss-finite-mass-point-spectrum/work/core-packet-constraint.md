# Joint multiplier constraint on the true low packet

The forty-first-batch [actual force and mixed-image theorem](core-force-packet.md#mixed-image-and-joint-constraint) improves $h^{3/2}$ to $h^{7/4}$ in the bounds below, using the same exact pairing. The mass-window norm rate is therefore $O(h^{5/12})$, with all fixed polynomial weights. Separate centered norms and the coupled count remain open.

## Result

The entire true physical Dirichlet low spectral packet satisfies a norm constraint between its angular Yukawa multiplier and scalar potential. The argument combines the actual same-charge anticommutator with the full polynomial-image theorem. It does not compress the outgoing angular images or require a finite angular degree.

Use

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad x=r/\mathfrak s_N,\\
V=\frac dN v,\qquad f=\frac F{\sqrt{Nd}},\qquad
L=\frac{2\mathfrak s_N^2}{d^2}H_D,
\qquad \Pi_\eta=\mathbf1_{[0,\eta]}(L).
\end{gathered}
\tag{1}
$$

The domain is a fixed natural ball or annulus, as in [the true polynomial-image theorem](core-yukawa-packet.md). All physical Spin(9) types and both fermion parities are retained. Fix $E_0<\infty$ and take $0\le\eta\le E_0$. Define the commuting Hermitian multiplier

$$
\mathcal C(x,\omega)=f(\omega)+2x^3V(\omega).
\tag{2}
$$

Then

$$
\boxed{
\|\mathcal C\Pi_\eta\|
\le C_{E_0}(\eta+h^{3/2})^{1/4}.
}
\tag{3}
$$

More generally, for every fixed polynomial $p$ in the commuting multipliers $V,f$,

$$
\boxed{
\|p(V,f)\mathcal C\Pi_\eta\|
\le C_{p,E_0}(\eta+h^{3/2})^{1/4}.
}
\tag{4}
$$

The polynomial and its degree are independent of rank. At the original mass window, $\eta=O(h^{5/3})$, the right side is $O(h^{3/8})$. These are norm estimates for actual multiplication on the whole packet. In particular, for every $a>0$,

$$
\left\|\mathbf1_{\{|\mathcal C|\ge a\}}\Pi_\eta\right\|
\le C_{E_0}a^{-1}(\eta+h^{3/2})^{1/4}.
\tag{5}
$$

The joint multiplier projection in (5) is pointwise in $x,\omega$ and in the fermion fiber. It is not a spectral projection of $L$ and need not preserve its low range. This is a fortieth-batch derivation, pending independent review. It supplies neither a separate centered-charge norm bound nor a count of the low spectral space.

## Radial charge and multiplier image

Conjugate by the usual radial unitary to $L^2(dx;\mathcal H_{\rm ang})$, and keep the same letters for the transformed vectors and operator. The actual normalized charge form is

$$
q_\alpha=h\partial_x-K_\alpha,
\qquad
K_\alpha=x^{-1}a_\alpha+x^2b_\alpha,
\qquad
a_\alpha=hA_\alpha,\quad
b_\alpha=\sqrt{d/N}\,B_\alpha.
\tag{6}
$$

For each physical Dirichlet vector $u$,

$$
\|q_\alpha u\|^2=q_L[u].
\tag{7}
$$

The identities from [mean-drift separation](core-constraint-propagation.md#mean-drift-separation) are

$$
\{a_\alpha+h,b_\alpha\}=2f,
\qquad b_\alpha^2=2V.
\tag{8}
$$

Consequently,

$$
\boxed{
\{K_\alpha,b_\alpha\}
=\frac2x(\mathcal C-hb_\alpha).
}
\tag{9}
$$

Both $K_\alpha$ and $b_\alpha$ are symmetric on the physical angular core, and $b_\alpha$ is independent of $x$. The multiplier $V$ commutes with $b_\alpha$; $f$ need not do so.

The [scalar moments](core-scalar-image.md) and [polynomial image](core-yukawa-packet.md) give, for every fixed polynomial $P(V,f)$ and every unit $u\in\operatorname{Ran}\Pi_\eta$,

$$
\|P(V,f)u\|\le C_{P,E_0},\qquad
\|q_\alpha P(V,f)u\|
\le C_{P,E_0}(\eta+h^{3/2})^{1/2}.
\tag{10}
$$

The same assertion holds for finite sums $g=\sum_j a_j(x)P_j(V,f)$ with fixed bounded $a_j,a_j'$ on the ball or annulus. Indeed,

$$
q_\alpha(a_jP_ju)=a_jq_\alpha(P_ju)+h a_j'P_ju.
\tag{11}
$$

The added $O(h)$ charge norm is smaller than the $h^{3/4}$ allowance in (10). This proves the radial-coefficient extension directly; it does not assert spectral invariance of the multiplier.

In particular, for

$$
\psi=x\mathcal C u=xfu+2x^4Vu,
\tag{12}
$$

equations (10)–(11) imply

$$
\|q_\alpha\psi\|\le C_{E_0}(\eta+h^{3/2})^{1/2},
\qquad
\|b_\alpha u\|+\|b_\alpha\psi\|\le C_{E_0}.
\tag{13}
$$

For the second bound use $b_\alpha^2=2V$, the fixed scalar moments and $\|f\|\le4\sqrt2$. No commutation of $b_\alpha$ with $f$ is used.

## Exact charge pairing

Pair (9) with $\psi=x\mathcal C u$ and take the real part. Symmetry gives

$$
\begin{aligned}
2\|\mathcal C u\|^2
-2h\operatorname{Re}\langle\mathcal C u,b_\alpha u\rangle
&=\operatorname{Re}\langle K_\alpha\psi,b_\alpha u\rangle
+\operatorname{Re}\langle b_\alpha\psi,K_\alpha u\rangle.
\end{aligned}
\tag{14}
$$

Replace each $K_\alpha$ by $h\partial_x-q_\alpha$. Since $b_\alpha$ is radial constant and both vectors have zero Dirichlet boundary trace, the two derivative terms cancel by integration by parts. Thus the exact identity is

$$
\boxed{
\begin{aligned}
2\|\mathcal C u\|^2
-2h\operatorname{Re}\langle\mathcal C u,b_\alpha u\rangle
={}&-\operatorname{Re}\langle q_\alpha\psi,b_\alpha u\rangle\\
&-\operatorname{Re}\langle b_\alpha\psi,q_\alpha u\rangle.
\end{aligned}
}
\tag{15}
$$

For a unit low-packet vector, $\|q_\alpha u\|\le\sqrt\eta$. Put $y=\|\mathcal C u\|$. Equations (13) and (15) imply

$$
2y^2\le C h y+C(\eta+h^{3/2})^{1/2}+C\sqrt\eta.
\tag{16}
$$

Absorb the first term using Young's inequality. Its remainder is $O(h^2)$, smaller than $(\eta+h^{3/2})^{1/2}$. Hence $y^2\le C(\eta+h^{3/2})^{1/2}$, uniformly over the whole unit sphere of $\operatorname{Ran}\Pi_\eta$. This proves (3).

The use of a charge pairing is essential to the exponent. Estimating $K_\alpha u$ by itself would retain a larger mean-drift contribution. Equation (15) moves the charge onto an actual low-form-energy polynomial image and cancels the radial derivatives exactly.

## Polynomial weight and domain

For a fixed complex polynomial $p=p(V,f)$, take instead

$$
\psi_p=x p^*p\mathcal C u.
\tag{17}
$$

Since $p,p^*,\mathcal C$ commute, the left side of (14) becomes

$$
2\|p\mathcal C u\|^2
-2h\operatorname{Re}\langle p\mathcal C u,pb_\alpha u\rangle.
\tag{18}
$$

The radial derivative cancellation is unchanged. The bounds in (10)–(11) apply to $\psi_p$. Also $\|b_\alpha\psi_p\|\le C_{p,E_0}$ by scalar moments. To bound $pb_\alpha u$, expand $p$ into monomials and use

$$
\|V^kf^m b_\alpha u\|
\le\|f\|^m\|V^kb_\alpha u\|
=\sqrt2\|f\|^m\|V^{k+1/2}u\|.
\tag{19}
$$

Thus the same absorption proves (4). This argument retains the order of $p$ and $b_\alpha$; it does not assume their commutativity.

At each fixed rank, the angular multipliers are smooth on the punctured domain and bounded with rank-dependent constants. Their Cartesian derivatives are bounded by constants times $x^{-1}$. Hardy makes them multipliers of the physical Dirichlet form domain, exactly as in the polynomial-image theorem. The radial unitary places a physical form vector and its fixed angular multiplier in radial $H^1$ with zero endpoint trace; the centrifugal term controls the origin on a ball. Smooth radial truncation away from zero and physical core approximation therefore justify (14)–(15), and form closure removes the truncation. No rank-uniform estimate is needed for this fixed-rank domain argument. The uniform estimates are precisely (10)–(13) and their polynomial-weighted versions.

## Pointwise consequence and remaining target

The norm observation (5) follows directly from the spectral calculus of the Hermitian multiplication operator $\mathcal C$. Since $V\ge0$ and $f\ge-4\sqrt2I$, the same commuting calculus also gives

$$
\|f_+\Pi_\eta\|
+\|(2x^3V-4\sqrt2)_+\Pi_\eta\|
\le C_{E_0}(\eta+h^{3/2})^{1/4}.
\tag{20}
$$

Thus the full true low packet concentrates near the joint relation $f=-2x^3V$, with negligible positive Yukawa part. The estimate is valid without differentiating this joint spectral projection.

The relation is a necessary constraint on the actual low packet, not a proof that the pointwise relation has no physical solutions. It does not separately bound $\delta a_\alpha u$ or $\delta b_\alpha u$, count the remaining coupled angular states, preserve the original mass window under polynomial multiplication, or construct an exact positive spectral atom. For the scalar radial exclusion implied by free/potential charge balance, see the separate [balanced core barrier](core-balanced-barrier.md).

## Forty-fourth-batch continuation

The forty-fourth-batch [constraint-image theorem](core-constraint-image.md) retains the small whole-packet norm in the exact matrix identity. At mass energy it improves every fixed weighted constraint norm to $O(h^{7/16})$ and gives image form energy $O(h^{7/4})$, for the native Dirichlet and compactly observed actual global packets. It does not close separate centered norms or the coupled count.
