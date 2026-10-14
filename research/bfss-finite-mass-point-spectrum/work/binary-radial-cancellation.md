# Radial scaling flux and conditional cancellation

## Result

This forty-sixth-batch note develops the actual fixed-coupling radial equation beyond [the preceding frequency-descent theorem](binary-radial-availability.md). It does not prove that the first weak-frequency crossing occurs by a fixed natural radius. It gives three new statements useful for that remaining step.

* The full radial scaling-virial family and the signed radial Ward family are moments of one exact cumulative flux. Combining them as independent signed constraints would count the same equation twice.
* At a downward frequency crossing on the natural radius scale, the **normalized conditional** angular profile has potential of order $n^{-1}$, profile-variation energy $O(n^{1/3})$, and cancellation $-\langle F\rangle_r=2\langle V\rangle_r[1+O(n^{-1})]$. These statements do not divide an absolute estimate by a potentially tiny radial probability.
* Exterior positivity of the scaling multiplier $F+2V$ is false in the actual canonical model, even on smooth even physical Spin(9)-singlet angular sections. The negative quadratic form can have size $c\sqrt{n(n^2-1)}\,r$ at every radius.

The crossing profile also gives a directly normalized compact physical trial by freezing its angular vector on a radial interval of width $O(n^{-1/6})$. The energy is $O(n^{1/3})$ whenever the crossing radius is $O(n^{5/6})$. Thus the unresolved upper location, rather than a new normalization or angular-profile premise, remains the obstacle to the weak binary datum.

## Convention

Let $\Omega_n$ be the accepted normalized actual ground state at canonical coupling one. Set

$$
d=n^2-1,\qquad D=9d,\qquad
s=\sqrt d\,n^{-1/6},\qquad
\kappa=4\sqrt{2nd},\qquad a=\frac{D-1}{2}.
\tag{1}
$$

Its full angular fermion half-density is

$$
\Phi(r)=f(r)v(r),\qquad f(r)>0,\qquad\|v(r)\|=1.
\tag{2}
$$

Write

$$
w=f^2,\quad M(r)=\int_0^r w(t)\,dt,\quad
\beta=rf'/f,\quad y=rM'/M,\quad
G=\|v'\|^2,\quad p(r)=\|\Phi'(r)\|^2.
\tag{3}
$$

The profile $v$ is the actual physical Spin(9)-singlet angular spinor. It is never replaced by a scalar or projected to a smaller angular space. The polar operators for each real unit charge obey

$$
\Phi'=\left(\frac{A_\alpha}{r}+r^2B_\alpha\right)\Phi,
\quad \{A_\alpha+1,B_\alpha\}=2F(\omega),
\quad B_\alpha^2=2V(\omega),
\quad \|A_\alpha u\|\ge a\|u\|.
\tag{4}
$$

These are the actual relations recorded in [the radial charge calculation](radial-charge-profile.md#actual-radial-operator). In particular, the full zero-charge equations give $\langle v,v'\rangle=0$. The quantities

$$
b(r)=\langle v,B_\alpha v\rangle,\qquad
T(r)^2=\langle v,B_\alpha^2v\rangle
=2\langle V(\omega)\rangle_r
\tag{5}
$$

do not depend on the real unit charge label along the actual ground state. Here $\langle\cdot\rangle_r$ denotes its normalized angular expectation at radius $r$.

Put

$$
\mathcal U(X)=F(X)+2V(X),\qquad
u(r)=\langle\mathcal U\rangle_r,\qquad
\sigma(r)=\langle F_{\rm rad}\rangle_r.
\tag{6}
$$

The sign and coefficient convention for $F_{\rm rad}$ is the one in [the radial spinor identity](radial-spinor-energy.md#coefficient-convention). The previously established local equations are

$$
\beta'=2rG+3r^2b,
\qquad b=\frac{\sigma}{8r},
\qquad \frac{dy}{d\log r}=y(1+2\beta-y).
\tag{7}
$$

## Cumulative scaling flux

Differentiating $b$ with $v'=(A_\alpha/r+r^2B_\alpha-\beta/r)v$ gives

$$
\begin{aligned}
b'
&=\frac1r\langle\{A_\alpha,B_\alpha\}\rangle_r
+2r^2T^2-\frac{2\beta}{r}b\\
&=\frac2r\langle F(\omega)\rangle_r
-\frac{2(\beta+1)}r b+2r^2T^2.
\end{aligned}
\tag{8}
$$

Since $w'/w=2\beta/r$, the exact flux is

$$
\boxed{\qquad
\mathcal J(r):=r^2w(r)b(r)=\frac{rw(r)}8\sigma(r),
\qquad \mathcal J'(r)=2w(r)u(r).
\qquad}
\tag{9}
$$

At each fixed rank, the analytic Taylor expansion at the origin has $w(r)=c_nr^{\nu-1}(1+O_n(r))$ with $\nu=D+2k\ge D$. Since $B_\alpha$ is bounded, $\mathcal J(0)=0$. Therefore

$$
\boxed{\qquad
\mathcal J(r)=2\int_0^r w(t)u(t)\,dt,
\qquad
\beta'=2rG+\frac6{w(r)}\int_0^r w(t)u(t)\,dt.
\qquad}
\tag{10}
$$

This equation retains the sign of the **cumulative** scaling source. Its sign is not determined by the vanishing global virial integral.

For a normalized conditional version, define

$$
\overline u(r)=\frac1{M(r)}\int_0^r w(t)u(t)\,dt.
\tag{11}
$$

Equations (7), (9), and differentiation of (11) give the exact system

$$
\boxed{\begin{aligned}
\overline u(r)&=\frac{ry(r)}2b(r),\\
\frac{d\overline u}{d\log r}&=y(r)\bigl(u(r)-\overline u(r)\bigr),\\
\frac{d\beta}{d\log r}&=2r^2G+\frac{6r^2}{y(r)}\overline u(r),\\
\frac{dy}{d\log r}&=y(1+2\beta-y).
\end{aligned}}
\tag{12}
$$

Thus the conditional cumulative source has an exact relaxation equation driven by the actual instantaneous angular source. No angular closure is assumed for $u$ or $G$.

At any downward point with $\beta'\le0$, (12) implies

$$
\overline u(r)\le-\frac{y(r)}3G(r)\le0.
\tag{13}
$$

At the first crossing $\beta(r_c)=K>0$, one also has $\beta\ge K$ on $(0,r_c)$, hence

$$
M(r_c)\le\frac{r_cw(r_c)}{2K+1},\qquad
y(r_c)\ge2K+1,\qquad
\overline u(r_c)\le-\frac{2K+1}{3}G(r_c).
\tag{14}
$$

The sign in (13) concerns the actual conditional ground law. It does not assert that $\mathcal U$ is a negative or positive multiplication operator.

## Exact weighted cancellation

For a fixed finite $R$, set

$$
S_R(t)=\int_t^R\frac{dr}{w(r)}.
\tag{15}
$$

Integrating (10) and changing the order of integration gives

$$
\boxed{\qquad
\beta(R)=\beta(0)+2\int_0^RrG(r)\,dr
+6\int_0^R w(t)u(t)S_R(t)\,dt.
\qquad}
\tag{16}
$$

The origin is harmless: the Taylor law makes $w(t)S_R(t)=O_n(t)$, while $|u(t)|\le\kappa t+Ct^4$ and $G$ is bounded near zero. Thus the exchange is absolutely integrable at each fixed rank.

For example, a crossing with $\beta(R)\le K$ requires

$$
-\int_0^R w(t)u(t)S_R(t)\,dt
\ge\frac{\beta(0)-K}{6}
+\frac13\int_0^RrG(r)\,dr.
\tag{17}
$$

This is a signed scaling cancellation against the resistance kernel, not just the global expectation of $F+2V$. Since $V$ is scalar and $F\ge-\kappa r$, its negative part is bounded pointwise by

$$
\mathcal U_-\le(\kappa r-2V)_+.
\tag{18}
$$

Consequently the right side of (17) must be supplied by the actual profile in the region $2V<\kappa r$, with the negative fermionic polarization retained. Equation (18) alone supplies only an upper bound on that contribution; it does not prove the cancellation.

## Full radial test identity

For every real $\phi\in C_c^\infty(0,\infty)$, integration of (9) gives

$$
\boxed{\qquad
\langle\phi(r)(F+2V)\rangle
=-\frac1{16}\langle r\phi'(r)F_{\rm rad}\rangle.
\qquad}
\tag{19}
$$

There is also a local density version of the signed Ward identity:

$$
\boxed{\qquad
w\sigma=\frac43\left(w''+\frac{w'}r\right)-\frac{16}3p,
\qquad p=|f'|^2+wG.
\qquad}
\tag{20}
$$

Indeed, (7) says $h'=2G-h/r+3\sigma/8$ with $h=f'/f$, and differentiating $w=f^2$ proves (20). The angular and fermionic variation remains in $p$.

For any compact annular test $\psi$, (20) gives

$$
\langle\psi F_{\rm rad}\rangle
=-\frac{16}3\int\psi p\,dr
+\frac43\int\left(\psi''-\frac{\psi'}r+\frac{\psi}{r^2}\right)w\,dr.
\tag{21}
$$

Insert $\psi=r\phi'$ in (19). The derivative combination simplifies exactly to $(r\phi')''-(r\phi')'/r+(r\phi')/r^2=\phi''+r\phi'''$. Thus

$$
\boxed{\qquad
\langle\phi(F+2V)\rangle
=\frac13\int r\phi'p\,dr
-\frac1{12}\int(\phi''+r\phi''')w\,dr.
\qquad}
\tag{22}
$$

All three compact identities are justified by smoothness on an annulus. They use neither an unbounded global dilation-generator domain nor an angular truncation.

For the already justified weights $p_0=1,2$ from [the negative-weight calculation](radial-negative-weight.md#weighted-notation-and-domain), cutoff exhaustion of (22) yields

$$
\langle r^{-p_0}(F+2V)\rangle
=-\frac{p_0}{3}J_{p_0},\qquad
J_{p_0}=\int r^{-p_0}
\left\|\Phi'-\frac{p_0+1}{2r}\Phi\right\|^2dr.
\tag{23}
$$

The other side of (19) gives exactly the same identity because $\langle r^{-p_0}F_{\rm rad}\rangle=-16J_{p_0}/3$. Therefore these are not independent signed constraints. The stronger fact is (22): the **entire compact radial scaling-test family** follows from the same flux and the signed Ward equation. This observation does not prevent further estimates using additional information about their actual terms.

## Global limit

The accepted [fixed-rank moment result](ground-measure.md) includes the fourth moment. The bounds $V(X)\le Cr^4$ and $\|F(X)\|\le\kappa r$ therefore imply $\langle V\rangle,\langle|F|\rangle<\infty$. Moreover, from (5) and (9),

$$
|\mathcal J(r)|\le w(r)\sqrt{2\langle V\rangle_r},\qquad
\int_0^\infty|\mathcal J(r)|\,dr
\le\sqrt{2\langle V\rangle}<\infty.
\tag{24}
$$

Also $\mathcal J'=2wu\in L^1$. Thus $\mathcal J$ has a finite limit at infinity, and its integrability forces that limit to be zero. Equations (9)--(10) prove

$$
\boxed{\qquad\langle F+2V\rangle=0.\qquad}
\tag{25}
$$

Ordinary scalar IMS exhaustion then gives finite kinetic energy and $\langle K\rangle=\langle V\rangle$, $\langle F\rangle=-2\langle V\rangle$. This establishes the global scaling identity without an unproved generator-domain assertion. It does not give the sign or size of the truncated source in (10) or (17).

## Conditional bound at a descent

There is useful normalized angular information at any point where

$$
\beta(r)\ge-1,\qquad \beta'(r)\le0.
\tag{26}
$$

Set $x=r^3T\ge0$. Equation (7) implies $b\le0$ and

$$
G\le-\frac32rb\le\frac32rT,
\qquad r^2G\le\frac32x.
\tag{27}
$$

The actual anticommutator, after substituting $A_\alpha v=(\beta-r^3B_\alpha)v+rv'$, is

$$
r^3T^2=(\beta+1)b
+r\operatorname{Re}\langle v',B_\alpha v\rangle
-\langle F(\omega)\rangle_r.
\tag{28}
$$

Multiply by $r^3$, use $\beta+1\ge0$, $b\le0$, $|\langle F(\omega)\rangle_r|\le\kappa$, and (27). This gives

$$
x^2\le\sqrt{\frac32}\,x^{3/2}+\kappa r^3.
\tag{29}
$$

If $x\ge6$, its first term is at most $x^2/2$. Thus the explicit estimates are

$$
\boxed{\begin{aligned}
x&\le6+\sqrt{2\kappa r^3},\\
G&\le\frac9{r^2}+\frac32\frac{\sqrt{2\kappa}}{\sqrt r},\\
\langle V(\omega)\rangle_r
&\le\frac{36}{r^6}+\frac{2\kappa}{r^3}.
\end{aligned}}
\tag{30}
$$

The third bound uses $T=x/r^3$ and $(a+b)^2\le2a^2+2b^2$. In particular, on any fixed natural annulus $c s\le r\le Cs$, these become

$$
G=O_{c,C}(n^{1/3}),\qquad
\langle V(\omega)\rangle_r=O_{c,C}(n^{-1}).
\tag{31}
$$

They hold for the normalized actual conditional profile, with no lower bound on $w(r)$ or $M(r)$.

There is also a lower potential bound at a weak-frequency descent. The angular gap in (4), the exact common charge action, and (27) give

$$
a\le\|A_\alpha v\|
\le x+\sqrt{\beta^2+r^2G}
\le x+\sqrt{\beta^2+\frac32x}.
\tag{32}
$$

Solving this quadratic inequality gives

$$
\boxed{\quad
x\ge\left[a+\frac34-
\sqrt{\beta^2+\frac32a+\frac9{16}}\right]_+.
\quad}
\tag{33}
$$

Suppose now $cs\le r\le Cs$ and $-1\le\beta(r)\le C_\beta n$, while $\beta'\le0$. Equations (30) and (33) imply $x=\Theta(d)$, more precisely $x\ge a-O(n)$. Therefore

$$
\boxed{\qquad
\langle V(\omega)\rangle_r=\Theta(n^{-1}),\qquad
\langle V(X)\rangle_r=\Theta(n^{7/3}).
\qquad}
\tag{34}
$$

The constants can depend on the fixed annulus and frequency bound. This does not mean that the potential is pointwise bounded below on the conditional support; it is an exact scale for its conditional first moment.

## Conditional virial balance

Equation (28) gives a sharper interpretation of the local scaling source:

$$
u(r)=r(\beta+1)b+r^2\operatorname{Re}\langle v',B_\alpha v\rangle.
\tag{35}
$$

Under (26)--(27),

$$
\boxed{\qquad
|u(r)|\le\frac{(\beta+1)x+\sqrt{3/2}\,x^{3/2}}{r^2}.
\qquad}
\tag{36}
$$

At a weak-frequency descent in a fixed natural annulus, $x=\Theta(d)$ and $\beta=O(n)$, so

$$
|\langle F+2V\rangle_r|=O(n^{4/3}).
\tag{37}
$$

Together with (34), this proves the conditional cancellation

$$
\boxed{\qquad
-\langle F\rangle_r
=2\langle V\rangle_r\,[1+O(n^{-1})].
\qquad}
\tag{38}
$$

This is a local normalized statement, stronger than the vanishing global scaling integral for the purpose of describing a prospective crossing profile. It supplies no existence assertion for a crossing inside the annulus.

## Profile control on the terminal interval

The angular variation can also be controlled on the interval produced by the preceding frequency theorem. Its proof, before minimizing the quadratic term, gives whenever $\beta\ge-1$,

$$
\frac{d\beta}{d\log r}
\ge2r^2G-3r\sqrt G-3\sqrt{2\kappa r^3}
\ge r^2G-\frac94-3\sqrt{2\kappa r^3}.
\tag{39}
$$

For $b\ge0$, the stronger inequality $d\beta/d\log r\ge2r^2G$ proves the same conclusion. Define

$$
\widetilde L_R=\frac94+3\sqrt{2\kappa R^3}.
\tag{40}
$$

Let $r_c\le R$ be the first crossing of a positive level $K$, and let $a_0<r_c$. Since $\beta(a_0)\ge K=\beta(r_c)$, integrating (39) gives

$$
\int_{a_0}^{r_c}rG(r)\,dr
\le\widetilde L_R\log(r_c/a_0).
\tag{41}
$$

Cauchy--Schwarz then gives the actual angular-profile estimate

$$
\boxed{\qquad
\|v(r_c)-v(a_0)\|
\le\sqrt{\widetilde L_R}\,\log(r_c/a_0).
\qquad}
\tag{42}
$$

At $R=Cs$, $\widetilde L_R=O(d)$. On a terminal logarithmic interval of length $\epsilon/\sqrt d$, the profile consequently changes by at most $C\epsilon$. Thus retaining $G$ does not leave an uncontrolled conditional spinor oscillation on that terminal scale. This estimate still requires the crossing and does not locate it.

## Frozen angular trial

The pointwise estimates yield another concrete way to turn a prospective crossing into the weak compact child datum. Assume the hypotheses preceding (34), and write $r_*=r_c$, $v_*=v(r_*)$. For every charge label,

$$
\begin{aligned}
\left\|\left(\frac{A_\alpha}{r_*}+r_*^2B_\alpha\right)v_*\right\|
&=\frac{\sqrt{\beta(r_*)^2+r_*^2G(r_*)}}{r_*}
\le C\frac{\sqrt d}{r_*},\\
\|A_\alpha v_*\|&\le Cd,\qquad
\|B_\alpha v_*\|\le C\frac d{r_*^3}.
\end{aligned}
\tag{43}
$$

Choose $\delta=c_0r_*/\sqrt d$ with fixed small $c_0>0$, and a normalized smooth real radial packet $g$ supported in $(r_*-\delta,r_*)$, with $\|g'\|\le C/\delta$. For $r$ in that interval,

$$
\left\|\left[\frac{A_\alpha}{r}+r^2B_\alpha
-\frac{A_\alpha}{r_*}-r_*^2B_\alpha\right]v_*\right\|
\le C\frac{\delta d}{r_*^2}
\le C\frac{\sqrt d}{r_*}.
\tag{44}
$$

Thus the normalized half-density $\Psi(r,\omega)=g(r)v_*(\omega)$ is an actual compact physical even singlet. The exact charge norm gives

$$
\boxed{\qquad
q_n[\Psi]
=\frac12\left\|g'v_*-g\left(\frac{A_\alpha}{r}+r^2B_\alpha\right)v_*\right\|^2
\le C\frac d{r_*^2}=O(n^{1/3}).
\qquad}
\tag{45}
$$

The estimate holds for all sixteen charges; no charge-invariant Dirichlet operator boundary condition is imposed. The packet is compactly supported inside the ball and is normalized directly. Its construction uses neither a ground-state probability lower bound nor a radial-cutoff normalization. Equation (45) provides the binary weak datum if the crossing can be shown to lie in a fixed natural ball.

## Actual failure of exterior source positivity

One possible closure of (10) would assert that $F+2V$ becomes nonnegative outside a ball. This is false for the actual fixed-coupling multiplier, including the even physical singlet sector. The following construction applies to every $n\ge3$ and every radius $R>0$.

Choose a trace-normalized regular diagonal matrix $T=\operatorname{diag}(t_1,\ldots,t_n)$. At the commuting sphere point $\omega_0=(T,0,\ldots,0)$, $V(\omega_0)=0$. The canonical fermion convention is $F=-i\theta^{\mathsf T}M_X\theta/2$. For each root plane, diagonalizing $\gamma^1$ gives sixteen Clifford pairs with minimum energy $-|t_i-t_j|/2$ each. Therefore

$$
\lambda_{\min}F(\omega_0)
=-8\sum_{i<j}|t_i-t_j|.
\tag{46}
$$

Eight of the root fermionic levels are occupied in this minimizing state, so its parity is even. The zero-frequency Cartan fermions can also be chosen even.

For the normalized arithmetic progression

$$
t_j=\sqrt{\frac{12}{n(n^2-1)}}
\left(j-\frac{n+1}{2}\right),
\qquad
\sum_{i<j}|t_i-t_j|=\sqrt{\frac{nd}{3}}.
\tag{47}
$$

A sufficiently small diagonal perturbation makes the spectrum different from its negative while retaining a regular trace-normalized $T$ and an even unit fermion vector $\eta$ with

$$
\langle\eta,F(\omega_0)\eta\rangle=-a_n,
\qquad a_n\ge\frac4{\sqrt3}\sqrt{nd}.
\tag{48}
$$

There are regular gauge--rotation orbit points arbitrarily close to $\omega_0$. To see this explicitly, choose a small second matrix whose diagonal part is nonzero and orthogonal to $T$, and whose every off-diagonal entry is nonzero. Complete to mutually orthogonal nonzero color matrices with distinct squared norms. Use nine matrices when $n\ge4$; for $n=3$, use eight and a zero ninth component. Normalize the tuple to the sphere.

Its spatial Gram matrix has distinct eigenvalues, so a joint stabilizer acts by coordinate signs. The spectrum of $T$ fixes its first sign and forces the gauge element to be diagonal. The nonzero diagonal part of the second matrix fixes its sign; all its nonzero off-diagonal entries then force the diagonal gauge element to be central. The remaining signs are positive, with the zero ninth component at $n=3$ fixed by determinant one. Thus the effective $PSU(n)\times SO(9)$ stabilizer is trivial.

Choose such a point $\omega_\epsilon$ close enough that

$$
\langle\eta,F(\omega_\epsilon)\eta\rangle
\le-\frac{3a_n}{4},\qquad
2R^3V(\omega_\epsilon)\le\frac{a_n}{4}.
\tag{49}
$$

This is possible for every prescribed $R$, since $V(\omega_\epsilon)\to0$. At that point,

$$
\langle\eta,[RF(\omega_\epsilon)+2R^4V(\omega_\epsilon)]\eta\rangle
\le-\frac{a_nR}{2}.
\tag{50}
$$

Extend $\eta$ equivariantly over a sufficiently small tubular neighborhood of its compact gauge--rotation orbit, using a smooth cutoff on a local slice. The extension is well-defined: the gauge center acts trivially, and the Spin(9) center acts trivially on the even fermion vector. This construction does not average a section and therefore has no possible cancellation of its norm. Covariance and continuity retain the bound $-a_nR/4$ on a sufficiently small tube.

After normalization, the resulting smooth even physical Spin(9)-singlet angular vector $u_R$ satisfies

$$
\boxed{\qquad
\langle u_R,[RF(\omega)+2R^4V(\omega)]u_R\rangle
\le-\frac1{\sqrt3}\sqrt{nd}\,R<0.
\qquad}
\tag{51}
$$

Thus the obstruction remains at the same rank and radius order as the available Yukawa norm bound. The vector $u_R$ may have large angular derivative energy and is not an actual conditional ground profile or a zero-charge solution. Equation (51) rules out the proposed multiplier positivity premise; it does not rule out a useful inequality that also includes actual angular dynamics or kinetic energy.

## Remaining step

The full normalized cumulative system (12) and the resistance-weighted cancellation (16) identify the signed quantity whose radial location matters. The global scaling Ward and the entire compact scaling-test family do not provide an additional independent equation for it. Exterior positivity of its actual multiplication operator is unavailable by (51).

At a prospective natural-radius weak crossing, the actual profile is now more constrained: its angular potential moment is of order $n^{-1}$, its radial angular variation has size $O(n^{1/3})$, and its local scaling source is smaller than its two cancelling terms by a factor $n^{-1}$. The terminal profile estimate (42) and the explicit frozen trial (45) remove further angular-normalization uncertainty once such a crossing is located.

The unresolved task is to force the cumulative signed source in (10) or (16) to perform its order-$n^2$ frequency cancellation by $Cs$. None of the estimates here proves that upper radius. No unconditional compact natural-ball child state, positive spectral atom, or point-spectrum exclusion is asserted.

The forty-seventh-batch [actual local germ construction](binary-radial-capture.md) sharpens the limitation on determining that crossing from local equations. At every fixed rank $n\ge3$, convergent analytic even physical Spin(9)-singlet solutions of all sixteen actual zero-charge equations have unbounded possible vanishing order. Thus the needed upper descent radius must use global normalizable-state selection. This does not alter the conditional crossing estimates above or produce a normalized global state.
