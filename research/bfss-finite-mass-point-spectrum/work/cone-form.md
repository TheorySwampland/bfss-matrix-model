# Global form control on a separated cone

## Result

The boundedness of the slow region in [channel-coercivity.md](channel-coercivity.md) can be removed on a separated cone. The near-collinear complement estimate, together with the exact finite vacuum charge column and its adjoint row, proves global slow regularity and vacuum-projection stability simultaneously. It does not require a global radius moment or separate integrability of the kinetic, bosonic-potential, and fermionic terms.

Let $\Omega$ be an unbounded open slow region in one labeled scalar chamber, and put

$$
\rho(c)=\min_{a<b}|\delta_{ab}(c)|,
\qquad \rho_0=\inf_\Omega\rho>0,
\qquad r_{\max}(c)\le\kappa\rho(c).
\tag{1}
$$

In particular, $\Omega$ may be a smooth angular cone truncated by a smooth positive homogeneous slow radius. Let $q$ be the closure of the exact nonnegative Hamiltonian form on smooth compactly supported slow sections with Schwartz neutral fast dependence. On this core $q[u]=\|Du\|^2$ for the exact formal charge. No self-adjoint first-order Dirichlet realization is asserted.

Assume the pointwise near-collinear hypotheses of [channel-coercivity.md, (23)](channel-coercivity.md), uniformly using $\rho_0$, so that on compact slow support

$$
q[v]\ge K_s[v]+\frac12\|\sqrt\rho\,v\|^2,
\qquad Pv=0,
\qquad K_s[v]=\frac12\|\nabla_cv\|^2.
\tag{2}
$$

There is a universal constant $C_*$ such that the additional sufficient separation condition

$$
\rho_0^3\ge C_*\kappa N^6
\tag{3}
$$

implies the following global estimate for every $u\in D(q)$:

$$
\boxed{
q[Pu]+q[Qu]+K_s[u]+\|\sqrt\rho\,Qu\|^2
\le C\left(q[u]+\kappa^2N^8\|\rho^{-1}u\|^2\right).
}
\tag{4}
$$

Here $P$ and $Q$ preserve $D(q)$, are bounded in its form norm, and the constant $C$ is universal once the smallness condition used below is fixed. Consequently

$$
H_\Omega\ge cK_s-C\kappa^2N^8\rho(c)^{-2},
\qquad
P D(q)=J_0H^1_0(\Omega;\mathcal F_s).
\tag{5}
$$

The multiplication term in (5) is bounded by $C\kappa^2N^8\rho_0^{-2}$. If the chosen homogeneous radius $s$ obeys $\rho\ge\gamma s$ on the angular cone, its uniform bound is $C\kappa^2N^8/(\gamma R_0)^2$ on $s>R_0$. The argument is already valid on arbitrary unbounded $\Omega$ satisfying (1)–(3); smoothness of its boundary is not needed for the form closure.

## Exact row and column

Write the exact charge as in [channel-remainder.md](channel-remainder.md):

$$
D=E+B+C,\qquad B=D_s+G,\qquad
BJ_0=J_0D_s+V,
\qquad \|V(c)\|\le24\kappa N^4\rho(c)^{-1}.
\tag{6}
$$

The mixed derivative $C$ is linear in $z$ and differentiates only transverse slow coordinates. Its coefficients depend on $c_e$ and $z$, so it is formally symmetric. The vacuum and its slow derivative are even in $z$. Therefore

$$
J_0^*CJ_0=0,\qquad J_0^*DJ_0=D_s.
\tag{7}
$$

Both statements include the zero-order contribution from differentiating $\chi(c)$ in $CJ_0$.

Let $\alpha(c)=C_1\sqrt\kappa N^3\rho(c)^{-3/2}$, increasing the universal constant $C_1$ if necessary. The existing finite-degree coordinate estimate gives the two bounds

$$
\begin{aligned}
\|CJ_0a\|&\le\|\alpha\nabla_ca\|
+C\|\alpha N\rho^{-1}a\|,\\
\|J_0^*Cv\|&\le\|\alpha\nabla_cv\|.
\end{aligned}
\tag{8}
$$

The second bound does not impose a finite oscillator-degree restriction on $v$. Each derivative is contracted against the finite-degree vector obtained by applying the corresponding $z$-linear coefficient to $\chi$. Cauchy–Schwarz in the slow derivative index gives (8) on arbitrary fast vectors.

On $Pv=0$, the formal adjoint of the identity for $BJ_0$ in (6), together with $J_0^*Ev=0$, gives the exact row

$$
J_0^*Dv=V^*v+J_0^*Cv.
\tag{9}
$$

The derivative of $J_0^*v=0$ has already been included in this identity. No derivative of an unbounded slow-radius coefficient is discarded.

## Bootstrap on the core

Take $u$ in the compact slow core and write

$$
u=J_0a+v,\qquad v=Qu,
\qquad h=\|Du\|,\quad s=\|D_sa\|,\quad t=\|Dv\|,
\quad w=\kappa N^4\|\rho^{-1}u\|.
\tag{10}
$$

This decomposition is legitimate before any global regularity theorem: all slow supports are compact, and the existing bounded-chart domain argument applies to these vectors. The oscillator vacuum preserves Schwartz fast dependence locally.

Choose (3) sufficiently strong that

$$
d:=\sqrt2\|\alpha\|_\infty\le\frac14.
\tag{11}
$$

By (2), $\|\nabla_cv\|\le\sqrt2t$. Applying $J_0^*$ to $Du$ and using (7)–(9) gives

$$
s\le h+dt+Cw.
\tag{12}
$$

Since $D_s^2=-\Delta_c/2$, (6)–(8) give

$$
\|DJ_0a\|\le(1+d)s+Cw.
\tag{13}
$$

Here $\|\rho^{-1}a\|\le\|\rho^{-1}u\|$, while $\alpha\le1$ makes the extra derivative-vacuum coefficient in (8) bounded by $CN/\rho$. The triangle inequality therefore gives

$$
t\le h+(1+d)s+Cw.
\tag{14}
$$

Combining (12) and (14),

$$
[1-d(1+d)]s\le(1+d)h+Cw.
\tag{15}
$$

The coefficient on the left is at least $11/16$. Thus $s+t\le C(h+w)$, and (13) also controls $q[Pu]^{1/2}$ by this quantity. Finally

$$
\|\nabla_cu\|
\le\sqrt2s+\|\nabla_c\chi\,a\|+\sqrt2t
\le\sqrt2(s+t)+CN\|\rho^{-1}u\|,
\tag{16}
$$

and (2) gives $\|\sqrt\rho\,v\|\le\sqrt2t$. Squaring proves (4) on the core. The weighted defect $w$ has been retained throughout, rather than replaced prematurely by $\rho_0^{-1}\|u\|$.

## Domain closure

Let $u_j$ be a core sequence converging to $u$ in the norm $(q[\cdot]+\|\cdot\|^2)^{1/2}$. Since $\rho^{-1}$ is bounded, (4) applied to differences makes $Pu_j$ and $Qu_j$ Cauchy in the same form norm. Their $L^2$ limits are $Pu$ and $Qu$, so both belong to $D(q)$ and (4) passes to the limit. The same difference estimate proves convergence in slow $H^1_0$ and in the weighted norm $\|\sqrt\rho\,Q\cdot\|$.

The amplitude $a=J_0^*u$ lies in $H^1_0$ by (15), initially on the core and then by closure. Conversely the exact column estimate (13), with its uniformly bounded coefficients and without using the bootstrap, makes $J_0:H^1_0\to D(q)$ continuous. Approximation by compact slow amplitudes proves the equality in (5).

This argument avoids splitting $q$ globally into separately finite kinetic, potential, and fermion expectations. Such a split can fail for a slowly decaying vacuum amplitude on an unbounded cone because the individual oscillator and fermion zero-point terms grow with $\rho(c)$.

## Alternative without an angular restriction

There is also a direct extension of the full-form proof in [projected-regularity.md](projected-regularity.md), which needs only (1), not the near-collinear condition. Put $m=N(N-1)$, $n_s=9(N-1)$, and

$$
A_m=196+16m,\qquad B(r)=m+\kappa+\log(2+r).
$$

A sufficient uniform hypothesis is

$$
\rho_0^3\ge\max\left\{
4096n_s^2\kappa^2(1+4m\kappa),\,
32768A_m\kappa B(\rho_0),\,
576N(N^2-1)
\right\}.
\tag{17}
$$

Then on the entire global form domain

$$
q[u]\ge\frac12K_s[u]+\frac3{32}\|\sqrt\rho\,Qu\|^2
-\int_\Omega\frac{\widetilde{\mathcal L}(\rho(c))}{\rho(c)^2}\|u(c)\|_f^2\,dc,
\tag{18}
$$

where

$$
\widetilde{\mathcal L}(r)
=24576A_m m\kappa^2B(r)+768mN(N^2-1)+6m^2
+1536n_s^2m\kappa^3+1.
\tag{19}
$$

Here is the extra global step; the near-tube charge estimate itself is unchanged. Use a variable fast radius

$$
R(c)^2=256\kappa B(\rho(c))/\rho(c)
\tag{20}
$$

and the sine-cosine partition $\eta_0=\cos\vartheta(|z|/R(c))$, $\eta_1=\sin\vartheta(|z|/R(c))$, where $\vartheta=0$ below one, $\vartheta=\pi/2$ above two, and $|\vartheta'|\le2$. The function $\rho$, as a minimum of linear gap functions in the fixed chamber, is Lipschitz with $|\nabla_c\rho|\le\sqrt2$. Therefore, almost everywhere on the transition annulus,

$$
|\nabla_c\vartheta|\le2\sqrt2/\rho,
\qquad |\nabla_z\vartheta|\le2/R.
\tag{21}
$$

The exact slice metric gives the scalar IMS multiplier

$$
W=\frac12\left(
|\nabla_c\vartheta|^2+|\nabla_z\vartheta|^2
+|L_c\nabla_z\vartheta+L_z(\nabla_c\vartheta,\nabla_z\vartheta)|^2\right).
$$

Radiality in $z$ gives $L_z(0,\nabla_z\vartheta)=0$, while $\|L_z(\nabla_c\vartheta,0)\|\le2|z|\,|\nabla_c\vartheta|/\rho$. Thus

$$
0\le W\le M(c):=\frac{4\kappa^2}{R^2}+\frac4{\rho^2}+\frac{128R^2}{\rho^4}\le\frac\rho{32}.
\tag{22}
$$

The last inequality follows from (17). The hypothesis at $\rho_0$ applies at every larger $\rho$, since $r^3/B(r)$ increases for $r\ge1$; (17) in particular places $\rho_0$ in that range.

The previous near-tube argument, now with $R^2$ four times as large, yields $H\ge\tfrac12K_s+\tfrac14H_f-(\widetilde{\mathcal L}-1)/\rho^2$ on $|z|\le2R(c)$. Its inequalities use $\rho(c)$ and $r_{\max}(c)\le\kappa\rho(c)$ pointwise; no derivative of $R$ enters that estimate for the localized vector. The near-tube separation condition and its $R^2$-dependent error both increase by a factor four, producing (17) and (19).

The vacuum tail satisfies

$$
T_R(c)\le\exp[-\rho R^2/(2\kappa)+4m\log2]
\le(2+\rho)^{-128}.
$$

Consequently, pointwise in $c$,

$$
W[v]\le\frac{2M}{\rho}H_f[v]+2MT_R\|v\|_f^2.
$$

This absorbs the near IMS term and leaves at least $3H_f/16$, with tail loss at most $\rho^{-2}$. On the far factor, the exact positive kinetic square, $V\ge\rho^2|z|^2/2$, and the linear fermion estimate give $H\ge K_s+\rho$; subtracting $W$ leaves $31\rho/32$. The scalar slow IMS identity gives $\sum_jK_s[\eta_ju]\ge K_s[u]$. Finally

$$
\|Qu(c)\|_f^2\le2\|Q\eta_0u(c)\|_f^2+2\|\eta_1u(c)\|_f^2
$$

recovers the positive term in (18). Lipschitz multipliers are obtained by the usual local Sobolev approximation on compact slow support. Closing the core inequality is legitimate because $\widetilde{\mathcal L}(r)/r^2$ is bounded and decreasing for $r\ge\rho_0$.

The amplitude estimate and the exact vacuum column then prove $P$-stability as above. This second route extends the earlier full-form theorem to bounded-shape unbounded regions. The first route is shorter and removes the logarithm when the stronger pointwise complement estimate (2) is available.

## Scope

The restricted global form on $QD(q)$ is now closed, and (2) extends to it by closure. It therefore defines a genuine complement operator $C_\Omega\ge\rho_0/2$ on the unbounded cone. No absolute upper bound on the center radius is used.

The result supplies neither a conic virial identity nor localization of a global physical eigenvector into this cone. The source from physical localization and global norm retention remain separate requirements.
