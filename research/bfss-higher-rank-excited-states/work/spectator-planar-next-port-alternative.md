# Spectator planar next-port alternative

Date: 2026-10-22. Batch: 077. Status: a new analytic classification of the flight after the accepted first planar return; the classification does not yet select the actual unstable branch's second flight. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The input is the exact invariant sector and finite-return theorem in [spectator-planar-side-return](spectator-planar-side-return.md). No numerical integration, trajectory enclosure, Hessian calculation, or earlier certificate is rerun.

After the first accepted crossing of \(c=0\), almost every normalized datum in this exact two-coordinate sector reaches \(c=0\) again at a finite time. There are exactly two exceptional normalized data: one tends to the phase-space origin at infinite physical time, and the other approaches the opposite planar escape at finite physical time. This statement concerns the one-dimensional normalized section, not ambient measure. The distinguished datum delivered by the actual unstable branch has not yet been excluded from those two exceptions.

## Exact incoming section

Use the accepted variables \(x,z\), and after the first crossing set \(y=-z\). The equations and zero-energy relation are

$$
\begin{aligned}
\ddot x&=-\kappa x^3+\beta xy^2,
&\ddot y&=\alpha y^3-\beta x^2y,\\
0=H&=\frac12(\dot x^2-\dot y^2)
+\frac\kappa4x^4-\frac\beta2x^2y^2+\frac\alpha4y^4,
&\beta&=6\alpha>\kappa>0.
\end{aligned}
\tag{1}
$$

All physical moments remain zero on this exact invariant sector. At the incoming section,

$$
y=0,\qquad x=X>0,\qquad
\dot x=\eta X^2,\qquad
\dot y=X^2\sqrt{\eta^2+\kappa/2}>0.
\tag{2}
$$

Quartic homogeneity removes \(X\), leaving \(\eta\in\mathbb R\). Immediately after (2), the orbit lies in \(x,y>0\), with

$$
L:=y\dot x-x\dot y<0,
\qquad
\dot L=xy\bigl[(\beta-\alpha)y^2+(\beta-\kappa)x^2\bigr]>0,
\qquad
\frac{d}{dt}\frac xy=\frac L{y^2}.
\tag{3}
$$

The sign of \(L\) here is opposite to the sign used for the accepted first return.

## Positive angular quantity

The accepted return theorem extends to every zero-energy datum with \(x,y>0\) and \(L>0\), regardless of the initial sign of \(\dot y\): the orbit reaches \(y=0\) at a finite time, with \(x>0\) and \(\dot y<0\).

Only the case \(\dot y\le0\) needs an argument. Until \(\dot y\) becomes positive, \(y\le y_0\), so

$$
\frac{d}{dt}\frac xy\ge\frac{L_0}{y_0^2}>0.
$$

If \(y\) has not already reached zero and \(\dot y\) has not become positive, the ratio reaches \(1/2\) in finite time. Thereafter

$$
\ddot y\le-\frac\alpha2y^3<0,
$$

and its negative velocity forces a finite zero. If \(\dot y\) becomes positive first, apply the accepted theorem at that point. No finite singularity is hidden in the decreasing part: \(y\) is bounded and \(\ddot x\le\beta y_0^2x\) bounds positive \(x\) on every finite interval. The increasing ratio prevents an earlier zero of \(x\); at the final zero, \(L=-x\dot y>0\) prevents a simultaneous zero of \(x\).

Consequently, the flight from (2) has a finite next \(y=0\) crossing whenever either of the following events occurs:

* \(L\) reaches zero at an interior point. Equation (3) makes it immediately positive; the next crossing has \(x>0\).
* \(x\) reaches zero while \(y>0\). Uniqueness gives \(\dot x<0\) at this first zero. With \(X_1=-x\), the new angular quantity is \(-L>0\), so the next crossing has \(x<0\). There is no second zero of \(x\) before that crossing.

A finite simultaneous zero of \(x,y\) is a third possibility. At that event zero energy and uniqueness give

$$
\dot x=\dot y<0.
\tag{4}
$$

Thus it is itself a transverse next \(y=0\) crossing. The normalized coordinate \(\dot x/x^2\) fails there, but the Cartesian phase-space port remains regular. In particular, a finite passage through the configuration origin must not be counted as a nonreturn end.

## No-event classification

Suppose none of the preceding finite events occurs. Then throughout the maximal future interval,

$$
x,y>0,\qquad L<0,\qquad
r:=x/y\downarrow\ell\ge0,
\qquad
\ddot y=c(t)y^3,
\quad c(t):=\alpha-\beta r(t)^2\ \text{increases}.
\tag{5}
$$

There are exactly two possible future behaviors.

### Bounded future

If \(y\) is bounded, then \(x\le r(t_0)y\) is bounded after any interior time \(t_0\). A finite terminal time would extend by the smooth polynomial equations, producing one of the excluded finite events. Thus the future interval is infinite. Bounded configuration and acceleration also bound velocity: integration of each velocity over an interval of fixed length gives a bound in terms of the configuration and acceleration bounds.

The increasing negative function \(L\) has limit zero. Indeed, a strictly negative limit would make \(\dot r=L/y^2\) bounded above by a negative constant, contradicting \(r>0\). The compact omega-limit set therefore lies in \(L=0\), and its invariance places it in \(\dot L=0\), hence on the union of the axes.

At \(y=0,x>0\), the equations \(L=0,H=0\) are incompatible. At \(x=0,y>0\), they force \(\dot x=0\) and

$$
\dot y=\pm\sqrt{\alpha/2}\,y^2.
$$

Either pure planar orbit is unbounded in one time direction and cannot belong to a compact invariant omega-limit set. At \(x=y=0\), a nonzero null velocity leaves the closed positive quadrant in one time direction; it too cannot belong to this limit set. Therefore

$$
(x,y,\dot x,\dot y)\longrightarrow0.
\tag{6}
$$

The coefficient \(c(t)\) must eventually be positive. Otherwise positive \(y\to0\) would remain concave, and an eventual negative velocity would force a finite zero. Hence \(c(t)\to c_\infty>0\), and eventually \(\dot y<0\). Multiplying \(\ddot y=c(t)y^3\) by \(\dot y\) and integrating to the zero limit gives

$$
\frac{c(t)}2y^4\le\dot y^2\le\frac{c_\infty}2y^4,
\qquad
y(t)\sim\sqrt{\frac2{c_\infty}}\,\frac1t.
\tag{7}
$$

If \(\ell>0\), equation (3) gives \(\dot L\ge C y^4\) for some \(C>0\). Since \(L(\infty)=0\), (7) implies \(L(t)\le-C_1t^{-3}\), and hence \(\dot r\le-C_2/t\), which contradicts \(r>0\). Thus

$$
\boxed{
\ell=0,\qquad
y(t)\sim\sqrt{\frac2\alpha}\,\frac1t,
\qquad x/y\longrightarrow0,
\qquad \dot y/y^2\longrightarrow-\sqrt{\alpha/2}.
}
\tag{8}
$$

Zero energy also gives \(\dot x/y^2\to0\). This is approach to the phase-space origin in the negative planar direction, not a finite second port.

### Unbounded future

If \(y\) is unbounded, \(c(t)\) must become strictly positive. If it stayed nonpositive, then \(y\) would be concave and could grow only over infinite time, while \(r\ge1/\sqrt6\) and (3) would force \(L\) to become positive. Once \(c\ge c_0>0\), unbounded \(y\) eventually has \(\dot y>0\). Integration in \(y\) gives

$$
\dot y(t_1)^2+\frac{c_0}2\bigl(y^4-y(t_1)^4\bigr)
\le\dot y^2
\le\dot y(t_1)^2+\frac\alpha2\bigl(y^4-y(t_1)^4\bigr).
\tag{9}
$$

The lower bound forces blow-up at a finite time \(T\). If \(\ell>0\), the upper bound in (9) and \(\dot L\ge C y^4\) give

$$
\int^{T}\dot L\,dt
\ge C_1\int^\infty y^2\,dy=\infty,
$$

contradicting \(L<0\). Thus \(\ell=0\), \(c(t)\to\alpha\), and (9), with the limiting coefficient, yields

$$
\boxed{
y(t)\sim\sqrt{\frac2\alpha}\,\frac1{T-t},
\qquad x/y\longrightarrow0,
\qquad \dot y/y^2\longrightarrow\sqrt{\alpha/2}.
}
\tag{10}
$$

The boundedness of \(L\) further gives

$$
0<r(t)=-\int_t^T\frac{L(s)}{y(s)^2}\,ds
=O((T-t)^3),\qquad x(t)=O((T-t)^2)\longrightarrow0.
\tag{11}
$$

The \(x\) equation then bounds \(\ddot x\); it follows that \(\dot x\to0\). In particular this end is the opposite planar escape, with the axial coordinate approaching zero. It is not an escape with two comparable diverging coordinates.

## Exceptional normalized datum

The preceding alternatives can be sharpened to an exact description of the section domain without any shooting computation. On \(y>0\), set

$$
ds=y\,dt,\qquad
r=x/y,\qquad a=\dot x/y^2,\qquad b=\dot y/y^2,
\qquad h=\sqrt{\alpha/2}.
$$

The exact scale-independent flow is

$$
\begin{aligned}
\frac{dr}{ds}&=a-rb,\\
\frac{da}{ds}&=-\kappa r^3+\beta r-2ab,\\
\frac{db}{ds}&=\alpha-\beta r^2-2b^2,
\end{aligned}
\qquad
a^2-b^2+\frac\kappa2r^4-\beta r^2+\frac\alpha2=0.
\tag{12}
$$

Near \(P_\pm=(0,0,\pm h)\), the energy surface is smooth and two-dimensional. Its linearization in \((r,a)\) is

$$
\begin{pmatrix}-b&1\\\beta&-2b\end{pmatrix}.
$$

At \(P_+\) its roots are \(2h,-5h\); at \(P_-\) they are \(5h,-2h\). Each is a hyperbolic saddle with exactly one local stable branch in \(r>0\). Equations (8) and (10), including the energy consequence \(a\to0\), show that every no-event orbit converges to one of these saddles in \(s\to\infty\). It therefore lies on the corresponding unique positive-\(r\) stable branch.

Both stable branches have \(a-rb<0\) near their endpoint: its leading term is \(-5hr\) at \(P_+\) and \(-2hr\) at \(P_-\). Reverse physical time on either branch. Its angular quantity is then positive, so the extended return lemma proves a finite previous \(y=0\) crossing with \(x>0\). This crossing is the unique nearest previous port, since the entire intervening segment has \(y>0\). Each branch therefore contributes one normalized incoming datum (2). Homogeneity and uniqueness show that varying the lift's scale changes \(X\), not \(\eta\).

Let these two values be \(\eta_{\mathrm{esc}}\) and \(\eta_{\mathrm{org}}\). They are distinct, because the same initial datum cannot have both future endpoints. The next-port domain is exactly

$$
\boxed{
\mathcal D_{\mathrm{next}}
=\mathbb R\setminus\{\eta_{\mathrm{esc}},\eta_{\mathrm{org}}\}.
}
\tag{13}
$$

At every point in this domain, the next \(y=0\) crossing is transverse. The Cartesian first-hitting map is smooth locally, including at a simultaneous configuration-origin passage. Before the crossing, there is at most one zero of \(x\). Equation (13) does not give a uniform return time near either deleted value, or a global bound on repeated flights.

## Distinguished shooting gap

Denote by \(\eta_u\) the first \(c=0\) datum of the accepted positive axial unstable branch, normalized as in (2). Its existence is proved in the accepted first-return note, but that proof does not locate \(\eta_u\) relative to the two values in (13).

There is one exact reversibility identity. Reverse the accepted trajectory from its first \(z=0\) crossing, and use its positive \(z\) coordinate as the new \(y\). This gives the stable branch tending to the origin in (8), and reverses \(\dot x\) on the section. Therefore

$$
\eta_{\mathrm{org}}=-\eta_u.
\tag{14}
$$

Thus the distinguished trajectory can enter the infinite-time origin alternative only if \(\eta_u=0\). The finite planar-escape alternative would require \(\eta_u=\eta_{\mathrm{esc}}\). Neither equality has been excluded here. In particular, no diagnostic shooting value is promoted to a rigorous selection of the second flight.

## Finite iteration

The finite return map preserves the canonical section form \(dx\wedge dp_x\), with \(p_x=\dot x\). Homogeneity writes its Cartesian output as

$$
x_{\mathrm{out}}=A(\eta)X,\qquad
p_{x,\mathrm{out}}=B(\eta)X^2.
$$

Since \(dx\wedge dp_x=X^2\,dX\wedge d\eta\) on the incoming section, symplecticity gives

$$
A B'-2A'B=1.
\tag{15}
$$

At an origin passage, \(A=0\) and \(B\ne0\), so \(A'B=-1/2\). Such passages are isolated section data and remain smooth Cartesian returns. Where \(A\ne0\), reflect \(x,p_x\) together when necessary, and reflect \(y,p_y\) to put the next flight back into the incoming convention (2). Its new normalized datum is

$$
f(\eta)=\frac{\operatorname{sgn}(A)B}{A^2},
\qquad
|A|^3 f'(\eta)=1.
\tag{16}
$$

Thus \(f\) is a local diffeomorphism wherever this normalized chart applies. The preimage of any point is countable. Removing the two true nonreturn values, the isolated origin-chart values, and their successive preimages removes at most a countable set of initial \(\eta\). Every remaining datum has \(N\) successive transverse \(c=0\) crossings for every finite \(N\). The auxiliary removal of origin-chart values is only for this simple iteration argument; those values are physical returns, as (4) and (15) show.

This conclusion does not assert that the crossing times tend to infinity, that the complete orbit is bounded, or that the distinguished value \(\eta_u\) avoids the exceptional set. The classification supplies a global domain statement for the exact invariant-sector next-port map and two precise nonreturn endpoints. Selecting the actual unstable branch in that domain remains the concrete shooting gap. It also remains separate from reinjection into an occupied tube, iteration of the full ninety-dimensional map, and quantum propagation with the complete Clifford coefficient and domain.
