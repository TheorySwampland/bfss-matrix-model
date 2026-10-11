# Necessary growth of the exterior radius

Status: a new consequence of the stipulated zero-state theorem and the moment-free interior estimate. It constrains an existing analytic method; it does not exclude finite-mass positive eigenstates. Written 2026-10-12.

Seventh-batch refinement: the [improved fermion bound](core-separation.md#improved-fermion-bound-and-radial-barrier) strengthens the necessary constant in (2) to $(81/(32\sqrt2))^{1/3}\approx1.21415$ by the same quantile argument. The earlier sufficient lower bound $3/4$ below is retained with its derivation.

## Result

Let \(D_{N,u}\) be an undeformed unit-spinor supercharge, so \(D_{N,u}^2=h_N\) on the physical space. Fix a constant \(c>0\), independent of rank. Suppose that a sequence of radii \(R_{N,c}\) has the exterior property

\[
 \|rD_{N,u}F\|\ge c\|F\|,
 \qquad \operatorname{supp}F\subset\{r>R_{N,c}\},
 \tag{1}
\]

for compactly supported physical graph-domain vectors. Put

\[
 d=N^2-1,\qquad s_N=\sqrt d\,N^{-1/6}.
\]

Then necessarily

\[
 \boxed{\qquad
 \liminf_{N\to\infty}\frac{R_{N,c}}{s_N}\ge\frac34.
 \qquad}
 \tag{2}
\]

The accepted threshold manuscript supplies (1) with \(c=1/\sqrt2\) and some finite rank-dependent radius. Its proof also supplies any fixed \(c<5/(2\sqrt2)\) at a possibly larger radius, as extracted in [uniform-exclusion.md](uniform-exclusion.md). Thus the missing rank dependence of that starting radius cannot be replaced by \(o(N^{5/6})\), and in particular cannot be replaced by \(o(\sqrt N)\).

The constant \(3/4\) comes from the [radial comparison bound](radial-barrier.md), which strengthens the initial value \(3/8\). It is not asserted to be the optimal asymptotic radius of a BFSS ground state or the optimal exterior threshold.

## Quantile implication of an exterior estimate

Adopt the supplied all-rank zero-state result at the authority fixed in [input/README.md](../input/README.md). Let \(\Omega_N\) be its normalized zero vector. Then \(D_{N,u}\Omega_N=0\), without imposing a radius moment. Write

\[
 p_N(R)=\int_{r\le R}|\Omega_N(x)|^2\,dx.
\]

Fix \(t>1\) and \(R>R_{N,c}\). Define a radial cutoff \(\chi\) that is zero for \(r\le R\), rises linearly to one on \((R,tR)\), and equals one for \(r\ge tR\). Its derivative obeys

\[
 |r\chi'(r)|\le\frac{t}{t-1},
 \qquad \operatorname{supp}\chi'\subset\{R<r<tR\}.
\]

To apply (1), first multiply by a compact outer cutoff \(\eta_T\), equal to one on \(r\le T\), vanishing on \(r\ge2T\), with \(|r\eta_T'|\le2\). The source's local regularity and graph approximation permit this compactly supported test. Since the supercharge kills \(\Omega_N\),

\[
 rD_{N,u}(\eta_T\chi\Omega_N)
 =r[D_{N,u},\eta_T\chi]\Omega_N.
\]

The outer-cutoff term tends to zero in norm as \(T\to\infty\): its operator norm is uniformly bounded and it is supported in the \(L^2\) tail of \(\Omega_N\). The remaining term converges on the fixed inner transition shell. The symbol identity \(\|\sigma_u(\nabla\chi)\|=|\nabla\chi|/\sqrt2\) therefore gives

\[
 c\|\chi\Omega_N\|
 \le\frac{t}{\sqrt2(t-1)}
       \sqrt{p_N(tR)-p_N(R)}.
 \tag{3}
\]

In particular,

\[
 c^2[1-p_N(tR)]
 \le\frac{t^2}{2(t-1)^2}p_N(tR),
\]

so every such radius satisfies

\[
 \boxed{\quad
 p_N(tR)\ge
 \frac{2c^2(t-1)^2}{t^2+2c^2(t-1)^2}>0.
 \quad}
 \tag{4}
\]

For the source choice \(c=1/\sqrt2\), taking \(t=2\) gives \(p_N(2R)\ge1/5\). Thus the starting radius of a weighted exterior charge estimate must locate a fixed quantile of a normalized zero state, up to a fixed enlargement. This conclusion uses neither moment finiteness nor a virial identity.

## Combination with interior escape

The [radial barrier](radial-barrier.md), applied at exact energy zero, proves that for every fixed \(0<a<3/4\), there is \(\kappa_a>0\) such that

\[
 p_N(as_N)\le\exp\{-\kappa_aN^2+O_a(\log N)\}\longrightarrow0.
 \tag{5}
\]

Suppose (2) failed. There would be a number \(\beta<3/4\) and infinitely many ranks with \(R_{N,c}<\beta s_N\). Choose fixed \(t>1\) sufficiently near one and \(a<3/4\) so that \(t\beta<a\). At those ranks choose

\[
 R_{N,c}<R<\frac{a}{t}s_N.
\]

Equation (4) bounds \(p_N(tR)\) below by a fixed strictly positive number. Equation (5) and monotonicity bound it above by a quantity tending to zero. This contradiction proves (2).

One can also reverse (3) to constrain a rank-dependent coefficient at a proposed smaller radius. If \((1+\delta)R\) lies deep inside the \(s_N\) scale, then

\[
 c_N^2\le
 \frac{(1+\delta)^2}{2\delta^2}
 \frac{p_N((1+\delta)R)}{1-p_N((1+\delta)R)}.
 \tag{6}
\]

For example, [radial-barrier.md](radial-barrier.md) gives \(c_N\le\exp\{-\tfrac32N^2\log N+O(N^2)\}\) when \(R=O(\sqrt N)\) and \(\delta>0\) is fixed. A small-radius version of the exterior estimate is possible only at the cost of losing its useful uniform coefficient.

## Method consequence

The earlier hypothetical use of \(R_{N,c}=o(\sqrt N)\) to control an intermediate annulus is now ruled out by the accepted zero state itself. This is stronger than merely observing that the source does not state a uniform radius estimate.

Consequently a strategy that joins interior suppression to the existing weighted exterior estimate has an unavoidable transition region at the natural \(N^{5/6}\) radius scale. The moment-free localization theorem suppresses smaller radii, but it does not suppress the whole region where the exterior theorem must begin. A successful uniform positive-energy argument must control the dynamics of that region, or introduce a different conjugate operator that does not require the same exterior coercivity premise. Enlarging the source's radius without controlling the remaining core cannot establish massive-window exclusion.
