# Uniform sharpness of the quartic heat cost

**Batch 80 update.** The [observed Gibbs comparison](core-observed-yukawa-gibbs.md) and [joint balance reference](core-balance-penalized-heat.md) retain additional actual fermionic information absent from the unconditioned bosonic reference below. The [penalized source bridge](core-penalized-source-wave-bridge.md) supplies actual Gram transfer. Their complete spatial heat and branch coverage remain open; the sharpness result here is unchanged.

The quartic exponent in the returned-child Gibbs reference is sharp. A Gaussian lower bound on the regulated classical integral and the actual coherent-state lower trace prove a rank-uniform lower bound with the same time exponent as the quartic upper bound. Consequently, a uniform upper bound on the remaining classical free-energy constant would improve its remainder, but would not remove the positive order-$N^2\log L$ bosonic cost at the times used by that entropy comparison.

At every fixed rank the same argument also gives the exact leading bosonic heat-trace coefficient. This statement concerns the full bosonic reference used for possibly charged returned children, not the supersymmetric physical heat trace or a positive point eigenvalue.

This is a batch-79 forward derivation. The own-unit entry was reread in full. The only mathematical inputs are the exact Gaussian quartic average and genuine coherent lower trace in [the regulator calculation](core-quartic-coherent-regulator.md), and the finite classical integral and upper trace in [the quartic Gibbs calculation](core-child-quartic-gibbs.md). No unchanged proof or certificate was rerun, and no other unit, forum or `AGENTS2.md` was accessed.

## Classical lower bound

Keep the full trace-coordinate normalization

$$
d=k^2-1,\qquad n=9d,\qquad
V_0(X)=\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2,
\tag{1}
$$

and the regulated integral

$$
A_k(\varepsilon)=
\left(\frac{k}{4\pi}\right)^{n/2}
\int_{\operatorname{Herm}_0(k)^9}
 e^{-kV_0(X)-8k\varepsilon|X|^2}\,dX,
\qquad \varepsilon\ge0.
\tag{2}
$$

Under $X=\sqrt{d/k}\,x$, (2) is exactly (R6) of the regulator note. In particular $A_k(0)=A_k$, with the same Cartesian measure as the Gibbs reference.

Let the $n$ real trace coordinates be independent centered Gaussian variables of variance $v/k$, where $v>0$. The adjoint Casimir identity gives

$$
\mathbb E|X|^2=\frac{9dv}{k},\qquad
\mathbb E V_0(X)=\frac{72dv^2}{k}.
\tag{3}
$$

Indeed each of the thirty-six independent spatial pairs contributes $2kd(v/k)^2$. Writing (2) against that probability density and applying scalar Jensen yields

$$
\begin{aligned}
A_k(\varepsilon)
&=\left(\frac v2\right)^{n/2}
\mathbb E\exp\left[-kV_0(X)-8k\varepsilon|X|^2
+\frac{k|X|^2}{2v}\right]\\
&\ge\exp\left\{d\left[
\frac92\log\frac v2+\frac92-72v^2-72\varepsilon v
\right]\right\}.
\end{aligned}
\tag{4}
$$

The integrability of the exponential is precisely that of (2), already known at $\varepsilon=0$ and immediate for positive regulator. Jensen also follows by bounded truncation if desired. No independence of an actual returned quantum state is assumed: the Gaussian is only an auxiliary classical integration measure.

Taking $v=1/8$ proves the uniform explicit bound

$$
\boxed{\quad
\frac{\log A_k(\varepsilon)}d
\ge-18\log2+\frac{27}{8}-9\varepsilon,
\qquad k\ge2.
\quad}
\tag{5}
$$

In particular the unknown unregulated constant cannot supply an arbitrarily large negative order-$d\log k$ contribution:

$$
\log A_k\ge-\left(18\log2-\frac{27}{8}\right)d.
\tag{6}
$$

This is a lower bound. It does not establish the missing uniform upper bound on $\log A_k/d$.

## Matching quantum lower scale

Use the complete bosonic operator

$$
H_{B,k}=-d^{-2}\Delta+\frac dk V_0(x),\qquad
Z_{B,k}(t)=\operatorname{Tr}_{L^2(\mathbb R^{9d})}e^{-tH_{B,k}},
\qquad a=\frac td>0.
\tag{7}
$$

In the coherent lower trace (R5), put $u=d\sigma^2$ and rescale the center variable by $x=a^{-1/4}z$. Its regulator becomes $\varepsilon=u\sqrt a$. The momentum integral and the quartic Jacobian supply the full factor $a^{-27d/4}$. Thus, for every $\varepsilon>0$,

$$
\boxed{\quad
Z_{B,k}(ad)\ge
a^{-27d/4}A_k(\varepsilon)
\exp\left[-d\left(
\frac{9a^{3/2}}{2\varepsilon}+18\varepsilon^2
\right)\right].
\quad}
\tag{8}
$$

The first exponent is the actual coherent kinetic cost; the second is the quartic fluctuation cost. Both remain in the bound. Equation (8) is a lower bound on the heat trace, so no reversal of Golden–Thompson or operator monotonicity of the exponential is involved.

Take $\varepsilon=1/2$ and combine (5) with (8). This gives, for every $a>0$,

$$
\boxed{\quad
\log Z_{B,k}(ad)
\ge\frac{27d}{4}\log\frac1a
-d\left(18\log2+\frac{45}{8}+9a^{3/2}\right).
\quad}
\tag{9}
$$

Consequently, with the absolute constant $C_*=18\log2+117/8$,

$$
\boxed{\quad
Z_{B,k}(t)\ge e^{-C_*d}
\left(\frac dt\right)^{27d/4},
\qquad 0<t\le d,\quad k\ge2.
\quad}
\tag{10}
$$

This estimate is uniform in rank and time in the displayed range. In particular a universal upper estimate with a strictly smaller time exponent and an order-$d$ remainder is impossible on this full bosonic Hilbert space.

## Exact fixed-rank coefficient

The accepted upper trace and (8) with $\varepsilon=\sqrt a$ give

$$
A_k(\sqrt a)e^{-(45/2)da}
\le a^{27d/4}Z_{B,k}(ad)\le A_k.
\tag{11}
$$

For fixed $k$, monotone convergence in the finite classical integral implies $A_k(\sqrt a)\to A_k$ as $a\downarrow0$. Therefore

$$
\boxed{\quad
\lim_{t\downarrow0}
\left(\frac td\right)^{27d/4}Z_{B,k}(t)=A_k,
\qquad k\ge2\text{ fixed}.
\quad}
\tag{12}
$$

The commuting valleys do not alter this leading coefficient because their complete classical phase integral is finite. The limit in (12) is not asserted to be uniform as $k\to\infty$.

The exact logarithmic gap in (11) is nevertheless useful at varying rank:

$$
0\le\frac1d\log\frac{A_k}{a^{27d/4}Z_{B,k}(ad)}
\le\frac1d\log\frac{A_k}{A_k(\sqrt a)}+\frac{45}{2}a.
\tag{13}
$$

For example, suppose the actual marginal in [the soft-spectrum calculation](core-quartic-soft-spectrum.md) satisfies its uniform counting envelope $F$, with $\int_0^1F(s)\,ds/s<\infty$. For $\sqrt a$ in its regulator interval, that note's exact removal identity gives

$$
\begin{aligned}
\frac1d\log\frac{A_k}{a^{27d/4}Z_{B,k}(ad)}
\le{}&\frac{45}{2}a+36\sqrt a\\
&+\frac92\int_0^1F(s)
\left(\frac1s-\frac1{s+8\sqrt a}\right)ds.
\end{aligned}
\tag{14}
$$

Dominated convergence makes the right side tend to zero uniformly in $k$. A power envelope $F(s)\le Cs^\alpha$ yields a modulus $O(a^{\alpha/2})$ for $0<\alpha<1$, $O(\sqrt a\,|\log a|)$ for $\alpha=1$, and $O(\sqrt a)$ for $\alpha>1$. This is a conditional normalized uniform semiclassical statement. The required soft-spectrum envelope is not established for the actual marginal.

## Consequence at the actual entropy time

For the returned-child reference take exactly the time of (G22), writing its fixed positive parameter as $a_0$ to distinguish it from $t/d$:

$$
t_k=\frac{a_0d_k}{R_k},\qquad
R_k=\frac L{\lambda_{N,k}},\qquad
\lambda_{N,k}=(N/k)^{1/6}\sqrt{d_k/d_N}.
\tag{15}
$$

For $R_k\ge a_0$, (10) gives

$$
\log Z_{B,k}(t_k)
\ge\frac{27d_k}{4}\log\frac{R_k}{a_0}-C_*d_k.
\tag{16}
$$

Since $d_k/d_N\le(k/N)^2$, one has $\lambda_{N,k}\le(k/N)^{5/6}\le1$. Hence for either actual rank pair $m+n=N$, $m,n\ge2$, and sufficiently large $L$,

$$
\boxed{\quad
\sum_{k\in\{m,n\}}\log Z_{B,k}(t_k)
\ge\frac{27}{4}(d_m+d_n)\log L
-C(a_0)(d_m+d_n).
\quad}
\tag{17}
$$

The reference is the same unconditioned bosonic reference appearing in the correlated entropy inequality. Its logarithmic cost is therefore present before any estimate of $A_k$ is chosen. Proving $\log A_k\le Cd_k$ would make the quartic upper estimate match (17) up to order $N^2$; it cannot change this leading $\log L$ term. This conclusion concerns that particular reference and its stated time, not an optimal bound on the entropy of the actual source and not the supersymmetric heat capacity.

To remove this cost, further information must enter the reference or the comparison: for example an actual constraint that reduces the available bosonic states, or a joint supersymmetric heat estimate retaining the boson–fermion cancellation. A better unconditioned classical free-energy constant alone is insufficient. The original continuous-label environment, fallback covariance and increasing-rank positive point-spectrum question remain open.
