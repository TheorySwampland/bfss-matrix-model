# Perpendicular flat tube

Date: 2026-10-14. Batch: 041. The unit [ENTRY](../ENTRY.md) was reread fully. This is a new multiplier derivation around the critical cone classified in [perpendicular critical stratum](perpendicular-critical-stratum.md). The corrected rank-three negative transverse Hessian bundle in [perpendicular Gram reduction](perpendicular-gram-reduction.md) is an input. The full finite-Clifford operator is retained throughout.

## Result

Use $y=(s,b,q)$, with $s\in\mathbb R^5$, $b\in\mathbb R^{30}$, and $q=(c,a)\in\mathbb R^{10}$. The complete differential expression is

$$
K=\frac12D^{\mathsf T}GD+V_4(s,b,q)+F_1(s)+F_r(b),
\qquad
G=\operatorname{diag}\!\left(I_5,\frac12I_{30},-\mu I_7,-\frac{3\mu}{2}I_3\right).
\tag{1}
$$

Let $\mathcal C\subset\mathbb R^{30}\setminus\{0\}$ be the smooth critical cone of equal-amplitude off-diagonal triples. Its dimension is 16 and its unit-sphere link is compact. Write $\pi(b)$ for the nearest point on this cone in a sufficiently small relative tubular neighborhood, and put

$$
r=|b|,\qquad \delta(b)=b-\pi(b).
$$

For positive $R,d$, define the fixed-width tube

$$
\mathcal T_{R,d}=\{r\ge R,\quad |\delta(b)|\le d,\quad |(s,q)|\le d\}.
\tag{2}
$$

For every $L<\infty$, there are $d_0>0$, $R_0(L)\ge1$, and $c>0$ such that, whenever $0<d\le d_0$, $R\ge R_0(L)$, and $|\lambda|\le L$,

$$
\boxed{\quad
\|(K-\lambda)u\|
\ge c\frac{R}{1+d\sqrt R}\,\|u\|,
\qquad
u\in C_c^\infty,\quad \operatorname{supp}u\subset\mathcal T_{R,d}.
\quad}
\tag{3}
$$

The bound holds for arbitrary profiles, momenta, and full-fiber entanglement, and for arbitrary radial extent of the compact support. For each fixed admissible width $d$, its right-hand coefficient grows at least as $\sqrt R/d$ as $R\to\infty$. It also extends to the graph closure of the specified supported test domain.

## Cone geometry

The pure-$b$ Hessian at $\beta\in\mathcal C$ has kernel $T_\beta\mathcal C$, three negative eigenvalues, and eleven positive eigenvalues. The nonzero eigenvalues are separated from zero by constant multiples of $|\beta|^2$. Let $P_-(\beta)$ be its orthogonal negative spectral projection. This is a smooth, equivariant rank-three projection, homogeneous of degree zero, and its range lies in the normal space of the cone.

The compact smooth link gives a uniform tubular neighborhood at unit radius; dilation gives the required neighborhood for all large radii. In this neighborhood, the nearest-point projection is smooth and homogeneous of degree one. Uniformly on (2),

$$
|\pi(b)|\asymp r,\qquad
D\pi(b)=P_{T_{\pi(b)}\mathcal C}+O(d/r),
\qquad
|D^jP_-(\pi(b))|\le C_jr^{-j}.
\tag{4}
$$

Define the actual unstable normal displacement

$$
z(b)=P_-(\pi(b))\delta(b).
\tag{5}
$$

Then $|z|\le d$, $P_-z=z$, and

$$
D_bz=P_-+O(d/r),\qquad
\operatorname{div}_b z=3+O(d/r)\ge2.
\tag{6}
$$

All these statements are uniform over the entire compact link. A global choice of three eigenvectors is unnecessary; the spectral projection itself defines the vector field.

## Multiplier and kinetic estimate

Choose fixed constants $e>0$ and $k>e$ below, and set on the tube

$$
v_b=\frac zr,\qquad v_s=0,\qquad
v_q=-\frac{kd}{r^2}q,\qquad
m=\frac{ed}{r^2},\qquad
A=\frac12(v\cdot D+D\cdot v).
\tag{7}
$$

For each compact supported test vector these coefficients can be smoothly extended off its neighborhood. Only their displayed values enter the integrations. Use the exact symmetric expression

$$
\mathcal B_\lambda=i[K,A]+m(K-\lambda)+(K-\lambda)m.
$$

With $(S_v)_{ij}=\frac12\sum_k(G_{ik}\partial_kv_j+G_{jk}\partial_kv_i)$ and $\Delta_G=\sum_{ij}G_{ij}\partial_i\partial_j$, its differential expression is

$$
\begin{aligned}
\mathcal B_\lambda={}&D^{\mathsf T}(S_v+mG)D
-v\cdot\nabla V_4+2m(V_4-\lambda)\\
&-v\cdot\nabla F+2mF
-\frac14\Delta_G\operatorname{div}v-\frac12\Delta_Gm,
\qquad F=F_1(s)+F_r(b).
\end{aligned}
\tag{8}
$$

The $b$ block of its kinetic tensor is

$$
\frac{1}{2r}P_-+O(d/r^2)+\frac{ed}{2r^2}I_{30}.
$$

The shear block is $edI_5/r^2$. The $q$ block is exactly $(k-e)d|G_q|/r^2$, where $G_q=\operatorname{diag}(-\mu I_7,-3\mu I_3/2)$. The $b,q$ mixed block is $O(kd^2/r^3)$.

Choose $e$ large enough to dominate the geometric $O(d/r^2)$ error, then fix $k>e$. Shrinking $d_0$ and increasing the lower radius if needed absorbs the mixed block. This gives

$$
S_v+mG\ge c_1\left(r^{-1}P_-+d r^{-2}I_{45}\right),
\tag{9}
$$

where $P_-$ is extended by zero on the other coordinates. The estimate controls every derivative, including those with negative kinetic sign.

## Scalar and matrix estimate

The full scalar potential and gradient vanish on $(0,\mathcal C,0)$. Its Hessian between a $b$ direction and an $s$ or $q$ direction vanishes there: the restriction at $q=0$ is even in $b$, so no $sb^3$ term exists; evenness in $q$ removes the other mixed block. Taylor expansion of the homogeneous quartic therefore gives, uniformly on the tube,

$$
\nabla_bV_4(s,b,q)
=H_b(\pi(b))\delta(b)+O(rd^2+d^3),
\tag{10}
$$

$$
|V_4|\le C(r^2d^2+rd^3+d^4),\qquad
|\nabla_qV_4|\le C(r^2d+rd^2+d^3).
\tag{11}
$$

Since $P_-$ is the negative spectral projection of $H_b$, the first term in (10) gives

$$
-\frac zr\cdot H_b(\pi(b))\delta(b)
\ge c_2r|z|^2.
$$

Young's inequality absorbs the error $C|z|d^2$ into half this positive term, leaving $Cd^4/r$. The remaining $q$ multiplier and scalar anticommutator cost at most $Cd^3$. Hence

$$
-v\cdot\nabla V_4+2mV_4
\ge c_3r|z|^2-C(d^3+d^4/r).
\tag{12}
$$

The full Clifford expression is retained. Its linearity gives $\|F\|\le C(r+d)$, $\|\nabla_bF\|\le C$, and $\nabla_qF=0$. Consequently

$$
\|-v\cdot\nabla F+2mF\|\le C\frac dr.
\tag{13}
$$

This bound does not require selecting an eigenspinor or cancelling the order-$r$ matrix $F_r(b)$ separately. The anticommutator coefficient $m=ed/r^2$ reduces its contribution to the displayed size.

The vector field $z/r$ is smooth and homogeneous of degree zero on the relative tube. The geometric derivative bounds yield

$$
\left|\frac14\Delta_G\operatorname{div}v+\frac12\Delta_Gm\right|
\le C(r^{-3}+dr^{-4}),\qquad
|2m\lambda|\le C_Ld/r^2.
\tag{14}
$$

Combining (9), (12), (13), and (14), define

$$
E(u)=\|r^{-1/2}P_-D_bu\|^2
+\|r^{1/2}zu\|^2+d\|r^{-1}Du\|^2.
\tag{15}
$$

Then

$$
\langle u,\mathcal B_\lambda u\rangle
\ge c_4E(u)-C\left(d^3+\frac{d^4}{R}+\frac dR
+\frac{Ld}{R^2}+R^{-3}\right)\|u\|^2.
\tag{16}
$$

## Normal uncertainty

The fixed rank of the unstable bundle supplies the missing zeroth-order coercivity. Compact support and (6) imply

$$
2\|u\|^2
\le\int(\operatorname{div}_bz)|u|^2
\le2\|r^{1/2}zu\|\,\|r^{-1/2}P_-D_bu\|.
\tag{17}
$$

In the last step $z=P_-z$ is used pointwise before applying Cauchy–Schwarz. No derivative of a chosen eigenframe and no momentum restriction appear. Thus

$$
E(u)\ge2\|u\|^2.
\tag{18}
$$

Choose $d_0$ sufficiently small and $R_0(L)$ sufficiently large. The error in (16) is absorbed using (18), leaving

$$
\langle u,\mathcal B_\lambda u\rangle\ge c_5E(u).
\tag{19}
$$

## Residual bound

The multiplier norm uses its actual unstable direction. Since $|z|\le d$ and $z=P_-z$,

$$
\|v_b\cdot D_bu\|\le\frac d{\sqrt R}E(u)^{1/2}.
$$

The $q$ field uses the third term of (15), giving

$$
\|v_q\cdot D_qu\|\le C\frac{d^{3/2}}R E(u)^{1/2}.
$$

Furthermore $|\operatorname{div}v|\le C/r$ and $|m|\le Cd/r^2$. By (18), and taking $d_0\le1$,

$$
\|Au\|+\|mu\|
\le C\left(\frac d{\sqrt R}+\frac{d^{3/2}}R+\frac1R\right)E(u)^{1/2}
\le C\left(\frac d{\sqrt R}+\frac1R\right)E(u)^{1/2}.
\tag{20}
$$

The exact compact-domain pairing is

$$
|\langle u,\mathcal B_\lambda u\rangle|
\le2\|(K-\lambda)u\|\bigl(\|Au\|+\|mu\|\bigr).
$$

Combining (18)–(20) proves (3). More precisely, it also proves the graph estimate

$$
\boxed{\quad
E(u)^{1/2}\le
C\left(\frac d{\sqrt R}+\frac1R\right)\|(K-\lambda)u\|.
\quad}
\tag{21}
$$

The geometric projections and scalar coefficients are equivariant under the compact stabilizer, spatial rotation, conjugation, and half-return operations. Restricting these full-fiber inequalities to the inherited physical domain is legitimate.

The result excludes bounded-energy approximate eigenvectors supported in increasingly distant tubes of fixed sufficiently small absolute width around this critical cone. It is not a global approximate-spectrum exclusion. Applying it to vectors with tails outside the tube requires retaining the cutoff commutator; small exterior mass by itself does not control that commutator.
