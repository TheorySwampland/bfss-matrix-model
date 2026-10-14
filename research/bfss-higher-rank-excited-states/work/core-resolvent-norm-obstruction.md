# Core resolvent norm obstruction

Date: 2026-10-14. Batch: 042. Status: a quantitative consequence of the actual child threshold mesh and the fixed-profile quartic transfer. The derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. The original positive-point-spectrum question remains unresolved.

The [previous core reduction](core-deformed-resonance-obstruction.md) states a sufficient scalar pole-count test using the norm of a continued background inverse. The [child operator quasimode](su2-fixed-tail-operator-quasimode.md) already obstructs the proposed large circles by their intersection with child rays. The new point is that making these circles smaller does not rescue that norm test for the present fixed-profile core. The same thresholds force a background resolvent norm too large for the available coupling scale.

## Sector assumption

Fix a sufficiently small distortion angle $\theta>0$, and put $\varphi=2\theta\in(0,\pi/2)$. Let $\mathcal H_*$ be a physical reducing sector of the SU(3) Hamiltonian, with its finite rotational carrier removed when appropriate. Assume its actual distorted Fredholm essential set contains

$$
\mathcal T+e^{-i\varphi}[0,\infty),
\qquad
\operatorname{dist}(T,\mathcal T)\le C T^{-1/2}
\quad(T\ge T_0),
\tag{1}
$$

where $\mathcal T$ consists of admitted genuine positive SU(2) child energies. The inclusion, not equality with the full essential set, is sufficient. In particular every additional child resonance or breakup channel may be retained.

The unrestricted physical sector satisfies (1) by the actual global Fredholm theorem and the child mesh. The [signed-channel calculation](signed-child-threshold-mesh.md) proves this input separately for the core sector $(6,6,6,0)$ with sign minus, including essential-ray singular sequences in its actual multiplicity space. The conclusions below therefore apply to the original signed core background. Its admission uses the new occupation-four, odd-first-row child family; the original occupation-two family had only the opposite parent sign.

Write the original energy scale and normalized Hamiltonian as

$$
E=h^{-4/3},\qquad P_h=E^{-1}H_3
\tag{2}
$$

with the physical spatial scaling understood. Use the compactly adjusted deformation from the previous core note, equal to the identity on a fixed neighborhood of the core support. Its normalized essential set $\Sigma_{h,*}$ therefore contains

$$
E^{-1}\mathcal T+e^{-i\varphi}[0,\infty).
\tag{3}
$$

All statements are for this fixed angle; no angle tending to zero with $h$ is needed.

## Mesh inside the outgoing wedge

Let $z=x+iy$, with $y\le0$, and define the intercept of its backward ray by

$$
p_0(z)=x+y\cot\varphi.
\tag{4}
$$

Fix $c>0$ and restrict to $p_0(z)\ge c$. This lies inside the outgoing wedge above the ray from zero. It is not the entire lower half-plane. Applying (1) at $Ep_0(z)$ gives $p\in\mathcal T$ with

$$
|p/E-p_0(z)|\le C E^{-3/2}p_0(z)^{-1/2}
\le C_c h^2.
\tag{5}
$$

The parameter $t=-y/\sin\varphi$ is nonnegative, and

$$
q=p/E+e^{-i\varphi}t\in\Sigma_{h,*},
\qquad \operatorname{Im}q=y,
\qquad \operatorname{Re}q-x=p/E-p_0(z).
$$

Consequently

$$
\boxed{
\operatorname{dist}(z,\Sigma_{h,*})\le C_c h^2,
\qquad y\le0,\quad x+y\cot\varphi\ge c.
}
\tag{6}
$$

Thus the mesh also constrains off-axis centers inside this part of the wedge. It gives no such conclusion below the zero-threshold ray. In original energy, the distance in (6) is $O(E^{-1/2})$ on the corresponding fixed scaled region.

If a disk centered at such a $z$ has radius greater than $C_c h^2$, it contains a point of an essential ray. That ray continues to infinity and must cross the disk's boundary. Hence its circle cannot be wholly contained in the actual Fredholm set. This observation does not require its threshold origin to lie inside the disk.

For a real center $x_h\in[c_1,c_2]\Subset(0,\infty)$, a simpler version uses the threshold itself. There is $p_h\in\mathcal T$ with $|p_h/E-x_h|\le C h^2$. If a circle $|z-x_h|=r_h$ avoids the essential set, necessarily

$$
\boxed{r_h\le C h^2.}
\tag{7}
$$

If equality puts a threshold on its boundary it is not admissible either. The weak necessary bound (7) is all that is used below. It does not assert that an admissible circle of that radius exists: other thresholds, child resonance rays or parent poles can obstruct it.

## Background inverse lower bound

Let $u_h$ be the normalized compact physical core, and set

$$
\lambda_h=\langle u_h,P_hu_h\rangle,\qquad
v_h=(P_h-\lambda_h)u_h,\qquad \delta_h=\|v_h\|.
$$

The actual deformed operator has the block realization

$$
\widehat P_{h,\theta}=
\begin{pmatrix}\lambda_h&v_h^*\\v_h&B_{h,\theta}\end{pmatrix}.
\tag{8}
$$

The core and its coupling vector lie in the identity region of the deformation. Both row and column in (8) are therefore the physical ones. Removing the two off-diagonal blocks is a bounded finite-rank perturbation. The finite scalar summand does not affect Fredholm essential spectrum, so $B_{h,\theta}$ has the same essential set as $\widehat P_{h,\theta}$.

For any closed operator $A$ and $z\in\rho(A)$, the resolvent identity and its Neumann series imply

$$
\|(A-z)^{-1}\|\ge\frac1{\operatorname{dist}(z,\sigma(A))}.
\tag{9}
$$

Indeed, the disk of radius $\|(A-z)^{-1}\|^{-1}$ is contained in $\rho(A)$. Equation (9) is a lower bound valid also for nonnormal operators; no inverse-distance upper bound is asserted. Combining (6), (8) and (9) proves

$$
\boxed{
\|(B_{h,\theta}-z)^{-1}\|\ge c_c h^{-2},
\qquad z\in\rho(B_{h,\theta}),\quad
\operatorname{Im}z\le0,\quad p_0(z)\ge c.
}
\tag{10}
$$

The same lower bound holds for the full inverse wherever it exists. It is caused by the admitted child spectrum and does not depend on whether a parent or background pole is nearby. If the inverse fails to exist, it cannot satisfy the proposed norm test in the first place.

## Fixed-profile coupling scale

Fix one normalized nonzero compact smooth equivariant profile $\phi$ in the inherited normal domain. The [weighted quartic transfer](weighted-quartic-core-operator.md#finite-profile-transfer) gives, for each fixed real $k$,

$$
(P_h-1-h^{4/3}k)u_h
=h^{4/3}\mathcal T_h[(\mathcal K_4-k)\phi]+o(h^{4/3}),
\tag{11}
$$

where $u_h$ is normalized and the leading transfer preserves inner products asymptotically. Its leading coefficient is $\phi$. Taking the inner product against $u_h$ gives

$$
\lambda_h=1+h^{4/3}k_\phi+o(h^{4/3}),
\qquad k_\phi=\langle\phi,\mathcal K_4\phi\rangle\in\mathbb R.
\tag{12}
$$

Subtract (12) in (11) and use the same norm-preserving transfer. Then

$$
\boxed{
\delta_h=h^{4/3}(d_\phi+o(1)),\qquad
d_\phi=\| (\mathcal K_4-k_\phi)\phi\|>0.
}
\tag{13}
$$

The strict inequality follows from the [fixed-support residual floor](characteristic-normal-profile.md#compactness-and-uniqueness). Equivalently, equality would make the nonzero compactly supported $\phi$ an exact real eigenfunction of the analytic scalar-principal normal system, which that argument excludes. No self-adjoint extension of the normal operator is chosen. The number $d_\phi$ may depend on the fixed profile and its support; it is not asserted uniform over escaping profiles.

Thus the current unfiltered fixed-profile construction has an actual two-sided residual scale, not merely an $O(h^{4/3})$ upper bound. The conclusion concerns this recomputed operator coupling. It is not a lower bound on the earlier filtered-core measure mass or on the on-shell radiation width.

## Failure of the circular norm test

The scalar Schur function from (8) is

$$
F_h(z)=\lambda_h-z-\langle v_h,(B_{h,\theta}-z)^{-1}v_h\rangle.
\tag{14}
$$

The norm-majorant sufficient condition on a circle centered at $\lambda_h$ was

$$
\delta_h^2\sup_{|z-\lambda_h|=r_h}
\|(B_{h,\theta}-z)^{-1}\|<r_h.
\tag{15}
$$

Suppose first that its circle and interior meet the required Fredholm continuation domain and both inverses exist on the circle. Since $\lambda_h\to1$, (7) forces $r_h\le C h^2$. At its bottom $z_h=\lambda_h-ir_h$, the intercept satisfies $p_0(z_h)\ge1/2$ for small $h$. Equations (10) and (13) then give

$$
\delta_h^2\sup_{|z-\lambda_h|=r_h}
\|(B_{h,\theta}-z)^{-1}\|
\ge c_\phi h^{8/3}h^{-2}=c_\phi h^{2/3}.
$$

In particular,

$$
\boxed{
\frac{\delta_h^2}{r_h}
\sup_{|z-\lambda_h|=r_h}
\|(B_{h,\theta}-z)^{-1}\|
\ge c_\phi h^{-4/3}\longrightarrow\infty.
}
\tag{16}
$$

Condition (15) therefore fails for every geometrically admissible real-centered circle at small $h$. Larger circles fail the geometric condition itself. This is an obstruction to the specified actual norm-majorant argument, rather than an unevaluated upper-bound request.

In original energy units the same comparison is transparent: the fixed-profile coupling norm tends to the positive constant $d_\phi$, the circle radius is at most $CE^{-1/2}$, and the continued background inverse has norm at least $cE^{1/2}$ at its lower point. The norm-majorant divided by the radius is therefore at least a positive constant times $E$.

The same proof applies to circles centered at any real $x_h\to1$ used to count the core, including a scalar conservative center. The comparison with $\lambda_h-z$ then needs $r_h>|x_h-\lambda_h|$ and uses the smaller right side $r_h-|x_h-\lambda_h|$. Replacing it by $r_h$ only weakens the requirement, and (16) already contradicts that weaker requirement.

More generally, for an alternative core whose actual coupling norm is $\delta_h$, the combination of geometric clearance and the lower bound (10) makes

$$
\delta_h=O(h^2)
\tag{17}
$$

a necessary scale for this norm-majorant test, with an appropriate sufficiently small constant still needed. In particular, a varying-profile normal construction that merely improves $h^{4/3}$ to $o(h^{4/3})$ need not reach this scale. Neither (17) nor a small residual suffices without a suitable contour and the actual inverse upper bound.

## What remains possible

The lower bound (10) does not imply a lower bound for the source pairing in (14). A large inverse norm can come from vectors nearly orthogonal to $v_h$. The source-specific inequality

$$
\sup_{z\in\Gamma}
|\langle v_h,(B_{h,\theta}-z)^{-1}v_h\rangle|
<\inf_{z\in\Gamma}|\lambda_h-z|
\tag{18}
$$

is not excluded here. It would require actual control of the continued response to this compact source. Nor is the on-shell width determined by (13).

Thin noncircular contours, a different threshold continuation surface, a substantially improved profile, and an exact radiation/conormal mechanism remain separate possibilities. The present argument neither excludes actual resonances nor proves that a resonance exists. It also leaves the original exact real point-spectrum question open.
