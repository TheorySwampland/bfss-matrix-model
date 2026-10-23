# Inverse-energy radial Clifford estimate

The inverse-energy supercharge and the band-limited radial Majorana have an actual thermal anticommutator that vanishes in the prescribed rank-first mass limit. Its squared norm, divided by the squared mass, has a rank-first integrable bound. The proof uses the exact radial Duhamel contact at every colder temperature and integrates that contact against the actual heat ratio. This removes an unnecessary factor of the thermal energy from a direct inverse-gap estimate.

There is also an operator-norm estimate showing that the Hermitian inverse-energy supercharge commutes with \(\sqrt W\) in the fixed-mass rank limit. These are bounded Clifford and commutation estimates. The inverse-energy supercharge retains its mass-energy isometry deficit, and the original unbounded signed current is not evaluated.

The [entry](../ENTRY.md) was read in full. Inputs are the [actual spectral floor and inverse-energy deficit](inverse-energy-cartan-deficit.md), [global radial propagation](global-radial-source-transport.md), and the [radial anticommutator sum rule](radius-weighted-clifford-budget.md#radial-anticommutator-sum-rule). The original positive-mass physical Hamiltonian and ordinary Gibbs trace are retained.

## Physical operator

Write

\[
H=H_s,\qquad M=\sqrt W,\qquad d=N^2-1,
\qquad \epsilon_N=C_0d^{1/3},
\qquad E_*=c_*N^2s,\quad c_*=\frac{33}{40}.
\]

The actual floor \(H\ge E_*\) holds for \(0<s\le1\). Fix one spinor index and define

\[
S=QH^{-1/2},\qquad F=\frac12(S+S^\dagger).
\tag{1}
\]

Both are physical odd contractions, and \(F\) is Hermitian. The recorded estimates give

\[
\|[H,F]\|\le\sqrt s,
\qquad
\|S-S^\dagger\|\le\frac{C}{N^2\sqrt s}.
\tag{2}
\]

Choose \(R\ge1\) and \(0<b\le1\), let \(B=f_RU\), and use the positive Schwartz time average from the global radial source note:

\[
Z=\mathcal G_b(B)
=\int_{\mathbb R}b\,k(bt)e^{itH}Be^{-itH}\,dt.
\tag{3}
\]

The kernel has unit mass and compactly supported Fourier multiplier in \([-b,b]\). Thus \(Z\) is a physical Hermitian odd contraction with exact actual energy bandwidth \(b\). Its definition is independent of inverse temperature. Put

\[
P_Z=\frac12\{Q,Z\}.
\]

No commutation of \(H\) with \(Q\), \(M\), or \(B\) is assumed.

## Colder-temperature radial contact

For the unfiltered cutoff operator,

\[
P_B=\frac12\{Q,B\}
=\frac c2\{f_R,p_r\}
=i[H,\Phi_R(M)],
\qquad c=(2N)^{-1/2},
\]

where \(\Phi_R'=f_R\) in the \(M\) variable. Its exact sum rule is

\[
\beta\|P_B\|_{\mathrm D,\beta}^2
=\frac12\langle f_R^2\rangle_\beta\le\frac12.
\tag{4}
\]

Let \(Y=\mathcal G_b(P_B)\). Its actual energy bandwidth implies

\[
\|Y\|_\beta^2
\le\frac b4\coth\frac{\beta b}{2}
\le\frac1{2\beta}+\frac b4.
\tag{5}
\]

The mass commutator \([H,Q]=isC_X\) and \(sW\le H\) give

\[
\|(Q(t)-Q)\Psi\|
\le\sqrt s\,|t|\langle\Psi,H\Psi\rangle^{1/2}.
\]

Together with the controlled insertion energy \(\langle BHB\rangle\le C_\chi[\langle H\rangle+d^{1/3}]\), this proves the established transfer bound

\[
\|P_Z-Y\|_\beta^2
\le C_{\chi,k}\frac{s}{b^2}
\left[U(\beta)+d^{1/3}\right],
\qquad U(\beta)=\langle H\rangle_\beta.
\]

In particular, for every \(\beta\ge\beta_0>0\),

\[
\boxed{
\langle P_Z^2\rangle_\beta
\le C_{\beta_0,\chi,k}
+C_{\chi,k}\frac{s}{b^2}
\left[U(\beta)+d^{1/3}\right].}
\tag{6}
\]

The constants in (6) are uniform over all colder temperatures \(\beta\ge\beta_0\), not only a compact interval. This follows directly from (5), while the insertion-energy estimate and mass-intertwining bound do not use a temperature-dependent constant. This uniformity is needed for the resolvent integration below.

## Resolvent-weighted anticommutator

For a fixed \(\beta\ge\beta_0\), positivity and the Laplace representation of \(H^{-1}\) give

\[
\begin{aligned}
\|P_ZH^{-1/2}\|_\beta^2
&=\operatorname{Tr}(\rho_\beta H^{-1}P_Z^2)\\
&=\int_0^\infty
\frac{Z(\beta+t,s)}{Z(\beta,s)}
\langle P_Z^2\rangle_{\beta+t}\,dt.
\end{aligned}
\tag{7}
\]

This is a positive trace identity; it does not require \([P_Z,H]=0\). The same operator \(P_Z\) occurs at all temperatures. The two scalar integrals needed in (7) are

\[
\int_0^\infty\frac{Z(\beta+t,s)}{Z(\beta,s)}\,dt
=\langle H^{-1}\rangle_\beta\le E_*^{-1},
\]

\[
\int_0^\infty\frac{Z(\beta+t,s)}{Z(\beta,s)}
U(\beta+t)\,dt=1.
\tag{8}
\]

The second identity is the integral of minus the derivative of the heat ratio. Its endpoint at infinity vanishes because \(H\ge E_*>0\). Combining (6)–(8) proves

\[
\boxed{
\|P_ZH^{-1/2}\|_\beta^2
\le C_{\beta_0,\chi,k}\left[
\frac1{N^2s}+\frac{s}{b^2}
+\frac{d^{1/3}}{N^2b^2}
\right].}
\tag{9}
\]

In particular, the \(s/b^2\) term has no factor \(u\) or \(\log(e/s)\). Replacing \(H^{-1}\) immediately by its operator norm would lose this gain.

The positive time average also gives a bounded operator commutator:

\[
[H,Z]
=i\int_{\mathbb R}k_b'(t)e^{itH}Be^{-itH}\,dt,
\qquad
\|[H,Z]\|\le b\|k'\|_{L^1},
\tag{10}
\]

The boundary term vanishes because the kernel is Schwartz and the time evolution preserves the operator norm. The inverse-square-root resolvent formula implies

\[
[H^{-1/2},Z]
=-\frac1\pi\int_0^\infty
t^{-1/2}(H+t)^{-1}[H,Z](H+t)^{-1}\,dt.
\]

Since \(Q^2=H_0\le H\),

\[
\|Q(H+t)^{-1}\|\le(E_*+t)^{-1/2},
\qquad \|(H+t)^{-1}\|\le(E_*+t)^{-1}.
\]

Therefore

\[
\boxed{
\|Q[H^{-1/2},Z]\|
\le\frac{2\|[H,Z]\|}{\pi E_*}
\le\frac{C_kb}{N^2s}.}
\tag{11}
\]

The exact algebraic relation is

\[
\{S,Z\}=2P_ZH^{-1/2}+Q[H^{-1/2},Z].
\tag{12}
\]

Equations (2), (9), and (11) now give a bound for the Hermitian contraction:

\[
\boxed{
\|\{F,Z\}\|_\beta^2
\le C_{\beta_0,\chi,k}\left[
\frac1{N^2s}+\frac{s}{b^2}
+\frac{d^{1/3}}{N^2b^2}
+\frac{b^2}{N^4s^2}+\frac1{N^4s}
\right].}
\tag{13}
\]

This is an unscaled actual thermal norm. It is a mixed Clifford estimate for the chosen spinor index; no corresponding cross-spinor anticommutator theorem is asserted.

## Commutation of the inverse-energy filter with radius

The global radial form estimate also gives an operator-norm bound for \([F,M]\). Indeed,

\[
\|[H,M]\Psi\|^2
=\|cp_r\Psi\|^2
\le\langle\Psi,(H+\epsilon_N)\Psi\rangle.
\tag{14}
\]

Use the inverse-square-root resolvent formula once more. For \(t>0\),

\[
\begin{aligned}
\|Q(H+t)^{-1}[H,M](H+t)^{-1}\|
&\le\frac{\sqrt{1+\epsilon_N/E_*}}{E_*+t}.
\end{aligned}
\]

The integral \(\pi^{-1}\int_0^\infty t^{-1/2}(E_*+t)^{-1}dt=E_*^{-1/2}\), together with \([Q,M]=-iU/2\), yields

\[
\begin{aligned}
\|[S,M]\|
&\le\|Q[H^{-1/2},M]\|
+\|[Q,M]H^{-1/2}\|\\
&\le\frac{\sqrt{1+\epsilon_N/E_*}+1/2}{\sqrt{E_*}}.
\end{aligned}
\tag{15}
\]

The commutator with \(S^\dagger\) has the same norm, so

\[
\boxed{
\|[F,\sqrt W]\|
\le C\left[
\frac1{N\sqrt s}+\frac{d^{1/6}}{N^2s}
\right].}
\tag{16}
\]

The commutators in (15)–(16) are initially defined on the common physical form core and have the displayed bounded extensions. This conclusion uses a resolvent estimate with the global radial form bound, not a propagation claim inferred from a thermal norm.

Equation (16) concerns the inverse-energy supercharge \(F\). It is not a bound on \([M,Z]\), which remains a different weighted correlation.

## Ordered consequence and scope

Choose the same parameters as the full-current transfer,

\[
R^2=s^{-\delta},\qquad b^2=s^\kappa,
\qquad 0<\delta<1,\quad0<\kappa<\delta/2.
\tag{17}
\]

At every fixed positive mass, all rank-suppressed terms in (13) disappear. Uniformly for \(\beta\) in any compact positive interval \(I\),

\[
\boxed{
\limsup_{N\to\infty}\sup_{\beta\in I}
\|\{F,Z\}\|_\beta^2
\le C_{I,\chi,k}s^{1-\kappa}.}
\tag{18}
\]

Its quotient by \(s\) is integrable at zero because \(\kappa<1\). The same first rank limit makes the operator norm in (16) vanish. Thus the actual inverse-energy supercharge asymptotically anticommutes with the radial band Majorana and commutes with the radius in these precise senses.

The mass-energy isometry deficit is still present:

\[
1-S^\dagger S=H^{-1/2}sWH^{-1/2}.
\]

Its actual expectation is the \(d_0\) analyzed in the inverse-energy deficit note. Neither (13) nor (16) makes this positive contraction vanish. The radius-weighted current also cannot be bounded by multiplying (18) by an unbounded \(M\) without an additional weighted estimate. These results strengthen the bounded physical Clifford structure available for that remaining problem; they do not replace the required signed mass-response bound.
