# Logarithmic cluster flattening

Date: 2026-10-16. Batch: 051. Status: a positive convex flattening for one coarse cluster cone, with an exact isotropic fine endpoint and an explicit compatible-weight calculation. This is a new derivation, not an independently reviewed simultaneous cluster construction. The unit [ENTRY](../ENTRY.md) was read in full.

## Result and hypothesis

Let $y\in\mathbb R^9$ be the outer coordinate, $x\in\mathbb R^d$ the combined internal center coordinate, and put

$$
r=|y|,\quad s=|x|,\quad t=s/r,\quad
\rho=(r^2+s^2)^{1/2},\quad p=d/2.
$$

Assume a positive internal weight $A(x)$ is homogeneous of degree $-p$ and satisfies, on its regular set,

$$
\lambda(\omega):=-s^2\frac{\Delta_x A}{A}\ge\frac{45}{4}.
\tag{1}
$$

There is a smooth convex homogeneous degree-five potential $\Phi=r^5F(t)$ which equals $c r^5$ on a sufficiently deep coarse cone and equals $\rho^5/5$ for $t\ge\delta$, where $0<\delta\le1/8$ is fixed. The coarse constant $c>0$ is explicit and independent of the angular profile of $A$. For the compatible weight

$$
\widetilde w=\rho^{-5}A(x),
$$

the exact ground-state remainder satisfies

$$
\boxed{\mathcal R_{\widetilde w}[\Phi]\ge7\rho.}
\tag{2}
$$

Consequently the free center Morawetz form obeys $\mathcal Q_\Phi[u]\ge7\int\rho|u|^2$ on compact smooth tests away from the singular set. As in the [positive two-vector construction](positive-cluster-plateau-current.md), this follows from the exact ground-state identity and convexity. Rescaling by $1/(5c)$ makes the coarse plateau exactly $r^5/5$, with the same rescaling of the fine endpoint and lower bound.

The compatible tree factor in [common cluster tree weight](common-cluster-tree-weight.md) meets (1). Its combined internal dimension is $d=9(n-2)$, its homogeneity is $-d/2$, and its exact Laplacian identity yields

$$
\lambda\ge\frac{45}{4}(n-2)=\frac54d.
$$

For example the $31$ case has $d=18$ and $\lambda\ge45/2$. The proof below uses only the weaker bound (1). It does not replace the compatible weight by the full sum of compatible and incompatible trees.

## Exact logarithmic-slope identity

First use the product weight $w=r^{-5}A(x)$. Write $b=F'>0$ on a transition interval and define

$$
m=\frac{d\log b}{d\log t},\qquad
\dot m=\frac{dm}{d\log t},\qquad
\ddot m=\frac{d^2m}{d(\log t)^2}.
$$

The full remainder splits exactly as

$$
\frac{\mathcal R_w[\Phi]}r=I+M+O,
\tag{3}
$$

where

$$
I=\frac{b}{4t^3}
\left[4\lambda+(3-m)(m-1)^2+(5-3m)\dot m-\ddot m\right],
\tag{4}
$$

$$
M=\frac{b}{2t}
\left[(4-m)(m-1)^2+3(2-m)\dot m-\ddot m\right],
\tag{5}
$$

$$
O=50F-10tb-\frac{tb}{4}
\left[(m-1)(m-2)(m-4)+(3m-7)\dot m+\ddot m\right].
\tag{6}
$$

Here $I$ is the inner radial contribution, $M$ is the mixed contribution, and $O$ is the outer contribution. In particular (4) alone is not being used as the full current.

For completeness, set

$$
g=b'+(d-1)b/t,\qquad
\ell=60F-16tb+t^2b',\qquad
B_3=30-12t\partial_t+t^2\partial_t^2.
$$

Then $\Delta\Phi=r^3(g+\ell)$, and direct substitution into the ground-state remainder gives

$$
\begin{aligned}
I&=-\frac14b'''+\frac{b''}{2t}-\frac{3b'}{4t^2}
+\frac{\lambda+3/4}{t^3}b,\\
M&=2(b/t-b')+\frac32tb''-\frac12t^2b''',\\
O&=50F-8tb-2t^2b'+t^3b''-\frac14t^4b'''.
\end{aligned}
\tag{7}
$$

The dimension cancels because the internal homogeneity is exactly $-d/2$. Using

$$
b'=mb/t,\quad
b''=(m^2-m+\dot m)b/t^2,
$$

$$
b'''=[m(m-1)(m-2)+3(m-1)\dot m+\ddot m]b/t^3
$$

in (7) proves (4)–(6).

If

$$
1\le m\le4,\qquad |\dot m|\le1,\qquad |\ddot m|\le1,
\tag{8}
$$

then (1) gives the finite bounds

$$
I\ge7b/t^3,\qquad
M\ge-\frac72b/t,\qquad
O\ge50F-16tb.
\tag{9}
$$

For (4), the cubic factor is at least $-9$ and the two derivative costs are at most $7+1$. For (6), the absolute product bound $18$ and derivative costs $5+1$ suffice. No limit or numerical scan is involved.

## Explicit slow ramp

Fix $0<\delta\le1/8$ and a smooth nonincreasing cutoff $\chi$ equal to one on $(-\infty,0]$ and zero on $[1,\infty)$. Choose

$$
L\ge\max\{1,12\|\chi'\|_\infty,
\sqrt{12\|\chi''\|_\infty}\},\qquad
a=\delta e^{-L}.
$$

The isotropic endpoint has

$$
F_{\rm iso}(t)=(1+t^2)^{5/2}/5,
\quad b_{\rm iso}=t(1+t^2)^{3/2},
\quad m_{\rm iso}=1+\frac{3t^2}{1+t^2}.
$$

Define

$$
m(t)=m_{\rm iso}(t)+[4-m_{\rm iso}(t)]
\chi\left(\frac{\log(t/a)}L\right),
\tag{10}
$$

and

$$
b(t)=b_{\rm iso}(\delta)
\exp\left[-\int_t^\delta m(v)\frac{dv}{v}\right]
\quad(0<t\le\delta).
\tag{11}
$$

Extend $b=b_{\rm iso}$ beyond $\delta$. Then $m=4$ below $a$ and $b=\beta t^4$ there, with the finite constant $\beta=b(a)/a^4>0$. All endpoint derivatives match. On $0<t\le\delta$, (8) holds: $|\dot m_{\rm iso}|\le3/32$, $|\ddot m_{\rm iso}|\le3/16$, and the cutoff derivative bounds in (10) give $|\dot m|\le11/32$ and $|\ddot m|\le29/64$.

Set

$$
F(t)=F_{\rm iso}(\delta)-\int_t^\delta b(v)\,dv
\quad(0\le t\le\delta),
\tag{12}
$$

and extend it by $F_{\rm iso}$ beyond $\delta$. Since $m\ge1$,

$$
0<b(t)\le2t,\qquad
F(t)\ge F_0:=F(0)\ge\frac15-\delta^2\ge\frac{59}{320}.
\tag{13}
$$

The radial Hessian Schur complement for $r^5F(s/r)$ is $20F-16b^2/b'$. As $b'=mb/t\ge b/t$, (13) gives

$$
20F-16b^2/b'\ge20F-32t^2>0,
\qquad 5F-tb>0.
\tag{14}
$$

Together with $b',b/t\ge0$, this proves convexity on the ramp. Beyond it the potential is exactly isotropic.

## Flat start

Use the fixed monotone $\theta$, profile $H$, and constant $C_0=H(0)$ from the [two-vector construction](positive-cluster-plateau-current.md#construction-and-finite-budget), with $H'=z^4\theta$, $H\ge z^5/5$, and $H=z^5/5$ for $z\ge2$. Replace (12) only for $t<2\eta<a$ by

$$
F(t)=F_0+\beta\eta^5H(t/\eta).
\tag{15}
$$

This agrees with the old $F_0+\beta t^5/5$ at and beyond $2\eta$. It is exactly constant for $t\le\eta$. Convexity follows from the same radial Schur calculation as for $K_\varepsilon$ in that note, in any inner dimension. The coarse coefficient is

$$
c=F_0+\beta\eta^5C_0>0.
$$

Write $M_j=\|\theta^{(j)}\|_\infty$ and choose the finite constant

$$
C_*=10000+4000M_1+700M_2+100M_3.
$$

A sufficient flat-start scale is

$$
0<\eta\le\min\{a/4,1/4,(\beta C_*)^{-1}\}.
\tag{16}
$$

There is no assertion that these two nested transition scales are optimal.

## Total-radius weight correction

The compatible tree factor is $\widetilde w=\rho^{-5}A$, rather than $w=r^{-5}A$. Their ratio is $G(t)=(1+t^2)^{-5/2}$. The exact change includes the differentiated Hessian term:

$$
\begin{aligned}
\mathcal R_{Gw}[\Phi]-\mathcal R_w[\Phi]
={}&-\operatorname{Hess}\Phi:\frac{D^2G}{G}
-\nabla\Delta\Phi\cdot\nabla\log G\\
&-2\operatorname{Hess}\Phi(\nabla\log w,\nabla\log G).
\end{aligned}
\tag{17}
$$

For the present radial profile, all dimension and angular terms cancel, leaving the explicit formula

$$
\boxed{
\begin{aligned}
\frac{\mathcal R_{\widetilde w}[\Phi]-\mathcal R_w[\Phi]}r
={}&\frac{100t^2(2-5t^2)}{(1+t^2)^2}F
+5t(1+t^2)b''-55t^2b'\\
&+\frac{20t(13t^2-2)}{1+t^2}b.
\end{aligned}
}
\tag{18}
$$

On the slow ramp, $b''\ge-b/t^2$, $b'\le4b/t$, and $t\le1/8$. The first term in (18) is positive, and the remaining terms give

$$
\mathcal R_{\widetilde w}[\Phi]-\mathcal R_w[\Phi]
\ge-10r b/t.
\tag{19}
$$

Consequently the positive term $7b/t^3$ in (9) absorbs both the mixed cost and (19). The remaining outer bound is

$$
\mathcal R_{\widetilde w}[\Phi]/r
\ge50F-16tb\ge\frac{279}{32}>8
\quad(2\eta\le t\le\delta).
\tag{20}
$$

On the flat-start switch, substitution of $b=\beta t^4\theta(t/\eta)$ into (7) bounds the negative product-weight contribution by

$$
\beta\eta(343M_1+420M_2+100M_3).
$$

The extra negative cost in (18) is at most

$$
\beta\eta^3(200M_2)
+\beta\eta^5(8320+3520M_1).
$$

All omitted terms in these lower bounds are nonnegative, using $\lambda\ge45/4$, $\theta'\ge0$, and $H\ge z^5/5$. Equation (16) therefore gives

$$
\mathcal R_{\widetilde w}[\Phi]/r
\ge50F_0-1\ge\frac{263}{32}>8
\quad(0\le t\le2\eta).
\tag{21}
$$

In the fine region the potential is exactly $\rho^5/5$. Homogeneity of $A$ gives

$$
\frac{\Delta\widetilde w}{\widetilde w}
=-\frac{10}{\rho^2}-\frac{\lambda}{s^2},
\qquad
\mathcal R_{\widetilde w}[\rho^5/5]
=10\rho+\lambda\rho^3/s^2\ge10\rho.
\tag{22}
$$

Since $t\le1/8$ implies $8r>7\rho$, (20)–(22) prove (2). For cluster weights the singular sets have codimension at least nine; compact tests extend across them by ordinary shrinking cutoffs, whose kinetic cost tends to zero. The exact coarse plateau also makes the current independent of the full internal block there.

## Scope

This construction closes one coarse flattening with the exact compatible tree factor, including its mixed and outer terms. It has an isotropic fine endpoint, unlike the separable endpoint of the earlier two-vector potential. Thus it can be compared directly with the positive global radial field supplied by the common tree-weight identity.

The [common tree-weight construction](common-cluster-tree-weight.md) supplies the separate incompatible-tree estimate, including its derivative losses, and assembles the disjoint binary cones using the same global weight. The present note supplies its compatible one-cone calculation. Simultaneous flattenings at intersecting nested cluster strata, their physical reconstructions, and a uniform bounded-coefficient regularization for this logarithmic profile remain separate requirements. No global SU(4) first-moment conclusion is drawn here.
