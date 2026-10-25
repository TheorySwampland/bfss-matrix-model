# Logarithmic buffer scale

Polynomial thinness of the actual nearest-point residual allows both the scalar cell diameter and the final normal width to shrink relative to the selected gap by a power of the logarithmic radius. The row-buffer rank still costs only \(O(N/\log D)\), apart from the diagonal color directions. In particular, a sixth-power soft-mode fraction is compatible with a total heat exponent \(CN^2+CN\log D\). It is insufficient to shrink only the offcell width while keeping the internal cell width fixed.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is an elementary parameter consequence of [nearest buffer normal width](nearest-buffer-normal-width.md), [nearest buffer partial gauge](nearest-buffer-partial-gauge.md), [buffer orientation gauge](buffer-orientation-gauge.md), and the order-three inverse-detuning moment in [robust spinor selection](robust-spinor-selection.md). A specified frozen heat estimate is a hypothesis in the final section; no actual coupled heat bound or universal density profile is inferred. These deductions have not undergone independent review.

## Geometric premise

Let \(X=C+Y\) be a nearest commuting decomposition at rank \(N\), with

\[
|C|^2\le ND^2,\qquad
|Y|^2\le\epsilon(D)ND^2,
\qquad
\epsilon(D)\le E D^{-\sigma},
\quad E<\infty,\quad\sigma>0.
\tag{1}
\]

Assume the aggregate joint-spectrum count in the cited buffer construction, with fixed exponent \(\nu>0\) and constant \(A\). Put

\[
L=\log(\mathrm e+D),\qquad
R=\sqrt L,\qquad
\rho=D L^{-1/\nu}.
\tag{2}
\]

The exterior buffer rank is at most \(N/L\). Scalar cells of diameter at most \(a\rho\) cover the remaining center cloud with

\[
m\le C a^{-9}L^{9/2+9/\nu}.
\tag{3}
\]

The actual internal cell compression has operator width at most \(147a\rho\). Trimming all offcell spatial rows to initial row norm \(u_0=K/10\), with \(K=\eta\rho\), costs at most

\[
\frac{q_1}{N}
\le C\epsilon(D)a^{-9}\eta^{-2}L^{9/2+11/\nu}.
\tag{4}
\]

Under the explicit small constants required by the partial gauge theorem, its convergent exact gauge conjugation gives final global offcell width \(K\). The diagonal drift is bounded by

\[
1600u_0^2/\rho=16\eta^2\rho.
\tag{5}
\]

Thus the final internal width relative to \(\rho\) is at most \(147a+16\eta^2\); it is not bounded solely by \(\eta\).

## Compatible logarithmic choice

Fix sufficiently small positive constants \(a_0,\eta_0\), independent of rank and radius, and choose

\[
\boxed{
a=a_0L^{-1/6},\qquad
\eta=\eta_0L^{-1/6},\qquad
K=\eta_0D L^{-1/\nu-1/6}.
}
\tag{6}
\]

The original smallness conditions hold for every \(D\ge1\) after decreasing \(a_0,\eta_0\). The absolute width \(K\) can grow with \(D\); its ratio to the selected gap shrinks.

Equations (3)–(4) become

\[
\boxed{
m\le C L^{6+9/\nu},\qquad
\frac{q_1}{N}\le C E D^{-\sigma}L^{19/3+11/\nu}.
}
\tag{7}
\]

Here and below constants may depend on \(A,\nu,E,\sigma,a_0,\eta_0\), but not on \(N\). Since every fixed power of \(\log D\) is dominated by \(D^\sigma\), there is \(D_0\), independent of rank, such that

\[
\boxed{
q=q_0+q_1\le\frac{2N}{L}
\quad(D\ge D_0).
}
\tag{8}
\]

The same substitutions in the retained color-dimension estimate yield

\[
\begin{aligned}
f:=\dim E_{\rm ret}
&\le N+C\frac{N^2}{L}
+C\epsilon(D)a^{-9}\eta^{-2}N^2L^{9/2+11/\nu}\\
&\le\boxed{N+C\frac{N^2}{L}},\qquad D\ge D_0.
\end{aligned}
\tag{9}
\]

The \(N\) term is retained explicitly. It later gives the permitted rank-linear logarithmic radius cost, and must not be absorbed into \(N^2/L\) uniformly in both variables.

## Coefficient error and cover count

Suppose the coefficient perturbation of a selected frozen supercharge is bounded by a fixed multiple of the final internal relative width plus the total offcell relative width. Equations (5)–(6) then give

\[
\boxed{
\varepsilon_*\le C(147a+16\eta^2+\eta)\le C L^{-1/6},
\qquad \varepsilon_*^6L\le C.
}
\tag{10}
\]

This is why both parameters in (6) shrink. With a fixed nonzero \(a\), the displayed coefficient estimate alone would only give a fixed soft-mode fraction, whose logarithmic heat cost could still be extensive in \(L\).

The buffer orientations themselves introduce no continuous net in a gauge-saturated scalar-cell family: exact cellwise alignment costs at most \(2^N\) rank profiles. If a fixed ambient frame is instead required, the earlier frame entropy estimate at accuracy \(\delta\ge c(\mathrm e+D)^{-p}\) gives

\[
\log\mathcal N_{\rm buffer}
\le N\log2+2Nq\log(1+4/\delta)
\le C N^2
\tag{11}
\]

by (8). This latter statement still requires a separate chart reason that the chosen accuracy is sufficient.

For comparison, the ambient residual operator-cover term at width \(K\) is

\[
\boxed{
N^2\frac{\epsilon(D)D^2}{K^2}
=C\epsilon(D)N^2L^{2/\nu+1/3}\le C N^2.
}
\tag{12}
\]

The center-label term \(CN\log(1+D/K)\) is at most \(CN\log(\mathrm e+L)\), hence at most \(CN L\). This counts an ambient tube cover; it does not identify its cells with the actual moving slice images.

## Conditional frozen heat consequence

Suppose a chosen, correctly normalized frozen partial square on the original bounded coordinate domain has an estimate

\[
\log Z_{\rm fr}(\beta)
\le C_\beta N^2+C_\beta
\left[f+d_{\rm hard}\varepsilon_*^6\right]L,
\qquad d_{\rm hard}\le N^2,
\tag{13}
\]

with all retained fermions included and constants independent of rank and radius in the stated positive-temperature range. The sixth power is the soft-mode rank scale obtained from the finite inverse-detuning moment of order three. This estimate must be proved for the actual selected frozen coefficient; the moment alone does not prove it.

Then (9)–(10) give

\[
\boxed{
\log Z_{\rm fr}(\beta)\le C_\beta N^2+C_\beta N\log(\mathrm e+D).
}
\tag{14}
\]

The gauge-profile count and the cover contributions (11)–(12), when legitimately applicable to the same chart construction, have the same allowable total scale. Thus no incompatibility of the logarithmic soft-mode, buffer-rank and residual-width budgets remains under (1) and the stated aggregate profile.

Equation (14) is conditional on (13). A frozen square is not the actual coupled Hamiltonian, and the aggregate spectrum profile is not a theorem for every commuting cloud. Chart density, kinetic transfer, nonlinear retained-field interactions, physical shared charge and coverage of configurations outside that profile remain independent requirements. The parameter calculation supplies none of the ordered rank or mass limits by itself.
