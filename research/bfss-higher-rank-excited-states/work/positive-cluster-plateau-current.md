# Positive cluster plateau current

Date: 2026-10-16. Batch: 051. Status: an explicit positive homogeneous degree-five current on two nine-dimensional center vectors, with exact coarse plateaus and an analytic finite derivative budget. The construction is new and awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. This does not assert compatibility between different Jacobi trees in the complete SU(4) cluster cover.

## Result

Let $x,y\in\mathbb R^9$, $s=|x|$, $r=|y|$, and $\rho=(r^2+s^2)^{1/2}$. There is an explicit convex potential $\overline\Phi_\varepsilon$, smooth away from the total origin and homogeneous of degree five, such that

$$
\begin{aligned}
\overline\Phi_\varepsilon&=r^5/5
&&\text{if }s\le\varepsilon r,\\
\overline\Phi_\varepsilon&=s^5/5
&&\text{if }r\le\varepsilon s,\\
\overline\Phi_\varepsilon&=(r^5+s^5)/(5N_\varepsilon)
&&\text{if }s\ge2\varepsilon r\text{ and }r\ge2\varepsilon s.
\end{aligned}
\tag{1}
$$

Here $N_\varepsilon=1+O(\varepsilon^5)$ is explicit. For $T=-(\Delta_x+\Delta_y)/2$ and $A_\Phi=\tfrac12(\nabla\Phi\cdot p+p\cdot\nabla\Phi)$, the exact free current obeys

$$
\boxed{
\langle u,i[T,A_{\overline\Phi_\varepsilon}]u\rangle
\ge\frac9{N_\varepsilon}\int(r+s)|u|^2
\ge\frac9{N_\varepsilon}\int\rho|u|^2.
}
\tag{2}
$$

The coefficient $u$ may take values in an arbitrary spectator Hilbert space. No child energy, spectral gap, or angular-type restriction enters (2).

The fine endpoint is the sum of the two nine-dimensional radial potentials. This permits removal of an inner term of size $s^5$, whose fourth-derivative cost is small near $s\ll r$. It avoids the much larger quadratic inner contribution in $(r^2+s^2)^{5/2}$. The [previous switching obstruction](graf-current-switching-obstruction.md) remains valid for a generic sharp convex maximum; the present construction supplies the additional positive-form estimate for a specific different potential.

## Construction and finite budget

Fix one nondecreasing smooth function $\theta$ with

$$
0\le\theta\le1,\qquad
\theta(z)=0\quad(z\le1),\qquad
\theta(z)=1\quad(z\ge2).
$$

For example, integrate and normalize a nonnegative smooth bump supported in $(1,2)$. Set

$$
H(z)=\frac{32}{5}-\int_z^2 q^4\theta(q)\,dq
\quad(0\le z\le2),
\qquad
H(z)=z^5/5\quad(z\ge2).
\tag{3}
$$

Then

$$
H'=z^4\theta,\qquad
H''=4z^3\theta+z^4\theta',\qquad
H(z)\ge z^5/5.
\tag{4}
$$

The constant $C_0=H(0)$ lies in $[1/5,32/5]$, and $H=C_0$ on $[0,1]$. Define

$$
K_\varepsilon(r,s)
=\varepsilon^5r^5H\left(\frac{s}{\varepsilon r}\right),
\qquad
\Phi_\varepsilon(r,s)
=K_\varepsilon(r,s)+K_\varepsilon(s,r),
\tag{5}
$$

with $K_\varepsilon(0,s)=s^5/5$. Finally put

$$
N_\varepsilon=1+5C_0\varepsilon^5,
\qquad
\overline\Phi_\varepsilon=N_\varepsilon^{-1}\Phi_\varepsilon.
\tag{6}
$$

Every transition uses the same fixed smooth profile $\theta$. Only three finite derivative norms are needed:

$$
M_j=\|\theta^{(j)}\|_\infty\quad(1\le j\le3),
\qquad
C_\theta=12M_1+16M_2+4M_3.
$$

The following explicit choice is sufficient:

$$
\boxed{
0<\varepsilon\le
\min\left\{\frac14,\frac1{4C_\theta+18}\right\}.
}
\tag{7}
$$

A fully explicit profile is obtained from $b(v)=\exp[-1/(v(1-v))]$ on $0<v<1$, extended by zero, and $\theta(z)=\int_{-\infty}^{z-1}b(v)\,dv/\int_0^1b(v)\,dv$. The denominator is at least $e^{-9/2}/3$. Writing $a(v)=1/[v(1-v)]\ge4$, the bounds $|a'|\le a^2$ and $a''\le2a^3$ give $\|b\|_\infty\le e^{-4}$, $\|b'\|_\infty\le16e^{-4}$, and $\|b''\|_\infty\le384e^{-4}$. Hence $M_1\le5$, $M_2\le80$, $M_3\le1920$, and $C_\theta\le9020$. The fixed choice $\varepsilon=1/40000$ satisfies (7). These are analytic bounds, with no numerical scan.

For $\varepsilon<1/2$, the two switching cones are disjoint. Equations (3)–(6) immediately give (1). Near either nonzero coordinate axis, the potential is exactly independent of the vanishing vector. Thus it is smooth there, as well as everywhere else away from the total origin. It is invariant under $O(9)\times O(9)$ and under exchange of the two vectors.

## Convexity

It suffices to prove convexity of $K_\varepsilon$. Write $z=s/(\varepsilon r)$. The two tangential Hessian eigenvalues are

$$
\frac{(K_\varepsilon)_r}{r}
=\varepsilon^5r^3(5H-zH')\ge0,
\qquad
\frac{(K_\varepsilon)_s}{s}
=\varepsilon^3r^3\frac{H'}z\ge0.
\tag{8}
$$

The first inequality follows from $5H\ge z^5$ and $zH'=z^5\theta$. Its radial Hessian block is

$$
r^3
\begin{pmatrix}
\varepsilon^5(20H-8zH'+z^2H'')
&\varepsilon^4(4H'-zH'')\\
\varepsilon^4(4H'-zH'')
&\varepsilon^3H''
\end{pmatrix}.
\tag{9}
$$

Where $H''>0$, (4) gives

$$
\frac{(H')^2}{H''}
\le\frac{z^5\theta}{4},
\qquad
20H-16\frac{(H')^2}{H''}
\ge4z^5(1-\theta)\ge0.
\tag{10}
$$

The second expression is the radial Schur complement in (9), after removing its positive prefactor. Where $H''=0$, also $H'=0$, so the off-diagonal entry vanishes and positivity is immediate. This proves convexity without a small-parameter estimate. In particular, on $s\le2\varepsilon r$,

$$
\operatorname{Hess}\Phi_\varepsilon
\ge\operatorname{Hess}(r^5/5)
\tag{11}
$$

as a form on all eighteen variables, since the opposite term is exactly $r^5/5$.

## Common ground-state identity

For a positive scalar $w$, define

$$
\mathcal R_w[\Phi]
=-\frac{\operatorname{div}(\operatorname{Hess}\Phi\,\nabla w)}w
-\frac14\Delta^2\Phi.
$$

The exact identity is

$$
\begin{aligned}
\mathcal Q_\Phi[u]
&:=\int\operatorname{Hess}\Phi(\nabla u,\nabla\overline u)
-\frac14\int\Delta^2\Phi\,|u|^2\\
&=\int w^2\operatorname{Hess}\Phi
\left(\nabla\frac uw,\nabla\frac{\overline u}w\right)
+\int\mathcal R_w[\Phi]|u|^2.
\end{aligned}
\tag{12}
$$

Use the same weight on every region:

$$
w(r,s)=r^{-5}s^{-5}.
\tag{13}
$$

For a radial two-vector potential in dimension $9+9$, direct differentiation gives

$$
\begin{aligned}
\mathcal R_w[\Phi]
={}&5\left[\frac{\partial_r\Delta\Phi}{r}
+\frac{\partial_s\Delta\Phi}{s}\right]
-30\left[\frac{\Phi_{rr}}{r^2}+\frac{\Phi_{ss}}{s^2}\right]
-\frac{50\Phi_{rs}}{rs}\\
&+40\left[\frac{\Phi_r}{r^3}+\frac{\Phi_s}{s^3}\right]
-\frac14\Delta^2\Phi.
\end{aligned}
\tag{14}
$$

In particular,

$$
\mathcal R_w[r^5/5]=10r,
\qquad
\mathcal R_w[s^5/5]=10s.
\tag{15}
$$

The inactive factor of $w$ contributes nothing to either equality. This is why one common weight accommodates both exact plateaus and the fine sum.

## Exact transition estimate

For $K_\varepsilon$ in (5), substitution of (3)–(4) into (14) gives the exact expression

$$
\begin{aligned}
\frac{\mathcal R_w[K_\varepsilon]}r
={}&10\varepsilon z\theta
+10\varepsilon^5(5H-z^5\theta)\\
&-\varepsilon(1+\varepsilon^2z^2)^2
\left[3z^2\theta'+2z^3\theta''+\frac{z^4}{4}\theta'''\right].
\end{aligned}
\tag{16}
$$

Both terms on the first line are nonnegative. On the switching interval $1\le z\le2$, the absolute value of the bracket is at most $C_\theta$. For $\varepsilon\le1/2$, its preceding square factor is at most four. On the inner plateau the expression is exactly $50C_0\varepsilon^5$, and outside the switch it is exactly $10s/r$. Therefore, throughout $s\le2\varepsilon r$,

$$
\mathcal R_w[\Phi_\varepsilon]
\ge(10-4C_\theta\varepsilon)r
\ge9(r+s),
\tag{17}
$$

where the last inequality follows from $s\le2\varepsilon r$ and (7). The exchanged cone has the same estimate. In the central region, (15) gives the stronger equality $\mathcal R_w[\Phi_\varepsilon]=10(r+s)$. Thus

$$
\mathcal R_w[\Phi_\varepsilon]\ge9(r+s)
\tag{18}
$$

globally away from the coordinate axes. Convexity makes the first term in (12) nonnegative. Scaling by (6) proves (2).

Initially apply (12) to smooth compact tests avoiding both axes. To extend across a nonzero axis, introduce a cutoff in the vanishing vector. For sufficiently small cutoff radius, the potential is exactly independent of that vector on the relevant support, so its Hessian cutoff energy is zero. The norm and potential terms converge directly. This proves the stated form bound for compact tests away from the total origin, which is the exterior class needed here. No angular partition or IMS estimate enters the proof.

## Cluster use and boundary

On a deep coarse cone, the normalized field in (1) is exactly the outer nine-dimensional field. An exact internal Hamiltonian such as $H_3$ therefore commutes with this multiplier there. On the associated $211$ fine chart, both center vectors enter, while the remaining exact $H_2$ and finite Clifford factors remain spectators. The estimate applies to their complete Hilbert spaces, including every threshold and angular channel.

The theorem supplies a positive common principal field for this particular two-vector coarse/fine transition. It does not yet produce one field compatible with every different $31$, $211$, and $22$ Jacobi tree. Averaging unrelated separable fields could reintroduce an internal derivative on another coarse plateau, so that operation is not justified by this note. The [bounded companion current](bounded-plateau-current.md) supplies a uniform regularization after a further fixed smallness condition on $\varepsilon$; its condition is not automatically implied by the illustrative value used here. The [logarithmic flattening](logarithmic-cluster-flattening.md) gives a separate one-coarse profile with an isotropic fine endpoint. Actual physical collar identification and the full inter-tree matching remain separate steps. No unrestricted global SU(4) first-moment theorem is asserted.
