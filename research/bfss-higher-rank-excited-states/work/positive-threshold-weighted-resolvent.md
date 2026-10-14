# Positive threshold weighted resolvent

Date: 2026-10-14. Batch 041. Status: an exact physical resolvent factorization and energy identities give a pole-subtracted weighted limiting absorption principle at a positive threshold in a fixed finite high ordinary sector. The subtraction is the true orthogonal eigenprojection. The regular remainder has an explicit continuous boundary value on each side of the physical spectrum. These deductions await independent review; they do not construct or exclude a positive BFSS eigenvector.

The unit [ENTRY.md](../ENTRY.md) was read in full. The analytic input is the actual weighted reference inverse and radiation-free reconstruction in [threshold conormal response](threshold-conormal-response.md). The physical finite matching chart is the one constructed in [finite core radiation matrix](finite-core-radiation-matrix.md). The argument below uses their established estimates without a new source check or an assumption of analytic continuation.

## Result

Fix one finite ordinary Spin(9) reducing sum with third row greater than four, with either conjugation sign. All operators in this note act on that physical Hilbert space. Fix a positive threshold $\tau$ and a weight

$$
1<s<\frac54,\qquad
\mathcal H_{\pm s}=\{u:\rho^{\pm s}u\in L^2\},
\qquad \rho=(1+|X|^2)^{1/2}.
\tag{1}
$$

Use a single interface, finite interior spectral window and finite boundary chart in a neighborhood of $\tau$. Retain every admitted child eigenspace at every threshold in that neighborhood, with its full multiplicity; retain all lower admitted levels needed for the same exterior construction. A threshold channel remains present when it is closed and at its opening. Only its radiation coordinate is zero there.

Let $P_\tau$ be the orthogonal projection onto $\ker(H-\tau)$ in this sector, and put $Q_\tau=I-P_\tau$. Then, after shrinking the neighborhood, the physical resolvent has the form

$$
\boxed{
(H-z)^{-1}=-\frac{P_\tau}{z-\tau}+\mathcal R_{\rm reg}(z),
\qquad
\mathcal R_{\rm reg}(z)=Q_\tau(H-z)^{-1}Q_\tau.
}
\tag{2}
$$

The regular term is uniformly bounded from $\mathcal H_s$ to $\mathcal H_{-s}$ and extends in that operator norm to each closed half-neighborhood, including its real boundary through $\tau$. In particular,

$$
\boxed{
\lim_{\substack{z\to\tau\\ \pm\operatorname{Im}z>0}}
\left[(H-z)^{-1}+\frac{P_\tau}{z-\tau}\right]
=\mathcal R_{\rm reg}^{\pm}(\tau)
\quad\text{in }\mathcal B(\mathcal H_s,\mathcal H_{-s}).
}
\tag{3}
$$

The approach in (3) need not be nontangential. Formula (19) below gives the exact regular family and its limit. At an internal threshold the two signs generally give different regular limits because lower channels are open. The claim is separate continuity of the incoming and outgoing families through the threshold, not a single continuation across the continuous spectrum.

If $P_\tau=0$, the full resolvent has the stated bounded, norm-continuous limiting absorption principle. If $P_\tau\ne0$, its only unbounded term in these weighted spaces is the simple physical eigenpole in (2). No additional threshold-resonance singularity occurs in this chart and weight range.

## Physical reference and source domain

Write $\mathscr V$ for the fixed finite coordinate space and

$$
Ju=(P_L\operatorname{tr}_\Sigma u,P_Zu_{\rm int}),
\qquad
\mathscr D_0=\ker J\cap D(q_H).
\tag{4}
$$

Here $Z$ is the whole fixed retained interior window, not merely the interior eigenspace at $\tau$. Let $H_0$ be the self-adjoint operator of the restricted physical form on $\mathscr H_0=(Z\text{ extended by zero})^\perp$, and let $P_0$ denote the orthogonal projection onto $\mathscr H_0$. Extend its resolvent to the full space by

$$
B_0(z)=\iota_0(H_0-z)^{-1}P_0,
\tag{5}
$$

where $\iota_0$ is the natural inclusion. The threshold conormal response construction proves that $B_0(z)$ is uniformly bounded and norm-continuous from $\mathcal H_s$ to $\mathcal H_{-s}$ on each closed half-neighborhood. The same construction controls the required local physical form norm. This is an actual reference operator inverse including the complementary reconstruction and the coercive high-boundary inverse.

For $\operatorname{Im}z\ne0$, let $\Psi_z:\mathscr V\to D(q_H)$ be the fixed-coordinate Poisson map, characterized by

$$
J\Psi_zx=x,
\qquad
q_H(v,\Psi_zx)-z\langle v,\Psi_zx\rangle=0
\quad(v\in\mathscr D_0).
\tag{6}
$$

The inner product is antilinear in its first argument. All full-space form statements use the original physical form domain; no exterior fiber projection is extended by zero across the interface.

One can choose a fixed compactly supported lift $L:\mathscr V\to D(H)$ with $JL=I$. Indeed, smooth compact collar extensions realize the finite smooth boundary coordinates; finitely many smooth interior test functions then adjust the $Z$ coordinates. Their overlap map onto $Z$ is surjective by density and finite dimensionality. These choices can be made in the reducing sum by the symmetry projections. Consequently

$$
\Psi_z=L-B_0(z)(H-z)L.
\tag{7}
$$

The source $(H-z)L$ lies in every fixed weighted $L^2$ space, with compact support. Thus (7) proves the operator-norm continuity of $\Psi_z:\mathscr V\to\mathcal H_{-s}$ directly from that of $B_0(z)$. It also avoids inferring Poisson continuity from an unweighted estimate on unrestricted boundary data.

Define the matching matrix by

$$
\langle y,M(z)x\rangle
=q_H(Ly,\Psi_zx)-z\langle Ly,\Psi_zx\rangle.
\tag{8}
$$

The value does not depend on the lift: a change of lift belongs to $\mathscr D_0$. Since $Ly\in D(H)$, the right side can also be evaluated as $\langle(H-\bar z)Ly,\Psi_zx\rangle$. This proves the finite-matrix continuity from (7). Self-adjointness gives $M(\bar z)=M(z)^*$ and $B_0(\bar z)^*=B_0(z)$, with the latter interpreted also in weighted duality.

For nonreal $z$, $M(z)$ is invertible. Otherwise its Poisson reconstruction would be a nonzero vector in $\ker(H-z)$: equation (8) removes the finite defects, and (6) already removes all zero-coordinate defects. Self-adjointness excludes that vector.

For $f\in L^2$, put $u_0=B_0(z)f$. Testing the full source equation against $\Psi_{\bar z}y$ gives $q_H(\Psi_{\bar z}y,u_0)-z\langle\Psi_{\bar z}y,u_0\rangle=0$, since $u_0\in\mathscr D_0$. The remaining coordinate is therefore $x=M(z)^{-1}\Psi_{\bar z}^*f$. This proves the exact Krein factorization, including its sign,

$$
\boxed{
(H-z)^{-1}=B_0(z)+\Psi_zM(z)^{-1}\Psi_{\bar z}^*.
}
\tag{9}
$$

Initially (9) is an equality on $L^2$ for nonreal $z$. On $\mathcal H_s$, the last factor is the dual map $\Psi_{\bar z}^*:\mathcal H_s\to\mathscr V$ of $\Psi_{\bar z}:\mathscr V\to\mathcal H_{-s}$. Thus every term in (9) also has a precise weighted interpretation. Incoming factors, rather than a second outgoing factor, occur in that source dual.

## Genuine kernel and exact energy identity

At the real threshold, the finite optical identity is

$$
M^+(\tau)=A(\tau)-iT(\tau)^*T(\tau),
\qquad A(\tau)=A(\tau)^*.
\tag{10}
$$

Hence

$$
K:=\ker M^+(\tau)=\ker M^-(\tau)
=\ker A(\tau)\cap\ker T(\tau),
\qquad M^-(\tau)=M^+(\tau)^*.
\tag{11}
$$

The established reconstruction makes every member of $K$ an actual eigenvector. Zero outgoing radiation permits the threshold and open-channel weighted bootstrap; the complete field lies in $\mathcal H_q$ for every $q<5/2$. Matching removes the interface source, and local elliptic regularity and the self-adjoint maximal domain put it in $D(H)$. Conversely every eigenvector is reconstructed from its unique coordinate in $K$.

Define

$$
U=\Psi_\tau^+|_K=\Psi_\tau^-|_K,
\qquad G=U^*U>0,
\qquad P_\tau=UG^{-1}U^*.
\tag{12}
$$

Here $U:K\to\mathcal H_s$ is bounded, and its range is the entire physical eigenspace in the fixed sector. Thus (12) is the true orthogonal eigenprojection with all multiplicities. It is not a coordinate projection or a norm of retained channel coefficients. The formula also shows that $P_\tau$ and $Q_\tau$ are bounded on both $\mathcal H_s$ and $\mathcal H_{-s}$.

Put $\delta=z-\tau$, and decompose the finite coordinate space as $K\oplus K^\perp$. Let $Q_c$ be the coordinate projection onto $K^\perp$, and write

$$
Y_z=\Psi_z|_{K^\perp},
\qquad F(z)=Q_cM(z)|_{K^\perp}.
\tag{13}
$$

Because $K$ is both the right and left kernel at $\tau$, the finite block $F^\pm(\tau)$ is invertible. It remains invertible in a sufficiently small closed half-neighborhood by continuity.

The reference equation, tested on $\mathscr D_0$, gives $\Psi_z|_K=U+\delta B_0(z)U$. Testing against an actual eigenvector gives the full row identity; using the reflected Poisson solution as a row gives the full column identity. Together they yield the exact formulas

$$
\boxed{\begin{aligned}
\Psi_z|_K&=U+\delta B_0(z)U,\\
M_{KK}(z)&=-\delta G-\delta^2U^*B_0(z)U,\\
M_{KQ_c}(z)&=-\delta U^*Y_z,\\
M_{Q_cK}(z)&=-\delta Y_{\bar z}^*U.
\end{aligned}}
\tag{14}
$$

For example, using $Ux$ as the coordinate lift for a row $x\in K$ gives $\langle x,M(z)y\rangle=-\delta\langle Ux,\Psi_zy\rangle$. For a column $x\in K$, the difference $\Psi_zx-Ux$ has zero coordinate, so pairing it against $\Psi_{\bar z}y$ in the form $q_H-z$ gives zero; the remaining term is $-\delta\langle\Psi_{\bar z}y,Ux\rangle$. All boundary limits in (14) are legitimate because $U\in\mathcal H_s$. These are exact identities, not derivatives of an energy-dependent radiation kernel.

## Exact regular part

Introduce the bounded continuous family

$$
\mathcal E(z)=B_0(z)+Y_zF(z)^{-1}Y_{\bar z}^*.
\tag{15}
$$

It maps $\mathcal H_s$ to $\mathcal H_{-s}$. Every composition below is well-defined: $U$ maps into $\mathcal H_s$, while $U^*$ acts on $\mathcal H_{-s}$ by weighted duality. The Schur matrix of $M(z)$ on $K$ is, by (14),

$$
S_K(z)=-\delta\bigl[G+\delta U^*\mathcal E(z)U\bigr].
\tag{16}
$$

The bracket has a uniformly bounded inverse near $\tau$, since $G>0$ and $\mathcal E(z)$ is uniformly bounded. The effective Poisson factors after the $K^\perp$ elimination are $U+\delta\mathcal E(z)U$ and $U^*+\delta U^*\mathcal E(z)$. Thus (9) becomes the exact identity

$$
(H-z)^{-1}
=\mathcal E(z)-\delta^{-1}
\bigl[U+\delta\mathcal E(z)U\bigr]
\bigl[G+\delta U^*\mathcal E(z)U\bigr]^{-1}
\bigl[U^*+\delta U^*\mathcal E(z)\bigr].
\tag{17}
$$

The bounded remainder requires more than knowing the leading Schur derivative: the exact first-order Poisson terms in (14) remove the apparent mixed singular terms. To see their cancellation explicitly, set $V=UG^{-1/2}$, so $V^*V=I$ and $VV^*=P_\tau$. Expanding (17) in the physical decomposition $P_\tau\oplus Q_\tau$ gives a $P_\tau P_\tau$ block equal to $-P_\tau/\delta$, zero mixed blocks, and

$$
\boxed{\begin{aligned}
\mathcal R_{\rm reg}(z)
={}&Q_\tau\mathcal E(z)Q_\tau\\
&-\delta Q_\tau\mathcal E(z)U
\bigl[G+\delta U^*\mathcal E(z)U\bigr]^{-1}
U^*\mathcal E(z)Q_\tau.
\end{aligned}}
\tag{18}
$$

This proves the projected identity in (2) directly, as also follows from the spectral projection commuting with $H$. It gives the promised finite explicit description of the limit:

$$
\boxed{\begin{aligned}
\mathcal R_{\rm reg}^{\pm}(\tau)
&=Q_\tau\mathcal E^{\pm}(\tau)Q_\tau,\\
\mathcal E^{\pm}(\tau)
&=B_0^{\pm}(\tau)
+Y_\tau^{\pm}[F^{\pm}(\tau)]^{-1}(Y_\tau^{\mp})^*.
\end{aligned}}
\tag{19}
$$

In particular, for the relevant sign and a fixed local constant $C$,

$$
\|\mathcal R_{\rm reg}(z)-\mathcal R_{\rm reg}^{\pm}(\tau)\|
\le C\|\mathcal E(z)-\mathcal E^{\pm}(\tau)\|+C|z-\tau|.
\tag{20}
$$

All norms in (20) are from $\mathcal H_s$ to $\mathcal H_{-s}$. This proves norm continuity, not merely a bounded remainder. No derivative of $\mathcal E$, $F$, or an opening radiation row is needed. If $K=0$, omit the $U,G$ terms: $F=M$, $\mathcal E=(H-z)^{-1}$, and the same bounded continuous conclusion follows directly from (9).

The finite matrices and maps in (19) are exact but have not been numerically evaluated. The value is independent of the choice of matching chart because (18) equals the physical projected resolvent. Incoming and outgoing regular values are weighted adjoints. A common two-sided value at $\tau$ would additionally require $Q_\tau[\mathcal E^+(\tau)-\mathcal E^-(\tau)]Q_\tau=0$; that equality is not asserted at an internal threshold.

## Singularity criterion and scope

If $K=0$, continuity and invertibility of $M^\pm(\tau)$ give a uniform bound for the full physical resolvent in a closed half-neighborhood. If $K\ne0$, choose a nonzero $f\in\operatorname{Ran}U\subset\mathcal H_s$. The spectral identity $(H-z)^{-1}f=-f/(z-\tau)$ then gives

$$
\|(H-z)^{-1}\|_{\mathcal H_s\to\mathcal H_{-s}}
\ge\frac{\|f\|_{-s}}{|z-\tau|\,\|f\|_s}.
\tag{21}
$$

Together with (18), this proves that failure of local weighted boundedness at $\tau$ occurs if and only if $\tau$ is a genuine eigenvalue in the fixed sector. In that case the unbounded contribution has exactly the physical residue $-P_\tau$ and rank $\dim\ker(H-\tau)$.

There is no separate outgoing non-$L^2$ nullspace hidden by the finite reduction. Every homogeneous outgoing weighted solution admitted by the exterior construction has a finite matching coordinate. Its vanishing conormal defect puts that coordinate in $\ker M^+(\tau)$; the optical identity removes open radiation; the actual weighted bootstrap then puts the complete solution in $L^2$ and $D(H)$. This is the reason a resonance term is absent here. It does not assert the absence of arbitrary formal growing threshold solutions outside the stipulated weighted outgoing class.

For $f\in\mathcal H_s$ with $P_\tau f=0$, equation (18) supplies the bounded projected limiting absorption solution at the threshold. In local distributional form it satisfies $(H-\tau)\mathcal R_{\rm reg}^{\pm}(\tau)f=f$ and $P_\tau\mathcal R_{\rm reg}^{\pm}(\tau)f=0$. For a general source the right side of the differential equation is $Q_\tau f$. These statements follow by passing to the limit in $(H-z)\mathcal R_{\rm reg}(z)=Q_\tau$; compactly supported physical tests are sufficient, and the established local form bounds give the same identity in the local weak domain.

Every statement is local in energy and restricted to the specified finite ordinary sum with third row greater than four. No angular-uniform norm, assertion for the complete low-row sector, or determination of $K$ follows. The result is a pole plus a continuous weighted physical remainder, not a meromorphic Laurent expansion or a continuation through the physical spectral cut. The actual $O(r^{-5/2})$ exterior interaction is used only through the established reference estimate and radiation-free decay. Positive-eigenvalue existence, absence and unboundedness remain unresolved by this argument.
