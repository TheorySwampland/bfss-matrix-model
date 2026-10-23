# Actual sea occupation and the ground-energy offset

**Batch 80 update.** The [observed Gibbs theorem](core-observed-yukawa-gibbs.md) converts the high-excitation alternative into a gap-free thermal probability bound. The [balance-penalized heat](core-balance-penalized-heat.md) uses the actual $\langle(\Phi+2U)^2\rangle=O(d^{-1})$ observation and supplies an offset barrier, with an [actual source bridge](core-penalized-source-wave-bridge.md). Complete heat, near-offset geometry and fallback remain unresolved.

## Result

The actual small-$B$ condition controls excitation energy relative to a moving scalar offset. It does not force proximity to the Yukawa ground state. Combining that exact offset with the complete second and fourth frequency moments and the [actual packet-width theorem](core-pauli-packet-width.md) gives a quantitative broad-region occupation constraint.

Consider a normalized actual packet on the accepted capped annulus, with

$$
q_{\mathsf A}[\psi]=o(1),\qquad
\|B\psi\|=O(\sqrt h),\qquad B=\Phi+2U,
\tag{1}
$$

and the proposed radius-two observations $x^2\to4$, $U\to4$. Retain the accepted radial estimate when using the sharper constant below. Define the quadratic color anisotropy and the complete Yukawa excitation energy by

$$
Z(y)=N\operatorname{Tr}\left(\frac{\sum_i y_i^2}{x^2}\right)^2-1,
\qquad
E(y)=\Phi(y)+G(y)\ge0,
\qquad
G(y)=\frac\delta4\operatorname{Tr}|\mathcal A_y|.
\tag{2}
$$

Set

$$
\kappa_* =\frac{331+\sqrt{4841}}{112}
\approx3.5765829924,
\qquad
e_*(z)=\left[\frac{16}{\sqrt{z+\kappa_*}}-8\right]_+.
\tag{3}
$$

The new actual conclusion is

$$
\boxed{\left\|[e_*(Z)-E]_+\psi\right\|\longrightarrow0.}
\tag{4}
$$

No one-particle spectral gap or closeness to a Pauli configuration is assumed. The positive part in (4) is ordinary pointwise spectral calculus: $Z$ is scalar and commutes with $E$.

In particular, a near-ground sea with $\|E\psi\|\to0$ can only retain mass where

$$
Z\ge z_*:=4-\kappa_*
=\frac{117-\sqrt{4841}}{112}
\approx0.4234170076.
\tag{5}
$$

On the quadratic-isotropic branch $\|Z\psi\|\to0$, (4) instead gives

$$
\boxed{
\left\|[e_*(0)-E]_+\psi\right\|\to0,
\qquad e_*(0)\approx0.4603012830.
}
\tag{6}
$$

This forces an extensive occupation of modes above a fixed normalized frequency, with the precise statement below. Without the additional radial estimate, the same results hold with $\kappa_*=29/8$, $z_*=3/8$, and $e_*(0)\approx0.4036117030$.

These are necessary conditions for the actual packet. They exclude a low-excitation sea mechanism on a specified broad isotropic region, rather than excluding the packet itself. The high-$Z$ branch and the extensively excited branch both remain. No native packet or eigenstate is constructed. These seventy-eighth-batch derivations are pending independent review.

## Exact offset and occupation

Use

$$
d=N^2-1,\qquad h=d^{-1},\qquad
s=\sqrt{d/N},\qquad\delta=hs.
$$

Let $\nu_j\ge0$, $1\le j\le8d$, be the positive frequencies of the full real skew matrix $\mathcal A_y$, including zero slots, and put $\lambda_j=s\nu_j$. The accepted cap is $0\le\lambda_j\le\Lambda$ for a fixed $\Lambda$. The complete diagonalization, with both fermion parities retained, is

$$
\Phi=h\sum_{j=1}^{8d}\lambda_j\left(n_j-\frac12\right),
\quad
G=\frac h2\sum_j\lambda_j,
\quad
E=h\sum_j\lambda_jn_j,
\quad n_j\in\{0,1\}.
\tag{7}
$$

This fixes the factor of two in the ground energy: each positive frequency has one complex fermion slot and contributes $-h\lambda_j/2$ in its ground state. All zero-frequency and unselected modes remain present.

Define the scalar offset

$$
b_0=2U-G,
\qquad b_+=(b_0)_+,
\qquad b_-=(b_0)_-.
$$

Then $B=b_0+E$, with $E\ge0$ commuting with $b_0$. Pointwise spectral calculus proves the joint estimate

$$
\boxed{
\|b_+\psi\|^2+\|(E-b_-)\psi\|^2
\le\|B\psi\|^2.
}
\tag{8}
$$

For $b_0<0$, the second difference is exactly $B$. For $b_0\ge0$, the inequality is $b_0^2+E^2\le(b_0+E)^2$. Thus the actual excitation energy tracks the negative ground offset in norm. It is small only if that offset is small on the actual state.

For $0<\tau<\Lambda$, define the measurable spectral occupation and the complete soft-band capacity

$$
\mathcal N_\tau=\sum_{\lambda_j\ge\tau}n_j,
\qquad
L_\tau=h\sum_{\lambda_j<\tau}\lambda_j.
\tag{9}
$$

These objects are independent of a basis inside a degenerate band. No derivative of the threshold projection is used. Exactly,

$$
\boxed{
h\tau\mathcal N_\tau\le E
\le h\Lambda\mathcal N_\tau+L_\tau,
\qquad 0\le L_\tau\le8\tau.
}
\tag{10}
$$

The central factor is retained through its full possible capacity $L_\tau$. Equations (8)--(10) also give

$$
\begin{aligned}
\|[h\tau\mathcal N_\tau-b_-]_+\psi\|&\le\|B\psi\|,\\
\|[b_--L_\tau-h\Lambda\mathcal N_\tau]_+\psi\|&\le\|B\psi\|.
\end{aligned}
\tag{11}
$$

## Frequency moment and the spatial Gram matrix

The exact second and fourth one-particle moments are the accepted identities in [the coupled-dynamics calculation](core-casimir-coupled-dynamics.md). For clarity, introduce

$$
z_j=\frac{\lambda_j^2}{2x^2},\qquad
\frac1{8d}\sum_jz_j=1,
\qquad
g(y)=\frac{\sum_{i,j}(\operatorname{Tr}y_iy_j)^2}{x^4}.
$$

Their fourth-moment combination is

$$
\boxed{
D(y):=\frac1{8d}\sum_jz_j^2
=\frac{U}{x^4}+\frac d{N^2}\left(1+\frac Z2+g\right).
}
\tag{12}
$$

Here $Z\ge0$, by the trace-square inequality for $\sum_i y_i^2/x^2$. The frequency cap and annulus bounds make $D$, $Z$, and $G$ uniformly bounded.

Interpolation between the first, second, and fourth positive frequency moments gives

$$
\left(\frac1{8d}\sum_j\sqrt{z_j}\right)^2\ge\frac1D.
$$

Since $G=4\sqrt2\,x\,(8d)^{-1}\sum_j\sqrt{z_j}$, this becomes

$$
\boxed{G^2D\ge32x^2.}
\tag{13}
$$

The bound retains the entire frequency distribution, including its kernel.

Let $p_1\ge\cdots\ge p_9\ge0$ be the eigenvalues of the spatial Gram matrix divided by $x^2$. They sum to one. The normalized distance from spatial rank two is

$$
t(y)=\frac{\mathfrak d_2(y)^2}{x^2}=\sum_{i=3}^9p_i.
$$

Because $p_2\ge t/7$,

$$
g=\sum_i p_i^2\le p_1\le1-t-p_2\le1-\frac87t.
\tag{14}
$$

This bound allows the optimal spatial plane to vary across the packet.

## An actual mean tradeoff

There is a general joint constraint before fixing the radius-two observations. Equations (12)--(14) and the identity $G+B=2U+E$ yield

$$
\boxed{
\left\langle
\frac{U}{x^4}
+\frac d{N^2}\left(2+\frac Z2-\frac87t\right)
\right\rangle
\ge32\left\langle x^2(2U+E)^{-2}\right\rangle-o(1).
}
\tag{15}
$$

To justify the replacement in (15), $G$ has a uniform positive lower bound on the cap: the second moment and $\lambda_j\le\Lambda$ give $G\ge8x^2/\Lambda$. Also $2U+E\ge2u_->0$. The inverse-square function is Lipschitz on these ranges, while $B$, $G$, and $E$ commute pointwise. The error in replacing $G^{-2}$ by $(2U+E)^{-2}$ is therefore $O(\|B\psi\|)$. No differentiated spectral projection is involved.

Now suppose $x^2\to4$ and $U\to4$ in the bounded actual observations. The width theorem gives

$$
\liminf\langle t\rangle\ge\frac{49}{128}.
\tag{16}
$$

With the accepted radial estimate, its angular refinement gives the stronger value

$$
\liminf\langle t\rangle
\ge\frac{173-\sqrt{4841}}{256}.
\tag{17}
$$

Jensen's inequality for the convex function $e\mapsto(8+e)^{-2}$ in the joint spectral measure of $E$ turns (15) into

$$
\boxed{
\langle Z\rangle
\ge\frac{256}{(8+\langle E\rangle)^2}-\kappa_*-o(1).
}
\tag{18}
$$

Equation (16) gives $\kappa_*=29/8$. Equation (17) gives the sharper constant in (3). In particular a vanishing excitation energy cannot coexist with vanishing quadratic color anisotropy on this actual branch.

## Scalar localization makes the constraint local

The mean inequality can be applied to actual scalar observations, which strengthens it to (4). The necessary multipliers have uniform first-derivative bounds on the capped annulus.

For the ground floor, the trace norm and the complete adjoint trace give

$$
|G(y)-G(y')|
\le\frac\delta4\|\mathcal A(y-y')\|_1
\le4\sqrt2\,|y-y'|.
\tag{19}
$$

Thus $b_0$, $b_+$, and $b_-$ are uniformly Lipschitz, since $\nabla U$ is bounded on the cap.

The same holds for $Z$. To see the rank scaling explicitly, normalized partial spin trace extracts $\operatorname{ad}_{y_i}$ from $\mathcal A_y$ with operator norm at most $\|\mathcal A_y\|$. Tracelessness gives $\|y_i\|_{\rm op}\le\|\operatorname{ad}_{y_i}\|$. Hence, for $Q_y=\sum_i y_i^2$,

$$
N\|Q_y\|_{\rm op}
\le9N\|\mathcal A_y\|^2\le C.
\tag{20}
$$

Differentiating $N\operatorname{Tr}Q_y^2/x^4-1$ on the annulus then gives $|\nabla Z|\le C$. The actual observations have a buffer, so these local multiplier estimates suffice for the native product rule.

For a fixed smooth gauge-invariant cutoff $\chi=\chi(Z,b_-)$,

$$
q_{\mathsf A}[\chi\psi]
\le2q_{\mathsf A}[\psi]+Ch\|\psi\|^2=o(1),
\qquad
\|B\chi\psi\|\le\|B\psi\|.
\tag{21}
$$

Scalar multiplication preserves the selected vacuum and physical Gauss condition. It also preserves the accepted radial estimate, because the added radial derivative is $O(h)=o(\sqrt h)$. If the observed norm stays bounded below, normalization therefore gives another packet to which (18) applies. The radius and potential observations persist.

Suppose a fixed rectangle

$$
\{Z\le z,\ b_-\le e\}
$$

satisfies the strict inequality $z+\kappa_*<256/(8+e)^2$. Choose a cutoff equal to one on the rectangle and supported in a slightly larger rectangle preserving that strict inequality. If its observed norm had a positive subsequential lower bound, (8) would give $\langle E\rangle\le e+o(1)$ on the normalized observation, contradicting (18). Hence that rectangle has vanishing actual mass.

Both scalars range over a fixed compact set. A finite cover of every fixed strict-violation set now proves

$$
\left\|\left[\frac{256}{(8+b_-)^2}-\kappa_*-Z\right]_+\psi\right\|\to0,
$$

or equivalently

$$
\|[e_*(Z)-b_-]_+\psi\|\to0.
\tag{22}
$$

Finally (8) and the scalar Lipschitz property of the positive part replace $b_-$ by $E$, proving (4). This argument uses only scalar spatial localization. It does not assign a native derivative estimate to the sharp frequency observation $\mathcal N_\tau$.

## Extensive occupation above a fixed frequency

Combining (4) with (10) gives the actual joint band statement

$$
\boxed{
\left\|[e_*(Z)-L_\tau-h\Lambda\mathcal N_\tau]_+\psi\right\|\to0.
}
\tag{23}
$$

For example, fix $z<z_*$ and $0<\tau<e_*(z)/8$. For every

$$
0<c<\frac{e_*(z)-8\tau}{\Lambda},
$$

equation (23) implies

$$
\boxed{
\left\|
\mathbf1_{\{Z\le z\}}
\mathbf1_{\{h\mathcal N_\tau\le c\}}\psi
\right\|\longrightarrow0.
}
\tag{24}
$$

Thus actual mass in this isotropic region must occupy a number of modes comparable to $d$, even after all frequencies below $\tau$ are allowed arbitrary occupation. This is incompatible there with the $O(\sqrt d)$ excitation hypothesis of the earlier sea-transfer calculation.

If the entire packet is quadratic-isotropic, (6) and (10) also give the mean bound

$$
\liminf h\langle\mathcal N_\tau\rangle
\ge\frac{e_*(0)-8\tau}{\Lambda}
\qquad(0<\tau<e_*(0)/8).
\tag{25}
$$

The exact soft capacity can be used instead of $8\tau$. Since

$$
h\sum_j\lambda_j^2=16x^2,\qquad
h\sum_j\lambda_j=2G,
$$

it satisfies

$$
L_\tau\le
\min\left\{
8\tau,
\frac{\tau(8\Lambda^2-16x^2)}{\Lambda^2-\tau^2},
\frac{2\Lambda G-16x^2}{\Lambda-\tau}
\right\}.
\tag{26}
$$

These refinements follow respectively by counting all slots, splitting the second moment into soft and hard parts, and using $\lambda(\Lambda-\lambda)\ge(\Lambda-\tau)\lambda$ in the soft band.

## A legitimate low-density observation

There is also a broad actual region on which the low-density condition follows directly, although capture there remains open. Choose $\eta_h\to0$ with $\eta_h/\sqrt h\to\infty$, and let a scalar cutoff $\chi_h$ equal one on $b_0\ge-\eta_h$ and zero on $b_0\le-2\eta_h$. Equations (19) and the charge product rule give

$$
q_{\mathsf A}[\chi_h\psi]
\le2q_{\mathsf A}[\psi]+Ch\eta_h^{-2}=o(1).
\tag{27}
$$

From (8) and (10), for every fixed $\tau>0$,

$$
\boxed{
\|h\mathcal N_\tau\chi_h\psi\|
\le\frac{2\eta_h\|\chi_h\psi\|+\|B\psi\|}{\tau}=o(1).
}
\tag{28}
$$

This is actual vanishing excitation density on a native-form-small observation, without Pauli localization. It is weaker than an $O(\sqrt d)$ occupation norm, but it suffices to make the scaled CAR density errors in the [integrated pair-divergence argument](core-sea-integrated-kinetic-transfer.md) vanish if its separate smooth-band hypotheses are supplied.

On the radius-two branch, (22) requires any nonvanishing near-offset observation to escape every region $Z\le z<z_*$. It does not prove that $\chi_h$ captures mass, or provide a uniform gap between its neighboring frequencies. The complementary negative-offset branch has the extensive occupations quantified above.

## Remaining mechanism and provenance

The broad constraint now separates two necessary possibilities: a low-excitation sea must carry a definite quadratic color anisotropy, while a more isotropic packet must have a negative ground offset and extensive hard occupation. These alternatives retain the order-one spatial width and the full central capacity. Neither is eliminated by the present argument.

To apply the previous positive pair transfer to the first branch, one still needs a suitable smooth spectral-band construction and an actual capture estimate. The second branch requires a kinetic argument robust to an order-one excitation density; the earlier small-density estimate does not cover it. No frozen-pressure inequality is treated as a physical packet exclusion.

The accepted inputs are the original actual packet bounds, complete frequency-moment identity, capped first-derivative estimates, and the batch-77 packet-width theorem. The new arguments are the offset norm identity, the excitation-anisotropy tradeoff, its scalar localization to an actual joint constraint, and the resulting extensive hard-occupation theorem. One focused reused helper derived the exact offset and soft-capacity estimates and the near-offset observation. The unit ENTRY was reread in full. No external source, forum, partner material, other research unit, shared metadata edit, or git action was used.
