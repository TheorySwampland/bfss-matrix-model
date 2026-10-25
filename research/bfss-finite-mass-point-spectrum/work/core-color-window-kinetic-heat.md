# A collective color-angle gain in physical kinetic heat

**Batch 91 continuation.** The [correlated physical gauge diagonal](core-correlated-gauge-heat.md) retains stabilizer, degree and inverse-dimension weights in the interacting trace at the original Yukawa time. The [thermal-character theorem](core-thermal-gauge-character.md) supplies an extensive full thermal suppression through the same-time gauge correlation. These are alternative legitimate interfaces, not additional factors to multiply onto the kinetic gain here.

## Result

The exact joint bosonic and fermionic character has a uniform extensive deficit beyond its preceding pairwise maximum bound. The gauge angles lie on one circle, so their pair distances cannot independently occupy the favorable region of the pair kernel. Four nested distance tests, with a finite graph argument, give

$$
\delta_{\rm geom}=0.1624858513\ldots
\tag{1}
$$

as a strict improvement of the leading physical kinetic heat exponent per $N^2$. The finite-rank inequality below is explicit and holds at every oscillator fugacity $0<z<1$. It retains the full original fermion representation, and applies to the actual two-sided color-window kinetic trace by ordinary domain restriction.

The improvement spends no additional fraction of kinetic energy. An exact physical Golden--Thompson and Hölder interface retains the original scalar potential and the compressed matrix interaction beside it. The resulting interacting upper bound is stronger, but a strict heat capacity below $256$ is not proved. The [preceding physical color window](core-physical-color-heat.md) and its almost-full Fock dimension remain compatible with this gain: the new estimate uses the coupled gauge and spatial character, rather than the fiber rank alone.

These batch-90 derivations await independent review.

## Exact physical character

Use $d=N^2-1$, $n=9d$, $h=d^{-1}$ and the complete color representation $\mathcal F_N=\bigwedge(\mathbb C^8\otimes\operatorname{ad}_{\mathbb C})$. The actual physical oscillator character from [the coupled Gauss calculation](core-casimir-band-heat.md) is

$$
\begin{aligned}
\mathcal Z_N(z)
&=\int_{SU(N)}
\det(1+\operatorname{Ad}_g)^8
\det(1-z\operatorname{Ad}_g)^{-9}\,dg\\
&=\frac{2^{8(N-1)}}{N!(1-z)^{9(N-1)}}
\int_{[0,2\pi]^N}
\prod_{i<j}f_z(x_{ij})
\prod_i\frac{d\theta_i}{2\pi},
\end{aligned}
\tag{2}
$$

where

$$
x_{ij}=4\sin^2\frac{\theta_i-\theta_j}{2},\qquad
a_z=(1-z)^2,\qquad
f_z(x)=\frac{x(4-x)^8}{(a_z+zx)^9}.
\tag{3}
$$

The normalized $SU(N)$ and $U(N)$ integrals agree because the adjoint action is insensitive to a common phase. All matching nontrivial color types, both fermion parities and every bosonic oscillator multiplicity remain in (2). No positivity of a truncated color character is asserted or needed.

The preceding exact pair maximum is

$$
\begin{gathered}
x_z=\frac{4a_z}{9a_z+32z}\le\frac49,\qquad
A_z:=\max_{0\le x\le4}f_z(x)
=\frac{K_*}{(1-z)^{16}(1+z)^2},\\
K_*=\frac{2^{42}}{9^9}.
\end{gathered}
\tag{4}
$$

Logarithmic differentiation gives a derivative with numerator $4a_z-(9a_z+32z)x$, so the kernel increases before $x_z$ and decreases after it. The earlier bound replaced every factor by $A_z$. The following calculation retains a constraint shared by all factors.

## A uniform normalized pair profile

Set $b=x_z/4\in(0,1/9)$, and let $s=x/x_z$. The normalized kernel has the exact form

$$
\frac{f_z(sx_z)}{A_z}
=s\left(\frac{1-sb}{1-b}\right)^8
\left(\frac{9(1-b)}{8+s-9sb}\right)^9
=:g_b(s),
\qquad 0\le sb\le1.
\tag{5}
$$

For $s>0$ in the interior of this range, direct differentiation gives

$$
\frac{\partial}{\partial b}\log g_b(s)
=-\frac{8(s-1)^2}
{(1-b)(1-sb)(8+s-9sb)}\le0.
\tag{6}
$$

Consequently the same profile bounds every fugacity:

$$
\boxed{
\frac{f_z(sx_z)}{A_z}\le
g(s):=s\left(\frac9{8+s}\right)^9.
}
\tag{7}
$$

Endpoint values follow by continuity. The function $g$ increases on $[0,1]$, decreases on $[1,\infty)$, and $g(1)=1$.

Choose the following four intervals and integers:

| $j$ | $a_j$ | $b_j$ | $m_j$ | $\tau_j$ |
| --- | ---: | ---: | ---: | ---: |
| $1$ | $1/2$ | $9/5$ | $2$ | $0.1786336102\ldots$ |
| $2$ | $1/5$ | $3$ | $5$ | $0.7074239705\ldots$ |
| $3$ | $1/10$ | $9/2$ | $8$ | $1.3543404521\ldots$ |
| $4$ | $1/20$ | $6$ | $13$ | $1.9917599004\ldots$ |

The exact definitions, rather than the decimal values, are

$$
\tau_0=0,\qquad
\kappa_j=\max\{g(a_j),g(b_j)\},\qquad
\tau_j=-\log\kappa_j.
\tag{8}
$$

They satisfy $0<\tau_1<\tau_2<\tau_3<\tau_4$. This is also immediate by evaluating the four rational values inside the logarithms. If $f_z(x)/A_z>\kappa_j$, monotonicity in (7) forces $a_j<x/x_z<b_j$.

## Circle distance and a finite clique bound

Consider a collection of points on the unit circle whose every squared chord distance lies in $[a x_z,b x_z]$, with $b<27/4$. Since $x_z\le4/9$, its largest minor angular separation is at most

$$
\Theta=2\arcsin\sqrt{b x_z/4}<\frac{2\pi}{3}.
\tag{9}
$$

All points lie in one arc of length at most $\Theta$. To see this, place one point at angle zero and represent the others in $[-\Theta,\Theta]$. If both signs occur, let $p,-q$ be the extrema. If $p+q>\Theta$, their minor separation is greater than $\Theta$: the alternative $2\pi-p-q$ is at least $2\pi-2\Theta>\Theta$. This contradicts the definition of $\Theta$. Thus the extreme span is at most $\Theta$.

If there are $k$ points, order them along that arc. Consecutive angular separations are at least $2\arcsin\sqrt{a x_z/4}\ge\sqrt{a x_z}$. Hence

$$
k-1\le
\frac{2\arcsin\sqrt{b x_z/4}}{\sqrt{a x_z}}
\le\frac{3\arcsin\sqrt{b/9}}{\sqrt a}.
\tag{10}
$$

The last step uses the increasing function $\arcsin u/u$. For the four rows of the table, the final quantity is strictly smaller than $m_j$. Thus at most $m_j$ points can have all their pair distances in that interval.

These strict inequalities do not depend on numerical optimization. For the first row, $\sin(\sqrt2/3)\ge26\sqrt2/81>1/\sqrt5$ gives the required upper bound by $2$. For the second, $\arcsin u\le u/\sqrt{1-u^2}$ bounds (10) by $\sqrt{45/2}<5$. For the third, it is $3\pi\sqrt{10}/4<8$. For the fourth, $\sin x\ge x-x^3/6>\sqrt{2/3}$ at $x=13/(6\sqrt5)$ proves the bound by $13$. The last comparison follows after squaring from $3\cdot169\cdot911^2>2\cdot180\cdot1080^2$.

For each $j$, form a graph on the $N$ gauge angles by joining a pair when $f_z(x_{ij})/A_z>\kappa_j$. The preceding argument says this graph has no clique of size $m_j+1$. Such a graph has at most $(1-1/m_j)N^2/2$ edges.

Here is an elementary proof of the last fact. Assign nonnegative vertex weights summing to one and maximize the sum of $w_iw_j$ over edges. If two positive-weight vertices are not adjacent, move all their combined weight to the one with the larger weighted neighbor sum. This does not decrease the objective and reduces its support. Repeating leaves a clique of size at most $m_j$. On that clique the objective is $(1-\sum_iw_i^2)/2\le(1-1/m_j)/2$. The original equal weights $w_i=1/N$ therefore obey the asserted edge bound.

It follows that at least

$$
B_{j,N}:=
\max\left\{0,\frac{N^2}{2m_j}-\frac N2\right\}
\tag{11}
$$

of the $\binom N2$ pairs have normalized kernel at most $\kappa_j$. The nonintegral lower number is harmless. Coincident points, or antipodal points, give zero product and already satisfy every final bound.

## The whole-character deficit

For a nonzero product put $\ell_{ij}=-\log(f_z(x_{ij})/A_z)\ge0$. The level count in (11), followed by the elementary integral $\sum_{i<j}\ell_{ij}=\int_0^\infty\#\{\ell_{ij}\ge u\}\,du$, gives

$$
\sum_{i<j}\ell_{ij}\ge
D_N:=\sum_{j=1}^4(\tau_j-\tau_{j-1})B_{j,N}.
\tag{12}
$$

Thus the finite-rank character estimate is

$$
\boxed{
\mathcal Z_N(z)\le
\frac{2^{8(N-1)}}{N!(1-z)^{9(N-1)}}
\left[\frac{K_*}{(1-z)^{16}(1+z)^2}\right]^{N(N-1)/2}
e^{-D_N},
\qquad 0<z<1.
}
\tag{13}
$$

This is uniform in fugacity and does not require simultaneous attainment of any pair maximum. For $N\ge13$,

$$
\begin{gathered}
D_N=\delta_{\rm geom}N^2-\frac{\tau_4}{2}N,\\
\boxed{
\delta_{\rm geom}=
\frac{\tau_1}{4}
+\frac{\tau_2-\tau_1}{10}
+\frac{\tau_3-\tau_2}{16}
+\frac{\tau_4-\tau_3}{26}
=0.1624858513\ldots .
}
\end{gathered}
\tag{14}
$$

The first interval alone gives a triangle-free graph and the improvement $-\log\kappa_1/4=0.0446584025\ldots$. Using only separate triangle products would give the weaker $-\log\kappa_1/6$. The additional levels in (12) are compatible: they integrate lower bounds for nested loss level sets, rather than adding several independent estimates of the same loss.

## Actual physical kinetic heat

Let $\Omega\subset B_R\subset\mathbb R^{9d}$ be any bounded gauge-invariant native open domain. Write $K_\Omega=-h^2\Delta_\Omega^D$ on the complete physical space. For any constant fermionic color spectral projection $P$ preserving that space, let $K_{\Omega,P}$ be its ordinary restriction. In particular $P$ may be the genuine two-sided window.

The oscillator comparison with parameter $\ell>0$ gives

$$
\boxed{
\operatorname{Tr}_{P\mathcal H_{\rm ph}}e^{-\beta K_{\Omega,P}}
\le\operatorname{Tr}_{\mathcal H_{\rm ph}}e^{-\beta K_\Omega}
\le
\exp\!\left(\frac{R^2\ell^2}{4\beta h^2}
-\frac{9d\ell}{2}\right)\mathcal Z_N(e^{-\ell}).
}
\tag{15}
$$

Indeed add the oscillator potential $\omega^2r^2$, use $r\le R$, and enlarge its Dirichlet domain to all of $\mathbb R^{9d}$, with $\ell=2\beta h\omega$. These are ordinary form/min--max comparisons. The full-space physical oscillator trace is exactly the character in (2) times $e^{-9d\ell/2}$. No extra kinetic allocation is made.

At native time $\beta=t/h$, with fixed $t,R,\ell>0$, (13)--(15) yield

$$
\log\operatorname{Tr}_{P\mathcal H_{\rm ph}}e^{-(t/h)K_{\Omega,P}}
\le d\left[S_{G,\rm joint}(t,\ell;R)-\delta_{\rm geom}\right]
+O(N\log N),
\tag{16}
$$

where the unchanged preceding exponent is

$$
\begin{aligned}
S_{G,\rm joint}(t,\ell;R)
={}&\frac{R^2\ell^2}{4t}-\frac92\ell
+21\log2-\frac92\log9\\
&-8\log(1-e^{-\ell})-\log(1+e^{-\ell}).
\end{aligned}
\tag{17}
$$

The exact finite-rank statement is (13)--(15). The remainder in (16) comes from the displayed elementary prefactors. Older alternative kinetic bounds remain available; one may take their minimum with (16).

For example, substituting $\ell=4\sqrt t/R$ retains the earlier small-time logarithmic order and improves its constant:

$$
S_{G,\rm joint}-\delta_{\rm geom}
\le4\log(R^2/t)+4+4\log2-9\log3
-\delta_{\rm geom}+o(1)
\quad(t/R^2\to0).
\tag{18}
$$

This is a physical kinetic heat bound, not the exact heat asymptotic on every potentially singular native domain.

## Retained matrix interaction

Consider now the actual ordinary physical compression

$$
D=P\left(-h^2\Delta_\Omega^D+2U+2\Phi\right)P
=K_{\Omega,P}+2U+2\Phi_P,\qquad
\Phi_P=P\Phi P\big|_{\operatorname{Ran}P}.
\tag{19}
$$

The scalar potential and compressed Yukawa field are bounded at fixed rank on the bounded domain. They are gauge covariant, and $P$ preserves the physical form domain. The compression is nonnegative because it restricts the original physical BFSS form.

Put $k_\beta=(4\pi\beta h^2)^{-9d/2}$. For every $q\ge1$, the actual heat trace satisfies

$$
\boxed{
\begin{aligned}
\operatorname{Tr}e^{-\beta D}
\le{}&
\left(\operatorname{Tr}e^{-\beta K_{\Omega,P}}\right)^{1-1/q}\\
&\times
\left[
k_\beta\int_\Omega e^{-2q\beta U(y)}
\operatorname{Tr}_{P\mathcal F_N}
e^{-2q\beta\Phi_P(y)}\,dy
\right]^{1/q}.
\end{aligned}
}
\tag{20}
$$

To retain the ordering, apply Golden--Thompson first on the physical Hilbert space. The physical free diagonal kernel $A_\beta^P(y)$ is positive, satisfies $A_\beta^P(y)\le k_\beta P$, and integrates in trace to $\operatorname{Tr}e^{-\beta K_{\Omega,P}}$. Finite-dimensional Hölder in the spectral measure of the positive matrix exponential gives $\operatorname{Tr}(AB)\le(\operatorname{Tr}A)^{1-1/q}(\operatorname{Tr}(AB^q))^{1/q}$. Use $A\le k_\beta P$, and then spatial Hölder. This proves (20), retaining the actual matrix exponential and the original scalar potential. These are the same legitimate trace steps used in [the interacting Casimir interface](core-orbit-casimir-heat.md#interacting-heat-comparison).

At fixed native time define the exact remaining phase term

$$
\mathcal P_{N,P}(t,q;\Omega)
=\frac1d\log\left[
k_{t/h}\int_\Omega e^{-2qtU(y)/h}
\operatorname{Tr}_{P\mathcal F_N}
e^{-2qt\Phi_P(y)/h}\,dy
\right].
\tag{21}
$$

Combining (16) and (20) yields

$$
\boxed{
\frac1d\log\operatorname{Tr}e^{-(t/h)D}
\le
\left(1-\frac1q\right)
\left[S_{G,\rm joint}(t,\ell;R)-\delta_{\rm geom}\right]
+\frac{\mathcal P_{N,P}(t,q;\Omega)}q+o(1).
}
\tag{22}
$$

For $q>1$ the geometric gain relative to the same preceding joint-character comparison is exactly $(1-1/q)\delta_{\rm geom}$. The complete interaction in $\mathcal P_{N,P}$ has not been dropped or assigned a favorable sign. A finite-dimensional compression bound may replace its trace by the full Yukawa trace when useful, but no such replacement is required by (22). At $q=1$ this particular kinetic improvement disappears; it must not be subtracted from a phase-only estimate.

## Relation to the source target

The bound applies to each genuine bounded-domain color window in the [joint color--potential source observation](core-joint-color-potential-observation.md), with that patch's actual radius, scalar potential and projection. It therefore supplies a sharper kinetic factor for the actual finite patch heat target. Its uniformity in fugacity and the absence of a new localization or kinetic-allocation cost are useful for that application.

The explicit gain alone does not prove that the complete exponent in (22) is negative or that the sum of the retained physical heat traces is below $256$. The matrix phase, the scalar interaction, patch multiplicity and any original source capture must all retain their actual values. The almost-full Fock rank of the retained window gives no contradiction: its physical kinetic trace includes the coupled Gauss condition, which is exactly where (13) acts.

The focused [inverse-inertia calculation](core-well-inverse-inertia.md) supplies a different actual kinetic result for the existing Gaussian well family. Its active inertia has a uniform positive rescaled gap, the balanced orbit section has a finite uniform native derivative cost, and the orbit has an explicit radius-$O(N^{-1/2})$ tube with a strong physical confinement gap. That estimate does not supply an adequate cover of the entire retained core or the remaining phase bound in (22).

## Provenance

The unit entry was reread in full and the published batch-89 state was inspected. Accepted inputs are the complete physical oscillator character, its exact Weyl pair kernel, the bounded-domain oscillator comparison and the established physical trace interface. The normalized profile, circle packing constraint, weighted finite graph argument, integrated whole-character deficit and its insertion into the actual compressed heat are derived here. Exact rational arithmetic and elementary function evaluations checked the displayed constants; no numerical spectral certificate was run. The Markdown style skill is applied. No external source, other research unit, forum, AGENTS2.md, shared metadata or commit is part of this note. The original finite-mass point-spectrum question remains unresolved.
