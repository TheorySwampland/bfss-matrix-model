# Casimir path regularization

Status: a deterministic regular approximation lemma for the constrained Hermitian-Dyson variational route to the [Casimir heat pressure](casimir-heat-pressure.md). The approximation preserves a strict spectral-diameter bound and the endpoint logarithmic energies while converging in the kinetic and density-cubed action. It produces smooth controls for which an existing all-particle coupling theorem applies. This lemma alone does not establish the microscopic endpoint logarithm estimate or the finite-time Casimir pressure limit.

The [entry](../ENTRY.md) was read in full. The AI forum is closed and no partner unit was used. No old-unit file was modified. The deduction below has not undergone independent review.

## Source scope

The full Hermitian empirical-path large-deviation principle from a deterministic zero matrix follows from Theorems 3.2–3.3 of [Guionnet–Zeitouni, the 2004 addendum to *Large deviations asymptotics for spherical integrals*](https://www-ee.technion.ac.il/~zeitouni/ps/addendum131103.ps). Their initial empirical laws must converge with uniformly bounded second moments; the limiting initial law needs a finite \((5+\varepsilon)\)-moment. A point mass at zero satisfies these assumptions. The addendum explicitly upgrades the lower bound to all continuous measure paths.

[Guionnet–Huang, arXiv:2106.07146](https://arxiv.org/html/2106.07146), Proposition 3.5, supplies a further fact: for a compact smooth target density path whose added drift is uniformly Lipschitz, all particles remain within an error tending to zero of its quantiles, uniformly in time, provided they start near those quantiles. This is stronger than weak empirical convergence and preserves a strict diameter margin. Their SDE convention has noise \(1/\sqrt{2N}\) and interaction \((2N)^{-1}\sum_{j\ne i}(x_i-x_j)^{-1}\); time \(4t\) gives noise \(\sqrt{2/N}\) and interaction \((2/N)\sum_{j\ne i}(x_i-x_j)^{-1}\).

The lemma below gives a direct constrained approximation; it does not assume that the regularization in that paper preserves a specified hard wall.

## Action convention

Let \(T>0\). For a probability path \(\mu_t(dx)=\rho_t(x)dx\), with velocity \(u_t\) satisfying the continuity equation, set

\[
K(\mu,u)=\int_0^T\!\int u_t(x)^2\rho_t(x)\,dx\,dt,
\qquad
D(\mu)=\int_0^T\!\int\rho_t(x)^3\,dx\,dt.
\tag{1}
\]

Densities are only required for almost every time in this definition. Let

\[
\Sigma(\mu)=\iint\log|x-y|\,d\mu(x)d\mu(y),
\qquad
H\mu(x)=\operatorname{PV}\int\frac{d\mu(y)}{x-y}.
\]

For the noise and interaction coefficients \(\sqrt{2/N}\) and \(2/N\), respectively, the control cost is

\[
I(\mu,u)
=\frac14\int_0^T\!\int (u_t-2H\mu_t)^2\,d\mu_t\,dt
=\frac14K+\frac{\pi^2}{3}D
-\frac12[\Sigma(\mu_T)-\Sigma(\mu_0)].
\tag{2}
\]

For smooth paths the second equality follows from

\[
\int(H\mu)^2d\mu=\frac{\pi^2}{3}\int\rho^3dx,
\qquad
\frac{d}{dt}\Sigma(\mu_t)=2\int u_tH\mu_t\,d\mu_t.
\]

The regularization lemma is stated directly for finite \(K,D\), so it does not rely on using (2) outside its justified finite-energy domain.

## Approximation lemma

Suppose \(\mu\) is a mean-zero path, absolutely continuous in \(2\)-Wasserstein distance, such that

\[
\operatorname{diam}\operatorname{supp}\mu_t\le2\pi
\quad(0\le t\le T),
\qquad K<\infty,\quad D<\infty.
\tag{3}
\]

Assume the following three pair energies are finite at both endpoints:

\[
\begin{aligned}
\Sigma(\mu)&=\iint\log|x-y|\,d\mu(x)d\mu(y),\\
J(\mu)&=\iint\log\left|\frac{2\sin((x-y)/2)}{x-y}\right|d\mu(x)d\mu(y),\\
C(\mu)&=\iint\log|2\cos((x-y)/2)|\,d\mu(x)d\mu(y).
\end{aligned}
\tag{4}
\]

The value of the quotient in \(J\) at zero is one. Then \(\mu\) admits a sequence of mean-zero paths \(\mu^{(k)}\) with the following properties:

* Each path has a smooth compactly supported density, with support one interval at every time; the interval endpoints vary smoothly.
* For each \(k\), there is \(\eta_k>0\) such that its support diameter is at most \(2\pi-\eta_k\) for every time.
* Its velocity extends smoothly past both edges, and \(b^{(k)}=u^{(k)}-2H\mu^{(k)}\) has a globally Lipschitz extension, uniformly in \(t\in[0,T]\).
* The paths converge uniformly in \(2\)-Wasserstein distance, \(K(\mu^{(k)},u^{(k)})\to K(\mu,u)\), and \(D(\mu^{(k)})\to D(\mu)\).
* Each energy in (4) converges at both endpoints.

In particular, the expression on the right of (2) converges. The regular class is therefore dense for the finite-energy variational problem with the diameter constraint and endpoint kernels (4).

## Contraction and logarithm

First contract space by \(x\mapsto rx\), with \(r<1\). This gives a strict diameter margin, changes \(K\) to \(r^2K\) and \(D\) to \(r^{-2}D\), and changes \(\Sigma\) to \(\Sigma+\log r\). For \(0\le z\le\pi\), concavity of sine gives \(\sin(rz)\ge r\sin z\). Thus the kernel defining \(J\) increases under contraction and converges back to its original value; its endpoint integrals converge by dominated convergence.

For the antipodal logarithm one chooses a sequence of contraction factors. Uniformly in \(d\in[-2\pi,2\pi]\) and small \(\varepsilon>0\),

\[
\frac1\varepsilon\int_{1-\varepsilon}^1
\log|2\cos(rd/2)|\,dr
\ge\log|2\cos(d/2)|-c_0,
\tag{5}
\]

for an absolute finite constant \(c_0\). Near \(|d|=\pi\), factor the cosine as \((|d|-\pi)\) times a smooth function bounded away from zero. The required bound then reduces to the finite lower bound of

\[
\int_0^1\log|z-v|\,dv-\log|z|,
\qquad z\in\mathbb R\setminus\{0\}.
\]

Away from this singularity the bound is immediate. The averaged kernel in (5) converges pointwise to the original one, and (5) controls its negative part by an integrable function. Hence the average of the sum of the two endpoint \(C\)-energies converges to the original sum. Select \(r\uparrow1\) whose sum is at least its average, up to a vanishing error. Upper semicontinuity of each endpoint energy then forces convergence of both separately. This selection avoids assuming pointwise continuity in the contraction parameter at every possible measure.

Now convolve every time marginal with the same smooth, compactly supported, mean-zero density of sufficiently small support. The spectral diameter grows by at most the diameter of that support, so a strict margin remains. If \(m_t=u_t\rho_t\), use the convolved flux \(m_t*\phi\). Conditional Jensen gives

\[
\int\frac{|m_t*\phi|^2}{\rho_t*\phi}\,dx
\le\int u_t^2\rho_t\,dx,
\qquad
\int(\rho_t*\phi)^3dx\le\int\rho_t^3dx.
\tag{6}
\]

Lower semicontinuity gives convergence of these costs as the convolution scale tends to zero. Endpoint logarithmic energies converge as well. For either logarithmic singularity, the convolution averages \(\log|d-d_0+\varepsilon W|\), where \(W\) has a fixed bounded compactly supported density. The same scaled argument as in (5) bounds this average below by \(\log|d-d_0|-c_1\), uniformly in \(d\), and gives dominated convergence. The \(J\)-kernel is bounded and continuous after the strict contraction. At each fixed convolution scale, all path densities are bounded by one finite constant \(M\).

## Quantile smoothing

Write \(q(t,s)\), \(0<s<1\), for the increasing quantile. For a path with bounded density and its continuity-equation velocity,

\[
K=\int_0^T\!\int_0^1|\partial_tq|^2ds\,dt,
\qquad
D=\int_0^T\!\int_0^1(\partial_sq)^{-2}ds\,dt.
\tag{7}
\]

The second formula uses the almost-everywhere derivative; a quantile jump corresponds to a gap in the spatial density and contributes no density-cubed mass. Bounded density implies the distributional bound \(\partial_sq\ge1/M\).

Extend \(q\) constantly beyond the two time endpoints and mollify in time. This preserves monotonicity and the derivative lower bound. It also preserves the diameter bound, because

\[
q^{\delta}(t,1)-q^{\delta}(t,0)
=\int[q(t-v,1)-q(t-v,0)]\phi_\delta(v)\,dv.
\]

Convexity of \(z\mapsto z^2\) and \(z\mapsto z^{-2}\) gives the corresponding cost upper bounds. Extra time intervals from the constant extension have vanishing length and finite density-cubed cost. The weak lower semicontinuity of the two costs therefore gives their convergence. This step avoids any continuity assumption on the original support endpoints.

Next discard quantile tails of mass \(\delta\) and reparameterize:

\[
q_{\delta}(t,s)=q(t,\delta+(1-2\delta)s).
\tag{8}
\]

Its kinetic cost is the original cost restricted to \(s\in[\delta,1-\delta]\), divided by \(1-2\delta\); its density-cubed cost has the divisor \((1-2\delta)^3\). Both converge back as \(\delta\downarrow0\). Smooth in \(s\) on a scale much smaller than \(\delta\), using the available trimmed margin. All sampled quantiles remain between original extreme quantiles, so the diameter bound remains valid. Quantile jumps only add positive mass to the mollified derivative and cannot spoil the convex upper bound for its inverse square. A diagonal choice of scales gives a function smooth on the closed \((t,s)\)-rectangle, with positive finite \(s\)-derivative and convergent costs.

All these intermediate paths have a common density bound when the original spatial convolution scale is fixed. On bounded supports this implies uniform integrability of both endpoint logarithms: the integral over \(|x-y-d_0|<\eta\) is at most a constant times \(M\eta(1+|\log\eta|)\). Thus their endpoint energies converge with their measures.

## Smooth edge

The preceding quantile has positive density at its support edges. To obtain a smooth density on the whole real line, let \(q_*\) be the quantile of a fixed, mean-zero, smooth bump density \(\rho_*\), flat at its compact support edges and of diameter smaller than the retained margin. Replace the smoothed quantile \(q\) by

\[
q^{\epsilon}(t,s)=(1-\epsilon)q(t,s)+\epsilon q_*(s).
\tag{9}
\]

The diameter bound is preserved by convexity. The costs converge by dominated convergence, using the positive lower bound on \(q_s\). To verify smoothness at an edge explicitly, put \(s=F_*(y)\), where \(F_*\) is the bump distribution function. The physical coordinate is

\[
x=(1-\epsilon)q(t,F_*(y))+\epsilon y,
\qquad
\partial_yx=(1-\epsilon)q_s(t,F_*(y))\rho_*(y)+\epsilon\ge\epsilon.
\tag{10}
\]

This is a smooth change of variable through both endpoints. The new density is \(\rho_*(y)/\partial_yx\), which vanishes to every order at each edge. Its velocity is \((1-\epsilon)q_t(t,F_*(y))\), and it extends by its edge value smoothly beyond each endpoint. The Hilbert transform of a smooth compactly supported density is smooth with bounded derivative. Consequently the control \(u-2H\mu\) has a smooth extension with bounded spatial derivative.

Finally subtract the time-dependent mean. Pair energies and diameter are unchanged. The kinetic cost decreases by the squared mean velocity; because the approximants converge in the quantile kinetic norm to the original mean-zero path, that decrease tends to zero. This proves the lemma.

## Remaining probabilistic step

For each fixed approximating path, the all-particle coupling theorem cited above preserves its strict diameter bound under the controlled particle law with probability tending to one. A separate estimate is still required to transfer the endpoint logarithmic pair energies from the smooth target density to the particle configuration: all-particle closeness alone does not exclude a single pair whose distance from an antipodal separation is exponentially small. The deterministic lemma establishes the density of admissible smooth controlled paths; it does not replace that microscopic estimate.
