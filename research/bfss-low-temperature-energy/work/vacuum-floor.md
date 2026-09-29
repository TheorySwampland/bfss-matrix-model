# Regulated vacuum floor

Status: a direct lower bound for the exact scalar-regulated Hamiltonian, uniform in the matrix rank. It strengthens the strictly positive finite-rank ground-energy statement in [the operator audit](operator-audit.md). The [independent review](vacuum-review.md) verifies this result and the separate BMN variational reduction. A subsequent [smooth-frequency construction](smooth-frequency-bound.md) supplies a vanishing upper bound, uniformly in rank; the present note remains the complementary positive-mass lower bound.

## Weighted supercharge

Use \(H_N=T+V+F\), \(M=Nm^2r^2/2\), and \(d=N^2-1\), with the notation and core verified in [the operator review](operator-review.md). The same calculation that proves \(H_N=\frac1{16}\sum_\alpha(K_\alpha+W_\alpha)^2\) gives

\[
A T+B V\pm\sqrt{AB}\,F
=\frac1{16}\sum_\alpha
\left(\sqrt A K_\alpha\pm\sqrt B W_\alpha\right)^2\geq0
\quad(A,B\geq0).
\tag{1}
\]

All inequalities below are initially core form inequalities. The common-form-core argument in the operator review extends them to the regulated form sum. No choice of thermal sector is made.

For \(0<a<1\), put \(\eta(a)=1-\sqrt{1-a}\). Choosing \(A=1-a\), \(B=1\) in (1) yields

\[
H_{N,m}\geq aT+\eta(a)F+M.
\tag{2}
\]

The established pointwise fermion estimate is \(F\geq-\sqrt{32Nd}\,r\). For \(0<\theta<1\), reserve \(\theta M\) and complete a square with the remaining regulator:

\[
H_{N,m}\geq
\frac{aP^2}{2N}+\frac{\theta Nm^2}{2}r^2
-\frac{16d\,\eta(a)^2}{(1-\theta)m^2}.
\tag{3}
\]

The comparison oscillator has \(9d\) real coordinates and frequency \(m\sqrt{a\theta}\). Its lower spectral endpoint, including its zero-point energy, gives the operator inequality

\[
H_{N,m}\geq d\left[
\frac92m\sqrt{a\theta}
-\frac{16\eta(a)^2}{(1-\theta)m^2}
\right]\mathbf1.
\tag{4}
\]

This step applies on the full space and hence on singlets. It does not subtract oscillator or regulator vacuum energy.

## Uniform bound

Take \(0<m\leq1\), \(a=m^2/6\), and \(\theta=2/3\). Since

\[
\eta(a)=\frac{a}{1+\sqrt{1-a}}
\leq(6-\sqrt{30})a\qquad(0<a\leq1/6),
\]

equation (4) proves

\[
\boxed{\quad H_{N,m}\geq c_*\,(N^2-1)m^2\mathbf1,
\qquad
c_*=\frac32-\frac43(6-\sqrt{30})^2
=16\sqrt{30}-\frac{173}{2}
=1.13560920082657\ldots>0.\quad}
\tag{5}
\]

It follows simultaneously for every \(N\geq2\), \(0<m\leq1\), and \(t>0\) that

\[
\frac{E_0(N,m)}{N^2}\geq
c_*\left(1-\frac1{N^2}\right)m^2,
\qquad
E_{N,m}(t)\geq
c_*\left(1-\frac1{N^2}\right)m^2.
\tag{6}
\]

In particular, the regulator produces an extensive positive vacuum floor at each fixed positive mass, rather than merely a finite-rank positive eigenvalue that might vanish per \(N^2\). Any existing planar thermal or ground-energy limit inherits this floor. The proof does not assume the existence of either limit.

The original Gaussian trial-state upper bound was

\[
\frac{E_0(N,m)}{N^2}
\leq\left(1-\frac1{N^2}\right)
\left(\frac{27}{4}+\frac{9m^2}{8}\right).
\]

It does not tend to zero with \(m\). This limitation is now overcome for the ground energy by [smooth-frequency-bound.md](smooth-frequency-bound.md), which proves \(\sup_N E_0(N,m)/N^2\to0\) and a sharper planar upper envelope \((6/\pi+o(1))m\log(1/m)\). The thermal mass-removal problem remains unresolved.

## Small-mass optimization

Within the comparison (4), set \(a=A_0m^2\). Uniformly in \(N\), its coefficient divided by \(dm^2\) tends as \(m\downarrow0\) to

\[
\frac92\sqrt{A_0\theta}-\frac{4A_0^2}{1-\theta}.
\]

The maximum over \(A_0>0\), \(0<\theta<1\) occurs at

\[
\theta=\frac23,\qquad
A_0=\left(\frac3{512}\right)^{1/3},\qquad
c_{\mathrm{asym}}=\left(\frac{6561}{4096}\right)^{1/3}
=1.17004715046669\ldots.
\]

Thus the slightly sharper, also unconditional statement is

\[
\liminf_{m\downarrow0}\inf_{N\geq2}
\frac{E_0(N,m)}{(N^2-1)m^2}
\geq c_{\mathrm{asym}}.
\tag{7}
\]

This optimizes one lower-bound construction; it is not an assertion that the true vacuum energy has this coefficient or even a quadratic asymptotic.

There is a consistency check using uncertainty. On a normalized state with finite moments, (1) implies \(|\langle F\rangle|\leq2\sqrt{\langle T\rangle\langle V\rangle}\), and the coordinate uncertainty inequality gives

\[
\langle T\rangle\langle r^2\rangle
\geq\frac{81d^2}{8N}.
\]

If a massless zero-energy state with finite moments exists, it must have \(\langle T\rangle=\langle V\rangle\) and \(\langle F\rangle=-2\langle T\rangle\). Combining this with the fermion norm bound forces

\[
\frac{N\langle r^2\rangle}{2d}\geq c_{\mathrm{asym}}.
\]

This is a conditional lower bound on that state's radius, not the missing upper bound. Neither the existence nor normalizability of a massless zero-energy state is used in (5)–(7).

## Consequence for limit order

For any sequence of positive temperatures \(t_j\downarrow0\), masses \(m_j\downarrow0\), and ranks \(N_j\geq2\), (6) gives

\[
\frac{E_{N_j,m_j}(t_j)}{t_j^{14/5}}
\geq\frac34c_*\left(\frac{m_j}{t_j^{7/5}}\right)^2.
\tag{8}
\]

Hence the ratio diverges if \(m_j/t_j^{7/5}\to\infty\). The same conclusion holds for already existing planar energies, with the factor \(3/4\) replaced by one. Boundedness of the ratio along a simultaneous mass-temperature path therefore requires \(m=O(t^{7/5})\); this condition is necessary, not sufficient, and does not assert that this rate yields the desired coefficient.

In particular, a path holding \(m/t=q>0\) fixed cannot reproduce the target canonical energy asymptotic: its lower bound is proportional to \(q^2t^{-4/5}\). The [source audit](source-audit.md#regulator-and-ensemble-audit) identifies this mass/temperature parameter in the scalar-regulator literature. This observation concerns the unshifted canonical energy of the question; a derivative along a fixed \(\beta m\) path is a different observable.

There is no contradiction with the problem, which removes the mass at each fixed \(t>0\) before sending \(t\) to zero. Nor does (8) constrain the allowed \(m_0(t)\) for existence of the fixed-mass planar limit: the proposition does not claim the black-hole coefficient at nonzero mass. The new floor instead quantifies why finite-mass low-temperature data cannot simply replace the specified iterated limit.
