# Internal threshold division

Sixteenth-batch continuation: [Uniform division through an internal threshold](threshold-uniform-charge.md) extends the stronger-source estimate to both sides of the shell and to the undifferentiated canonical charge equation, uniformly over arbitrary internal spectra. Its complete source weight is $5/2$; the $3/2$ obstructions proved below remain valid.

Twelfth-batch continuation: [Root threshold propagation](root-threshold-propagation.md) encodes the internal-position restriction. It proves a uniform first-order moment estimate for the completely free channel, constructs a cone-supported descendant-threshold counterexample with continuous child spectrum, and states the remaining physical propagation premise.

## Result

The center dimension nine and positivity of the internal Hamiltonian do **not** make the three-halves source weight sufficient at an internal threshold. This fails for the exact paired slow-charge equation, including when the internal spectrum is purely continuous and the total coefficient belongs to the charge domain. There are explicit solutions with both sources in the stated weighted space and with no first center-radius moment.

The scalar division loss away from a threshold is exactly one inverse power of the center momentum, namely $|\lambda-\varepsilon|^{-1/2}$. An elementary radial identity proves this loss on the open side. Weighted energy proves it on the closed side. At the closed threshold, raising a genuine scalar source weight from $3/2$ to $5/2$ gives a uniform estimate in dimension nine. A different possible repair is cancellation of the internal-charge part of the source, leaving a central divergence.

These are statements about the abstract canonical channel assumptions. The examples are not constructed BFSS eigenstates or actual projected BFSS sources. In particular, an internal spectral representation alone does not encode the ordered-root support restriction relating internal position to center radius. The examples identify a missing hypothesis in a proposed spectral-division step; they do not settle Physics Atlas #70.

## Setup

Let $c\in\mathbb R^9$, $r=|c|$, and let $H_{\mathrm{int}}\ge0$ be independent of $c$. The canonical slow Hamiltonian and selected charge satisfy

$$
H_s=-\frac12\Delta_c+H_{\mathrm{int}},
\qquad D^2=H_s.
\tag{1}
$$

The actual channel equation in [Projected block equation](block-channel-equation.md) has the form

$$
D\eta_0=\sqrt\varepsilon\,\eta_1+s_0,
\qquad
D\eta_1=\sqrt\varepsilon\,\eta_0+s_1,
\tag{2}
$$

and hence, in the charge-form dual,

$$
(H_s-\varepsilon)\eta_0=Ds_0+\sqrt\varepsilon\,s_1.
\tag{3}
$$

The intrinsic sources established in [Block complement moment](block-complement-moment.md) have $r^{3/2}s_j\in L^2$, since $r\le B$. The present question is whether that hypothesis, together with $\eta_j\in L^2$, yields $r^{1/2}\eta_j\in L^2$ once the geometric source has been handled separately.

In an internal spectral fiber, a genuine scalar forcing equation is

$$
\left(-\frac12\Delta_c+\delta\right)u=f,
\qquad \delta=\lambda-\varepsilon.
\tag{4}
$$

Its Fourier divisor is $|\xi|^2/2+\delta$. For $\delta<0$, its zero sphere has radius $\sqrt{-2\delta}$ and normal derivative of that same size. At $\delta=0$, it is a quadratic zero at the origin. The fiber numerator in (3) contains the internal charge, whose size is $\sqrt\lambda$ near $\lambda=\varepsilon>0$; it does not in general vanish with the central momentum.

## Scalar estimate

Suppose $u,f\in L^2(\mathbb R^9;\mathcal K)$ solve (4) distributionally, where $\mathcal K$ is an arbitrary Hilbert multiplicity space, and $r^{3/2}f\in L^2$. Then $u\in H^2$ in the center variable. The following estimates hold:

$$
\boxed{
\begin{aligned}
2|\delta|\,\|r^{1/2}u\|^2
&\le\|r^{3/2}f\|^2,
&&\delta<0,\\
24\delta\,\|r^{1/2}u\|^2
&\le\|r^{3/2}f\|^2,
&&\delta>0.
\end{aligned}
}
\tag{5}
$$

In particular, each separated fiber has the desired moment, but the norm of the division map blows up at least as fast as $|\delta|^{-1/2}$. Equation (5) attains that order. The constants are independent of internal multiplicity.

### Radial identity

For center dimension $d$, set

$$
v(r,\omega)=r^{(d-1)/2}u(r\omega),
\qquad g(r,\omega)=r^{(d-1)/2}f(r\omega),
\qquad
L=-\Delta_{\mathbb S^{d-1}}+\frac{(d-1)(d-3)}4.
\tag{6}
$$

The equation becomes

$$
-v''+\frac L{r^2}v+2\delta v=2g.
\tag{7}
$$

All inner products below include angular and multiplicity variables. In dimension nine, $L\ge12$.

For the open side, write $k^2=-2\delta>0$ and multiply (7) by $a(r)v'$. Integration by parts gives

$$
\frac12\int a'\bigl(\|v'\|^2+k^2\|v\|^2\bigr)\,dr
-\frac12\int\left(\frac a{r^2}\right)'
\langle Lv,v\rangle\,dr
=2\operatorname{Re}\int a\langle g,v'\rangle\,dr.
\tag{8}
$$

Take $a=a_R=r^2/(1+r/R)$. Then $(a_R/r^2)'\le0$, and

$$
a_R'=\frac{r(2+r/R)}{(1+r/R)^2},
\qquad
\frac{2a_R^2}{a_R'}\le r^3.
\tag{9}
$$

With $X_R=\frac12\int a_R'\|v'\|^2$ and $F=\|r^{3/2}f\|$, the right side of (8) is at most $2F\sqrt{X_R}$. Since $2F\sqrt X-X\le F^2$, one obtains

$$
\frac{k^2}2\int a_R'\|v\|^2\,dr\le F^2.
\tag{10}
$$

Fatou's lemma as $R\to\infty$ gives the first line of (5). This argument uses the $L^2$ solution itself; it does not assume separately that a prescribed arbitrary forcing has an $L^2$ outgoing solution. The necessary shell cancellation is already contained in existence of $u\in L^2$.

For the closed side, put $\kappa^2=2\delta>0$ and multiply (7) by $w_Rv$, where $w_R=r/(1+r/R)$. The energy identity is

$$
\int w_R\|v'\|^2
+\int\frac{w_R}{r^2}\langle Lv,v\rangle
-\frac12\int w_R''\|v\|^2
+\kappa^2\int w_R\|v\|^2
=2\operatorname{Re}\int w_R\langle g,v\rangle.
\tag{11}
$$

Since $w_R''\le0$ and $w_R\le r$, writing $J_R=\int w_Rr^{-2}\|v\|^2$ yields

$$
12J_R+\kappa^2\int w_R\|v\|^2
\le2F\sqrt{J_R}.
\tag{12}
$$

Optimizing in $J_R$ gives $\kappa^2\int w_R\|v\|^2\le F^2/12$. Monotone convergence proves the second line of (5). In general dimension $d>3$, replace $12$ by $(d-1)(d-3)/4$.

The multiplier identities start with compact radial cutoffs. For fixed $R$, $a_R=O(Rr)$, $a_R'=O(R)$, and the other coefficients are bounded by the ordinary kinetic and Hardy integrands. The added outer cutoff errors tend to zero using $u\in H^2$ and $r^{3/2}f\in L^2$. At the origin, central Hardy estimates in dimension nine justify the radial transform and removal of the inner cutoff. The bounded $w_R$ in (11) causes no outer weighted-domain assumption. These truncations establish the moment estimates without assuming the moments in advance.

### Direct integral

For a genuine $L^2$ forcing $f(c,\lambda)$, the fiber estimates imply

$$
\boxed{
\begin{aligned}
\|r^{1/2}u\|^2
\le{}&\frac12\int_{\lambda<\varepsilon}
\frac{\|r^{3/2}f_\lambda\|^2}{\varepsilon-\lambda}\,d\mu(\lambda)\\
&+\frac1{24}\int_{\lambda>\varepsilon}
\frac{\|r^{3/2}f_\lambda\|^2}{\lambda-\varepsilon}\,d\mu(\lambda),
\end{aligned}
}
\tag{13}
$$

provided the right side is finite and there is no uncontrolled $\lambda=\varepsilon$ component. Absence of an atom alone does not make these singular integrals finite. The needed quantitative condition is an internal spectral weight of one inverse power in the squared forcing norm.

## Exact threshold obstruction

The counterexample can satisfy both equations (2). Use a Clifford representation with Hermitian matrices $\Gamma_1,\ldots,\Gamma_9,\beta$ such that

$$
\{\Gamma_i,\Gamma_j\}=2\delta_{ij},
\qquad \{\Gamma_i,\beta\}=0,
\qquad\beta^2=1,
\qquad
D=\frac{\Gamma\cdot p}{\sqrt2}+\beta\sqrt\lambda.
\tag{14}
$$

Then $D^2=-\Delta_c/2+\lambda$. For any $u$ with the needed domains, set

$$
\eta_0=u,
\qquad \eta_1=\varepsilon^{-1/2}Du,
\qquad s_0=0,
\qquad s_1=\varepsilon^{-1/2}
\left(-\frac12\Delta_c+\lambda-\varepsilon\right)u.
\tag{15}
$$

Equations (2) hold exactly, in fact with an $L^2$ Hamiltonian residual in every example below.

At $\lambda=\varepsilon>0$, choose a smooth radial cutoff $\chi$, zero near the origin and one for $r\ge2$, a unit $\beta$-positive vector $v_+$, and

$$
u(c)=\chi(r)r^{-\alpha}v_+,
\qquad \frac92<\alpha\le5.
\tag{16}
$$

Then $u\in H^2\cap L^2$, while

$$
\|r^{1/2}u\|^2
\asymp\int_2^\infty r^{9-2\alpha}\,dr=\infty.
\tag{17}
$$

Its Laplacian is $O(r^{-\alpha-2})$, so

$$
\|r^{3/2}s_1\|^2
\lesssim 1+\varepsilon^{-1}
\int_2^\infty r^{7-2\alpha}\,dr<\infty.
\tag{18}
$$

The partner has the same nonzero mass tail $u$ plus a derivative decaying one power faster, so $\eta_1\in L^2$ and $r^{1/2}\eta_1\notin L^2$. This defeats weighted regularity itself, even at fixed $\varepsilon$ and with smooth data away from the origin. Adding an unweighted $\eta$ norm to a proposed moment estimate does not repair it.

## Sharp scaling family

Take a smooth normalized annular profile $\phi\in C_c^\infty(\{1<|c|<2\})$, and write

$$
u_R(c)=R^{-9/2}\phi(c/R)v_+,
\qquad \lambda-\varepsilon=\sigma R^{-2},
\qquad \sigma\in\{-1,1\}.
\tag{19}
$$

For $\sigma=-1$, take $R>\varepsilon^{-1/2}$ so that $\lambda\ge0$. Define the partners and sources by (15). If

$$
A=\||y|^{1/2}\phi\|,
\qquad
B_\sigma=\left\||y|^{3/2}
\left(-\frac12\Delta_y+\sigma\right)\phi\right\|,
\tag{20}
$$

then

$$
\begin{aligned}
\|u_R\|&=1,\\
\|r^{1/2}u_R\|&=A R^{1/2},\\
\|r^{3/2}s_{1,R}\|&=
\varepsilon^{-1/2}B_\sigma R^{-1/2},\\
\frac{\|r^{1/2}u_R\|}{\|r^{3/2}s_{1,R}\|}
&=\frac A{B_\sigma}
\sqrt{\frac\varepsilon{|\lambda-\varepsilon|}}.
\end{aligned}
\tag{21}
$$

Both partners have bounded $L^2$ norms when $\varepsilon R^2\to\infty$. Thus the paired equation has the same threshold loss, with the nonvanishing internal mass contributing the factor $\sqrt\varepsilon$. This also allows $\varepsilon\to0$, provided $|\lambda-\varepsilon|/\varepsilon\to0$.

The scalar version of (21), with $f_R=(-\Delta/2+\lambda-\varepsilon)u_R$, has ratio $C_\sigma|\lambda-\varepsilon|^{-1/2}$ and proves the sharp order in (5). An arbitrary fixed angular harmonic preserves this scaling; removing finitely many central angular sectors does not cure it.

## Continuous threshold obstruction

Let $H_{\mathrm{int}}$ be multiplication by $\lambda$ on $L^2((0,\infty),d\lambda)$, so it has no spectral atoms, and retain (14). Fix $\varepsilon>0$, $0<a<\varepsilon/2$, choose either sign $\sigma=\pm1$, and parametrize

$$
\lambda=\varepsilon+\sigma\delta,
\qquad 0<\delta<a.
\tag{22}
$$

For $1/2\le b<1$, set

$$
u(c,\lambda)=
\delta^{-b/2}\delta^{9/4}
\phi(\sqrt\delta\,c)v_+,
\tag{23}
$$

and set it to zero outside this internal spectral interval. The same partner construction gives

$$
\begin{aligned}
\|\eta_0\|^2
&=\int_0^a\delta^{-b}\,d\delta<\infty,\\
\|r^{1/2}\eta_0\|^2
&=A^2\int_0^a\delta^{-b-1/2}\,d\delta=\infty,\\
\|r^{3/2}s_1\|^2
&=\frac{B_\sigma^2}{\varepsilon}
\int_0^a\delta^{1/2-b}\,d\delta<\infty.
\end{aligned}
\tag{24}
$$

The central derivatives and the bounded internal energy on this interval put $\eta_0$ in $D(H_s)$ and $\eta_1$ in $D(D)\cap L^2$. A real radial profile makes the weighted mass–derivative cross term vanish; the mass contribution alone then shows $r^{1/2}\eta_1\notin L^2$. The construction works on either side of the threshold. By choosing $a$ small, all center profiles can be supported arbitrarily far outside a fixed center ball.

Swapping the two partners in (15) gives the same counterexample with $s_1=0$. Thus neither source slot by itself avoids the obstruction. In (24), the singular integral in (13) is exactly $\int\delta^{-b-1/2}$, the same divergence as the desired moment.

## Stronger scalar source

For a genuine scalar forcing, an additional full center power is sufficient on the closed side, including the threshold. In dimension nine,

$$
\boxed{
\left(-\frac12\Delta+\delta\right)u=f,
\quad \delta\ge0,
\quad u,f\in L^2,
\quad r^{5/2}f\in L^2
\quad\Longrightarrow\quad
\|r^{1/2}u\|\le\frac15\|r^{5/2}f\|.
}
\tag{25}
$$

To prove this without assuming the target moment, use (11) with

$$
w_R=\frac{r^3}{(1+r/R)^3},
\qquad
J_R=\int\frac{w_R}{r^2}\|v\|^2,
\qquad
q_R=\frac{rw_R'}{w_R}=\frac3{1+r/R}.
\tag{26}
$$

The weight is bounded for each $R$. Completing a square gives

$$
\begin{aligned}
&\int w_R\|v'\|^2
-\frac12\int w_R''\|v\|^2
+\int\frac{w_R}{r^2}\langle Lv,v\rangle\\
&=\int w_R\left\|v'+\frac vr\right\|^2
+\int\frac{w_R}{r^2}
\left\langle
\left(L-2+q_R-\frac{r^2w_R''}{2w_R}\right)v,v
\right\rangle.
\end{aligned}
\tag{27}
$$

The extra scalar coefficient is nonnegative:

$$
q_R-\frac{r^2w_R''}{2w_R}
=\frac{6(r/R)}{(1+r/R)^2}\ge0.
\tag{28}
$$

Since $L-2\ge10$, while $w_Rr^2\le r^5$, the energy identity gives

$$
10J_R\le2\|r^{5/2}f\|\sqrt{J_R}.
\tag{29}
$$

Now $w_R/r^2\uparrow r$, proving (25). The same calculation in $d>5$ gives constant $8/((d+1)(d-5))$.

At $\delta=0$, annular scaling yields

$$
\|r^{1/2}u_R\|\asymp R^{1/2},
\qquad
\|r^p\Delta u_R\|\asymp R^{p-2}.
\tag{30}
$$

Consequently $p\ge5/2$ is necessary for a scale-independent homogeneous estimate of this type. Equation (25) reaches that critical exponent. The improvement from dimension nine is that the required weighted energy is coercive; it does not lower the critical source exponent.

## Central divergence repair

At the threshold, an alternative is to remove the internal mass numerator. Suppose, more strongly, that the residual is a central divergence:

$$
\left(-\frac12\Delta+\delta\right)u
=\operatorname{div}_c t,
\qquad \delta\ge0,
\qquad u\in H^1\cap L^2,
\qquad t,r^{3/2}t\in L^2.
\tag{31}
$$

Then the same bounded weight (26), now tested in the weak equation, gives

$$
\boxed{\quad
\|r^{1/2}u\|\le2\|r^{3/2}t\|
\quad(d=9).
\quad}
\tag{32}
$$

A direct bound retaining a slightly better constant is as follows. Let $Z_R^2$ be the square term in (27), and let $A_R$ be its angular kinetic term. The left side of twice the physical energy identity is at least

$$
E_R=Z_R^2+A_R+10J_R.
\tag{33}
$$

Since $v=r^4u$, the physical gradient satisfies

$$
\|\sqrt{w_R}\nabla_cu\|
\le Z_R+5\sqrt{J_R}+\sqrt{A_R}.
\tag{34}
$$

Here each radial norm is understood with the corresponding transformed measure, so the identity is the usual decomposition of the center gradient. Integration by parts on the source, $w_R\le r^3$, and $0\le w_R'\le3w_R/r$ bound its magnitude by

$$
2\|r^{3/2}t\|
\bigl(Z_R+\sqrt{A_R}+8\sqrt{J_R}\bigr)
\le2\sqrt{42/5}\,\|r^{3/2}t\|\sqrt{E_R}.
\tag{35}
$$

Thus $J_R\le(84/25)\|r^{3/2}t\|^2<4\|r^{3/2}t\|^2$. Letting $R\to\infty$ proves (32). Boundedness of $w_R$ and its derivative permits the weak test without any prior positive moment.

Writing $D=D_c+D_{\mathrm{int}}$, the actual form-dual numerator in (3) is

$$
Ds_0+\sqrt\varepsilon\,s_1
=D_cs_0+
\bigl(D_{\mathrm{int}}s_0+\sqrt\varepsilon\,s_1\bigr).
\tag{36}
$$

If the bracket vanished in a threshold sector, (32) would apply there to the central Clifford divergence $D_cs_0$. The known intrinsic source estimates do not establish this cancellation. It is a concrete algebraic target, not a consequence of having a charge partner.

## Form-dual distinction

The positive estimates (5), (13), and (25) concern a genuine $L^2$ forcing $f$, with the indicated center weight. The actual hypothesis $r^{3/2}s_j\in L^2$ does **not** imply that

$$
f=Ds_0+\sqrt\varepsilon\,s_1
\tag{37}
$$

is in $L^2$, or in weighted $L^2$. The $D s_0$ term is only defined in the charge-form dual. Replacing its graph-dual norm by an $L^2$ forcing norm would be an additional unjustified step.

This domain issue does not weaken the obstruction: all examples above have $s_0=0$, a genuine smooth central $L^2$ forcing, and $\eta_0\in D(H_s)$. Swapping partners also puts the nonzero source into the derivative slot. The failure therefore occurs inside a regular subclass of the actual form-dual assumptions.

Additional regularity in the internal spectral variable would need a precise quantitative consequence. For example, a spectral gap from $\varepsilon$ or the integrability in (13) would suffice for a genuine forcing. Merely declaring the spectral measure continuous does not suffice. A condition controlling the approach to the threshold must either make the singular weighted integral finite, improve the center source decay, or provide the numerator cancellation in (36).

## Scope for the physical channel

The useful conclusions for the next physical step are:

* A proof based only on positivity, nine center coordinates, the pair equation, and three-halves source weights cannot deliver the first center moment.
* A division estimate on separated fibers has a sharp inverse-square-root loss. A direct-integral argument must retain that loss, not pass to the threshold by continuity.
* At a closed threshold, a scalar source weight $5/2$ is a complete sufficient repair, and a pure central divergence has a different sufficient repair at weight $3/2$.
* The actual BFSS source correlations, the internal spatial support of a root chart, and any internal propagation estimate remain available additional information. None is represented by the abstract scalar spectral model alone.

In particular, the continuous example concentrates internal energy in a window of order $r^{-2}$. In a concrete internal Hamiltonian, producing that concentration may require an internal spatial extent incompatible with a given root support. Ruling it out would require an actual internal propagation or uncertainty estimate, especially near internal point spectrum; it cannot be inferred from $H_{\mathrm{int}}\ge0$. The present note leaves that physical question open.
