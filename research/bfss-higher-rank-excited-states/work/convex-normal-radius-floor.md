# Convex normal radius floor

Date: 2026-10-16. Batch: 052. Status: an explicit convex normal flattening with a positive current throughout its transition, including the actual compatible tree weight and the incompatible-tree contribution. The unit [ENTRY](../ENTRY.md) was read in full. The construction uses the accepted binary potential and the pair geometry from [pair stratum current](su4-pair-stratum-current.md). These new deductions await independent review. The finite bounded-current regularization is a separate step.

## Pair data and result

Let $y\in\mathbb R^{18}$ be the mass-normalized macro coordinate of a selected $2+1+1$ partition, $x\in\mathbb R^9$ its retained pair coordinate, and

$$
R=|y|,\qquad s=|x|,\qquad t=s/R.
\tag{1}
$$

On the narrow pair tube, the accepted convex potential $\Phi_{\rm bin}$ is radial in $x$. Write it as $\Phi_*(y,s)$. Its restriction $\phi(y)=\Phi_*(y,0)$ is the corresponding three-block binary potential. The actual compatible tree weight has the form

$$
w_c=s^{-9/2}B(y,s^2),\qquad B_0(y)=B(y,0),
\qquad \mathcal R_{B_0}^{,y}[\phi]\ge c_0R,
\tag{2}
$$

with $c_0>0$. The superscript means that this remainder uses only macro derivatives. The pair geometry shows that every modification which is not already identically zero lies in a compact macro-angular set where all macro gaps are bounded below by a fixed multiple of $R$. Thus $B_0$, its logarithmic derivatives, and the required finite scaled derivatives of $\Phi_*$ are uniformly controlled there. No lower bound on the normal curvature is assumed.

There are fixed scales $0<\eta<\delta$ and a convex homogeneous radius $\mathsf G(R,s)$ satisfying

$$
\mathsf G(R,s)=c_*R\quad(s\le\eta R),
\qquad \mathsf G(R,s)=s\quad(s\ge\delta R),
\qquad s\le\mathsf G(R,s)\le\delta R\quad(s\le\delta R),
\tag{3}
$$

such that

$$
\boxed{
\Phi_{\rm new}(y,x)=\Phi_*(y,\mathsf G(R,|x|)),
\qquad
\operatorname{Hess}\Phi_{\rm new}\ge0,
\qquad
\mathcal R_w[\Phi_{\rm new}]\ge c_1R>0
}
\tag{4}
$$

throughout the pair tube, for the full common tree weight $w$, not only its compatible part. The constant $c_1$ is fixed after a finite analytic choice of parameters. The potential is exactly independent of the full pair coordinate on its inner tube and agrees to all orders with the old potential outside its outer tube. The inner value need not equal $\phi(y)$; it differs by a controlled $O(\delta^2R^5)$ term.

The construction remains convex and positive where the old normal curvature tends to zero at a binary plateau edge. This is the point that a strictly positive normal Hessian or an endpoint-only argument would not cover.

## Explicit radius

Choose a fixed smooth nonincreasing $\chi$, equal to one on $(-\infty,0]$ and zero on $[1,\infty)$. Put $M_j=\|\chi^{(j)}\|_\infty$. Choose a large finite logarithmic length $L$ and set $a=\delta e^{-L}$. On $0<t\le\delta$ define

$$
\begin{aligned}
m(t)&=1+3\chi\left(\frac{\log(t/a)}L\right),\\
b(t)&=\delta\exp\left[-\int_t^\delta m(v)\frac{dv}{v}\right],\\
H(t)&=\frac{\delta^2}{2}-\int_t^\delta b(v)\,dv.
\end{aligned}
\tag{5}
$$

Extend $b=t$ and $H=t^2/2$ for $t\ge\delta$. For $t\le a$, $b=\beta t^4$ with a finite $\beta>0$. With $D=t\partial_t$,

$$
1\le m\le4,
\quad Dm\le0,
\quad |Dm|,|D^2m|\le1,
\quad 0<b\le t,
\quad \frac{t^2}2\le H\le\frac{\delta^2}2.
\tag{6}
$$

The derivative bounds hold once $L$ exceeds fixed multiples of $M_1$ and $\sqrt{M_2}$. Moreover $H(0)\ge3a^2/10$: integrate $b\le t$ on $[a,\delta]$ and $b=\beta t^4$, $\beta a^3\le1$, on $[0,a]$.

Use the fixed smooth monotone switch $\theta$ from [positive cluster plateau current](positive-cluster-plateau-current.md), with $\theta=0$ below one and $\theta=1$ above two. Let $H_5'=z^4\theta(z)$, with $H_5=z^5/5$ for $z\ge2$ and $H_5\ge z^5/5$. For $2\eta<a$, replace (5) only below $2\eta$ by

$$
H(t)=H(0)+\beta\eta^5H_5(t/\eta).
\tag{7}
$$

The old $H(0)$ appears on the right. All derivatives match at $2\eta$. The inequalities $H\ge t^2/2$, $b=H'\le t$, and $b'\ge b/t$ persist. The upper bound $H\le\delta^2/2$ follows from monotonicity and its endpoint value. Define

$$
h(t)=\sqrt{2H(t)},
\qquad \mathsf G(R,s)=Rh(s/R).
\tag{8}
$$

The scalar identities

$$
h''=\frac{2Hb'-b^2}{h^3}\ge0,
\qquad h-th'=\frac{2H-tb}{h}\ge0,
\qquad h'\ge0
\tag{9}
$$

prove that $\mathsf G$ is convex and nondecreasing in both nonnegative arguments. It is therefore convex as a function of the two vector norms $(|y|,|x|)$. Equation (3) follows, with $c_*=\sqrt{2[H(0)+\beta\eta^5H_5(0)]}$.

The function $(y,u)\mapsto\Phi_*(y,u)$ is convex and nondecreasing in $u\ge0$: it is a linear restriction of the convex pair-even potential. Composition with the convex last argument $\mathsf G$ preserves convexity. This proves the Hessian statement in (4) without a positive lower bound on any old Hessian eigenvalue.

## Slow anisotropy budget

It is useful to control more than $1\le m\le4$. Define

$$
X=b'-b/t=(m-1)b/t,
\qquad
\kappa_L=\max\{\|X\|_\infty,\|DX\|_\infty,\|D^2X\|_\infty\}
\tag{10}
$$

first for the untrimmed profile (5). On the logarithmic ramp, set
$\tau=\log(t/a)/L$ and $J(\tau)=\int_\tau^1\chi(v)\,dv$. Then

$$
\frac bt=e^{-3LJ},
\qquad J\ge\frac{\chi^2}{2M_1},
\qquad
\sup\chi^k e^{-3LJ}
\le\left(\frac{kM_1}{3eL}\right)^{k/2}.
\tag{11}
$$

The middle inequality follows by integrating the Lipschitz lower triangular bound for the monotone $\chi$. In particular,

$$
\begin{aligned}
\|X\|_\infty&\le\sqrt{\frac{3M_1}{eL}},\\
\|DX\|_\infty&\le\left(3+\frac6e\right)\frac{M_1}{L},\\
\|D^2X\|_\infty&\le\frac{3M_2}{L^2}
+\left(\frac{27}{\sqrt{3e}}+\frac{27}{e^{3/2}}\right)
\left(\frac{M_1}{L}\right)^{3/2}.
\end{aligned}
\tag{12}
$$

These bounds also cover $t\le a$, where $X=3\beta t^3$. Thus $\kappa_L$ can be made arbitrarily small by increasing one finite $L$.

For the flat start (7), with $z=t/\eta$, the exact expressions are

$$
\begin{aligned}
X&=\beta t^3(3\theta+z\theta'),\\
DX&=\beta t^3(9\theta+7z\theta'+z^2\theta''),\\
D^2X&=\beta t^3(27\theta+37z\theta'+12z^2\theta''+z^3\theta''').
\end{aligned}
\tag{13}
$$

Their additional budget is at most $C_\theta\beta\eta^3$. It can be made small after $L$ and $\delta$ have been fixed.

There is no uncontrolled derivative blowup when $\eta$ is subsequently decreased. Since $\beta a^3\le1$, direct differentiation in the ramp and flat start gives

$$
|H^{(j)}|\le C_{L,\theta}\delta^{2-j},
\qquad |h^{(j)}|\le C_{L,\theta}\delta^{1-j},
\qquad 0\le j\le4,
\tag{14}
$$

uniformly for all $\eta\le a/4$. For example $h\ge\sqrt{3/5}\,a$ and $b^{(j)}$ is bounded by $C_\theta a^{1-j}$ for $j\le3$. The constants in (14) are finite; dependence on the already fixed $L$ is allowed.

## Normal remainder

For a radial scalar function $f(s)$ in nine dimensions, with normal weight $s^{-9/2}$, its purely normal ground-state remainder is

$$
\mathcal I_s[f]
=-\frac14f^{(4)}+\frac{f^{(3)}}{2s}
-\frac{3f''}{4s^2}+\frac{12f'}{s^3}.
\tag{15}
$$

The dimension cancellation uses exactly the exponent $9/2$. For the dimensionless $H$ and $b=H'$, let $I[H]$ denote the corresponding expression in $t$. On the slow ramp,

$$
I[H]=\frac{b}{4t^3}
\left[45+(3-m)(m-1)^2+(5-3m)Dm-D^2m\right]
\ge7b/t^3.
\tag{16}
$$

The quartic profile has the additional exact identity

$$
\begin{aligned}
I[H^2]
&=2H I[H]-2bb''-\frac32(b'-b/t)^2\\
&=2H I[H]
-2\left[\frac{(7m-3)(m-1)}4+Dm\right]\frac{b^2}{t^2}.
\end{aligned}
\tag{17}
$$

Since $Dm\le0$, (6), (10), and (16) give

$$
\boxed{
I[H^2]\ge\left(7-\frac{25}{2}\kappa_L\right)\frac bt\ge0
\quad\text{if }\kappa_L\le\frac14.
}
\tag{18}
$$

This condition is achieved by the explicit finite length in (12). A bound on $m$ alone would not supply (18).

On the flat start, substitution of $b=\beta t^4\theta(t/\eta)$ into (15) gives exactly

$$
I[H]=\beta t\left[
9\theta-\frac{23}{4}z\theta'
-\frac52z^2\theta''-\frac14z^3\theta'''
\right].
\tag{19}
$$

Thus, writing $N_j=\|\theta^{(j)}\|_\infty$,

$$
I[H]\ge-\beta\eta(23N_1+20N_2+4N_3),
\qquad
I[H^2]\ge-C_\theta(\delta^2\beta\eta+\beta^2\eta^6).
\tag{20}
$$

The second estimate follows directly from (17), $H\le\delta^2/2$, and the finite derivatives in (13). These losses can be made arbitrarily small without dividing by a normal-curvature coefficient.

## Exact composition and mixed derivative

The old potential is smooth and even in its radial normal variable. On the fixed macro-angular set define

$$
f_{\widehat y}(u)=R^{-5}\Phi_*(y,R\sqrt{2u}),
\qquad
\Phi_{\rm new}=R^5f_{\widehat y}(H(t)),
\qquad f_{\widehat y}'\ge0.
\tag{21}
$$

The last inequality follows from convexity and evenness of the old potential. The function $f$ is smooth through $u=0$. Its derivatives through order four, together with the finite macro derivatives used below, have a fixed analytic bound. For example one can take a normalized $C^6$ bound on $f(\widehat y,u)$ on a fixed compact neighborhood of $u=0$. This involves only the previously specified old profile and geometry, and no inverse normal curvature.

For any such scalar $f$, direct differentiation gives the exact normal identity

$$
\boxed{
\begin{aligned}
I[f(H)]={}&f'(H)I[H]
+f''(H)\left[-\frac34X^2-bb''\right]\\
&+f'''(H)\left[-\frac{b^3}{t}-\frac32b^2X\right]
-\frac14f^{(4)}(H)b^4.
\end{aligned}
}
\tag{22}
$$

The complete nonnegative coefficient $f'(H)$ is retained. Since
$tb''=DX+X$, the second bracket is $O(\kappa_L+C_\theta\beta\eta^3)$; the third and fourth are $O(\delta^2)$ and $O(\delta^4)$. Equations (16) and (20) therefore give a normal lower bound $-C[\kappa_L+\delta^2+C_\theta\beta\eta]R$. No Taylor remainder has been multiplied by an uncontrolled inverse normal radius.

For the product weight $w_0=s^{-9/2}B_0(y)$, the entire mixed part has a useful exact form:

$$
\boxed{
\mathcal R_{w_0}[\Phi]
=\mathcal I_s[\Phi]+\mathcal R_{B_0}^{,y}[\Phi]
-\left(\nabla_y\log B_0\cdot\nabla_y+\frac12\Delta_y\right)
\left(\Phi_{ss}-\frac{\Phi_s}s\right).
}
\tag{23}
$$

To verify it, expand the two Laplacians and the Hessian contraction in the definition of $\mathcal R$. The mixed first-derivative coefficient is $2p-d+1=1$ and the mixed Laplacian coefficient is $p-(d-1)/2=1/2$, with $p=d/2=9/2$. This combines all cross terms into (23).

For the exact composition (21), the last argument in (23) is

$$
\Phi_{ss}-\Phi_s/s
=R^3\left[f'(H)X+f''(H)b^2\right].
\tag{24}
$$

Its macro derivatives through order two cost at most
$C[\kappa_L+\delta^2+C_\theta\beta\eta^3]R$ in (23). Indeed a macro derivative of $t$ becomes $R^{-1}D$, the first two $D$ derivatives of $X$ have the bound (12)–(13), and $D^j(b^2)=O(\delta^2)$ for $j\le2$. Also $D^jH=O_\theta(\delta^2)$ for $j\le4$, both on the ramp and on the flat start. Thus every macro derivative through order four of $\Phi_{\rm new}-\phi$ is $O_\theta(\delta^2R^{5-j})$, so the macro-only remainder changes by $O_\theta(\delta^2R)$. Consequently

$$
\boxed{
\mathcal R_{w_0}[\Phi_{\rm new}]
\ge\left[c_0-C\kappa_L-C_\theta\delta^2
-C_\theta\beta\eta\right]R.
}
\tag{25}
$$

The harmless $\beta\eta^3$ term was included in $\beta\eta$ by taking $\eta\le1$. The proof uses the full first term in (22), so it does not require positivity or a relative bound for any higher normal Taylor coefficient.

## Actual compatible weight

The compatible factor is not exactly $B_0$. The [exact tree contraction](su4-pair-stratum-current.md) gives

$$
q(y,s):=\frac{B(y,s^2)}{B_0(y)}
=1-k(y)s^2+O(s^4/R^4),
\qquad k(y)\ge0,
\tag{26}
$$

with the corresponding finite scaled derivatives. The sign follows because each compatible factor involving the normal coordinate is $(u(y)^2+s^2)^{-a/2}$ with $a>0$. A positive weighted sum has the same sign for its first $s^2$ coefficient.

For any positive radial $q(y,s)$, the terms in $\mathcal R_{qw_0}-\mathcal R_{w_0}$ containing only normal derivatives of $q$ satisfy the exact identity

$$
\boxed{
\Delta\mathcal R_{\rm normal}
=-\frac{q_s}{q}\Phi_{sss}
-\frac{q_{ss}-q_s/s}{q}\Phi_{ss}.
}
\tag{27}
$$

Again $p=d/2$ cancels every term proportional to $\Phi_s$. Equation (26) therefore has leading contribution $2ks\Phi_{sss}$, not an unrestricted $O(R)$ quadratic error. The exact composition gives

$$
s\Phi_{sss}
=R^3\left[f'(H)(DX+X)
+3f''(H)tbb'+f'''(H)tb^3\right].
\tag{28}
$$

Since $k=O(R^{-2})$, its entire contribution is bounded by
$C[\kappa_L+\delta^2+C_\theta\beta\eta^3]R$. This estimate does not need to divide by $f'(H)$ and does not require a sign for the higher derivatives of $f$.

Every remaining term has a macro derivative of $q$ or an $O(s^4)$ normal remainder from (26). A macro derivative supplies $O(s^2/R^3)$, a mixed derivative supplies $O(s/R^3)$, and the remainders in (27) supply $O(s^3/R^4)$ or $O(s^2/R^4)$. Inserting the explicit $b,b',b'',b'''$ bounds shows that these terms are bounded by $C_\theta\delta^2R$. For example the potentially largest factors reduce to $tb$, $t^2b'$, or $t^3b''$, each $O(\delta^2)$ on the ramp; the same bound follows from (7) on the flat start. Thus (25) persists for $w_c$, after increasing its finite constants:

$$
\mathcal R_{w_c}[\Phi_{\rm new}]
\ge\left[c_0-C\kappa_L-C_\theta\delta^2
-C_\theta\beta\eta\right]R.
\tag{29}
$$

This is uniform as the old normal curvature tends to zero at a binary plateau edge. No inverse normal curvature occurs.

## Incompatible tree and parameter order

On the active macro-angular compact set, every incompatible tree is smooth in the pair coordinate and satisfies

$$
\frac{w_{\rm inc}}{w_c}\le Ct^{9/2},
\qquad |D^j w_T|\le CR^{-j}w_T\quad(j\le2).
\tag{30}
$$

The modified potential's absolute current bound for such a tree is

$$
\mathcal R_{w_T}[\Phi_{\rm new}]
\ge-C_{L,\theta}R
\left(1+\frac b{t^3}+\frac{|b'|}{t^2}
+\frac{|b''|}t+|b'''|\right).
\tag{31}
$$

This follows by differentiating the exact composition (21); the term $f'(H)b'''$ can have a second inverse power of $t$, while the other chain-rule terms have the same bound or a better one. On the ramp, the parenthesis is at most $C(1+b/t^3)$ by (6), and $b\le t$. Weighting (31) by (30) therefore costs at most

$$
C_{L,\theta}R\left(t^{9/2}+bt^{3/2}\right)
\le C_{L,\theta}R\left(\delta^{9/2}+\delta^{5/2}\right).
\tag{32}
$$

On the flat start the derivative parenthesis is bounded by $C_\theta(1+\beta\eta)$; on the exact plateau it is bounded because the potential is independent of $x$. The same fixed smallness budget applies. Since the remainder is linear in the weight before division by that weight, (29)–(32) prove (4) by taking these parameters in order:

* Choose the finite $L$ so that $\kappa_L\le1/4$ and the $C\kappa_L$ cost is a prescribed small fraction of $c_0$.
* Choose $\delta$ below the geometric pair-tube margin and small enough for the finite $C_{L,\theta}(\delta^2+\delta^{5/2}+\delta^{9/2})$ cost.
* Compute $a=\delta e^{-L}$ and $\beta$, then choose $\eta<a/4$ so that the flat-start costs in (20), (25), and (29) are within the remaining fraction of $c_0$.

All choices involve finitely many derivatives of two fixed scalar cutoffs and of the accepted old profile. In particular, reducing $\eta$ does not alter the earlier derivative constant (14). For example these choices can ensure a full-weight lower bound $c_1R$ with $c_1=c_0/4$ after increasing the fixed budgets to include the denominator $1+w_{\rm inc}/w_c$.

## Assembly boundary

The pair geometry establishes that active binary partitions respect the selected pair, so the radial formula used in (4) crosses binary-to-isotropic boundaries without an additional angular cutoff. Distinct narrow pair modification tubes overlap only inside deeper $31$ or $22$ plateaus. Taking $\delta$ sufficiently smaller than their fixed width ensures that the radius inflation still stays inside those plateaus, where the correction is exactly zero. Thus the local construction is compatible with the global convex assembly described in the pair-stratum note. A slightly smaller fixed deep coarse cone remains exactly inactive in every retained child coordinate.

Equations (23), (27), and (32) supply the transition estimates absent from an endpoint argument. They use the actual contracted common tree weight and its incompatible part; no separable-weight transfer is made. The remaining finite-$N$ regularization must retain its own modified quadratic and quartic coefficients. No bounded-current estimate is inferred merely from the unbounded positivity proved here.

The pointwise weight calculations are on the regular set of cluster radii. Their compact-test current bound extends across the selected pair collision by a shrinking cutoff: the new potential is exactly independent of that normal coordinate near the collision, so the corresponding Hessian cutoff cost vanishes. On the deeper collision set the field is the unchanged coarse plateau, and the same argument or the accepted high-codimension density argument applies.
