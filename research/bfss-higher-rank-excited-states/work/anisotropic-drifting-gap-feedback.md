# Drifting-gap feedback

Date: 2026-10-20. Batch: 056. Status: exact finite traversal inside a Lamé gap, with radial speed halved and exponentially small outgoing transverse energy; a separate complete-passage construction in a resonant model. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

The logarithmic escape question remains unresolved. The new result identifies an actual obstruction to excluding it by small gap width or radial concavity alone. The exact system can lose a fixed fraction of its radial speed while its transverse excitation becomes much smaller than the outgoing kinetic energy. The proof below concerns a finite passage strictly inside a gap, rather than the previously constructed finite-height asymptote.

## Exact traversal

Use the symmetric child system

$$
u''=-(3e^2+2w^2+u^2)u,\qquad
w''=-4w^3-2u^2w,\qquad e''=-6eu^2,
$$

and write

$$
s=e',\quad A=u'^2+(3e^2+2w^2)u^2+u^4/2,\quad Q=A+s^2/2,
\qquad H=2Q+2w'^2+4w^4.
$$

Fix $H>0$, $a_\infty=(H/4)^{1/4}$, and a closed interval $0<e_-<e_+$ strictly inside one open gap of the frozen equation

$$
z''+[3e^2+2a_\infty^2\operatorname{cn}^2(2a_\infty t\mid1/2)]z=0.
$$

Put $L=e_+-e_->0$. There are constants $C,c,\sigma_*>0$, depending on this fixed interval, such that for every $0<\sigma<\sigma_*$ there is an exact energy-$H$ solution traversing this interval with

$$
\boxed{s_{\rm in}=2\sigma,\qquad s_{\rm out}=\sigma,
\qquad 0<A_{\rm out}\le C\sigma\exp(-c/\sigma).}
$$

Thus $A_{\rm out}/s_{\rm out}^2\to0$. The constants are not claimed uniform as the interval approaches a band edge or its gap index tends to infinity.

### Shooting

On the child energy oval use the exact coordinates established in [terminal child dynamics](anisotropic-terminal-child-dynamics.md#symmetric-child-phase):

$$
w=aC(\theta),\quad w'=2a^2C'(\theta),\quad C=\operatorname{cn}(\theta\mid1/2),
\qquad a'=-u^2CC',\quad \theta'=2a+(u^2/a)C^2.
$$

At the outgoing section set $e=e_+$, $s=\sigma$, fix a child phase, and prescribe $(u,u')$ to be $\rho$ times a nonzero forward-stable frozen Floquet vector. Choose the child amplitude by the exact energy equation. The implicit function theorem gives an amplitude near $a_\infty$ for small $\rho,\sigma$; the Floquet vector may be chosen smoothly at that amplitude.

Integrate backward to $e=e_-$. While $e>0$, $s$ increases backward, so it remains at least $\sigma$. The crossing occurs in finite time and is transverse. Its incoming speed $S_\sigma(\rho)$ is continuous, with $S_\sigma(0)=\sigma$.

There is a small $\rho$ with $S_\sigma(\rho)=2\sigma$. Here is a useful contradiction proof which also supplies the output estimate. Suppose no such root occurs for $0\le\rho\le\sqrt\sigma$. Then every member of this interval has $\sigma\le s<2\sigma$ throughout its passage. The estimates below imply that its outgoing amplitude is at most $C\sqrt\sigma\exp(-c/\sigma)$, contradicting $\rho=\sqrt\sigma$. Continuity therefore gives a root.

### Uniform estimate on the root

Whenever $\sigma\le s\le2\sigma$ along the passage,

$$
\frac L{2\sigma}\le T\le\frac L\sigma,\qquad
\int eu^2\,dt=\frac{s_{\rm in}-s_{\rm out}}6\le\frac\sigma6.
$$

The oscillator coefficient $3e^2+2w^2+u^2$ is uniformly bounded on this fixed separation interval and fixed energy surface. The elementary fixed-window observability inequality for $u''+k(t)u=0$, $|k|\le K$, gives

$$
\sup_{\rm passage}(u^2+u'^2)\le C\int_{\rm passage}u^2\,dt\le C\sigma.
$$

To include endpoints, use a one-sided window of fixed small length inside the passage. The inequality follows by comparing the fundamental solution on that window with $(u,u')\mapsto u+tu'$; bounded $k$ gives a uniform positive lower bound for the observation Gramian. The passage length tends to infinity, so such windows exist everywhere. Consequently $A=O(\sigma)$ uniformly and the exact energy relation gives $a-a_\infty=O(\sigma)$.

Over a compact interior gap there is a smooth bounded real Floquet frame $P(e,a,\theta)$, with bounded inverse and first derivatives, such that the frozen $u$ equation becomes $\operatorname{diag}(-\gamma,+\gamma)$, where $\gamma\ge\gamma_*>0$. A doubled period handles negative real Floquet multipliers. For the actual solution, $Z=P^{-1}(u,u')^T$ satisfies

$$
Z'=\left[\operatorname{diag}(-\gamma(e,a),\gamma(e,a))+B(t)\right]Z,
\qquad \|B(t)\|\le C(s+u^2)\le C\sigma.
$$

This follows directly by differentiating $P$: its extra terms are $P_e s$, $P_a a'$, $P_\theta(\theta'-2a)$, and the cubic force. Thus the coefficient error is tied to the actual feedback, rather than supplied as an arbitrary external perturbation.

The terminal vector is on the forward-stable axis. In backward time it lies in a uniformly expanding cone when $\sigma$ is small. For example, $|Z_2|\le|Z_1|/2$ is invariant after a fixed normalization, and $|Z_1|$ grows at least as $\exp(\gamma_*\tau/2)$. Hence

$$
\rho^2\exp(\gamma_*T)\le C\sigma,
\qquad
A_{\rm out}\le C\rho^2\le C\sigma\exp[-\gamma_*L/(2\sigma)].
$$

This proves the shooting assertion and its quantitative conclusion. Every solution used here solves the exact nonlinear equations at energy $H$.

## Complete passage in the resonant model

The distinction between a compact interior passage and crossing both band edges remains substantive. A separate reduced system shows why even complete passage plus small outgoing action is compatible with large fractional slowdown. This construction is exact for the displayed reduced Hamiltonian, not a proved approximation theorem for the full system over infinitely many gaps.

Consider

$$
\mathcal H=\frac{y^2}{2}+\frac{(x+1)X^2+(x-1)Y^2}{2},
$$

with equations

$$
\dot x=y,\quad \dot y=-(X^2+Y^2)/2,\quad
\dot X=(x-1)Y,\quad \dot Y=-(x+1)X.
$$

Prescribe at $x=1$ the data $y=\epsilon>0$, $X=0$, $Y=b>0$, and integrate backward in $x$. Then $X,Y$ increase backward, $y\ge\epsilon$, and

$$
y(-1)^2-\epsilon^2=\int_{-1}^{1}(X^2+Y^2)\,dx.
$$

At $b=0$, $y(-1)=\epsilon$. Since $Y\ge b$, choosing $b\ge\sqrt{3/2}\,\epsilon$ makes $y(-1)\ge2\epsilon$. Continuity gives a complete crossing with $y(-1)=2\epsilon$. It has $\epsilon\le y\le2\epsilon$.

On $[-1/2,1/2]$, backward differentiation gives growth of $X+Y$ at rate at least $(X+Y)/(4\epsilon)$. Monotonicity on the remaining left interval and the integral identity therefore imply

$$
b\exp[1/(4\epsilon)]\le (X+Y)(-1/2)\le2\sqrt3\,\epsilon.
$$

Writing $J=(X^2+Y^2)/2$, this yields

$$
y_{\rm out}/y_{\rm in}=1/2,\qquad
J_{\rm out}/y_{\rm out}^2\le6\exp[-1/(2\epsilon)].
$$

For a gap scale $g>0$, the rescaling $\delta=gx$, $s=g^2y$, $I=g^3J$, $\tau=gt$ converts this to the Hamiltonian $s^2/2+\delta I+gI\cos2\phi$. The separation width is $2g$, while

$$
s_{\rm out}/s_{\rm in}=1/2,\qquad
I_{\rm out}/s_{\rm out}^2\le6g^{-1}\exp[-1/(2\epsilon)].
$$

Choosing $\epsilon$ small makes the outgoing action ratio arbitrarily small at any gap width. Consequently a summable list of gap widths does not itself imply summable fractional speed losses, even after imposing the small outgoing action needed to traverse a following stable interval.

## Exact remaining issue

The actual-system proposition stops strictly inside a frozen gap. Extending its specially selected small outgoing vector through the right band edge, relating it to the next stable-band action, and arranging compatible incoming phases at every later gap are not proved here. The complete reduced-model passage does not supply those missing estimates for the actual Hamiltonian.

A compactness shortcut also fails: initial transverse data can shrink to zero while the exact trajectory reaches an arbitrarily prescribed finite height, and the limiting trajectory can be the invariant free branch $u\equiv0$. Similarly, limits of long monotone passages may approach a finite-height stable endpoint. Neither limit constructs nontrivial infinite escape without an additional nondegeneracy argument.

The forward result is therefore an exact attenuation passage and a sharper diagnosis of the remaining global problem. No conclusion excluding or constructing logarithmic escape, and no quantum BFSS spectral conclusion, follows from it.
