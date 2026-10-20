# Actual band-edge transfer

Date: 2026-10-20. Batch: 057. Status: an exact finite passage through one entire frozen Lamé gap and stable intervals on both sides, with prescribed half-speed loss and exponential action attenuation. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

This note advances the [compact interior-gap passage](anisotropic-drifting-gap-feedback.md) to exterior stable sections. It uses the exact child and radial feedback. A thin edge strip can be crossed with a crude estimate because a fixed central part of the gap supplies a larger exponential attenuation. No Airy approximation or reduced resonant Hamiltonian is needed.

## Setting

Use the exact symmetric system

$$
u''=-(3e^2+2w^2+u^2)u,\qquad
w''=-4w^3-2u^2w,\qquad e''=-6eu^2,
$$

and define

$$
s=e',\qquad X=(u,u')^T,\qquad R=|X|^2,
$$

$$
A=u'^2+(3e^2+2w^2)u^2+u^4/2,
\qquad H=2A+s^2+2w'^2+4w^4.
$$

Fix $H>0$ and $a_H=(H/4)^{1/4}$. The frozen transverse equation is

$$
z''+[3e^2+2a_H^2C(2a_Ht)^2]z=0,
\qquad C(\theta)=\operatorname{cn}(\theta\mid1/2).
$$

Let $(b_-,b_+)$ be one bounded open gap at positive separation, with a nonempty stable band on each side. Choose $e_L>0$ in the preceding stable band and $e_R$ in the following stable band. The intervals between these sections and the gap contain no additional band edge. Everything below concerns this fixed finite corridor. Constants need not remain bounded with gap index, shrinking band width, or movement of the exterior sections toward an edge.

On either compact stable-band segment, let $G(e,a,\theta)$ be a smooth positive Floquet metric normalized by $\det G=1$, and put

$$
J=\frac12X^TG(e,a,\theta)X.
$$

Here the exact child coordinates are

$$
w=aC(\theta),\quad w'=2a^2C'(\theta),\qquad
 a'=-u^2CC',\quad \theta'=2a+(u^2/a)C^2,
$$

so that $4a^4=H-2A-s^2$. These identities were derived in [terminal child dynamics](anisotropic-terminal-child-dynamics.md#symmetric-child-phase).

## Finite transfer result

For every sufficiently small $\sigma>0$, there is a nonzero exact energy-$H$ trajectory crossing from $e_L$ to $e_R$ with

$$
\boxed{
 s_L=2\sigma,\qquad s_R=\sigma,\qquad
 0<J_L\le C\sigma^2,\qquad
 0<J_R\le C e^{-\kappa/\sigma}J_L
}
$$

for some $C,\kappa>0$ depending on the fixed corridor. In particular,

$$
J_R/\sigma^2\longrightarrow0.
$$

The child phase can be prescribed at the chosen interior shooting section. The constants can be chosen uniformly over that phase, using a doubled period when necessary to orient the frozen stable eigenvector continuously.

The prescribed speed loss is across the entire stable–gap–stable passage. The proof does not assert that a fixed fraction of this loss occurs inside the gap itself. The earlier interior-gap construction has that different localization property.

## Exact estimate on a stable interval

Write

$$
L(e,a,\theta)=
\begin{pmatrix}0&1\\-(3e^2+2a^2C(\theta)^2)&0\end{pmatrix}.
$$

The positive Floquet metric satisfies

$$
2aG_\theta+L^TG+GL=0.
$$

For completeness, if $\Phi(\theta)$ is a frozen fundamental matrix and $F$ its elliptic monodromy, choose a positive $G_0$ with $F^TG_0F=G_0$. Then $G=\Phi^{-T}G_0\Phi^{-1}$ is periodic and positive. Ellipticity strictly inside a band permits a smooth choice; compactness provides bounded derivatives and uniform positive upper and lower bounds. A scalar normalization makes $\det G=1$.

The actual equation is $X'=(L-u^2E_{21})X$. Differentiating $J$ and using the exact child equations therefore gives

$$
|J'|\le C(s+u^2)J
$$

on an outward crossing in a compact stable segment. Consequently

$$
\left|\log\frac{J(t_2)}{J(t_1)}\right|
 \le C\left(e(t_2)-e(t_1)+\int_{t_1}^{t_2}u^2\,dt\right).
$$

The radial equation also gives, whenever $e\ge e_L>0$ and $s>0$,

$$
\int u^2\,dt\le\frac{s(t_1)-s(t_2)}{6e_L}.
$$

Thus stable-band transport costs a bounded multiplicative factor, rather than an exponential in $1/\sigma$. This is an estimate for the actual evolving child.

## Fixed core and thin edge strip

Choose a fixed central interval $[c,d]\Subset(b_-,b_+)$. Later choose small fixed $\delta_L,\delta_R>0$ and set

$$
p=b_-+\delta_L<c<d<q=b_+-\delta_R.
$$

The fixed energy and finite separation corridor bound the oscillator coefficient. In particular there is an $M$, independent of the edge-strip widths, such that

$$
|R'|\le MR.
$$

This follows directly from $R'=2(1-k)uu'$ with $k=3e^2+2w^2+u^2$. Across an edge strip of separation width $2\delta$, a trajectory with $s\ge\sigma/2$ therefore obeys

$$
R_{\rm end}\le R_{\rm start}\exp(4M\delta/\sigma).
$$

On the compact gap interval $[p,q]$, use a smooth real Floquet frame $P(e,a,\theta)$ in which the frozen generator is $\operatorname{diag}(-\gamma,+\gamma)$. Its inverse and first derivatives are bounded for the fixed strip widths. A doubled period accommodates negative real multipliers. For the actual trajectory,

$$
Z=P^{-1}X,\qquad
Z'=\left[\operatorname{diag}(-\gamma,+\gamma)+B\right]Z,
\qquad \|B\|\le C_{\delta_L,\delta_R}(s+u^2).
$$

The extra terms are precisely those from $e'=s$, $a'=-u^2CC'$, $\theta'-2a=(u^2/a)C^2$, and the cubic transverse force.

Suppose $s\le2\sigma$ and $R\le C\sigma$ on the passage, and prescribe $Z(q)$ on the forward-stable axis. For sufficiently small $\sigma$, the cone $|Z_2|\le|Z_1|/2$ is invariant in backward time throughout $[p,q]$, and $|Z_1|$ grows backward at rate at least $\gamma/2$. On the fixed core, $\gamma\ge\gamma_0>0$ uniformly for $a$ near $a_H$. Its duration is at least $(d-c)/(2\sigma)$. Hence

$$
R(q)\le C_{\delta_L,\delta_R}R(p)e^{-c_0/\sigma},
\qquad c_0=\gamma_0(d-c)/2>0.
$$

The positive exponent $c_0$ is independent of sufficiently small strip widths. Only the prefactor and the permissible threshold for $\sigma$ deteriorate near an edge. This separation of constants avoids needing any band-edge asymptotic formula.

Choose the strip widths so small that

$$
4M\delta_R<c_0/4,\qquad
2M(\delta_L+\delta_R)<c_0/2.
$$

They remain fixed as $\sigma\to0$.

## Two-parameter shooting

Fix the child phase at $e=q$. Let $v(q,a,\theta)$ be a unit forward-stable frozen Floquet vector. Prescribe

$$
s(q)=h,\qquad X(q)=\rho v(q,a,\theta),
$$

where

$$
\frac34\sigma\le h\le\frac54\sigma,\qquad
0\le\rho\le\rho_{\max},\qquad
\rho_{\max}^2=\sigma e^{-c_0/(2\sigma)}.
$$

The exact energy equation determines $a$ smoothly near $a_H$: at $(h,\rho)=(0,0)$ its derivative with respect to $a$ is $16a_H^3>0$. The amplitude dependence of the stable vector causes no difficulty for this implicit-function argument.

### Incoming face

Every shot reaches $e_L$ backward in finite time. Indeed $s$ increases backward and stays at least $h>0$, while the energy bounds all variables in the fixed corridor. Let its incoming speed be $S_L(h,\rho)$; this is a continuous, in fact smooth, section map.

If $S_L\le2\sigma$, then throughout the backward passage

$$
\tfrac34\sigma\le s\le2\sigma,
\qquad \int u^2\,dt\le C\sigma.
$$

For an oscillator $u''+k(t)u=0$ with uniformly bounded $k$, short-window observability gives

$$
\sup R\le C\int u^2\,dt\le C\sigma.
$$

One-sided windows handle the endpoints. The window inequality follows by comparing the fundamental solution with $u(0)+tu'(0)$ on a fixed sufficiently short interval; the resulting observation Gramian has a uniform positive lower bound. Since the crossing duration tends to infinity, those windows fit throughout the passage.

It follows that $A=O(\sigma)$ and $a-a_H=O(\sigma)$. The gap-cone estimate applies and gives

$$
\rho^2\le C\sigma e^{-c_0/\sigma}.
$$

For small $\sigma$ this is incompatible with $\rho=\rho_{\max}$. Therefore

$$
S_L(h,\rho_{\max})>2\sigma
$$

uniformly on the $h$ interval. At $\rho=0$, the exact free branch has $S_L=h<2\sigma$.

### Outgoing face

Every shot in the entire parameter rectangle also reaches $e_R$ forward. Bootstrap $s\ge\sigma/2$ across $[q,b_++\delta_R]$. The raw edge estimate and the definition of $\rho_{\max}$ give

$$
\sup R\le\sigma e^{-c_0/(4\sigma)}.
$$

The radial loss on this strip is at most $C e^{-c_0/(4\sigma)}$, which closes the bootstrap because $h\ge3\sigma/4$. The energy identity gives $a-a_H=O(\sigma^2)$ there.

On the subsequent compact stable segment, the exact metric estimate bounds $J$ by a constant times its strip-exit value. Its duration under the same bootstrap is $O(1/\sigma)$, so its additional radial loss is again exponentially small. Thus, for some $c_1>0$,

$$
0\le h-S_R(h,\rho)\le C e^{-c_1/\sigma}
$$

uniformly on the rectangle, where $S_R$ is continuous and smooth. It follows that $S_R<\sigma$ on $h=3\sigma/4$ and $S_R>\sigma$ on $h=5\sigma/4$.

### Exact endpoint speed

Apply the rectangle intermediate-value principle to

$$
F(h,\rho)=\big(S_L(h,\rho)-2\sigma,\ S_R(h,\rho)-\sigma\big).
$$

The first component has opposite strict signs on the two $\rho$ faces and the second on the two $h$ faces. Hence $F=0$ somewhere in the rectangle. This principle follows, for example, by applying the fixed-point theorem to the rectangle projection of $(\rho,h)-\varepsilon(F_1,F_2)$; the boundary signs force a fixed point into the interior.

The resulting trajectory has the exact stated endpoint speeds. It is nonzero because the free branch cannot have two different endpoint speeds. Radial concavity gives $\sigma\le s\le2\sigma$ throughout.

## Action attenuation and incoming bound

For the selected trajectory, the stable metric carries $R(e_L)$ to $b_--\delta_L$ at bounded cost. Crossing the left edge strip costs at most $\exp(2M\delta_L/\sigma)$, because now $s\ge\sigma$. The gap-cone estimate supplies $\exp(-c_0/\sigma)$. The right edge strip costs at most $\exp(2M\delta_R/\sigma)$, and the final stable segment again has bounded cost. Metric comparability therefore yields

$$
J_R\le C J_L\exp\left[-\frac{c_0-2M(\delta_L+\delta_R)}\sigma\right].
$$

This proves exponential attenuation relative to the actual incoming action, not merely absolute smallness of the outgoing data.

To bound $J_L$, take a fixed positive-width stable subinterval starting at $e_L$. The metric estimate makes $R(t)$ comparable to $J_L$ there, and its duration is at least a constant times $1/\sigma$. Summing the short-window observation inequality over this segment gives

$$
\int u^2\,dt\ge cJ_L/\sigma.
$$

The exact radial budget over the full passage is

$$
\int e u^2\,dt=\frac{s_L-s_R}{6}=\frac\sigma6.
$$

Thus $J_L\le C\sigma^2$, completing the theorem.

## Phase and finite connection

On a compact stable segment one can choose a symplectic Floquet frame with $X=PZ$, $J=|Z|^2/2$, and

$$
Z'=\omega(e,a)\mathsf J Z+B Z,
\qquad \mathsf J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad \|B\|\le C(s+u^2).
$$

Writing $Z=\sqrt{2J}(\cos\phi,\sin\phi)$ gives the exact bounds

$$
|(\log J)'|\le C(s+u^2),\qquad
|\phi'-\omega(e,a)|\le C(s+u^2).
$$

In particular the stable-band phase transfer is

$$
\phi_2-\phi_1=\int_{t_1}^{t_2}\omega(e(t),a(t))\,dt+O(1),
$$

with a bounded error on the fixed segment. The phase itself can rotate by order $1/\sigma$; bounded error does not mean a limiting phase has been selected.

There is also an exact finite connection matrix along each constructed orbit. Freeze its realized coefficient $k(t)=3e(t)^2+2w(t)^2+u(t)^2$, and let $\Phi$ be the fundamental matrix of $X'=\left(\begin{smallmatrix}0&1\\-k(t)&0\end{smallmatrix}\right)X$. Its trace-zero generator implies $\det\Phi=1$. In symplectic stable frames at the two sections,

$$
\mathcal M=P_R^{-1}\Phi P_L\in\operatorname{SL}(2,\mathbb R),
\qquad Z_R=\mathcal M Z_L,
\qquad \frac{|Z_R|^2}{|Z_L|^2}=\frac{J_R}{J_L}\le Ce^{-\kappa/\sigma}.
$$

Thus its smallest singular value is at most $C e^{-\kappa/(2\sigma)}$ and its largest is at least $C^{-1}e^{\kappa/(2\sigma)}$. This matrix is defined along the realized nonlinear orbit. It is not the derivative of the full coupled Poincaré map when the incoming data vary, because then the child and radial trajectories also change.

## Remaining global issue

This gives an actual transition relation across one whole gap with exact feedback, an exponentially contracting selected transverse direction, and stable-band action and phase bounds. It eliminates the finite right-edge crossing as an obstacle to the previous attenuation construction.

It does not yet give an infinite escape orbit. The selected incoming phase and action at the next gap must match the preceding output after stable propagation. The rectangle argument proves existence at each separate gap but does not establish uniqueness, continuous branches of the selected phase, or a covering relation between successive admissible sets. Its constants and speed thresholds also depend on the gap. In particular, a proof that the outgoing action is tiny does not prove that it has the phase or size required by the next selected passage.

Nor does this theorem by itself disprove a bound tying speed loss specifically inside a high-index gap to its width: the fixed fractional loss here is measured across the whole chosen corridor. The original localized interior result and this whole-gap connection supply complementary statements.

Logarithmic escape remains unresolved, and no quantum BFSS spectral conclusion follows from this finite classical result.
