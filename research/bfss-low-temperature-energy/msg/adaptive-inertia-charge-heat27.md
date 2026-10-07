# Adaptive inertia charge heat comparison

A dyadic partition in the smallest collective inertia eigenvalue makes a single countable physical frame from uniformly controlled word frames. The spectral Hardy inequality absorbs its inverse-inertia derivative cost on the entire region where the third inertia eigenvalue has a fixed positive lower bound. The resulting same-temperature adjoint heat comparison includes the intermediate band that the earlier narrow block tubes did not cover.

The proof uses the original [entry](../ENTRY.md) and [problem](../input/problem.md), the [gap-independent word frame](gap-independent-word-frame27.md), and the [spectral Hardy estimate](global-inertia-hardy27.md), both with their completed full-source reviews. The root developed the adaptive assembly and independently read both complete inputs and their reviews. The existing geometric collaborator and its same focused reviewer independently checked this entire twenty-one-display source, including the singular-set density, countable ancillary form, and actual-region scope; the [consolidated full-source review](adaptive-inertia-charge-heat-review27.md) passes. This records shared problem development followed by separate derivation audits, not blind discovery. No completion of the original problem is claimed.

## Statement

Write \(d=N^2-1\), \(r_X^2=\sum_I\operatorname{Tr}X_I^2\), and let \(\lambda_j(X)\) be the increasingly ordered eigenvalues of \(\mathcal I_X=\sum_I\operatorname{ad}_{X_I}^2\) on traceless Hermitian matrices. Fix \(g,m>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). Define

\[
\mathcal D_g=\{X:\lambda_3(X)>g\},
\qquad
Z_{\rm adj}^{\mathcal D_g}(\beta)
=\operatorname{Tr}_{[L^2(\mathcal D_g)\otimes\mathcal F_N\otimes\mathcal M_N^0]^{SU(N)}}
e^{-\beta H_{N,m}^{\mathcal D_g}}.
\tag{1}
\]

The Hamiltonian in (1) is the original componentwise Dirichlet realization, with its complete fermion space. Let \(Z_s(\beta)\) be the original full-singlet partition function at the same rank, mass, and inverse temperature. For sufficiently large \(N\),

\[
\boxed{
\sup_{\beta\in I}
\log\frac{Z_{\rm adj}^{\mathcal D_g}(\beta)}{Z_s(\beta)}
\le C_{g,m,I}N^{3/2}\sqrt{\log(100N)}.
}
\tag{2}
\]

There is no upper bound on the matrix radius, no bound on \(\lambda_2\), and no positive lower bound on \(\lambda_1\) in (1). The region's boundary at \(\lambda_3=g\) remains an actual Dirichlet boundary. An empty trace uses \(\log0=-\infty\).

## Input estimate

Use the physical kinetic form

\[
T[f]=\frac1{2N}\int\sum_\alpha\|\partial_\alpha f\|^2\,dX.
\tag{3}
\]

The spectral Hardy source gives constants \(C_H,C_{H,g}<\infty\), independent of rank, such that on the entire Dirichlet form domain of \(\mathcal D_g\),

\[
\int_{\mathcal D_g}\frac{\|f\|^2}{\lambda_1}\,dX
\le\frac{32}{81N}T[f]+\frac{5000}{g}\|f\|^2.
\tag{4}
\]

This is an inequality for the actual ambient kinetic form, with arbitrary finite-dimensional auxiliary fibers. The zero set of \(\lambda_1\) has Lebesgue measure zero, and (4) includes source functions that do not vanish in a neighborhood of that set.

For every positive cap \(R\) and threshold \(h\), the gap-independent word source provides a finite smooth covariant isometry

\[
W_{R,h}(X):\mathcal M_N\longrightarrow\mathbb C^{K_{R,h}},
\qquad W_{R,h}^*W_{R,h}=I,
\qquad
\Omega_{R,h}=\{\max_I\|X_I\|_{\rm op}<R,\ \lambda_1>h\},
\tag{5}
\]

with absolute constants, whenever the region is nonempty,

\[
\sum_\alpha\|(\partial_\alpha W_{R,h})v\|^2
\le\left[\frac{CN\log(100N)}h+1\right]\|v\|^2,
\qquad
\log K_{R,h}\le C\log P_{R,h},
\qquad
P_{R,h}=100(3+N+R+R^{-1}+h+h^{-1}).
\tag{6}
\]

The word list is fixed independently of position before differentiation. Both statements in (6) hold for arbitrarily small positive \(h\); there is no hidden condition \(h\gtrsim N^{-1}\). Restriction of (5) to the traceless external fiber sends every physical coefficient into an original full singlet. The estimate is an operator row bound and retains arbitrary entanglement with the entire fermion fiber.

## Spectral partition

The function \(s(X)=\sqrt{\lambda_1(X)}\) is globally Lipschitz with constant two: it is the least singular value of \(L_XK=(i[K,X_I])_I\), and \(\|L_{\Delta X}\|\le2\|\Delta X\|\). Take a fixed locally finite square partition \(\sum_{\ell\ge0}\chi_\ell(s)^2=1\) on \(s>0\), with a high member supported in \(s\ge1/2\), and low members supported in \([2^{-\ell-1},2^{1-\ell}]\), \(\ell\ge1\). Smooth bumps on these intervals, divided by the square root of their squared sum, give this partition with uniformly bounded overlap. Set

\[
h_\ell=2^{-2\ell-4},\qquad
v(X)=1+\lambda_1(X)^{-1},\qquad
\mathcal L_N=\log(100N).
\tag{7}
\]

The support thresholds have a strict margin: each active member satisfies \(\lambda_1\ge4h_\ell\). Constants below depend only on the fixed bumps. Almost everywhere on \(\lambda_1>0\),

\[
\begin{aligned}
\sum_\ell|\nabla_X\chi_\ell|^2&\le Cv,\\
\chi_\ell\ne0\quad&\Longrightarrow\quad
h_\ell^{-1}\le64v,\\
\chi_\ell\ne0\quad&\Longrightarrow\quad
\ell+1\le C\bigl[1+\log_+(\lambda_1^{-1})\bigr].
\end{aligned}
\tag{8}
\]

Eigenvalue crossings cause no domain problem. The partition is locally Lipschitz as a function of the physical tuple, which suffices for its weak derivatives, the product rule, and IMS. Smooth equivariant approximants with the same open support margins can be obtained by ordinary local approximation followed by Haar averaging.

Use the established invariant radial square partition \(\sum_{j\ge0}\xi_j^2=1\), now with \(A_N=N\) and \(R_j^2=4\,2^jN\). Its properties are

\[
\sum_j|\nabla\xi_j|^2\le C/N,
\qquad
\operatorname{supp}\xi_j\subset\{r_X^2<R_j^2/2\},
\qquad
\xi_j\ne0\Longrightarrow R_j^2\le8(N+r_X^2).
\tag{9}
\]

This is the radial partition in the [polynomial word heat proof](polynomial-word-charge-heat25.md#radial-assembly), with its fixed smooth scalar bump construction. It supplies a strict operator-cap margin at every active shell. Since \(R_j\ge2\sqrt N\), the bounds in (8)–(9) imply on an active pair

\[
\log P_{R_j,h_\ell}
+\log(j+1)+\log(\ell+1)
\le C\left[\mathcal L_N+\frac{r_X^2}{N}
+\log(1+\lambda_1^{-1})\right].
\tag{10}
\]

All zero or empty frame domains can be omitted. Each remaining frame is chosen once for its pair \((j,\ell)\).

## Countable physical frame

On compact equivariant tests supported away from \(\lambda_1=0\), define

\[
Vf=\bigl(\xi_j\chi_\ell W_{R_j,h_\ell}f\bigr)_{j,\ell},
\qquad
V^*V=I.
\tag{11}
\]

Only finitely many components are active for any such test. Every component is a full singlet. The external isometry and the square partitions preserve the original scalar multiplication forms and the complete signed Yukawa expectation exactly after summing the components.

For real scalar cutoffs, \(W^*\partial W\) is skew adjoint, so the real cutoff/frame cross term vanishes. The cutoff/input derivative cross terms cancel after summation of the square partition. Consequently (6), (8), (9), and the product inequality with any \(e>0\) give

\[
T[Vf]
\le(1+e)T[f]
+C(1+e^{-1})\mathcal L_N\int v\|f\|^2
+\frac CN\int v\|f\|^2
+\frac C{N^2}\|f\|^2.
\tag{12}
\]

In particular, the spectral partition costs only \(C/(N\lambda_1)\) in the physical form. The Hardy inequality is applied to \(f\) itself after the pointwise row sum; it is not applied separately to unknown coordinate charts or different tube sheets.

Let the ancillary Hilbert space be \(\mathcal A=\bigoplus_{j,\ell}\mathbb C^{K_{R_j,h_\ell}}\), and on its corresponding block assign energy

\[
a_{j\ell}=\frac2{\beta_-}
\left[\log K_{R_j,h_\ell}+2\log(j+1)+2\log(\ell+1)\right].
\tag{13}
\]

Thus, with \(A\) this nonnegative diagonal ancillary operator,

\[
\operatorname{Tr}_{\mathcal A}e^{-uA}
\le\left(\sum_{n\ge1}n^{-2}\right)^2<4,
\qquad u\ge\beta_-/2.
\tag{14}
\]

This trace includes the whole frame multiplicity. The elementary inequality \(\log(1+x)\le\log N+x/N\), valid for \(x\ge0\), \(N\ge1\), turns (10) into the form bound

\[
\langle Vf,(I\otimes A)Vf\rangle
\le C_I\left[\mathcal L_N\|f\|^2
+\frac1N\int r_X^2\|f\|^2
+\frac1N\int\frac{\|f\|^2}{\lambda_1}\right].
\tag{15}
\]

Thus the unbounded number of increasingly small inertia shells introduces only a logarithmic pointwise ancillary energy, which is controlled by (4).

## Closed form and heat

Put \(B_N=32d/m^2\), and let \(\mathbb H=H_s^{\rm full}\otimes I+I\otimes A\). The original ambient lower bound is

\[
H_{N,m}+B_N\ge T+\frac{Nm^2}{4}r_X^2.
\tag{16}
\]

Insert (4) in (12) and (15), and use (16) for the remaining radial form. For \(0<e\le1\) this yields

\[
\begin{aligned}
q_{\mathbb H}[Vf]
&\le(1+\eta_N)q_{H_{\rm adj}^{\mathcal D_g}}[f]
+c_N\|f\|^2,\\
\eta_N&\le e+\frac{C_H'(1+e^{-1})\mathcal L_N}{N}
+\frac{C_{m,I}}{N^2},\\
c_N&\le\eta_N B_N+C_{g,I}(1+e^{-1})\mathcal L_N.
\end{aligned}
\tag{17}
\]

Constants can be enlarged without dependence on rank. All original potentials have remained in the same physical forms; only the kinetic and ancillary allowances use (16).

For completeness, (4) supplies the needed density across the reducible locus. Its measure-zero assertion also follows directly because \(\det\mathcal I_X\) is a polynomial not identically zero: an irreducible \(SU(2)\) tuple has only scalar commutant at every \(N\). On a compact core take a Lipschitz invariant cutoff vanishing for \(s\le\delta\), equal to one for \(s\ge2\delta\), with derivative bounded by \(C/s\). Its kinetic error is bounded by

\[
C\int_{0<\lambda_1<4\delta^2}
\frac{\|f\|^2}{\lambda_1}\,dX\longrightarrow0.
\tag{18}
\]

The other product and potential terms converge by ordinary compact-support approximation. The cutoff region stays inside \(\mathcal D_g\); no new condition is imposed on its existing Dirichlet boundary. This proves that the away-from-reducible core is dense. The same conclusion for arbitrary form-domain inputs follows by first approximating with compact equivariant cores. The frame components have strict spectral and radial margins, so their zero extension into the original full-singlet target form is legitimate.

After adding \(B_N\) to both sides, (17) bounds a nonnegative closed target form by a multiple of the source shifted form plus a scalar norm. Applying it to differences extends (11) and (17) to the entire source Friedrichs domain. The extension is a countable exact Hilbert-space isometry; no value of the individual frames on the measure-zero reducible set is required.

Choose

\[
e=\sqrt{\frac{\mathcal L_N}{N}}.
\qquad
\eta_N=O_{g,m,I}\!\left(\sqrt{\frac{\log N}{N}}\right),
\qquad
c_N=O_{g,m,I}(N^{3/2}\sqrt{\log N}).
\tag{19}
\]

For large rank, \(e\le1\) and \(\eta_N\le1\). The source has compact resolvent and finite heat trace by confinement. The target has these properties by the original full-singlet confinement and (14). Min–max through the form isometry, followed by (14), gives, with \(u=\beta/(1+\eta_N)\),

\[
Z_{\rm adj}^{\mathcal D_g}(\beta)
\le4e^{u c_N}Z_s(u).
\tag{20}
\]

Finally the established original full-singlet energy bound \(\langle H_{N,m}\rangle_u\le\mathcal E_{m,I}N^2\) on \([\beta_-/2,\beta_+]\) returns the prescribed inverse temperature:

\[
\log\frac{Z_{\rm adj}^{\mathcal D_g}(\beta)}{Z_s(\beta)}
\le\log4+u\bigl[c_N+\eta_N\mathcal E_{m,I}N^2\bigr]
\le C_{g,m,I}N^{3/2}\sqrt{\log N}.
\tag{21}
\]

This proves (2). The comparison uses the actual Dirichlet adjoint heat trace; it is not a position-restricted Gibbs trace and introduces no adjoint dimension factor.

## Scope

The whole region \(\lambda_3>g\) is covered, including all second-inertia values and points where one or both lowest inertia eigenvalues vanish. The proof bypasses a wide nearest-block projection by differentiating the inertia spectrum and assembling exact covariant word frames directly on the original configuration space.

The remaining region where \(\lambda_3\) is small is not covered. No unrestricted adjoint heat comparison, estimate uniform as the prescribed scalar mass is removed, convergence of the full rank sequence, energy convergence at every temperature, or low-temperature coefficient follows from (2) alone.
