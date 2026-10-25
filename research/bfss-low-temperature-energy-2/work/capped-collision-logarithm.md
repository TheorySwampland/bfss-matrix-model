# Capped collision logarithm

The dense scalar heat argument does not require a polynomial pair-count profile. A single capped logarithmic moment controls both its fast determinant and the dimension of the retained collision coordinates. The cap permits exact collisions of sufficiently small total pair multiplicity. Polynomial thinness of the actual nearest-point residual remains compatible with the resulting larger number of spatial cells.

This is a geometric extension of [dense partial bosonic heat](dense-partial-bosonic-heat.md), together with an explicit budget for the row-buffer atlas. It does not replace the separate physical embedding and normalization argument. The [entry](../ENTRY.md) was read in full. The Markdown style skill was applied, and this new deduction has not undergone independent review.

## Capped moment

Let \(C\) be a commuting tuple with joint centers \(c_a\in\mathbb R^9\), and assume
\(\sum_a|c_a|^2\le ND^2\), with \(D\ge2\). Count unordered roots with their multiplicities \(w_e\), and write \(r_e\ge0\) for their lengths. Thus \(\sum_e w_e=N(N-1)/2\) when every unordered color pair is included.

Fix \(0<\theta<1\), and set

\[
T=\theta\log D,\qquad
\rho=D^{1-\theta},\qquad
L=\log(\mathrm e+D).
\tag{1}
\]

Define

\[
\boxed{
\mathcal J_\theta(C;D)
=\sum_e w_e\min\{\log_+(D/r_e),T\}.
}
\tag{2}
\]

A zero root contributes \(T\), so the expression is finite at every collision. With
\(\mathcal M(t)=\sum_{e:r_e\le t}w_e\), layer cake gives

\[
\mathcal J_\theta(C;D)
=\int_0^T\mathcal M(De^{-s})\,ds.
\tag{3}
\]

In particular,

\[
\boxed{
\mathcal M(\rho)\le\frac{\mathcal J_\theta}{T},
\qquad
\sum_{e:r_e>\rho}w_e\log_+(D/r_e)
\le\mathcal J_\theta.
}
\tag{4}
\]

Therefore the sole hypothesis

\[
\mathcal J_\theta(C;D)\le A N^2
\tag{5}
\]

gives a retained root multiplicity \(O_{A,\theta}(N^2/\log D)\) and a fast root-logarithm cost \(O_A(N^2)\) simultaneously. It assumes nothing about the distribution below \(\rho\).

## Cell reference

The same conclusion holds for the scalar cell reference used by the row-buffer construction. Take cells of diameter at most \(a\rho\), and choose a scalar reference point \(c_p\) in the convex hull of each cell, or a fixed grid reference within the same diameter bound.

If two cell references have gap \(g_{pq}<\rho\), all original color pairs in their rectangles have length at most \((1+2a)\rho\). For large enough \(D\),

\[
\log\frac{D}{(1+2a)\rho}
=T-\log(1+2a)\ge T/2.
\]

Hence the real color dimension of the diagonal cells and near rectangles is at most

\[
N+2\mathcal M((1+2a)\rho)
\le N+\frac{4\mathcal J_\theta}{T}.
\tag{6}
\]

For a far pair \(g_{pq}\ge\rho\) and any original colors \(a\in p,b\in q\),
\(r_{ab}\le g_{pq}+2a\rho\le(1+2a)g_{pq}\). Consequently

\[
\log_+(D/g_{pq})
\le\min\{\log_+(D/r_{ab}),T\}+\log(1+2a).
\tag{7}
\]

Summing over the original rectangles, and then decreasing their ranks by removing buffers, proves

\[
\sum_{\{p,q\}\ {\rm far}}k_pk_q\log_+(D/g_{pq})
\le\mathcal J_\theta+C_aN^2.
\tag{8}
\]

Thus both parts of the scalar heat criterion survive cell rounding and buffer compression. The bounded range of \(D\) excluded by the displayed large-\(D\) inequality can be absorbed into constants.

## Buffer and atlas budget

Assume \(C\) is an actual nearest commuting tuple to \(X=C+Y\), and that

\[
|Y|^2\le\varepsilon(D)ND^2,
\qquad
\varepsilon(D)\le C_\varepsilon D^{-\gamma},
\qquad \gamma>0.
\tag{9}
\]

Use an exterior buffer for centers beyond \(D\sqrt L\), then cells of diameter \(a\rho\), with fixed sufficiently small \(a>0\). The number of available cells and the exterior rank obey

\[
m\le M\le C a^{-9}D^{9\theta}L^{9/2},
\qquad q_0\le N/L.
\tag{10}
\]

The all-offcell row truncation in [nearest buffer partial gauge](nearest-buffer-partial-gauge.md), with fixed sufficiently small relative width \(K=\eta\rho\), gives

\[
\frac{q_1}{N}
\le C a^{-9}\eta^{-2}
\varepsilon(D)D^{11\theta}L^{9/2}.
\tag{11}
\]

Combining (6), (11), and the complete buffer-incident color dimension \(2N(q_0+q_1)\), one gets

\[
\boxed{
f\le N+C_{A,\theta}\frac{N^2}{L}
+C_{a,\eta}\varepsilon(D)N^2D^{11\theta}L^{9/2}.
}
\tag{12}
\]

If \(11\theta<\gamma\), the last term is \(o(N^2/L)\). Thus the retained dimension has the same useful order as in the polynomial-profile construction, even though \(m\) is now allowed to be a small power of \(D\).

The [raw chart thickness](raw-chart-thickness.md) construction supplies an ambient operator mesh of the form

\[
k=c_0\rho/\sqrt m
\tag{13}
\]

with a fixed numerical \(c_0>0\). Its optional cap by a fixed multiple of \(D\) is inactive after decreasing \(c_0\), since \(\rho\le D\) and \(m\ge1\). Equations (1), (10) give

\[
k^2\ge c_aD^{\,2-11\theta}L^{-9/2}.
\tag{14}
\]

For the earlier ambient residual-cover estimate and the invariant operator IMS estimate, respectively, this implies

\[
\begin{aligned}
\frac{N^2\varepsilon(D)D^2}{k^2}
&\le C_aN^2\varepsilon(D)D^{11\theta}L^{9/2},\\
\frac{N^2}{Dk^2}
&\le C_aN^2D^{-3+11\theta}L^{9/2}.
\end{aligned}
\tag{15}
\]

The second line includes the warm factor \(\tau\asymp D^{-1}\). Both are admissible extensive budgets whenever

\[
\boxed{11\theta<\min\{\gamma,3\}.}
\tag{16}
\]

These inequalities state the budget at the mesh (13); the physical isometry and normalized partition remain the responsibility of their corresponding chart constructions.

There is also a direct discrete chart-data count. Canonical buffer alignment costs only the rank profiles, and assigning each color to one of \(M\) grid cells or the exterior gives the elementary overcount

\[
2^N(M+1)^N,
\qquad
\log\bigl[2^N(M+1)^N\bigr]\le C_{a,\theta}N L.
\tag{17}
\]

This count does not require an operator net for every buffer orientation. The ambient residual estimate in (15) is therefore a compatible fallback budget, rather than an unavoidable additional factor in the direct canonical-grid construction.

## Warm scalar consequence

At \(\tau=b/D\), equation (8) bounds the selected-root determinant in the actual scalar quartic integral by \(e^{CN^2}\). The retained coordinate radius remains at most \(C\sqrt N D\), and its free heat-volume factor has logarithm at most
\(CN^2+CfL\).

Under (5), (9), and (16), equation (12) therefore yields

\[
\log Z_{\rm scalar}(b/D)
\le CN^2+CN L.
\tag{18}
\]

This is the same local scalar conclusion as the polynomial-profile theorem, with (5) replacing its pair-count hypothesis. No new independent weak Hamiltonian or weak Lie algebra is introduced.

The physical premises are now supplied by [raw chart thickness](raw-chart-thickness.md), [convolved gauge chart partition](convolved-gauge-chart-partition.md), [chart fiber compression](chart-fiber-compression.md), and [positive shell heat composition](positive-shell-heat-composition.md). More precisely, let \(\Omega\) be a gauge-invariant open region with \(|X|\le\sqrt N D\), and suppose every point admits an actual nearest commuting tuple satisfying (5), (9), and the stated center-radius bound, with common constants. Tighten the fixed cell and row widths to the raw-target constants of those notes. Equations (10)–(12) construct a finite covering family with the required retained dimension, and (8) supplies its root-logarithm budget. Its direct chart count is (17), and (14)–(16) bound its warm IMS loss. The density debt is smaller, of order \(N^2/(D\rho^2)\) in the warm exponent. Thus for the original physical massless Dirichlet operator, the same isometric min–max argument proves

\[
\boxed{
\log\operatorname{Tr}_{\rm phys}e^{-\beta H_0^{\Omega,D}}
\le C_\beta N^2+C_\beta N\log(\mathrm e+D).
}
\tag{18a}
\]

Here the operator superscript \(D\) denotes Dirichlet realization. For an original positive regulator with floor \(m_D\) on \(\Omega\), the right side of (18a) becomes \(-\beta m_D+C_\beta N^2+C_\beta N\log(\mathrm e+D)\); its suppression remains at the original inverse temperature. This is coverage of the specified capped-moment region, not a claim that every shell satisfies (5).

## Scope beyond a power profile

An integrable logarithmic tail is one sufficient condition for (5):

\[
\mathcal M(De^{-s})
\le\frac{A_0N^2}{(1+s)^{1+\delta}},
\qquad 0\le s\le T,\quad\delta>0.
\tag{19}
\]

Its integral is bounded by \(A_0N^2/\delta\). This permits much slower decay than the exponential-in-\(s\) condition associated with a fixed polynomial profile in \(r/D\).

For another illustration, a subcloud carrying pair fraction \(1/s\) at relative scale \(e^{-s}\) has only an \(O(N^2)\) logarithmic cost, provided its internal rescaled logarithmic moment is bounded. Such subclouds can violate every fixed power profile as \(s\to\infty\). Exact collision blocks are also allowed, subject only to total collision pair multiplicity \(O(N^2/L)\).

The criterion still excludes a macroscopic pair fraction at a polynomially smaller scale. If at least \(\alpha N^2\) root pairs have
\(r_e\le D^{1-\sigma}\), with fixed \(\alpha,\sigma>0\), then

\[
\mathcal J_\theta
\ge\alpha N^2\min\{\sigma,\theta\}\log D.
\tag{20}
\]

Such regions require a different retained-radius or warm-floor mechanism. Equation (20) is a limitation of the capped-moment class, not a lower bound on the physical heat trace.
