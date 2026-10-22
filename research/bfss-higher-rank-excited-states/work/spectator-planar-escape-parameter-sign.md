# Spectator planar escape-parameter sign

Date: 2026-10-22. Batch: 078. Status: a new analytic strict-sign theorem for the finite-escape exception; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the exact invariant-sector equations in [the first-return theorem](spectator-planar-side-return.md), the two-exception classification in [the next-port alternative](spectator-planar-next-port-alternative.md), and the accepted physical parameter box in [the finite-flight note](spectator-planar-finite-flight.md#exact-shooting-family). No numerical flight, coefficient calculation, Hessian, or earlier certificate is rerun.

The finite planar-escape exception has strictly negative normalized incident shear momentum:

$$
\boxed{\eta_{\mathrm{esc}}<0.}
\tag{1}
$$

The proof applies whenever \(\beta=6\alpha\) and \(0<\kappa<4\alpha\), with the accepted condition \(\beta>\kappa\) used for the finite previous-port theorem. All of these inequalities hold throughout the accepted physical parameter box. In particular, its coarse consequences \(\mu>9/20\), \(0<\kappa<3/4\) already imply

$$
4\alpha=12\mu^2>12(9/20)^2=243/100>3/4>\kappa.
\tag{2}
$$

The separate identity \(\eta_{\mathrm{org}}=-\eta_u\) was proved in the next-port note. Consequently a proof that the distinguished first-port parameter satisfies \(\eta_u>0\) separates it from both nonreturn values. This note supplies the analytic sign in (1), without assigning a numerical value to either shooting parameter.

## Reversed escape branch

Use the exact zero-energy equations

$$
\begin{aligned}
\ddot x&=-\kappa x^3+\beta xy^2,
&\ddot y&=\alpha y^3-\beta x^2y,\\
0&=\frac12(\dot x^2-\dot y^2)
+\frac\kappa4x^4-\frac\beta2x^2y^2+\frac\alpha4y^4.
\end{aligned}
\tag{3}
$$

Reverse physical time on the exceptional branch which escapes with \(y>0\) at its finite future endpoint. Its original forward shear coordinate is positive and tends to zero. The reversed branch remains in \(x,y>0\) until its finite next \(y=0\) crossing, where \(x>0\). This finite crossing follows from the accepted positive-angular-quantity theorem, as already used to construct \(\eta_{\mathrm{esc}}\).

Put

$$
h=\sqrt{\alpha/2},\qquad
ds=y\,dt,\qquad
r=x/y,\qquad
a=\dot x/y^2,\qquad
b=\dot y/y^2.
\tag{4}
$$

The reversed branch is the positive-\(r\) unstable branch at
\(P_-=(0,0,-h)\) with unstable root \(5h\). The exact constrained shape flow is

$$
\begin{aligned}
r_s&=a-rb,\\
a_s&=\beta r-\kappa r^3-2ab,\\
b_s&=\alpha-\beta r^2-2b^2,
\end{aligned}
\qquad
a^2-b^2+\frac\kappa2r^4-\beta r^2+h^2=0.
\tag{5}
$$

The local unstable manifold is a smooth graph over \(r\). Its reflection symmetry \((r,a,b)\mapsto(-r,-a,b)\) gives an odd graph for \(a\) and an even graph for \(b\). Its first terms are

$$
\boxed{
\begin{aligned}
a&=4hr+\frac{4\alpha-\kappa}{17h}\,r^3+O(r^5),\\
b&=-h-2hr^2+O(r^4).
\end{aligned}}
\tag{6}
$$

For completeness, write \(q=a/r\) and \(t=-b\). Then

$$
r_s=r(q+t),\qquad
q_s=\beta-\kappa r^2+qt-q^2,
\qquad
t^2=h^2+(q^2-\beta)r^2+\frac\kappa2r^4.
\tag{7}
$$

The tangent gives \(q(0)=4h\), \(t(0)=h\); the energy equation gives \(t=h+2hr^2+O(r^4)\). If \(q=4h+q_2r^2+O(r^4)\), invariance gives

$$
10h q_2=8h^2-\kappa-7h q_2,
\qquad
q_2=\frac{8h^2-\kappa}{17h}
=\frac{4\alpha-\kappa}{17h}>0,
$$

which proves (6).

At \(b=-h\) and \(r>0\), equation (5) gives \(b_s=-\beta r^2<0\). The expansion (6) therefore places the reversed branch in the forward invariant region \(b<-h\). In particular,

$$
w:=-\dot y>0
\tag{8}
$$

throughout its quadrant flight: this exceptional branch has no radial turn when followed back to the incident port.

## Strict momentum barrier

Along the reversed branch define

$$
F:=\dot x-4hxy.
\tag{9}
$$

By (6), \(F=xy(q-4h)>0\) sufficiently close to its planar endpoint. We show that it cannot reach zero while \(x>0,y\ge0,w>0\).

At any proposed zero of \(F\), one has \(\dot x=4hxy\). Zero energy then gives

$$
w^2=h^2y^4+4h^2x^2y^2+\frac\kappa2x^4,
\tag{10}
$$

while differentiation of (9) using the exact equations yields

$$
\dot F=x\bigl(4hw-4h^2y^2-\kappa x^2\bigr).
\tag{11}
$$

The quantity \(hy^2+\kappa x^2/(4h)\) is positive. A direct square comparison gives

$$
\begin{aligned}
w^2-\left(hy^2+\frac{\kappa x^2}{4h}\right)^2
&=(8h^2-\kappa)
\left(\frac{x^2y^2}{2}+\frac{\kappa x^4}{16h^2}\right)\\
&=(4\alpha-\kappa)
\left(\frac{x^2y^2}{2}+\frac{\kappa x^4}{16h^2}\right)>0.
\end{aligned}
\tag{12}
$$

Together with \(w>0\), this implies

$$
w>hy^2+\frac{\kappa x^2}{4h},
\qquad \dot F>0.
\tag{13}
$$

A differentiable function which is positive immediately before its first zero cannot have a strictly positive derivative at that zero. Hence no such zero occurs. The comparison remains strict at \(y=0\), because \(x>0\) and \(\kappa>0\). At the finite reversed section crossing,

$$
\dot x=F>0.
\tag{14}
$$

Reversing time again leaves \(x\) unchanged and reverses its momentum. Therefore the original incoming escape datum satisfies

$$
\eta_{\mathrm{esc}}
=-\frac{\dot x_{\mathrm{reversed}}}{x_{\mathrm{port}}^2}<0,
$$

which is (1).

The proof uses the actual indefinite Hamiltonian and its exact invariant sector. It gives no ambient open-set escape or return claim, no uniform negative numerical margin for \(\eta_{\mathrm{esc}}\), and no quantum reducing subspace.
