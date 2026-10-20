# Terminal child dynamics and logarithmic escape

Date: 2026-10-20. Batch: 055. Status: a controlled exponential improvement of the bounded-child escape restriction, and an exact terminal normal form in the symmetric child subfamily. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit. The preceding [all-orders restriction](anisotropic-slow-end-classification.md) is an accepted input.

The new estimate is

$$
e'(t)\le \frac{C}{e(t)}\exp(-ce(t)),
\qquad e(t)=O(\log t),
\tag{1}
$$

for any hypothetical nontrivial escaping end with bounded child coordinates. This follows by optimizing a finite corrected energy with factorially controlled coefficients, while treating the feedback from the actual child equations as an integrable nonlinear error. It does not exclude logarithmic or slower escape.

For the invariant subfamily $v=\pm d=w$, the child does approach a definite periodic orbit, including a limiting phase. An exact time change then gives a transverse equation with a periodic child coefficient, a monotone unbounded separation, and an integrable remainder. The remaining issue is passage through infinitely many moving parametric gaps, not an uncontrolled accumulated child phase.

## Setting

Retain the exact constrained system

$$
\begin{aligned}
u''&=-(3e^2+v^2+d^2+u^2)u,&
e''&=-6eu^2,\\
v''&=-2u^2v-4d^2v,&
d''&=-2u^2d-4v^2d,
\end{aligned}
\tag{2}
$$

and its energy

$$
H=2u'^2+v'^2+d'^2+e'^2
+u^4+2u^2(v^2+d^2+3e^2)+4v^2d^2.
\tag{3}
$$

Assume $u\not\equiv0$, $v,d$ are bounded on a terminal half-line, and $e(t)\to+\infty$. Use

$$
\begin{gathered}
s=e',\quad \lambda=\sqrt3e,\quad b=v^2+d^2,\quad q=\lambda^2+b,\\
A=u'^2+qu^2+\frac12u^4,\qquad
Q=A+\frac12s^2,\qquad H_{\rm child}=H-2Q.
\end{gathered}
\tag{4}
$$

The earlier [bounded-child argument](bounded-child-slow-escape.md) supplies

$$
s>0,\quad s\to0,\quad A\to0,\quad Q\to0,\qquad
\int_t^\infty eu^2\,d\tau=\frac{s(t)}6.
\tag{5}
$$

All constants below may depend on $H$ and an eventual child-coordinate bound. They do not depend on the truncation order selected later at a large starting radius.

## Autonomous child derivative

Put $y=(v,d,p_v,p_d)=(v,d,v',d')$. Its exact equation is

$$
y'=F_0(y)+u^2F_1(y),
\qquad
F_0=(p_v,p_d,-4d^2v,-4v^2d),
\quad
F_1=(0,0,-2v,-2d).
\tag{6}
$$

Write $D_0=F_0\cdot\partial_y$ and $D_1=F_1\cdot\partial_y$. The bounded child coordinates and energy-bounded velocities put $y(t)$ in a fixed compact set. The polynomial autonomous field $F_0$ has a complex analytic flow on a fixed short time disk, uniformly for initial points in a complex neighborhood of that set. Consequently, on a slightly smaller fixed neighborhood,

$$
|D_0^j b(y)|\le B\rho^{-j}j!
\tag{7}
$$

for constants $B,\rho>0$. This concerns the autonomous child derivative. It does not assume a fixed-width complex time strip for the rapidly oscillating actual solution $u(t)$.

Use the same algebraic multiplier construction as in the preceding note, now with $D_0$ in place of differentiation along the actual child:

$$
\mathfrak a^2
+z\left(b\mathfrak a^2+\frac12\mathfrak a D_0^2\mathfrak a
-\frac14(D_0\mathfrak a)^2\right)=1,\qquad
\mathfrak a=\sum_{j\ge0}f_j(y)z^j.
\tag{8}
$$

Thus

$$
f_0=1,\quad f_1=-\frac b2,\quad
f_2=\frac{3b^2+D_0^2b}{8}.
\tag{9}
$$

Each $f_j$ is a polynomial in the autonomous derivatives of $b$. In particular, it depends only on the child phase point $y$, not on $u,u',e'$ or higher derivatives of the actual trajectory.

## Factorial control

The finite coefficients satisfy, on a fixed neighborhood containing the actual child tail,

$$
\boxed{
\|f_j\|_{C^3}\le C_0 C_1^j(2j)!.
}
\tag{10}
$$

Here $C^3$ denotes the fixed finite collection of ordinary phase-space derivatives needed below. The same estimate, with changed constants, bounds $D_0f_j$.

A coefficient argument proves (10). Give a jet $D_0^k b$ weight $k+2$. Every monomial in $f_j$ has total weight $2j$. For a differential polynomial $P$, sum the absolute coefficients of its monomials after replacing each jet $D_0^k b$ by $B\rho^{-k}k!$; call this majorant $\|P\|_*$. It is submultiplicative. For weight $m$,

$$
\|D_0P\|_*\le \frac m\rho\|P\|_*,
\qquad
\|D_0^2P\|_*\le\frac{m(m+1)}{\rho^2}\|P\|_*.
\tag{11}
$$

Indeed differentiating a monomial contributes a factor $k+1$ at one jet, and the sum of these factors is at most its total weight.

Taking the coefficient of $z^j$ in (8) gives the explicit recursion

$$
\begin{aligned}
2f_j={}&-\sum_{\substack{r+\ell=j\\r,\ell\ge1}}f_rf_\ell
-b\sum_{r+\ell=j-1}f_rf_\ell\\
&-\frac12\sum_{r+\ell=j-1}f_rD_0^2f_\ell
+\frac14\sum_{r+\ell=j-1}(D_0f_r)(D_0f_\ell).
\end{aligned}
\tag{12}
$$

Equations (11)--(12) imply $\|f_j\|_*\le C_1^j(2j)!$ by induction after choosing $C_1$ sufficiently large. The convolution factors are controlled by

$$
\sum_{r=1}^{j-1}
\frac{(2r)!(2j-2r)!}{(2j)!}\le\frac16
\qquad(j\ge2),
\tag{13}
$$

and by the same sums with one or both indices shifted by one or two; those sums are uniformly bounded. The differentiated terms in (12) have one fewer power of $C_1$, so increasing $C_1$ absorbs the factors $B$ and $\rho^{-2}$. This establishes a uniform analytic sup-norm estimate on the complex neighborhood used in (7). Cauchy estimates on a smaller fixed neighborhood give the stated $C^3$ bound. No derivative order grows with $j$ in this last Cauchy step.

## Optimized finite multiplier

Fix a time $t_0$ with large $\lambda_0=\lambda(t_0)$. Choose a sufficiently small fixed $\eta>0$ and set

$$
N=\lfloor\eta\lambda_0\rfloor,\qquad
a_N(y,\lambda)=\sum_{j=0}^Nf_j(y)\lambda^{-2j}.
\tag{14}
$$

Keep this integer $N$ fixed on the entire interval $[t_0,\infty)$. There is no differentiation of a radius-dependent truncation order. Since $e$ increases, $\lambda\ge\lambda_0$ there.

The ratio of consecutive factorial majorants is

$$
\frac{C_1(2j+2)(2j+1)}{\lambda^2}.
\tag{15}
$$

Choose $\eta$ so that this is at most a fixed $\vartheta<1$ for $j\le N+1$ and sufficiently large $\lambda_0$. The finite series and its required derivatives then obey bounds uniform in $t_0,N$:

$$
\begin{aligned}
a_N&=1-\frac b{2\lambda^2}+O_{C^3_y}(\lambda^{-4}),\\
\partial_\lambda^k(a_N-1)&=O_{C^3_y}(\lambda^{-2-k})
\qquad(0\le k\le3).
\end{aligned}
\tag{16}
$$

The harmless polynomial factors in $j$ from $\lambda$ derivatives are summable against the geometric majorant.

Differentiating the formal identity (8) gives the coefficient relation

$$
2D_0f_{j+1}+2bD_0f_j+(D_0b)f_j+\frac12D_0^3f_j=0.
\tag{17}
$$

Therefore the frozen-child defect of the finite polynomial is exactly

$$
\begin{aligned}
\mathcal R_N
&:=2qD_0a_N+(D_0b)a_N+\frac12D_0^3a_N\\
&=-2(D_0f_{N+1})\lambda^{-2N}.
\end{aligned}
\tag{18}
$$

The factorial bound and (15) yield

$$
\boxed{
|\mathcal R_N(t)|\le C\vartheta^N
\le C\exp(-c e(t_0))
\qquad(t\ge t_0).
}
\tag{19}
$$

For example, the relevant bound is $C C_1^{N+1}(2N+2)!\lambda^{-2N}$. Starting with $2C_1$ at $N=0$, its successive ratios are bounded by (15), so no unbounded polynomial prefactor is required in (19).

## Actual child feedback

The exact nonlinear multiplier identity from the preceding note holds for every actual scalar $a(t)$:

$$
\begin{gathered}
L_a=aA-a'uu'+\frac12a''u^2+\frac12s^2,\\
L_a'=\left(2qa'+q'a+\frac12a'''-2\lambda\lambda'\right)u^2
+\frac32a'u^4.
\end{gathered}
\tag{20}
$$

Take $a(t)=a_N(y(t),\lambda(t))$. Actual differentiation is

$$
\frac d{dt}=D_0+\lambda'\partial_\lambda+u^2D_1.
\tag{21}
$$

Because $D_1b=0$, one still has $b'=D_0b$ exactly. The first-derivative radial contribution in (20) is

$$
\lambda'\left[2q\partial_\lambda a_N+2\lambda(a_N-1)\right]
=\frac{\lambda'b}{\lambda}+O(s/e^3).
\tag{22}
$$

Its leading term is nonnegative. This is why the leading radial drift is retained rather than bounded in absolute value.

For completeness, the nonlinear terms in the third derivative can be estimated without differentiating the child field to order $N$. Put $f=u^2$. Energy and (2) give

$$
\begin{aligned}
f&\le CA/e^2,& |f'|&\le CA/e,& |f''|&\le CA,\\
|s'|&\le CA/e,& |s''|&\le CA.
\end{aligned}
\tag{23}
$$

The third derivative of $a_N$ under (21) contains only phase-space derivatives through order three. Its terms containing $fD_1$ have at least one factor among $f,f',f''$, with bounded remaining coefficients; (16) and (23) bound their sum by $CA/e^2$. The terms containing $\lambda'\partial_\lambda$ but no $fD_1$ are

$$
\begin{aligned}
3\lambda'D_0^2\partial_\lambda a_N
&+3\lambda''D_0\partial_\lambda a_N
+3(\lambda')^2D_0\partial_\lambda^2a_N\\
&+\lambda'''\partial_\lambda a_N
+3\lambda'\lambda''\partial_\lambda^2a_N
+(\lambda')^3\partial_\lambda^3a_N.
\end{aligned}
\tag{24}
$$

They are bounded by $C(s/e^3+A/e^2)$. The additional first-derivative term $2qfD_1a_N$ has the same $CA/e^2$ bound. Finally $a'=O(e^{-2})$, so the quartic term in (20) is also absorbed by $C(A/e^2)u^2$.

Equations (18)--(24) prove the uniform inequality

$$
\boxed{
L_{a_N}'\ge
-C\left[\exp(-ce(t_0))+\frac{s}{e^3}+\frac A{e^2}\right]u^2
\qquad(t\ge t_0).
}
\tag{25}
$$

Also $a=1+O(e^{-2})$, $a',a''=O(e^{-2})$, uniformly in the chosen $N$. Hence

$$
L_{a_N}=Q+O(e^{-2}A),\qquad
\frac12Q\le L_{a_N}\le\frac32Q,\qquad L_{a_N}(\infty)=0.
\tag{26}
$$

The exponentially small frozen defect is therefore compatible with the exact nonlinear feedback. No analytic continuation of the full fast trajectory has entered the estimate.

## Exponential terminal estimate

Using $A\le2L_{a_N}$, absorb the last term in (25) by an integrating factor with logarithmic derivative $Cu^2/e^2$. Its total future exponent is bounded:

$$
\int_{t_0}^\infty\frac{Cu^2}{e^2}\,dt
\le\frac{Cs(t_0)}{6e(t_0)^3}.
\tag{27}
$$

Integrate (25) to its zero terminal value. With $e_0=e(t_0)$ and $s_0=s(t_0)$, the two remaining errors satisfy

$$
\int_{t_0}^\infty u^2\,dt\le\frac{s_0}{6e_0},
\qquad
\int_{t_0}^\infty\frac{s}{e^3}u^2\,dt
=\frac16\int_{t_0}^\infty\frac{s(-s')}{e^4}\,dt
\le\frac{s_0^2}{12e_0^4}.
\tag{28}
$$

Thus

$$
Q(t_0)\le
C\frac{s_0}{e_0}\exp(-ce_0)
+C\frac{s_0^2}{e_0^4}.
\tag{29}
$$

The second term is absorbed into the left side for large $e_0$. Since $t_0$ was arbitrary, the theorem is

$$
\boxed{
Q(t)\le C\frac{s(t)}{e(t)}\exp(-ce(t)),
\qquad
0<s(t)\le C\frac{\exp(-ce(t))}{e(t)}.
}
\tag{30}
$$

In particular,

$$
|u(t)|\le C\frac{\exp(-ce(t))}{e(t)^2},\qquad
|u'(t)|\le C\frac{\exp(-ce(t))}{e(t)}.
\tag{31}
$$

The derivative of $e\exp(ce)$ is bounded above by a constant using (30). Therefore

$$
e(t)\exp(ce(t))\le C(1+t),\qquad
e(t)=O(\log t).
\tag{32}
$$

This estimate has controlled constants. It is stronger than taking an arbitrary fixed order in the earlier formal expansion.

The same calculation gives useful terminal integrals:

$$
\int_t^\infty Q(\tau)\,d\tau
\le C\int_{e(t)}^\infty\frac{\exp(-cr)}r\,dr
\le C\frac{\exp(-ce(t))}{e(t)},
\tag{33}
$$

and, for every fixed nonnegative integer $m$,

$$
\int^\infty e(t)^m Q(t)\,dt<\infty,\qquad
\int^\infty e(t)^m u(t)^2\,dt<\infty.
\tag{34}
$$

For the second statement, substitute $-s'=6eu^2$ and integrate by parts, using (30). These are spatially weighted time integrals, not first time-moment estimates.

## Symmetric child phase

Now restrict to the exact invariant subfamily $v=w$, $d=\sigma w$, with fixed $\sigma\in\{1,-1\}$. Put

$$
C(\theta)=\operatorname{cn}(\theta\mid1/2),\qquad
C''=-C^3,\qquad 2C'^2+C^4=1.
\tag{35}
$$

On the terminal half-line, define $a>0$ and a continuously lifted phase $\theta$ by

$$
4a^4=H_{\rm child}=H-2Q,\qquad
w=aC(\theta),\qquad w'=2a^2C'(\theta).
\tag{36}
$$

The phase coordinate is regular across the turning points of this positive-energy oval. Direct substitution into $w''=-4w^3-2u^2w$ gives the exact equations

$$
\boxed{
a'=-u^2CC',\qquad
\theta'=2a+\frac{u^2}{a}C^2.
}
\tag{37}
$$

Let $a_\infty=(H/4)^{1/4}$. Since $|a-a_\infty|\le CQ$ and $Q,u^2$ are integrable,

$$
\left|(\theta-2a_\infty t)'\right|\le C(Q+u^2).
\tag{38}
$$

There is a definite limiting phase $\phi_\infty$, and

$$
|\theta(t)-2a_\infty t-\phi_\infty|
\le C\int_t^\infty(Q+u^2)\,d\tau
\le C\frac{\exp(-ce(t))}{e(t)}.
\tag{39}
$$

Consequently the actual child approaches the fixed periodic orbit with phase $\phi_\infty$:

$$
\left|
\begin{pmatrix}w\\w'\end{pmatrix}
-
\begin{pmatrix}
a_\infty C(2a_\infty t+\phi_\infty)\\
2a_\infty^2 C'(2a_\infty t+\phi_\infty)
\end{pmatrix}
\right|
\le C\frac{\exp(-ce(t))}{e(t)}.
\tag{40}
$$

Equation (40) alone does not make the coefficient difference integrable in $t$. A tail integral of an integrable function can itself fail to be integrable. The following exact change of time removes that issue.

## Integrable-remainder normal form

Set

$$
\tau=\frac{\theta(t)}{2a_\infty},\qquad
r=\frac{d\tau}{dt}
=\frac a{a_\infty}+\frac{u^2C^2}{2aa_\infty},\qquad
E(\tau)=e(t(\tau)),\qquad
u(t)=r(t)^{-1/2}U(\tau).
\tag{41}
$$

Then $r>0$ eventually, $r\to1$, and $\tau-t\to\phi_\infty/(2a_\infty)$. The exact transformed oscillator equation is

$$
\boxed{
U_{\tau\tau}
+\left[3E(\tau)^2
+2a_\infty^2C(2a_\infty\tau)^2+\mathcal V(\tau)\right]U=0,
\qquad \mathcal V\in L^1(d\tau).
}
\tag{42}
$$

In terms of the original time, its remainder is

$$
\begin{aligned}
\mathcal V={}&3e^2(r^{-2}-1)
+2\left(\frac{a^2}{r^2}-a_\infty^2\right)C^2
+\frac{u^2}{r^2}\\
&+\frac{3(r')^2}{4r^4}-\frac{r''}{2r^3}.
\end{aligned}
\tag{43}
$$

The primes on $r$ in (43) are original-time derivatives. All assertions here follow from finite derivatives and already controlled integrals:

* $r-1=O(Q+u^2)$, so the first term in (43) is integrable by (34).
* With $f=u^2$, one has $f,f'\in L^1$ and
  $$
  f''=2u'^2-2(3e^2+2w^2+u^2)u^2,\qquad |f''|\le CA.
  $$
  Thus $f''\in L^1$ as well.
* Differentiating (37) and (41) gives $r',r''\in L^1$. Also $r'$ is bounded, so $(r')^2\in L^1$.
* The remaining terms in (43) are bounded by integrable combinations of $Q,f,r',r''$.

Since $d\tau=r\,dt$ and $r$ is bounded above and below on the tail, this proves the claimed $L^1(d\tau)$ statement. The radial term in particular can be checked without invoking all of (34):

$$
\int_t^\infty e^2u^2\,d\sigma
=\frac16\left[e(t)s(t)+\int_t^\infty s(\sigma)^2\,d\sigma\right]<\infty.
\tag{44}
$$

The new separation remains monotone, $E_\tau=s/r>0$. Its feedback equation is

$$
E_{\tau\tau}+\frac{r'}{r^2}E_\tau
=-\frac{6E}{r^3}U^2.
\tag{45}
$$

Thus concavity in the original time must not be silently imposed in the new time.

At frozen $E$, rescaling $\zeta=2a_\infty\tau$ turns the principal periodic part of (42) into the same irrational-order Lamé equation as in the [high finite-height construction](anisotropic-slow-end-classification.md#high-finite-height-terminal-orbit). Its parameter is $\tfrac12+3E^2/(4a_\infty^2)$. If $E\to\infty$, it traverses infinitely many open gaps. Equation (42) makes that remaining problem precise; it does not establish a transmission estimate through those gaps.

## General child limit

For general bounded $v,d$, integrability of the forcing in (6) gives a weaker, exact conclusion. For every fixed $L$,

$$
\sup_{|h|\le L}|y(t+h)-\Phi_h^0(y(t))|\longrightarrow0,
\tag{46}
$$

where $\Phi_h^0$ is the autonomous child flow. This follows from the variation formula and Gronwall on a fixed compact neighborhood, since the forcing is bounded by $Cu^2\in L^1$. Therefore the child omega-limit set is nonempty, compact, connected, fully invariant under $\Phi^0$, and contained in $H_{\rm child}=H>0$. It contains no equilibrium. These facts do not identify it as one periodic orbit.

The exact energy and virial identities add a time-average constraint. Define

$$
P=4v^2d^2,\qquad B=vv'+dd'.
\tag{47}
$$

Then

$$
H-2Q=3P+B'+2u^2b.
\tag{48}
$$

Using the integrability of $Q,u^2$ and boundedness of $B$, one obtains, uniformly over terminal intervals,

$$
\begin{aligned}
\int_t^{t+T}4v^2d^2\,d\sigma&=\frac{HT}{3}+O(1),\\
\int_t^{t+T}v'^2\,d\sigma&=\frac{HT}{3}+O(1),\\
\int_t^{t+T}d'^2\,d\sigma&=\frac{HT}{3}+O(1).
\end{aligned}
\tag{49}
$$

For the latter two identities use $(vv')'=v'^2-P-2u^2v^2$ and its $d$ counterpart. This sustained internal motion rules out convergence to a stationary child configuration, but does not impose the one-degree-of-freedom phase description used in (36).

## Remaining question

The strongest new general restriction is the exponential velocity bound (30), hence logarithmic maximal growth (32). In the symmetric child subfamily, (42)--(45) reduce the unresolved end to a coupled oscillator with a periodic internal profile, monotone unbounded frequency parameter, and an integrable remainder.

An integrable remainder alone is insufficient to declare that nontrivial oscillatory action survives infinitely many arbitrarily narrow parametric gaps. Nor does the finite-order optimization prove that the formal multiplier series converges to an exact positive invariant. A proof excluding logarithmic or slower ends would still need a uniform argument across this succession of gaps, or a different invariant of the coupled radial and oscillator dynamics.

The general two-coordinate child has the additional unresolved issue of its invariant terminal set. The periodic reduction is proved only for $v=\pm d$. None of these classical conclusions supplies a normalizable eigenstate or a positive-spectrum exclusion for the full higher-rank gauge-singlet BFSS Hamiltonian.
