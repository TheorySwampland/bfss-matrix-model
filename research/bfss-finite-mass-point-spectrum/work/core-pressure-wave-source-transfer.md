# Pressure heat through the actual source without a spatial derivative debit

**Batch 80 update.** The [assembly obstruction](core-pressure-assembly-obstruction.md) shows that the stated ball-wave sufficient certificate fails for every parameter choice even with the exact weakened pressure. This does not bound the true heat from below. The [selective balance source bridge](core-penalized-source-wave-bridge.md) extends the actual comparison through spectral Jensen and keeps a subexponential Gram for $\kappa_N=o(d)$ under the actual balance premise, with propagation, overlap and relative depletion costs retained.

## Result

The local oscillator heat can be inserted into an actual native low-form source without multiplying that source by a differentiable small-ball partition. A sharp endpoint observation is applied after the original heat evolution, and the whole center-valued row is retained. The accepted interior wave comparison then replaces the heat by genuine local Dirichlet heat. The new cost is an explicit overlap and propagation remainder, rather than the Fisher energy of a translation window.

For an actual capped domain, a continuous family of centers in a fixed enlarged color cap observes all but an exponentially small fraction of every input norm. This statement is uniform over the input and needs no spatial regularity or probabilistic hypothesis on the physical state. It follows from a finite-dimensional sphere estimate for the center displacement.

The resulting source inequality is exact at the stated native interface. It does not yet give a negative complete capacity exponent. The pressure and overlap rates must satisfy the simultaneous inequalities below, and all auxiliary heat factors remain if the source has other ordinary children or centers. The sharper anisotropic local weight is developed separately in [the anisotropic pressure window](core-anisotropic-pressure-window.md).

This is a batch-79 internal derivation, pending independent review. The [universal local heat comparison](core-universal-pressure-heat-interface.md) and the [interior wave comparison](core-source-quantum-geometry.md), equations (W1)–(W3), are accepted unchanged. The new steps are the unsplit endpoint row, its direct-integral propagation estimate, and the explicit color-cap coverage theorem. No old computation is rerun.

## Native domain and local heat

Let

$$
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad
\mathscr H_D=-h^2\Delta+2U+2\Phi\ge0
\tag{1}
$$

be the actual doubled native operator on a bounded open domain $D$ in the complete matrix-coordinate space. It is the genuine Dirichlet form restriction of the original operator. The complete Fock space is retained. A genuine constant fermion-band restriction may also be used, with the same principal symbol.

One may carry out the construction in the full kinematic space before restricting the input to physical vectors. Nonnegativity follows from the averaged sixteen-charge row, as in [the charged native interface](core-charged-macro-child-transfer.md). A translated local ball need not be gauge invariant; its operator below is the ambient Dirichlet restriction, not an asserted physical Dirichlet supercharge. This ambient comparison is legitimate for a physical input embedded in that space.

Fix $0<r<\eta$ and a measurable center set $Y$. Put

$$
D_y=D\cap B_\eta(y),\qquad
\mathscr H_y=\mathscr H_{D_y},\qquad
Z_\beta(y)=\operatorname{Tr}e^{-\beta\mathscr H_y},
\qquad v=\left(\frac\eta r\right)^n.
\tag{2}
$$

All boundary conditions inherited from $D$ remain. The added boundary is only the boundary of the outer ball. In particular, an existing color-cap boundary is shared by $\mathscr H_D$ and $\mathscr H_y$ and does not shorten the distance to the added boundary.

Let $V_r$ denote the Euclidean volume of $B_r$. The actual coverage and heat-weight functions are

$$
g_r(x)=\frac1{V_r}\int_Y\mathbf1_{B_r(y)}(x)\,dy,
\qquad
b_\beta(x)=\frac1{V_r}\int_Y
 Z_\beta(y)\mathbf1_{B_\eta(y)}(x)\,dy.
\tag{3}
$$

Then $0\le g_r\le1$ and $b_\beta\le v\sup_Y Z_\beta$. Keeping $b_\beta$ rather than this supremum preserves the spatially varying pressure information.

For every actual native form vector $u$,

$$
\boxed{
\begin{aligned}
\|g_r^{1/2}u\|
\le{}&\|b_\beta^{1/2}u\|
+\epsilon_{\rm prop}\|u\|
+\sqrt{\frac\beta2\,q_D[u]},\\
\epsilon_{\rm prop}
={}&(1+\sqrt v)\operatorname{erfc}
 \left(\frac{\eta-r}{h\sqrt{2\beta}}\right).
\end{aligned}
}
\tag{4}
$$

There is no derivative of a sharp ball indicator in (4), and no form energy is assigned to its cut output. The local heat is used only after evolution and comparison of the full row.

## Endpoint row and propagation

The exact endpoint analysis is

$$
(Au)(y)=V_r^{-1/2}\mathbf1_{B_r(y)\cap D}u,
\qquad A^*A=g_r,
\qquad \|A\|\le1.
\tag{5}
$$

Define the heat rows at time $\beta/2$ by

$$
\begin{aligned}
(A_\beta u)(y)
&=V_r^{-1/2}\mathbf1_{B_r(y)\cap D}
 e^{-\beta\mathscr H_D/2}u,\\
(B_\beta u)(y)
&=V_r^{-1/2}\mathbf1_{B_r(y)\cap D}E_y
 e^{-\beta\mathscr H_y/2}E_y^*u,
\end{aligned}
\tag{6}
$$

where $E_y$ is zero extension from $D_y$. The complete output space is the direct integral over $Y$. In particular, no independent state or covariance is assigned to an individual center.

For the cosine rows obtained by replacing each heat factor in (6) with $\cos(s\sqrt{\mathscr H})$, write $A_s$ and $B_s$. The accepted wave identity and its adjoint give

$$
A_s=B_s
\quad\text{for }|s|<(\eta-r)/h.
\tag{7}
$$

The identity is local relative to the common native boundary of $D$. No potential estimate is used to change this propagation time. The contraction of the nonnegative cosine operators and the exact ball-volume integral give

$$
\begin{aligned}
\|A_su\|^2
&\le\|\cos(s\sqrt{\mathscr H_D})u\|^2\le\|u\|^2,\\
\|B_su\|^2
&\le\frac1{V_r}\int_Y\|E_y^*u\|^2\,dy
\le v\|u\|^2.
\end{aligned}
\tag{8}
$$

Integrating the cosine representation of the heat in the direct-integral operator norm proves

$$
\boxed{\|A_\beta-B_\beta\|\le\epsilon_{\rm prop}.}
\tag{9}
$$

This is a bound before any trace or source count. Its factor $1+\sqrt v$ is explicit. It is not silently replaced by a number independent of dimension, and there is no extra number-of-centers factor.

Since

$$
\|e^{-\beta\mathscr H_y/2}\|^2
\le\operatorname{Tr}e^{-\beta\mathscr H_y}=Z_\beta(y),
\tag{10}
$$

one has

$$
\|B_\beta u\|^2
\le\frac1{V_r}\int_Y Z_\beta(y)\|E_y^*u\|^2\,dy
=\|b_\beta^{1/2}u\|^2.
\tag{11}
$$

Finally, the scalar inequality $(1-e^{-a})^2\le a$ for $a\ge0$ gives

$$
\|(A-A_\beta)u\|
\le\|(1-e^{-\beta\mathscr H_D/2})u\|
\le\sqrt{\frac\beta2q_D[u]}.
\tag{12}
$$

Combining (5), (9), (11), and (12) proves (4). The source has never been commuted through a spatial cutoff.

## Actual source and covariance

Suppose an already constructed source $X:\mathscr V\to\mathcal H_D$ satisfies its original bounds

$$
\|X\|\le1,\qquad X^*X\ge aI,
\qquad q_D[Xf]\le e_N\|f\|^2.
\tag{13}
$$

If $g_r\ge1-\delta_N$ on $D$, equation (4) gives

$$
\boxed{
\sqrt{a(1-\delta_N)}\,\|f\|
\le\|b_\beta^{1/2}Xf\|
+\left(\epsilon_{\rm prop}+\sqrt{\beta e_N/2}\right)\|f\|.
}
\tag{14}
$$

This is an observation inequality for the actual source. It preserves its complete original-space Gram and every covariance block. For a finite collection of input vectors, the same proof in the Hilbert–Schmidt norm preserves their actual joint covariance. If $X$ already has additional direct-integral labels, the proof applies before integrating those labels, provided the displayed constants hold uniformly; no decorrelation is needed.

In the accepted ordinary mass normalization $m=hN^{-4/3}$, a doubled native source with $e_N=O(m)$ and $\beta=td$ has

$$
\sqrt{\beta e_N/2}=O_t(N^{-2/3}).
\tag{15}
$$

Thus the actual source-energy error vanishes at this time. This fact uses the energy already proved for the original native source. It does not assume that its sharp spatial cuts have small energy.

If the source Hamiltonian contains other ordinary children or relative centers, $Z_\beta(y)$ in (2) is the heat trace of the complete local native operator. A bulk oscillator estimate alone cannot replace this full trace. The remaining factors or a justified joint comparison have to be kept in $b_\beta$.

## Color-cap coverage without a derivative

Assume the actual native domain obeys

$$
|x|\le R,\qquad
\tau(x):=\left\|\sum_{i=1}^9x_i^2\right\|^{1/2}
\le\frac{M_0}{\sqrt N}.
\tag{16}
$$

Choose the center set

$$
Y=\left\{y:\ |y|<R+r,
\quad \tau(y)<\frac{M_0+12r}{\sqrt N}\right\}.
\tag{17}
$$

Boundary equalities can be included without changing any integral. Then, uniformly for every $x\in D$,

$$
\boxed{
 g_r(x)\ge1-\delta_N,\qquad
\delta_N=\min\left\{1,
18e^{-(12-2\log9)N}\right\}.
}
\tag{18}
$$

Here is a direct finite-dimensional proof. Let $z$ be uniform in the radius-$r$ ball of the real $n=9(N^2-1)$ dimensional tuple space. For a fixed complex unit vector $v$, $v^*z_iv$ is a real linear functional whose Euclidean coefficient norm is at most one, since the coordinates are trace-orthonormal traceless Hermitian matrices. A coordinate of a uniform sphere of radius at most $r$ has the elementary cap bound

$$
\mathbb P\{|v^*z_iv|>a\}
\le2\exp\left[-\frac{na^2}{2r^2}\right].
\tag{19}
$$

For completeness, a coordinate $S$ of the unit sphere has odd moments zero and even moments $\mathbb E S^{2k}=(2k-1)!!/[n(n+2)\cdots(n+2k-2)]$. Thus $\mathbb E e^{sS}\le e^{s^2/(2n)}$ by its power series. Chernoff's scalar bound gives (19), and conditioning on the radius proves the same bound for the ball. For $a\ge r$ the probability is zero.

A $1/4$ net of the complex unit sphere has at most $9^{2N}$ elements, by the disjoint-ball volume argument in $2N$ real coordinates. For every Hermitian matrix $Z$,

$$
\|Z\|\le2\max_{v\ \mathrm{in\ the\ net}}|v^*Zv|.
\tag{20}
$$

Using (19) with $a=2r/\sqrt N$ and then a union bound over the nine matrices gives

$$
\begin{aligned}
\mathbb P\left\{\max_i\|z_i\|>\frac{4r}{\sqrt N}\right\}
&\le18\,9^{2N}\exp\left[-\frac{2n}N\right]\\
&\le18e^{-(12-2\log9)N},
\end{aligned}
\tag{21}
$$

because $n\ge6N^2$ for $N\ge2$. On the complementary event,

$$
\tau(z)^2\le\sum_i\|z_i\|^2\le\frac{144r^2}N.
\tag{22}
$$

The map $\tau$ is the norm of the column operator with entries $z_i$, so it obeys the triangle inequality. Consequently $y=x-z$ lies in (17), except on the event in (21). The fraction of admissible translations is exactly $g_r(x)$, proving (18). No assertion that the physical source is random has been made.

## Inserting the universal pressure

For $y\in Y$ and $x\in D_y$, the actual displacement $z=x-y$ satisfies

$$
|z|<\eta,\qquad
\tau(z)\le\frac{2M_0+12r}{\sqrt N}.
\tag{23}
$$

The accepted translated-tube comparison therefore applies to the genuine subdomain $D_y$ with center cap $M_1=M_0+12r$ and displacement constant $M_{\rm tube}=(2M_0+12r)/\eta$. Inserting the universal pressure gives, for $\beta=td$,

$$
\boxed{
\begin{aligned}
\frac1d\log Z_{td}(y)
\le{}&\frac{\eta^2}{t}-\log2
-4t^4f_0(6tM_1)U(y)\\
&+t\left[12\varepsilon|y|
+\frac{2(2M_0+12r)^2\eta^2}{\varepsilon}
+8\sqrt2\eta\right],
\qquad 0<\varepsilon<1.
\end{aligned}
}
\tag{24}
$$

Every affine, quartic and full-Clifford error is retained. The coefficient $4$ uses [the sharp universal deficit](core-sharp-universal-pressure-deficit.md); the source transfer itself uses the actual local trace and does not depend on which proved deficit is inserted.

Let the right side of (24), or any stronger actual local heat estimate, be at most $-\kappa$ uniformly on the chosen centers. For fixed $r,\eta,t$, the two sufficient exponential conditions are

$$
\boxed{
\kappa>9\log(\eta/r),
\qquad
\frac{(\eta-r)^2}{t}>9\log(\eta/r).
}
\tag{25}
$$

Indeed the first makes $v\sup Z_{td}$ tend to zero. For the second, $\operatorname{erfc}(s)\le e^{-s^2}$ gives

$$
\epsilon_{\rm prop}
\le\left[1+e^{(9d/2)\log(\eta/r)}\right]
\exp\left[-\frac{d(\eta-r)^2}{2t}\right]\longrightarrow0.
\tag{26}
$$

Together with (15) and (18), these conditions contradict any source with fixed $a>0$ in (13). More generally, one may use the actual scalar $b_{td}$ in (14), retaining nonuniform pressure and the actual source observation instead of a uniform heat supremum.

The original local sign without an additional pressure gain cannot satisfy this particular sufficient criterion. After dropping its positive errors, it gives only $\kappa\le\log2-\eta^2/t$. Writing $\alpha=r/\eta$, the two inequalities in (25) would require

$$
\frac{\eta^2}{t}
>\frac{9\log(1/\alpha)}{(1-\alpha)^2},
\qquad
\frac{\eta^2}{t}<\log2-9\log(1/\alpha).
\tag{27}
$$

They are incompatible. The elementary inequality $-\log\alpha\ge1-\alpha$ makes the first lower bound larger than $9$, while the second upper bound is below $\log2$. This concerns the displayed sufficient certificate, not a lower bound on the true heat or a no-go theorem for every nonlocal source method.

## Remaining step

The source-localization obstruction has a different exact formulation: a genuine native source can reach local pressure heat without a Fisher debit, but the complete overlap and propagation factors must be paid. The actual capped domain has a derivative-free center coverage theorem, and its mass-order source energy is sufficient at time $td$. The present bounds do not prove that the universal pressure wins the combined criterion (25), or that the nonuniform observation in (14) is small on the retained physical source. A better local trace, reduced geometric overlap, anisotropic comparison with paid nonlinear errors, or a direct estimate of that nonuniform observation remains necessary.

The original increasing-rank finite-mass point-spectrum question remains unresolved. The exact entry was read in full. No forum, partner material, other research unit or AGENTS2.md was used. No numerical spectrum or external theorem is a premise of the new source and coverage calculations.
