# Compact-child balanced chart

Date: 2026-10-14. Batch: 037. Status: a concrete geometry and kinetic-form derivation for a fixed compact child and a fixed physical fast tube. The [entry](../ENTRY.md) was read in full. The deformation is intrinsic and preserves the unreduced SU(2) child. The full potential and fermion assembly is in [compact-child balanced form](compact-child-balanced-form.md).

## Statement

Use physical coordinates with $\hbar=1$. Write the SU(3) binary decomposition as

$$
X_i=C_i+B_i+Y_i,\qquad
C_i=\frac{c_i}{3}(P-2Q),\qquad
r=|c|,\qquad e=c/r,
\tag{1}
$$

where $Q$ is the singleton projector, $P=1-Q$, $B_i=PB_iP$ is traceless in the rank-two block, and $Y_i$ is off block. The intrinsic slice condition is $\sum_i c_iY_i=0$. Fix $K<\infty$ and work on

$$
r>R_0,\qquad |B|<K,\qquad |Y|<K.
\tag{2}
$$

The larger fixed bounds required by a small deformation are understood. For sufficiently large $R_0=R_0(K)$ there is a gauge- and Spin(9)-equivariant real-analytic local flow

$$
\Phi_s(X)=e^s(C+B)+e^{-s/2}Y.
\tag{3}
$$

It leaves $Q$ and $e$ unchanged. It is holomorphic in $s$ on a fixed complex disk, is uniformly near the identity in differential norm for small $s$, and requires no inverse child gap.

Let $T_{\rm phys}(s)$ be the pullback of the actual physical kinetic operator by the real unitary flow, including the exact orbit density, followed by its holomorphic continuation. Let

$$
T_{\rm s}=T_B+T_C^{\rm hor},\qquad
T_{\rm f}=\frac12|p_Y|^2,\qquad
H_{\rm f}=T_{\rm f}+\frac12r^2|Y|^2+rF_e\ge0,
\qquad q_* = T_{\rm s}+H_{\rm f}.
\tag{4}
$$

The center metric is the trace metric; for (1) it is $(2/3)|dc|^2$. The horizontal derivative in $T_C^{\rm hor}$ is the canonical metric connection on the bundle $e^\perp\otimes\mathfrak n$. The finite matrix $F_e$ has uniformly bounded norm. All forms initially act on the smooth compact physical core in (2).

The precise kinetic identity is anchored at the actual undeformed operator:

$$
\boxed{
T_{\rm phys}(s)
=T_{\rm phys}(0)
\quad +(e^{-2s}-1)T_{\rm s}
\quad +(e^s-1)T_{\rm f}
\quad +\mathcal E_s,
\qquad \mathcal E_0=0.
}
\tag{5}
$$

For $|s|\le s_0$, its remainder obeys the stronger estimate

$$
\boxed{
|\mathcal E_s[u,u]|
\le C_K|s|
\left(R_0^{-2}q_*[u]+R_0^{-1}\|u\|^2\right).
}
\tag{6}
$$

In particular it has the requested uniform bound $C_K|s|(q_*[u]+\|u\|^2)$. The associated sesquilinear estimate follows with the product of the two corresponding form norms. The principal fast metric error is $O_K(r^{-2})$ in the intrinsic horizontal representation. A raw local center derivative has an $O_K(r^{-1})$ mixed coefficient and still gives the weaker uniform estimate.

The anchoring in (5) is necessary: the actual metric at $s=0$ is not the product metric. Moreover, the separate positive terms $T_{\rm phys}(s)$ and $T_{\rm f}$ need not be finite on the whole $q_*$ domain. Identity (5) is first a core identity; the remainder extends to that domain. The balanced full Hamiltonian must be assembled before closure.

## Intrinsic coordinate

For a Hermitian trace-zero tuple $X$, maximize

$$
\mathcal F_X(Q)=\sum_i\bigl(\operatorname{tr}(QX_i)\bigr)^2
\tag{7}
$$

over rank-one projectors. At a scalar binary tuple the singleton is the unique maximizer. Its Hessian on $\mathbb{CP}^2$ is negative definite with size comparable with $r^2$. On $|B|,|Y|\le K$, division by $r$ puts the tuple in a uniformly small neighborhood of the scalar cone as $r\to\infty$. The analytic implicit-function theorem, together with the strict maximum away from that neighborhood, therefore gives a unique real-analytic $Q(X)$. This is the intrinsic construction in [positive-energy projection](positive-energy-projection.md#intrinsic-su3-slice), now restricted to the fixed compact child.

The functional (7) is invariant under spatial rotation and covariant under gauge conjugation. Thus its maximizing projector has those same properties. Define

$$
c_i=-\frac32\operatorname{tr}(QX_i),\qquad
b_i=PX_iP+QX_iQ=C_i+B_i,\qquad
Y_i=PX_iQ+QX_iP.
\tag{8}
$$

Its stationarity equation is exactly $\sum_i c_iY_i=0$. Conversely, near the scalar cone this stationary projector is the unique maximizer. The associated bundle coordinates $(Q,c,B,Y)$ are therefore genuine analytic coordinates, rather than coordinates obtained by diagonalizing the child.

Under (3),

$$
\sum_i c_{s,i}Y_{s,i}
=e^{s/2}\sum_i c_iY_i=0.
\tag{9}
$$

For real sufficiently small $s$, the same $Q$ remains the unique maximizer. Hence $Q(\Phi_sX)=Q(X)$, $e(\Phi_sX)=e(X)$, and $\Phi_s\Phi_t=\Phi_{s+t}$ whenever both sides stay in the tube. Its vector field is

$$
\mathcal V(X)=X-\frac32Y(X).
\tag{10}
$$

The defining expressions have analytic continuations in the real coordinates. Along the flow, their dependence on $s$ is through $e^s$ and $e^{-s/2}$. For complex $s$, the radial square root is continued from the positive real branch, so $r_s=e^sr$ and $e_s=e$. No complex absolute value is used.

The normalized implicit-function estimate gives $\|dQ\|\le C/r$. Consequently $db$ and $dY$ are uniformly bounded in ambient norm on the compact-child tube. Equation (3) then gives $\|d\Phi_s-1\|\le C_K|s|$ for a fixed small disk. The deformation is near the identity in this differential sense; its center displacement itself can have size $|s|r$.

## Chart transition

Choose analytic local gauge sections $g_\alpha(Q)$ and analytic orthonormal frames $L_\beta(e)$ of $e^\perp$. The local coordinate is $Y=L_\beta(e)y$, with $32$ real components in $y$. Gauge transitions lie in $S(U(2)\times U(1))$ and depend only on $Q$. Spatial frame transitions are orthogonal and depend only on $e$.

Both $Q$ and $e$ are fixed by (3). These transitions therefore commute exactly with the weights $e^s$ on $B,c$ and $e^{-s/2}$ on $y$. This proves global compatibility without a global normal frame. The fermionic factor transforms by the usual finite gauge and Spin(9) representations; the coordinate flow does not rotate it separately.

The fast fiber used here is normal to the scalar binary stratum. For a nonscalar child it is generally only transverse to the full gauge orbit through $C+B$. It is not asserted to be its metric-normal space. The distinction is recorded by the nonzero block $\mathsf D$ below.

No child eigenbasis is chosen. Residual SU(2) equivariance is retained on all $27$ real child coordinates, so child stabilizer changes and collisions do not affect the construction.

## Exact kinetic differential

Use the exact physical differential from [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md). In the ambient orthogonal slow, transverse, and longitudinal decomposition, its matrix is

$$
M=
\begin{pmatrix}
1&0&\mathcal A\\
C_t&1&\mathsf D\\
C_\ell&0&\mathsf K
\end{pmatrix},
\quad
\mathcal Aw=[w,Y],\quad
\mathsf Kw=[w,b_e],\quad
\mathsf Dw=\Pi_{e^\perp}[w,b].
\tag{11}
$$

Here $C_t=(L^*dL)y$ and $C_\ell\delta c=-r^{-1}\sum_iY_i\delta c_i$. Both vanish on child variations. On (2),

$$
\|\mathcal A\|+\|\mathsf D\|\le C_K,\qquad
\|C_t\|+\|C_\ell\|\le C_K/r,\qquad
\|\mathsf K^{-1}\|\le C/r.
\tag{12}
$$

In particular $\mathsf D$ is $O_K(1)$, since the scalar center has no transverse component. Put

$$
\mathsf H=\mathsf K-C_\ell\mathcal A.
\tag{13}
$$

Then $\|\mathsf H^{-1}\|\le C/r$. This inverse uses only the cross-block separation: $\mathsf K$ is the action of $rI_2+B_e$ on the four real off-block gauge directions.

Let $S$ be the finite fermionic gauge generator, with uniformly bounded matrix norm. On a gauge-equivariant state, the exact momentum identities are

$$
\xi_t=p_y,\qquad
\xi_\ell=\mathsf H^{-*}
\left(S-\mathcal A^*p_b-(\mathsf D-C_t\mathcal A)^*p_y\right),
\qquad
\xi_s=p_b-C_t^*p_y-C_\ell^*\xi_\ell.
\tag{14}
$$

The kinetic form before flattening is one half the squared norm of this ambient momentum, integrated against the exact density.

Define the intrinsic horizontal momentum

$$
p_{\rm h}=p_b-C_t^*p_y.
\tag{15}
$$

Its child component is exactly $p_B$. Its center component is the connection derivative for the Euclidean normal bundle. The skew frame connection $L^*dL$ has zero fiber divergence, so each real horizontal derivative is divergence free in the flat local measure. Under a frame change, (15) is the covariant derivative, not a new choice of raw coordinate derivative.

Substitution into (14) cancels the frame-dependent correction in the longitudinal numerator:

$$
\boxed{
\xi_t=p_y,\qquad
\xi_\ell=\mathsf H^{-*}
(S-\mathcal A^*p_{\rm h}-\mathsf D^*p_y),
\qquad
\xi_s=p_{\rm h}-C_\ell^*\xi_\ell.
}
\tag{16}
$$

Write these three rows as $N(p_{\rm h},p_y)+\sigma$. Their coefficient sizes are

$$
\begin{aligned}
N_s&=(1+O_K(r^{-2}),\,O_K(r^{-2})),\\
N_t&=(0,1),\\
N_\ell&=(O_K(r^{-1}),\,O_K(r^{-1})),\\
\sigma_s&=O_K(r^{-2}),\qquad
\sigma_t=0,\qquad
\sigma_\ell=O(r^{-1}).
\end{aligned}
\tag{17}
$$

Consequently the principal metric is $N^*N=1+G$, with every block of $G$ bounded by $C_Kr^{-2}$. The spin first-order coefficients $N^*\sigma$ and spin square are also $O_K(r^{-2})$.

This is the useful improvement from the horizontal derivative. With the raw $p_b$, the term $C_t^*p_y$ instead gives a mixed metric coefficient $O_K(r^{-1})$; it must not be mistaken for an order-one fast error.

## Exact half-density

The orbit density is

$$
j=|\det_{\mathbb R}\mathsf H|.
\tag{18}
$$

Its sign is fixed on the chosen tube. With $\ell=\log j$, the exact determinant formula gives

$$
|\nabla_b\ell|\le C/r,\qquad
|\nabla_y\ell|\le C_K/r^2,\qquad
|\nabla^2_{b,y}\ell|\le C_K/r^2.
\tag{19}
$$

These estimates and their necessary first differentiated coefficient bounds are uniform through child collisions. They follow by differentiating the inverse of $\mathsf H$; there is no internal spectral denominator.

Flatten the measure by $\psi=j^{1/2}f$. A derivative changes to $p+(i/2)d\ell$. The density cross terms with the Hermitian spin multipliers cancel. The scalar density cross terms are integrated by parts, rather than estimated separately as first-order errors. In the horizontal frame the resulting scalar term is

$$
V_j
=\frac18(d\ell)^*N^*N(d\ell)
+\frac14\operatorname{div}_{\rm h,f}(N^*N\,d\ell).
\tag{20}
$$

The divergence is taken in the divergence-free horizontal and fast derivative frame. Formula (20) is just the weighted-form integration by parts; it does not require commuting two horizontal derivatives. Equations (17)–(19) imply $V_j=O_K(r^{-2})$.

Thus the exact flattened kinetic form has the structure

$$
T_{\rm phys}(0)
=T_{\rm s}+T_{\rm f}
\quad +\frac12\langle p,Gp\rangle
\quad +\operatorname{Re}\langle p,\mathcal B\,\cdot\rangle
\quad +\langle\,\cdot,V\,\cdot\rangle,
\quad
p=(p_{\rm h},p_y),
\tag{21}
$$

where $G,\mathcal B,V=O_K(r^{-2})$ in coefficient norm. The real-form notation in (21) stands for its sesquilinear polarization. The scalar and finite matrix lower-order terms have the stated bounds. In particular no density term proportional to $r$ has been introduced.

## Balanced pullback

Set $\lambda=e^s$, $\mu=e^{-s/2}$. In a local flat representation the slow dimension is $36$ and the fast dimension is $32$, so the real unitary pullback is

$$
(D_s\psi)(b,y)=e^{10s}\psi(\lambda b,\mu y).
\tag{22}
$$

In the original density measure its multiplier is

$$
e^{10s}
\left(\frac{j(\lambda b,\mu y)}{j(b,y)}\right)^{1/2}.
\tag{23}
$$

The orbit coordinate is unchanged, but its volume is not discarded: it is exactly the density ratio in (23).

The geometry scales as

$$
\mathcal A_s=\mu\mathcal A,\quad
\mathsf K_s=\lambda\mathsf K,\quad
\mathsf D_s=\lambda\mathsf D,\quad
(C_t)_s=\frac\mu\lambda C_t,\quad
(C_\ell)_s=\frac\mu\lambda C_\ell,
\tag{24}
$$

and hence

$$
\mathsf H_s
=\lambda\left(\mathsf K-e^{-3s}C_\ell\mathcal A\right).
\tag{25}
$$

Since $\|\mathsf K^{-1}C_\ell\mathcal A\|\le C_Kr^{-2}$, the inverse in (25) is a uniformly convergent holomorphic Neumann series on a fixed complex disk for large $R_0$. The determinant and its square root have the corresponding nonvanishing holomorphic branch:

$$
j(\lambda b,\mu y)
=e^{4s}\det_{\mathbb R}\mathsf K\,
\det\left(1-e^{-3s}\mathsf K^{-1}C_\ell\mathcal A\right),
\tag{26}
$$

with the fixed sign convention in (18). This is also a direct check of the half-density continuation.

The real coefficient matrices in (11) are complexified entry by entry. Their real transpose in the momentum formulas continues as a transpose, not as an adjoint involving $\bar s$. Likewise the determinant in (26) means the holomorphic determinant of the complexified real $4\times4$ matrix. The adjoint notation in (14)–(16) describes the original real slice.

Equation (24) makes the horizontal scaling exact:

$$
D_sp_{\rm h}D_s^{-1}=e^{-s}p_{\rm h},
\qquad
D_sp_yD_s^{-1}=e^{s/2}p_y.
\tag{27}
$$

Indeed, the factor $\mu/\lambda$ in $C_t$ cancels the inverse fast factor $\mu^{-1}$. Therefore the leading part of (21) becomes exactly $e^{-2s}T_{\rm s}+e^sT_{\rm f}$.

The remainder coefficients in (21), after (22), remain $O_K(r^{-2})$ on a slightly larger fixed disk and on the enlarged fixed $K$-tube. Their derivatives in $s$ have the same bounds, by (24)–(26), or by Cauchy's estimate on that disk. Subtracting their values at zero proves (5) and

$$
|\mathcal E_s[u,v]|
\le C_K|s|\,a[u]^{1/2}a[v]^{1/2},
\qquad
a[u]=\int r^{-2}
\left(|p_{\rm h}u|^2+|p_yu|^2+|u|^2\right).
\tag{28}
$$

For real $s$ this follows from the unitary pullback. The coefficient formulas extend it holomorphically. Equivalently the continued second-order form is obtained by pairing the momentum expression at $\bar s$ in the first slot with that at $s$ in the second slot. One does not replace analytic coefficients by their complex absolute values.

## Oscillator comparison and form domain

The nonnegative scalar-center fast oscillator gives the fiberwise form inequality

$$
T_{\rm f}\le H_{\rm f}+Cr.
\tag{29}
$$

The negative finite fermion matrix is the sole reason for the $Cr$ term. Multiply (29) by $r^{-2}$, which commutes with all fast operators, and integrate. Since $r\ge R_0$,

$$
a[u]\le C\left(R_0^{-2}q_*[u]+R_0^{-1}\|u\|^2\right).
\tag{30}
$$

Equations (28)–(30) prove (6). This calculation is precisely where the decay of the fast metric error matters: an order-one multiple of $T_{\rm f}$ would leave an uncontrolled $r\|u\|^2$. Here even the weaker $r^{-1}$ coefficient would cost only a bounded scalar term.

Close $q_*$ as the sum of the nonnegative horizontal slow form and the nonnegative direct-integral fast oscillator form. The remainder $\mathcal E_s$ extends continuously to this common form domain and is holomorphic there. The same is true of the undeformed remainder in (21). These assertions concern the combined differences after the integration by parts in (20).

For a fast-vacuum coefficient spread over large $r$, the unrestricted fiber oscillator can have $H_{\rm f}u=0$ while $T_{\rm f}[u]=\infty$. The fixed Dirichlet fast tube has the same domain issue: apply a fixed interior fast cutoff to the Gaussian vacuum and choose a square-integrable center coefficient with divergent first radial moment. The fast cutoff energy decays exponentially in $r$, whereas $T_{\rm f}$ grows like $r$. Thus the combined $q_*$ form can be finite while the separate fast kinetic form is infinite. Neither (29) without its weight nor the separately written kinetic terms in (5) gives a common-domain statement. The full balanced Hamiltonian is first combined on the compact core, where the leading fast kinetic, potential, and fermion terms have the same factor $e^s$. Its extension is the separate full-form argument in the companion note.

## Global compatibility and raw coordinate comparison

The horizontal kinetic form, the oscillator, the density, and the remainder are bundle forms. Their chart transitions are orthogonal or unitary and commute with the balanced weights. Consequently (5) is an intrinsic identity and needs no angular sector projection or chartwise normalization.

A finite angular partition can nevertheless be used to prove estimates in raw coordinates. Its functions depend only on $e$, which is fixed by the flow, and its kinetic IMS cost is $O(r^{-2})\|u\|^2$. The anchored change of that cost is $O(|s|r^{-2})\|u\|^2$. Gauge charts merely describe the same equivariant associated bundle; the exact gauge generator in (14) already accounts for their orbit derivatives.

On each angular chart,

$$
p_b=p_{\rm h}+C_t^*p_y,\qquad
|C_t|\le C_K/r.
\tag{31}
$$

Thus replacing $T_C^{\rm hor}$ by the raw local $T_C$ introduces a mixed coefficient $O_K(r^{-1})$ and a fast diagonal coefficient $O_K(r^{-2})$. Its anchored change is bounded by

$$
C_K|s|\int r^{-1}
\left(|p_bu|^2+|p_yu|^2+|u|^2\right)
\le C_K|s|\left(q_{\rm lead,raw}[u]+\|u\|^2\right),
\tag{32}
$$

where $q_{\rm lead,raw}=T_B+T_C+H_{\rm f}$ is interpreted on that chart. Summing the partition recovers the intrinsic estimate with only the stated scalar IMS cost. No equality of a raw frame derivative with a globally defined product derivative is assumed.

All small denominators in this proof are $\mathsf K^{-1}$ or $\mathsf H_s^{-1}$, controlled by the external binary gap. The result is confined to fixed $|B|,|Y|\le K$ and a small parameter disk. It does not construct a nested child dilation, a complete deformation outside the binary tube, or a global resonance family.
