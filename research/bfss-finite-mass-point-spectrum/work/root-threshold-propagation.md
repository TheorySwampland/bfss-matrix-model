# Root cone and internal propagation

## Result

The later [frame propagation stability theorem](frame-propagation-stability.md) uses the same free division operator below on two weighted spaces. It proves a moment gain for small retained remainders without presupposing that moment, and transfers the estimate through exact isometric frame geometry. Its coupled comparison still requires actual child dynamics. The [common frame connection](common-frame-connection.md) separately supplies the complete weighted BFSS source; descendant thresholds are not removed by that source estimate.

The ordered-root support restriction changes the threshold question in an essential way. The abstract internal spectral variable in [Internal threshold division](threshold-division.md) did not retain the relation between internal position and center radius. On the physical root support,

$$
r=|c|,\qquad \rho=(|c|^2+|y|^2)^{1/2},
\qquad |y|\le C_Nr,
\qquad r\le\rho\le L_Nr,
\quad L_N=(1+C_N^2)^{1/2}.
\tag{1}
$$

The coefficient $C_N$ here denotes the root-cone comparison constant, not the fermion coefficient in earlier notes.

There are two distinct conclusions.

* For fully free internal motion, use the full coordinate $(c,y)$ before dividing the equation. The apparent internal threshold at $\lambda=\varepsilon$ is then an artifact of an unnecessary spectral decomposition. A free paired-charge weighted estimate, stated below, does give the desired first center moment on (1).
* Cone support and absence of positive point spectrum of the whole child do not suffice for a general child Hamiltonian. A positive threshold inherited from a smaller bound subsystem permits cone-supported packets with residual $O(r^{-2})$, even when the entire child spectrum is absolutely continuous.

A quantitative internal local-return bound at time proportional to $r$ rules out this second type of concentration away from genuine thresholds. Below it is converted directly into a charge-form-dual uncertainty bound, so no unproved $L^2$ derivative of the physical source is needed. For BFSS, establishing this propagation premise over all child cluster strata remains open. An uncertainty bound for packets alone is also weaker than a global first-moment estimate for the untruncated physical coefficient.

## Free comparison

First suppose $H_{\mathrm{int}}=-\Delta_y/2$, so

$$
H_s=-\frac12\Delta_{c,y}.
\tag{2}
$$

For a genuine $L^2$ forcing $f$, the full-radius radial identity proved in [Internal threshold division](threshold-division.md#radial-identity), now in dimension $d=9+\dim y$, gives

$$
\left(-\frac12\Delta_{c,y}-\varepsilon\right)u=f,
\quad u\in L^2,
\quad\rho^{3/2}f\in L^2
\quad\Longrightarrow\quad
2\varepsilon\|\rho^{1/2}u\|^2
\le\|\rho^{3/2}f\|^2.
\tag{3}
$$

Consequently cone support of the forcing gives

$$
\|r^{1/2}u\|
\le\frac{L_N^{3/2}}{\sqrt{2\varepsilon}}
\|r^{3/2}f\|.
\tag{4}
$$

It is enough that the source obey the cone support, since $r\le\rho$ everywhere. A local differential equation with a coefficient supported in a closed cone has its distributional source supported there too, provided the asserted global equation includes every localization contribution.

In contrast, a partial Fourier transform in $y$ produces the divisors $|\xi_c|^2/2+|\xi_y|^2/2-\varepsilon$ and their shrinking center spheres. Their degeneracy at $|\xi_y|^2/2=\varepsilon$ disappears when the full nonzero-energy sphere is used. The full radius is the correct propagation variable in this comparison.

Equation (3) alone does not handle the physical numerator $Ds_0+\sqrt\varepsilon s_1$, because that numerator is generally only a form-dual distribution. The free first-order formulation below addresses that distinction directly.

## Free paired moment

Let $x=(c,y)\in\mathbb R^d$, $d>4$, and let

$$
D_{\mathrm f}=-\frac i{\sqrt2}\Gamma\cdot\nabla_x,
\qquad
\{\Gamma_j,\Gamma_k\}=2\delta_{jk}I.
\tag{F1}
$$

For every $q>0$, there is a constant $C_d$ independent of $q$, spinor dimension, and Hilbert multiplicity such that

$$
\boxed{
u\in L^2,
\quad(D_{\mathrm f}-q)u=s,
\quad |x|^{3/2}s\in L^2
\quad\Longrightarrow\quad
\||x|^{1/2}u\|\le C_d\||x|^{3/2}s\|.
}
\tag{F2}
$$

The equation can be distributional. In particular, no derivative of $s$ is required. The actual physical sources additionally belong to unweighted $L^2$, although the weighted theorem does not need that additional condition.

Diagonalizing a free charge pair by $\eta_\pm=(\eta_0\pm\eta_1)/\sqrt2$ gives equations at $q$ and $-q$. Spatial reflection handles the negative sign. Therefore

$$
\boxed{
\sum_{j=0}^1\|\rho^{1/2}\eta_j\|^2
\le C_d^2\sum_{j=0}^1\|\rho^{3/2}s_j\|^2.
}
\tag{F3}
$$

For sources on the root cone (1), this proves the desired actual first-center-moment estimate in the free comparison:

$$
\boxed{
\sum_{j=0}^1\|r^{1/2}\eta_j\|^2
\le C_d^2L_N^3
\sum_{j=0}^1\|r^{3/2}s_j\|^2.
}
\tag{F4}
$$

There is no inverse power of $\varepsilon=q^2$ in this bound. The dimension and root-cone constants are retained. The equation and cone support must refer to the complete source; a geometric localization term cannot be omitted from (F4).

### Fourier division

Here is a proof of (F2) which does not differentiate the source. Under Fourier transform, multiplication by $|x|^\sigma$ becomes the homogeneous Sobolev norm $\dot H^\sigma$ in the momentum variable $\xi$. It is enough first to prove the normalized assertion

$$
(\Gamma\cdot\xi-1)v=h,
\quad v\in L^2,
\quad h\in\dot H^{3/2}
\quad\Longrightarrow\quad
\|v\|_{\dot H^{1/2}}\le C_d\|h\|_{\dot H^{3/2}}.
\tag{F5}
$$

We construct a single regularized inverse on all sources and interpolate its bounds, avoiding interpolation of trace-constrained subspaces.

For $d>4$, ordinary and weighted Hardy inequalities give

$$
\begin{aligned}
\|h/|\xi|\|&\le\frac2{d-2}\|\nabla h\|,\\
\|\nabla h/|\xi|\|&\le\frac2{d-2}\|\nabla^2h\|,\\
\|h/|\xi|^2\|&\le\frac2{d-4}\|\nabla h/|\xi|\|.
\end{aligned}
\tag{F6}
$$

The last line follows by integrating $\operatorname{div}(\xi|\xi|^{-4})=(d-4)|\xi|^{-4}$. Consequently every fixed smooth matrix cutoff $a$ supported in an annulus satisfies

$$
\|ah\|_{H^j}\le C_d\|h\|_{\dot H^j},
\qquad j=1,2.
\tag{F7}
$$

Choose a radial cutoff $\chi$ equal to one when $||\xi|-1|\le1/8$ and zero when $||\xi|-1|\ge1/4$. The spectral projectors are

$$
P_\pm(\xi)=\frac12\left(I\pm\frac{\Gamma\cdot\xi}{|\xi|}\right),
\qquad
(\Gamma\cdot\xi-1)^{-1}
=\frac{P_+(\xi)}{|\xi|-1}
-\frac{P_-(\xi)}{|\xi|+1}.
\tag{F8}
$$

On the fixed annulus, use $t=|\xi|-1$ and $\omega=\xi/|\xi|$. Localize $P_+h$ by a second cutoff equal to one for $|t|\le1/3$, obtaining $f(t,\omega)$. Define

$$
Tf(t,\omega)=\int_0^1\partial_t f(\theta t,\omega)\,d\theta,
\qquad
Nh=\chi(1+t)Tf(t,\omega).
\tag{F9}
$$

For functions on the fixed cylinder,

$$
\|g(\theta t,\omega)\|_{L^2_{t,\omega}}
\le\theta^{-1/2}\|g\|_{L^2_{t,\omega}}.
\tag{F10}
$$

Minkowski's inequality proves $T:H^1\to L^2$. Differentiating (F9) once in $t$ or angularly proves $\chi T:H^2\to H^1$: the normal derivative introduces a factor $\theta$, and the angular derivative leaves the integrable factor $\theta^{-1/2}$. The fixed coordinate change and (F7) therefore give

$$
N:\dot H^1\longrightarrow L^2,
\qquad
N:\dot H^2\longrightarrow\dot H^1.
\tag{F11}
$$

The complementary smooth multiplier is

$$
m(\xi)=
(1-\chi(|\xi|))(\Gamma\cdot\xi-1)^{-1}
-\chi(|\xi|)\frac{P_-(\xi)}{|\xi|+1}.
\tag{F12}
$$

It is smooth across the unit sphere and near the origin, and obeys

$$
\|m(\xi)\|_{\mathrm{op}}\le C|\xi|^{-1},
\qquad
\|\nabla m(\xi)\|_{\mathrm{op}}\le C_d|\xi|^{-2}.
\tag{F13}
$$

Equation (F6) gives the same two bounds (F11) for multiplication by $m$. Thus $B=N+m$ is a single operator bounded $\dot H^1\to L^2$ and $\dot H^2\to\dot H^1$. Interpolation of these homogeneous Hilbert scales yields

$$
\|Bh\|_{\dot H^{1/2}}\le C_d\|h\|_{\dot H^{3/2}}.
\tag{F14}
$$

All homogeneous exponents here are below $d/2$, so the spaces have their usual unambiguous distributional realizations.

To identify $Bh$ with the given solution, project the equation onto $P_+$ near the sphere:

$$
P_+h=tP_+v.
\tag{F15}
$$

Localizing (F7) and interpolating shows that $P_+h$ is locally $H^{3/2}$, hence is an $H^1$ function of $t$ with values in angular $L^2$. It has a continuous angular-$L^2$ trace at $t=0$. That trace is zero: otherwise $(P_+h)/t\in L^2$, required by $v\in L^2$, would be impossible. The fundamental theorem of calculus then identifies (F9) with $(P_+h)/t$ on the support of $\chi$. Equations (F8) and (F12) imply $Bh=v$ almost everywhere, proving (F5).

Finally, write $k=\sqrt2q$ in the actual Fourier equation

$$
(\Gamma\cdot\xi-k)\widehat u=\sqrt2\,\widehat s.
\tag{F16}
$$

Apply (F5) after $\xi=k\zeta$. The homogeneous scaling identity

$$
\|F(k\,\cdot)\|_{\dot H^\sigma}
=k^{\sigma-d/2}\|F\|_{\dot H^\sigma}
\tag{F17}
$$

cancels every power of $k$ between the source and target norms. This proves (F2) uniformly for $q>0$.

If only the weighted source norm is assumed, truncate $s$ to $1/n<|x|<n$. These truncations converge in $L^2(|x|^3dx)$ and as distributions, since $|x|^{-3/2}\phi\in L^2$ for every Schwartz test in $d>3$. Their Fourier transforms identify the actual source distribution with the canonical $\dot H^{3/2}$ limit. This justifies the formulation of (F2) without an unweighted source assumption.

## Cone-supported continuous threshold

There is a local supersymmetric matrix Schrödinger example showing that purely continuous child spectrum does not by itself supply the missing propagation. Let $y=(s,t)\in\mathbb R^2$. Choose mutually anticommuting Hermitian Clifford matrices for the nine center coordinates and for $s,t,w$. Put

$$
\begin{aligned}
D&=\frac1{\sqrt2}
\left(\Gamma_c\cdot p_c+\Gamma_s p_s+
\Gamma_t p_t+\Gamma_w t\right),\\
M&=i\Gamma_t\Gamma_w,\qquad M^2=1,\\
D^2&=-\frac12\Delta_c+h,\\
h&=-\frac12\partial_s^2+
\left(-\frac12\partial_t^2+\frac12t^2-\frac12M\right)\ge0.
\end{aligned}
\tag{5}
$$

The transverse oscillator has levels $0,1,2,\ldots$, with the appropriate spin multiplicities. The free $s$ direction makes the full child $h$ purely absolutely continuous on $[0,\infty)$, with no point spectrum. Its positive transverse levels are nevertheless channel thresholds.

Fix the target $\varepsilon=1$. Let $\varphi_1(t)$ be the normalized first excited scalar oscillator eigenfunction, choose a unit spinor $v_+$ with $Mv_+=v_+$, and choose normalized smooth profiles

$$
a\in C_c^\infty(\{1<|c|<2\}),
\qquad b\in C_c^\infty((-1,1)).
\tag{6}
$$

Let $\chi=1$ on $[-1/2,1/2]$ and be supported in $(-1,1)$. Define

$$
u_R(c,s,t)=R^{-9/2}a(c/R)\,
R^{-1/2}b(s/R)\,\chi(t/R)\varphi_1(t)v_+.
\tag{7}
$$

These vectors satisfy

$$
\begin{aligned}
\operatorname{supp}u_R
&\subset\{R<r<2R,\ |y|\le\sqrt2R\}
\subset\{|y|\le\sqrt2r\},\\
\|u_R\|&=1+O(e^{-a_0R^2}),\\
\|(D^2-1)u_R\|&=O(R^{-2}),\\
\|r^{1/2}u_R\|&\asymp R^{1/2},\\
\|r^{3/2}(D^2-1)u_R\|&=O(R^{-1/2}).
\end{aligned}
\tag{8}
$$

The $R^{-2}$ residual comes from the center and $s$ cutoffs. The transverse cutoff residual is exponentially small because $\varphi_1$ is Gaussian times a polynomial. The parameter $a_0>0$ only records this Gaussian decay.

Set

$$
\eta_{0,R}=u_R,
\quad \eta_{1,R}=Du_R,
\quad s_{0,R}=0,
\quad s_{1,R}=(D^2-1)u_R.
\tag{9}
$$

Then the exact paired-charge equations hold at $\varepsilon=1$, both partners have bounded $L^2$ norms, every vector and source has cone support, and (8) violates a uniform first-moment bound with three-halves source weight.

One can make failure of regularity itself, instead of merely failure of a uniform bound. Take $R_n=4^n$, coefficients $a_n=R_n^{-1/4}$, and

$$
u=\sum_{n\ge1}a_nu_{R_n}.
\tag{10}
$$

The center supports are disjoint. Thus

$$
\begin{aligned}
\|u\|^2&\asymp\sum_nR_n^{-1/2}<\infty,\\
\|r^{1/2}u\|^2&\asymp\sum_nR_n^{1/2}=\infty,\\
\|r^{3/2}(D^2-1)u\|^2
&\lesssim\sum_nR_n^{-3/2}<\infty.
\end{aligned}
\tag{11}
$$

Moreover $u\in D(D^2)$, so the construction (9) gives an exact global paired solution. This example has the same local kinetic principal part as the canonical channel and a polynomial supersymmetric potential. It is not BFSS: its purpose is to show why excluding only positive atoms of the full child is insufficient. The obstruction is a positive atom of a smaller transverse subsystem, transported by a free descendant coordinate.

## Local-return premise

Let $h\ge0$ be an actual child Hamiltonian on internal position $y$ and an internal fiber. Put

$$
H=K_c+h,
\qquad K_c=-\Delta_c/2,
\qquad \varepsilon>0.
\tag{12}
$$

Choose a smooth real function $0\le g_\varepsilon\le1$, equal to one on $[\varepsilon/2,3\varepsilon/2]$ and supported in $[\varepsilon/4,2\varepsilon]$. Let $\chi_R(y)$ equal one on $|y|\le L R$ and vanish outside a slightly larger ball. A useful concrete propagation premise is

$$
\boxed{
\left\|\chi_R e^{-it_Rh}g_\varepsilon(h)\chi_R\right\|
\le\theta<1,
\qquad
t_R=\frac{T R}{\sqrt\varepsilon},
\qquad R\sqrt\varepsilon\ge R_0.
}
\tag{13}
$$

The constants may depend on the child rank, the energy neighborhood, and the radius ratio $L$. They must be uniform in $R$. This is a local-to-local operator norm bound. A one-sided bound with only the final spatial cutoff cannot hold in general, since incoming data can be arranged to arrive in the ball at the indicated time.

The displayed energy interval is a convenient sufficient choice. For an energy close to, but distinct from, a descendant threshold, shrink the interval and the allowed center kinetic energy together. For example, taking $K_c\le\gamma\varepsilon$, a cutoff equal to one on $[(1-2\gamma)\varepsilon,(1+2\gamma)\varepsilon]$, and a slightly larger support gives the same argument below with the constant $6$ replaced by $O(\gamma^{-1})$. This keeps the dependence on the distance to nearby thresholds explicit.

For a free child, (13) follows directly. The localized propagator kernel has phase

$$
(y-y')\cdot p-\frac{t_R}2|p|^2,
\qquad |y|,|y'|\lesssim LR,
\qquad |p|\gtrsim\sqrt\varepsilon.
\tag{14}
$$

Take $T$ larger than the ratio of the localization diameter to the minimum speed on the spectral support. Then the phase has no stationary point on that support. Repeated integration by parts in $p$, followed by Schur's kernel estimate over the two balls, gives decay by any prescribed power of $R\sqrt\varepsilon$. Thus (13) holds with, for example, $\theta=1/2$ once $R\sqrt\varepsilon$ is large enough.

The example (5) cannot satisfy (13) at $\varepsilon=1$. Its wave packets near the excited transverse threshold move along $s$ with speed $O(R^{-1})$ and remain in a ball of radius $R$ for time of order $R^2$.

## Form-dual uncertainty

The local-return premise has a direct consequence for the actual regularity of the paired equation. Suppose $u$ is supported in $|y|\le LR$ and lies in the low-center-momentum sector

$$
u=\mathbf1_{[0,\varepsilon/4]}(K_c)u.
\tag{15}
$$

Define the energy-scaled form-dual residual

$$
\mathfrak r(u)=
\left\|(H+\varepsilon)^{-1/2}(H-\varepsilon)u\right\|.
\tag{16}
$$

Then (13) implies

$$
\boxed{
(1-\theta)\|u\|
\le
\left(\sqrt2\,t_R\sqrt\varepsilon+
\sqrt{2t_R}+6\varepsilon^{-1/2}\right)
\mathfrak r(u).
}
\tag{17}
$$

In particular, when $R\sqrt\varepsilon\ge1$,

$$
\boxed{
\mathfrak r(u)\ge
\frac{1-\theta}{\sqrt2T+\sqrt{2T}+6}\,
\frac{\|u\|}{R}.
}
\tag{18}
$$

This is the needed linear-scale uncertainty for the dangerous low-center-momentum sector. Its proof requires no second derivative of a source.

For completeness, spectral calculus gives, for every $t\ge0$,

$$
\left\|(e^{-itH}-e^{-it\varepsilon})u\right\|
\le\left(t\sqrt{2\varepsilon}+\sqrt{2t}\right)
\mathfrak r(u).
\tag{19}
$$

Indeed, with $a=|E-\varepsilon|$,

$$
\frac{|e^{-itE}-e^{-it\varepsilon}|\sqrt{E+\varepsilon}}
{|E-\varepsilon|}
\le\min(t,2/a)(\sqrt{2\varepsilon}+\sqrt a)
\le t\sqrt{2\varepsilon}+\sqrt{2t}.
\tag{20}
$$

On (15), the spectral region where $1-g_\varepsilon(h)$ is nonzero has $|H-\varepsilon|\ge\varepsilon/4$. The stronger pointwise multiplier estimate gives

$$
\|(1-g_\varepsilon(h))u\|
\le6\varepsilon^{-1/2}\mathfrak r(u).
\tag{21}
$$

Since $\chi_Ru=u$ and the center evolution is unitary and commutes with all internal operators,

$$
\|\chi_R e^{-it_RH}g_\varepsilon(h)u\|
\le\theta\|u\|.
\tag{22}
$$

Combine (19), (21), and (22) to obtain (17). For an ordinary $L^2$ residual, the same proof instead gives a lower bound of order $\sqrt\varepsilon\,R^{-1}$ for $\|(H-\varepsilon)u\|/\|u\|$.

If $D^2=H$ and $u=\eta_0$ belongs to an exact pair with sources $s_0,s_1$, then

$$
\mathfrak r(\eta_0)
\le\left(\|s_0\|^2+\|s_1\|^2\right)^{1/2}.
\tag{23}
$$

Thus (18) rules out normalized, cone-supported packets whose paired-source norm is $o(R^{-1})$. The center spectral projection in (15) preserves internal spatial support and commutes with the canonical pair equation, so it can be applied after an actual center localization.

## Moment versus packet uncertainty

Equation (18) is not itself a proof that a global coefficient with $r^{3/2}s_j\in L^2$ has $r^{1/2}\eta_j\in L^2$. Applying it to a center annulus introduces

$$
[D,\chi(r/R)]\eta_j,
\qquad
\|[D,\chi(r/R)]\eta_j\|
\lesssim R^{-1}\|\eta_j\|_{\text{transition annulus}}.
\tag{24}
$$

This has exactly the scale appearing on the left of (18). A dyadic summation cannot simply discard or absorb it. After multiplication by the desired source weight, its squared norm is proportional to $R$ times annular mass, which is the unknown moment itself.

A global first-moment theorem therefore needs a coherent escape observable, a weighted propagation estimate with an absorbable localization error, or an exact first-order division theorem after the complete free channel has been identified. The free result above is of this last type. The local-return argument is a useful and noncircular test of whether the dangerous threshold concentration is physically possible; it is not a replacement for that final global step.

## Actual BFSS obstruction

For a child BFSS Hamiltonian, write $h=T+V+F$, with quartic $V\ge0$ and linear Hermitian $F$. Ordinary dilation $A_y=(y\cdot p_y+p_y\cdot y)/2$ gives formally

$$
[h,iA_y]=2T-4V-F
=2h-3(2V+F).
\tag{25}
$$

The last term has no useful sign supplied by $h\ge0$. Near an escaping supersymmetric oscillator ground state, its leading expectation cancels because the fermion energy cancels the bosonic zero-point energy. A proof must preserve that cancellation. The ordinary kinetic estimate does not do so.

Indeed the available pointwise fermion bound is $F\ge-c_N|y|$. For vectors supported in $|y|\le LR$ with bounded energy expectation, it only yields

$$
\|p_yu\|^2\lesssim(E+c_NLR)\|u\|^2,
\qquad
\|A_yu\|\lesssim LR\sqrt{E+c_NLR}\,\|u\|+O_N(\|u\|).
\tag{26}
$$

The latter grows like $R^{3/2}$, not $R$. Even if a strict positive commutator were available, this crude bound would not supply the linear-scale estimate needed for the three-halves-to-one-half weight gain. Moreover the commutator positivity itself is not established by (25).

The accepted separated scalar-cone analysis constructs a corrected dilation preserving the oscillator vacuum cancellation; see [Eigenstate virial on an exterior cone](cone-virial.md). Its present scope does not cover all proper-cluster directions of an arbitrary child. Extending it recursively requires a compatible family of child escape observables and control of the localization and off-block errors, including their weights. It cannot be inferred from the existence of a child spectral representation.

## Threshold hierarchy

The relevant cases should be kept separate.

* **Zero child energy at positive total energy.** An internal spectral window near zero leaves center kinetic energy near $\varepsilon>0$. The center shell does not collapse there. A zero-energy bound subsystem is compatible with ordinary positive-energy propagation of the remaining centers.
* **A positive point threshold.** If a retained bound subsystem has energy exactly $\varepsilon$, its remaining free centers can have arbitrarily small kinetic energy. A strict escape estimate at that threshold is not available merely from positivity or cone geometry.
* **Continuous child spectrum at a nonthreshold energy.** Positive internal energy can be carried by actual escaping descendant centers. Full-coordinate propagation then supplies the missing velocity, as in the free comparison. This requires a quantitative propagation theorem, not just absence of an atom.
* **Continuous child spectrum at a descendant threshold.** The whole child can have no point spectrum and still fail the needed estimate, as (5)–(11) show. The relevant threshold set includes sums of point energies of proper bound subsystems.

A plausible recursive formulation therefore has threshold energies

$$
\mathcal T_N\supset
\left\{\sum_{j=1}^k E_j:
N_1+\cdots+N_k=N,\ k\ge2,
\ E_j\in\sigma_{\mathrm p}(h_{N_j})\right\},
\tag{27}
$$

with the trivial rank-one energy zero included. Equation (27) records the channel bookkeeping; it is not a theorem identifying the full BFSS Mourre threshold set.

If a child conjugate operator were proved to satisfy a positive commutator estimate modulo a compact remainder on an interval avoiding such thresholds, absence of a child atom at a particular energy would remove that compact remainder after shrinking the interval. The compactness argument is elementary: $\mathbf1_I(h)\to\mathbf1_{\{\varepsilon\}}(h)=0$ strongly as $I\downarrow\{\varepsilon\}$, so $\|\mathbf1_I(h)K\mathbf1_I(h)\|\to0$ for compact $K$. This observation explains why both threshold exclusion and point-spectrum exclusion enter a recursive propagation premise. It does not construct the BFSS conjugate operator or provide its regularity and position bounds.

At fixed rank and energy separated from the relevant thresholds, the required constants could be finite without being rank-uniform. For #70, where $\varepsilon\asymp N^{-1}$, quantitative dependence on rank and distance to every relevant descendant threshold would still have to be retained.

## Next physical premise

The useful next theorem is a recursive internal propagation statement, on the actual child physical Hilbert space, which implies (13) away from descendant thresholds and controls the global weighted localization error. Fully free leaves satisfy it. Bound leaves contribute their actual point energies to the threshold set. The new cone-supported example shows why replacing that statement by “the child has continuous spectrum” loses essential information.

No such complete BFSS propagation theorem is established here. The present result removes the artificial free internal threshold, gives a form-dual test for the physical cone, and identifies a genuine remaining threshold obstruction compatible with that cone.
