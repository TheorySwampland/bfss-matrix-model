# Gauge composition current

Date: 2026-10-16. Batch: 052. Status: exact coordinate identities and a finite compact-jet cancellation for the bounded regularization of the [logarithmic cluster flattening](logarithmic-cluster-flattening.md). This is a new derivation, not an independently reviewed result. The unit [ENTRY](../ENTRY.md) was read in full.

## Composition identity

Let $q>0$ be a smooth degree-one gauge, let $w>0$, and define

$$
\mathcal R_w[\phi]
=-\frac{\operatorname{div}(D^2\phi\,\nabla w)}w
-\frac14\Delta^2\phi.
$$

Write $\xi=\nabla q$, $H=D^2q$, $V=|\xi|^2$, $k=\Delta q$, $\ell=\nabla\log w$, and $C_w=D^2w/w$. Introduce the normalized invariants, which have degree zero when $w$ is homogeneous,

$$
\begin{aligned}
\mathsf A&=q^3\left[-H:C_w-\nabla k\cdot\ell-\frac14\Delta k\right],\\
\mathsf B&=q^2\left[-C_w(\xi,\xi)-(2H\xi+k\xi)\cdot\ell
-\frac14\left(k^2+2|H|^2+4\xi\cdot\nabla k\right)\right],\\
\mathsf C&=q\left[-V\xi\cdot\ell-\frac12Vk-H(\xi,\xi)\right],\\
\mathsf Q&=V^2.
\end{aligned}
\tag{1}
$$

The chain rule gives the exact identity

$$
\mathcal R_w[\Psi(q)]
=q^{-3}\Psi'\mathsf A+q^{-2}\Psi''\mathsf B
+q^{-1}\Psi'''\mathsf C-\frac14\Psi''''\mathsf Q.
\tag{2}
$$

For example, the fourth-order chain rule used here is

$$
\Delta^2\Psi(q)=\Psi''''V^2
+\Psi'''\bigl(2Vk+4H(\xi,\xi)\bigr)
+\Psi''\bigl(k^2+2|H|^2+4\xi\cdot\nabla k\bigr)
+\Psi'\Delta k.
$$

Take

$$
\Phi=q^5/5,\qquad
\Psi_N'(q)=\frac{q^4}{(1+q/N)^4},\qquad
h_N=(1+q/N)^{-4},\qquad
\tau=\frac q{N+q}\in[0,1].
$$

Eliminating $\mathsf A$ in favor of the unregularized remainder yields

$$
\boxed{
\frac{\mathcal R_w[\Psi_N(q)]}{q h_N}
=\frac{\mathcal R_w[\Phi]}q
+\tau(-4\mathsf B-32\mathsf C+36\mathsf Q)
+\tau^2(20\mathsf C-60\mathsf Q)+30\tau^3\mathsf Q.
}
\tag{3}
$$

In particular, the regularization correction uses only three gauge derivatives. It introduces no fourth derivative beyond the existing unregularized remainder.

Equivalently, with $z=q/N$,

$$
\mathcal R_w[\Psi_N(q)]
=\frac q{(1+z)^7}\sum_{j=0}^3P_jz^j,
\tag{4}
$$

where

$$
\begin{aligned}
P_0&=\mathsf A+4\mathsf B+12\mathsf C-6\mathsf Q
=\mathcal R_w[\Phi]/q,\\
P_1&=3\mathsf A+8\mathsf B+4\mathsf C+18\mathsf Q,\\
P_2&=3\mathsf A+4\mathsf B-8\mathsf C-6\mathsf Q,\\
P_3&=\mathsf A.
\end{aligned}
$$

If $q=\rho$ and $w$ has degree $-(D+1)/2$ in ambient dimension $D$, put $K_w=-\rho^2\Delta w/w$. Euler's identity gives

$$
(\mathsf A,\mathsf B,\mathsf C,\mathsf Q)
=(K_w+2,-2,1,1),
\qquad
(P_0,P_1,P_2,P_3)=(K_w,3K_w+12,3K_w-16,K_w+2).
\tag{5}
$$

Thus the isotropic region with $K_w\ge10$ has, uniformly in $N$,

$$
\mathcal R_w[\Psi_N(\rho)]
\ge\frac{14}{3}\frac{\rho}{(1+\rho/N)^4}.
$$

## Finite jet on the cluster cone

Use $r=|y|$, $y\in\mathbb R^9$, $s=|x|$, $x\in\mathbb R^d$, $t=s/r$, and $q=ra(t)$. First take $w_0=r^{-5}A(x)$, where $A$ has degree $-d/2$. Define

$$
\begin{gathered}
S=1+t^2,\quad J=a'/t,\quad K=a'',\quad T=ta''',\\
u=a-t^2J,\quad E=J-u,\quad V=u^2+t^2J^2,\quad L=SK+8u-J.
\end{gathered}
\tag{6}
$$

All internal dimension and angular weight terms cancel from the invariants in (3):

$$
\boxed{
\begin{aligned}
\mathsf Q&=V^2,\\
\mathsf C_0&=a\left[V\left(u+\frac{J-SK}{2}\right)-t^2KE^2\right],\\
\mathsf B_0&=a^2\left[-34u^2+\frac12J^2+6uL-\frac14L^2
-\frac12S^2K^2+E\bigl((1-4t^2)K-J-ST\bigr)\right].
\end{aligned}
}
\tag{7}
$$

To see the dimension cancellation directly, write $p=d/2$. Then $r\Delta q=L+2pJ$, $r\nabla\log w_0\cdot\nabla q=-5u-pJ$, and

$$
r^2 C_{w_0}(\nabla q,\nabla q)
=30u^2+10puJ+p(p+1)J^2.
$$

Inserting these into (1), the $p^2$ terms cancel. The residual coefficient of $2pJ$ in $\mathsf B_0/a^2$ is $u-J+E=0$. The remaining terms give (7).

For the actual compatible weight $\widetilde w=\rho^{-5}A(x)=S^{-5/2}w_0$, set $\zeta=-5t^2E/S$. The exact correction is

$$
\boxed{
\begin{aligned}
\mathsf C-\mathsf C_0&=5aVt^2E/S,\\
\mathsf B-\mathsf B_0&=a^2\left[
\frac{5V}S-\frac{10a^2}{S^2}+5u^2-\zeta^2
+(10u-L)\zeta+10t^2KE\right].
\end{aligned}
}
\tag{8}
$$

Indeed, for $G=S^{-5/2}$,

$$
r\nabla\log G\cdot\nabla q=\zeta,\qquad
r^2D^2\log G(\nabla q,\nabla q)
=-5V/S+10a^2/S^2-5u^2.
$$

The terms proportional to $p$ cancel between the weight Hessian correction and the differentiated gauge Hessian correction.

## Slow-ramp cancellation

For the logarithmic flattening, write $a=(5f)^{1/5}$, $f'=b=tv$, $m=d\log b/d\log t$, and $\dot m=dm/d\log t$. The only gauge jets needed in (7)–(8) are

$$
\begin{aligned}
J&=v/a^4,\\
K&=mJ-4t^2J^2/a,\\
T&=(m^2-m+\dot m)J-12mt^2J^2/a+36t^4J^3/a^2.
\end{aligned}
\tag{9}
$$

Thus $\mathsf B,\mathsf C,\mathsf Q$ are smooth rational functions of the finite jet $(a,t^2,v,m,\dot m)$ even at $t=0$. On

$$
59/320\le f\le1,\quad 0\le t^2\le1/64,\quad
0\le v\le2,\quad1\le m\le4,\quad|\dot m|\le1,
\tag{10}
$$

the denominators are bounded away from zero. Their deviations from the values at $v=0$, with $a$ fixed, are exactly divisible by $v$, with a finite uniform bound on the quotient. This is an algebraic smooth-extension statement, not a numerical scan or an asymptotic interchange of limits. The regularization correction in (3), after subtracting its frozen value, therefore adds only $O(v)$ to the normalized remainder $\mathcal R/(rh_N)$, uniformly in $N$; it does not alter the $v/t^2$ singular term of the unregularized inner contribution.

At the frozen jet $v=0$,

$$
\mathsf Q=a^4,\qquad
\mathsf C=a^4(5/S-4),\qquad
\mathsf B=a^4(45/S-35/S^2-12).
\tag{11}
$$

Writing $z_0=t^2/S$, the full frozen remainder is

$$
\frac{\mathcal R_{\widetilde w}[\Psi_N(ar)]}{r h_N}
=a^5\left[P(\tau)+20z_0(1-\tau)(2+5\tau-7z_0)\right],
\quad
P(\tau)=10+12\tau-40\tau^2+30\tau^3.
\tag{12}
$$

For $0\le\tau\le1$, $P(\tau)\ge26/3$, since $6-20\tau+15\tau^2\ge-2/3$. The second term in (12) is nonnegative on (10).

The explicit unregularized formula in the logarithmic-flattening note gives an inner term $I\ge(\lambda/2+11/8)v/t^2$ when $\lambda\ge45/4$. Its remaining deviation from the frozen expression is $O(v)$ on the same compact jet domain, now also with $|\ddot m|\le1$. Combining it with (3) and (7)–(12) gives a finite constant $C\ge0$, independent of $N$, such that on the slow ramp

$$
\frac{\mathcal R_{\widetilde w}[\Psi_N(q)]}{r h_N}
\ge\left(\frac\lambda2+\frac{11}{8}\right)\frac v{t^2}
+\frac{26}{3}a^5-Cv.
\tag{13}
$$

Choosing the fixed cone width to satisfy $\delta^2\le3/[8(C+1)]$ therefore retains the positive singular coefficient $\lambda/2+1$, together with the strictly positive frozen mass. One may define $C$ directly as a supremum of the explicit smooth residual quotient on (10), $|\ddot m|\le1$, and $\tau\in[0,1]$; its finiteness follows from (7)–(9) and the displayed unregularized coordinate formulas.

This establishes the uniform bounded-profile cancellation and positivity on the slow ramp and the two exact endpoint regions. A uniform estimate on the separate flat-start switch, simultaneous nested flattenings, and physical reconstruction require their own arguments. No statement is made that an arbitrary positive homogeneous current remains positive under this regularization.
