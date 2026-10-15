# Slow-escape obstruction with a bounded child

Date: 2026-10-16. Batch: 053. Status: an exact conditional obstruction for the four-coordinate classical system, and an analytic construction of nontrivial outward motion approaching a finite-height periodic binary configuration. The first conclusion does not exclude every zero-speed spatial escape; the second is not spatial escape. The unit [ENTRY](../ENTRY.md) was reread in full. The underlying constrained family and energy are those of [the anisotropic corridor](anisotropic-corridor-channel.md).

## Result

Consider a finite-energy solution of

$$
\begin{aligned}
u''&=-(3e^2+v^2+d^2+u^2)u,&
e''&=-6u^2e,\\
v''&=-2u^2v-4d^2v,&
d''&=-2u^2d-4v^2d,
\end{aligned}
\tag{1}
$$

with conserved energy

$$
H=2u'^2+v'^2+d'^2+e'^2
+u^4+2u^2(v^2+d^2+3e^2)+4v^2d^2.
\tag{2}
$$

Assume that $u\not\equiv0$, that the child coordinates $v,d$ are bounded for all sufficiently large positive times, and that $e(t)\to+\infty$. Then, for all sufficiently large $t$, with constants depending only on the energy and a bound for the child,

$$
\boxed{
0<e'(t)\le \frac{C}{e(t)^3},\qquad
A(t)\le \frac{C e'(t)}{e(t)^3},
\qquad
A=u'^2+(3e^2+v^2+d^2)u^2+\frac12u^4.
}
\tag{3}
$$

In particular,

$$
e(t)=O(t^{1/4}),\qquad
u(t)=O(e(t)^{-4}),\qquad
u'(t)=O(e(t)^{-3}),
\tag{4}
$$

and

$$
e'(t)\longrightarrow0,\qquad A(t)\longrightarrow0,
\qquad H_{\rm child}(t)\longrightarrow H,
\quad H_{\rm child}=v'^2+d'^2+4v^2d^2.
\tag{5}
$$

Thus a bounded-child binary end with positive limiting speed is impossible away from the exact invariant subfamily $u\equiv0$. More strongly, any putative zero-speed end growing faster than $t^{1/4}$ is impossible. The pointwise bounds (3) constrain slower ends as well, but do not contradict all of them. Reflection gives the corresponding statement for $e(t)\to-\infty$.

The bounded-child hypothesis is substantive. This argument is complementary to a corrected-action criterion involving integrability of an inverse power of the full fast frequency; it does not assume that integrability and includes some slower growth regimes.

Finite-height outward asymptotes cannot instead be ruled out in this larger family. The construction below produces $u\not\equiv0$, bounded child motion, and $e'(t)>0$ for all sufficiently large $t$, but $e(t)\uparrow e_0<\infty$. Its endpoint is an internal periodic binary configuration, not a radiation end.

## Preliminary exact balance

Write

$$
s=e',\qquad b=v^2+d^2,\qquad
R=(3e^2+b)^{1/2},\qquad W=uu'.
\tag{6}
$$

Once $e>0$, its acceleration is nonpositive. A trajectory tending to $+\infty$ must therefore have $s>0$ throughout that final positive leg, with a limit $s_\infty\ge0$. It cannot have a final zero of $s$: subsequent concavity would prevent positive escape. Nontrivial $u$ also implies $s(t)>s_\infty$ at every finite time on this leg.

The energy gives

$$
0<A\le H/2,\qquad |W|\le\frac{A}{2R},
\qquad u^2\le\frac{H}{6e^2},\qquad 0<s\le\sqrt H.
\tag{7}
$$

The exact differential identities are

$$
\begin{aligned}
A'&=6es u^2+b'u^2,\\
H_{\rm child}'&=-2b'u^2,\\
Q'&=b'u^2,
\qquad Q=A+\frac12s^2=\frac12(H-H_{\rm child}),\\
W'&=A-2R^2u^2-\frac32u^4.
\end{aligned}
\tag{8}
$$

Bounded $v,d$ and the velocity bounds from (2) give a constant bound for $b'$. Also

$$
\int_t^\infty e u^2\,d\tau
=\frac{s(t)-s_\infty}{6},\qquad
\int_t^\infty u^2\,d\tau
\le\frac{s(t)-s_\infty}{6e(t)}.
\tag{9}
$$

It follows from (8)--(9) that $A$ and $H_{\rm child}$ have finite total variation on the final outward leg, and hence limits. For the first term in $A'$ use $6es u^2=-ss'$.

## Vanishing terminal fast energy and speed

The virial identity in (8) gives

$$
\frac{A}{e}
=\left(\frac We\right)'
+\frac{sW}{e^2}
+\left(6e+\frac{2b}{e}\right)u^2
+\frac{3u^4}{2e}.
\tag{10}
$$

Every term on the right has a finite improper integral along the proposed escaping leg. The boundary term is bounded by (7). The second is absolutely integrable because $|sW|/e^2\le C_Hs/e^3$ and $de=s\,dt$. The remaining terms use (9), bounded $b$, and $u^2\le H/(6e^2)$. Therefore

$$
\int^\infty\frac{A(t)}{e(t)}\,dt<\infty.
\tag{11}
$$

Since $e(t)$ grows at most linearly, $\int^\infty dt/e(t)=\infty$. The existing limit of $A$ must consequently be zero.

Integrating $Q'$ now gives

$$
A(t)+\frac{s(t)^2-s_\infty^2}{2}
=-\int_t^\infty b'u^2\,d\tau.
\tag{12}
$$

If $M_1$ bounds $|b'|$, (9) bounds the absolute value of the right side by $M_1(s-s_\infty)/(6e)$. If $s_\infty>0$, the left side is at least $s_\infty(s-s_\infty)$. Since $s-s_\infty>0$, division would give $s_\infty\le M_1/(6e)$ at arbitrarily large $e$, a contradiction. Thus $s_\infty=0$, and (12) becomes

$$
Q(t)=-\int_t^\infty b'u^2\,d\tau.
\tag{13}
$$

The elementary absolute-value estimate in (13) gives only $s=O(e^{-1})$. The following identity captures the oscillation which that estimate loses.

## Corrected transfer identity

Put $k=\sqrt3$ and define

$$
\alpha=1-\frac{ke}{R},\qquad
B=\frac{ke(R'-ks)}{R^2},\qquad
D=\frac{ks(R-ke)}{R^2},
\tag{14}
$$

and the scalar correction

$$
\mathcal G=\alpha A-BW+\frac12 B'u^2.
\tag{15}
$$

All quantities in these formulas are actual functions of the exact solution. In particular $B'$ is the time derivative of (14), not an averaged coefficient. Direct differentiation gives

$$
\boxed{
b'u^2
=\mathcal G'+DA-\frac12 B''u^2-\frac32Bu^4.
}
\tag{16}
$$

Here $D\ge0$, because $b\ge0$, $R\ge ke$, and $s>0$. This sign is useful and is retained.

For clarity, an algebraic derivation uses $A'=2RR'u^2$ and the last identity in (8). If $F=\alpha A$, then

$$
b'u^2-F'
=2ke(R'-ks)u^2-\alpha'A
=DA-BW'-\frac32Bu^4.
$$

Write $-BW'=(-BW)'+B'W$ and $B'W=(B'u^2/2)'-B''u^2/2$. This is exactly (16). No phase average, prescribed radial speed, or sinusoidal approximation appears.

## Coefficient bound and quarter-power restriction

For $e\ge1$, bounded child coordinates and (2) bound $b,b',b'',b'''$. Explicitly,

$$
b''=2(v'^2+d'^2)-4u^2b-16v^2d^2,
\tag{17}
$$

and its derivative is bounded using the equations of $v,d$, bounded child positions and velocities, and $|uu'|\le A/(2R)$. Also

$$
e''=-6eu^2=O(e^{-1}),\qquad
e'''=-6su^2-12euu'=O(1).
\tag{18}
$$

These are bounds before using the stronger conclusion (3). They imply

$$
|B|+|B'|+|B''|\le\frac{C}{e^2},
\qquad
|\mathcal G|\le\frac{CA}{e^2}.
\tag{19}
$$

One can check the first bound without estimating a difference of large terms by writing

$$
B=\frac{ke b'}{2R^3}
-\frac{3es(R-ke)}{R^3},
\qquad
R-ke=\frac{b}{R+ke}.
\tag{20}
$$

The second bound in (19) follows from $\alpha=O(e^{-2})$, $|W|\le A/(2R)$, and $u^2\le A/R^2$. In particular $\mathcal G(t)\to0$ at the proposed end.

Integrate (16), use (13), and retain the sign of $D$:

$$
\begin{aligned}
Q(t)
&=\mathcal G(t)-\int_t^\infty DA\,d\tau
+\frac12\int_t^\infty B''u^2\,d\tau
+\frac32\int_t^\infty Bu^4\,d\tau\\
&\le\frac{CA(t)}{e(t)^2}
+C\int_t^\infty\frac{u^2}{e^2}\,d\tau.
\end{aligned}
\tag{21}
$$

The quartic term is absorbed using (7). If the nonnegative integral of $DA$ were infinite, the finite-interval version of (21) would already be a contradiction; otherwise the displayed improper identity holds directly. Finally,

$$
\int_t^\infty\frac{u^2}{e^2}\,d\tau
=\frac16\int_t^\infty\frac{-s'}{e^3}\,d\tau
\le\frac{s(t)}{6e(t)^3}.
\tag{22}
$$

Choose $e(t)$ large enough to absorb $CA/e^2$ into $Q=A+s^2/2$. Equations (21)--(22) give

$$
A(t)+s(t)^2\le\frac{C s(t)}{e(t)^3}.
\tag{23}
$$

This proves (3). Integrating $(e^4)'=4e^3s\le4C$ proves the first bound in (4). Since $A\le Cs/e^3\le C/e^6$, its remaining two bounds follow from (7).

## Finite-height periodic binary limit

There is an exact invariant subfamily $v=d=w$. Its equations are

$$
u''=-(3e^2+2w^2+u^2)u,\qquad
w''=-2u^2w-4w^3,\qquad e''=-6u^2e.
\tag{24}
$$

For any $a>0$, the binary subfamily $u=0$, $e=e_0$ contains the periodic child

$$
w=q_a(t):=a\operatorname{cn}(2at\mid1/2),
\qquad q_a''=-4q_a^3.
\tag{25}
$$

The full energy of this periodic configuration is $4a^4$. The transverse $u$ equation, with $\tau=2at$, is

$$
\frac{d^2u}{d\tau^2}
+\bigl(\lambda-V_0(\tau)\bigr)u=0,
\qquad
V_0(\tau)=\frac12\operatorname{sn}^2(\tau\mid1/2),
\qquad
\lambda=\frac12+\frac{3e_0^2}{4a^2}.
\tag{26}
$$

An open interval of positive $e_0$ makes this exact equation hyperbolic. The following elementary argument specifies such an interval without numerical Floquet data.

Write $\kappa=K(1/2)$ for the quarter-period of the elliptic functions. On $[0,\kappa]$, $V_0$ is strictly increasing from zero to $1/2$. Let $\lambda_{ND}$ and $\lambda_{DN}$ be the first eigenvalues of $-\partial_\tau^2+V_0$ with, respectively, Neumann-Dirichlet and Dirichlet-Neumann endpoints. Since

$$
\kappa=\int_0^{\pi/2}
\frac{d\theta}{\sqrt{1-\tfrac12\sin^2\theta}}
<\frac{\pi}{\sqrt2},
$$

the mixed-boundary Poincaré inequality gives

$$
\lambda_{ND},\lambda_{DN}
\ge\frac{\pi^2}{4\kappa^2}>\frac12.
\tag{27}
$$

The positive first DN eigenfunction $y$ is strictly increasing: its equation gives $y''=(V_0-\lambda_{DN})y<0$, while $y'(\kappa)=0$. Reflect it to $z(\tau)=y(\kappa-\tau)$, an admissible strictly decreasing ND function. Pairing the two halves of the interval gives

$$
\int_0^\kappa
\bigl[V_0(\tau)-V_0(\kappa-\tau)\bigr]z(\tau)^2\,d\tau<0.
$$

The Rayleigh quotient of $z$ therefore proves the strict ordering

$$
\frac12<\lambda_{ND}<\lambda_{DN}.
\tag{28}
$$

For completeness, the instability between these two values follows directly from the transfer matrix. Let $c,s$ solve (26) with initial data $(c,c')=(1,0)$ and $(s,s')=(0,1)$ at zero. Reflection of the potential about $\kappa$ gives the trace of the period-$2\kappa$ monodromy as

$$
\Delta(\lambda)
=4c(\kappa;\lambda)s'(\kappa;\lambda)-2.
\tag{29}
$$

For $\lambda_{ND}<\lambda<\lambda_{DN}$, $c(\kappa;\lambda)<0$ and $s'(\kappa;\lambda)>0$. The former crosses negatively at its first ND eigenvalue; its next zero lies beyond this interval, since the second ND eigenvalue is at least $9\pi^2/(4\kappa^2)$ whereas $\lambda_{DN}\le\pi^2/(4\kappa^2)+1/2$. The latter has not reached its first DN zero. Thus $\Delta<-2$. The determinant-one monodromy has a real stable multiplier of modulus less than one and its reciprocal unstable multiplier.

Choose any $\lambda$ strictly between the two values in (28), and set

$$
e_0=\frac{2a}{\sqrt3}\sqrt{\lambda-\frac12}>0.
\tag{30}
$$

The actual $u$ linearization at (25) has a nonzero exponentially decaying solution $u_-(t)$, including its velocity, with some decay exponent $\gamma>0$.

## Nonlinear terminal construction

The stable linear solution yields an actual solution of (24), not merely a variational solution. Here is a terminal integral construction. Write $w=q_a+z$ and $e=e_0+\xi$. The exact equations for the corrections are

$$
\begin{aligned}
z''+12q_a^2z
&=-2u^2(q_a+z)-12q_a z^2-4z^3,\\
\xi''&=-6(e_0+\xi)u^2,\\
u''+(3e_0^2+2q_a^2)u
&=-\bigl[3((e_0+\xi)^2-e_0^2)
+2((q_a+z)^2-q_a^2)+u^2\bigr]u.
\end{aligned}
\tag{31}
$$

Impose vanishing corrections at the future endpoint using

$$
\boxed{
e(t)=e_0-6\int_t^\infty (s-t)e(s)u(s)^2\,ds.
}
\tag{32}
$$

For the child equation, its first-order fundamental matrix has transition bound $C(1+|s-t|)$. Indeed its two variational solutions are the phase derivative $q_a'$ and the amplitude derivative $\partial_a q_a$; the former is periodic and the latter has at most linear growth, with the usual periodic-plus-linear decomposition giving the stated transition bound. Integrating its forced first-order system backward from infinity therefore maps a forcing $O(e^{-2\gamma t})$ to $(z,z')=O(e^{-2\gamma t})$.

For the last equation in (31), use its full hyperbolic fundamental matrix and prescribe the stable leading term $c\,u_-(t)$, where $c\ne0$ is small. The backward propagator grows at most as $C e^{\gamma(s-t)}$ for $s\ge t$. Its nonlinear forcing is cubic in the small data, hence $O(c^3e^{-3\gamma t})$, and its terminal integral converges with the same cubic order. These three integral formulas are a contraction on a sufficiently late half-line in the weighted norms

$$
\begin{aligned}
(u,u')&=c(u_-,u_-')+O(c^3e^{-3\gamma t}),\\
(z,z')&=O(c^2e^{-2\gamma t}),\qquad
(\xi,\xi')=O(c^2e^{-2\gamma t}).
\end{aligned}
\tag{33}
$$

The kernel bounds just given preserve the ball with $u$-correction radius $C|c|^3$ and child/radial correction radii $Cc^2$. In the product norm using weights $e^{3\gamma t}$ for $u-cu_-$ and $e^{2\gamma t}$ for $z,\xi$, the cross-equation Lipschitz constants are $O(|c|)$ and the diagonal nonlinear ones are $O(c^2)$ on that ball. Choosing $c$ sufficiently small therefore gives the stated contraction. The resulting solution is smooth and solves the exact polynomial system. Its finite-energy continuation exists for every finite time because (2) bounds all velocities and the coordinates can grow at most linearly on a finite interval.

For sufficiently small $c$, (32) keeps $e>0$ and gives

$$
e_0-e(t)=6\int_t^\infty(s-t)e(s)u(s)^2\,ds>0,
\qquad
e'(t)=6\int_t^\infty e(s)u(s)^2\,ds>0.
\tag{34}
$$

Both inequalities are strict for nonzero $c$. Therefore this is a nontrivial outward leg which never turns on the terminal half-line, while its height converges to the finite value $e_0$. Its child converges to the internal periodic binary configuration (25), and its energy is $H=4a^4$. The transverse hyperbolicity and the exact nonlinear terminal integral, rather than instantaneous negative stiffness or a numerical continuation, establish the example.

## Remaining possibility

The identity excludes, for example, an escaping bounded-child trajectory with $e(t)\asymp t^a$ for any $a>1/4$, including some zero-speed powers for which a bound involving only $\int dt/R^3$ is inconclusive. It also shows that a hypothetical slower binary escape must transfer all available energy to the bounded child and drive the cross-block mode to the specific small scales (3)--(4).

There is still no contradiction for an arbitrarily slow monotone unbounded end obeying these bounds. The argument does not prove such an end exists. The finite-height construction (24)--(34) shows why a separate general finite-turnaround claim would be false in this four-coordinate family. Neither result bounds successive excursion heights separated by returns, establishes spatial scattering of the full matrix model, or makes a quantum spectral assertion.
