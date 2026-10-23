# Low-band current accounting

Projecting the complete BFSS source into a shrinking energy-difference band loses its absolute current at every fixed positive mass. The band contribution tends to zero uniformly in rank-normalized units, while the full actual current has a strictly positive lower bound uniform in rank. This statement concerns the actual singlet Gibbs state and the full source \(C=\sqrt W\,U\), including its radius factor.

A signed difference between temperatures can still cancel in the discarded band. The result does not exclude that cancellation, exchange rank and mass, or prove a mass-removal limit.

The [entry](../ENTRY.md) was read in full. The physical square, Ward identity, commutator and weighted-domain inputs are those of [supercharge mass response](supercharge-mass-response.md). The [fixed-mass pressure bound](../../bfss-low-temperature-energy/work/pressure-limit.md#consequence-for-compactness) supplies a rank-uniform energy upper bound on compact positive temperature intervals; its small-mass improvement is recorded in [eigenvalue crowding](eigenvalue-crowding.md#integrable-actual-gibbs-estimate).

## Complete source and spectral band

Fix \(N\ge2\), \(s=m^2>0\), and the original physical Hamiltonian
\[
H_s=H_0+sW,\qquad
\rho_\beta=Z^{-1}e^{-\beta H_s}.
\]
For one spinor index, suppress that index and write
\[
Q=K+L,\qquad
C=C_{X,\alpha}=\sqrt W\,U_\alpha,\qquad
Q^2=H_0,\quad C^2=W,\quad L^2=V.
\]
All operators preserve the physical singlet space. The normalized expectations are
\[
u=\frac{\langle H_s\rangle}{N^2},\quad
w=\frac{\langle W\rangle}{N^2},\quad
\tau=\frac{\langle T\rangle}{N^2},\quad
v=\frac{\langle V\rangle}{N^2}.
\tag{1}
\]
The Ward contribution of this spinor component is
\[
j_\alpha(\beta,s)
=\frac{\beta s}{N^2}\mathscr D_\beta(C,C)\ge0,
\qquad
j_N=\frac1{16}\sum_\alpha j_\alpha.
\tag{2}
\]

Let \(\mathcal L=\operatorname{ad}H_s\). The even spectral projection
\(\Pi_{\le b}=\mathbf1_{\{|\mathcal L|\le b\}}\) is defined by
\[
(\Pi_{\le b}C)_{nm}
=\mathbf1_{\{|E_n-E_m|\le b\}}\,C_{nm}.
\]
It is an orthogonal projection in the thermal Duhamel Hilbert space. Define the nonnegative band contributions
\[
j_{\alpha,\le b}
=\frac{\beta s}{N^2}
\mathscr D_\beta(C,\Pi_{\le b}C),\qquad
j_{\alpha,>b}=j_\alpha-j_{\alpha,\le b}\ge0.
\tag{3}
\]
These definitions use spectral quadratic forms; no separate operator domain for a sharply filtered commutator is needed.

The exact identity \([H_s,Q]=isC\) gives
\[
(E_n-E_m)Q_{nm}=isC_{nm}.
\]
In particular, \(C\) has zero matrix elements within every equal-energy subspace. Positivity of the Duhamel weights now yields
\[
\begin{aligned}
\mathscr D_\beta(C,\Pi_{\le b}C)
&\le\frac{b^2}{s^2}\mathscr D_\beta(Q,Q)\\
&\le\frac{b^2}{s^2}\langle Q^2\rangle.
\end{aligned}
\]
Consequently,
\[
\boxed{
0\le j_{\alpha,\le b}
\le\frac{\beta b^2}{s}(u-sw)
\le\frac{\beta b^2u}{s}.}
\tag{4}
\]
The same bound holds after spinor averaging. The frequency \(b\) is measured against the actual \(H_s\), not the energy density \(H_s/N^2\).

Fix \(I=[\beta_0,\beta_1]\subset(0,\infty)\) and \(s>0\). Choose a finite rank-independent bound
\[
u_N(\beta,s)\le A_I(s),\qquad N\ge2,\quad\beta\in I.
\tag{5}
\]
Then every sequence \(b_N\to0\) obeys
\[
\boxed{
\sup_{\beta\in I}j_{N,\le b_N}(\beta,s)
\le\frac{\beta_1 A_I(s)}s\,b_N^2
\longrightarrow0.}
\tag{6}
\]

## Positive lower spectral estimate

Let \(p_n=Z^{-1}e^{-\beta E_n}\). The positive symmetric spectral measure
\[
d\nu_\alpha(\omega)
=\frac1{2N^2}\sum_{n,m}
(p_n+p_m)|C_{nm}|^2
\,\delta_{|E_n-E_m|}(d\omega)
\tag{7}
\]
has total mass \(w\). Its second moment is
\[
\int\omega^2\,d\nu_\alpha(\omega)
=\frac{\|[H_s,C]\|_\rho^2}{N^2}
=:h_\alpha,
\qquad
\|A\|_\rho^2=\operatorname{Tr}\rho A^\dagger A.
\tag{8}
\]
The Duhamel multiplier is
\[
\frac{\mathscr D_\beta(C,C)}{N^2}
=\int\kappa(\beta\omega/2)\,d\nu_\alpha(\omega),
\qquad
\kappa(x)=\frac{\tanh x}{x},\quad\kappa(0)=1.
\tag{9}
\]

For \(x\ge0\), the elementary inequality \(\sinh x\ge x\) gives
\[
\kappa(x)\ge\frac1{\sqrt{1+x^2}}
\ge\frac1{1+x}.
\]
Apply Jensen's inequality to the convex function
\(y\mapsto(1+y)^{-1/2}\) and the probability measure \(\nu_\alpha/w\). This proves
\[
\boxed{
\frac{\mathscr D_\beta(C,C)}{N^2}
\ge
\frac{w}{\sqrt{1+\beta^2h_\alpha/(4w)}}
\ge
\frac{w}{1+(\beta/2)\sqrt{h_\alpha/w}}.}
\tag{10}
\]

The actual commutator is
\[
[H_s,C]=-iQ+3iL.
\]
Thus, using the thermal squared norm and \(Q^2=H_0\le H_s\),
\[
\boxed{h_\alpha\le2u+18v.}
\tag{11}
\]
Equations (10)–(11) already give the requested lower bound in terms of the actual \(u,v,w\). A sharper estimate is available without replacing the state. Put
\(f=\langle\mathcal F\rangle/N^2\), with \(\mathcal F\) the full Yukawa operator. The exact square and thermal virial identities give
\[
\begin{aligned}
h_\alpha
&=\frac{\langle(K-2L)^2\rangle}{N^2}
=2u-\frac92f-3sw,\\
\tau&=\frac23u-\frac12f-\frac13sw.
\end{aligned}
\tag{12}
\]
The Yukawa norm bound retains the actual radius:
\[
|f|\le8\sqrt{(1-N^{-2})w}\le8\sqrt w.
\]
Therefore
\[
\boxed{
h_\alpha\le2u+36\sqrt w,\qquad
\tau\le\frac23u+4\sqrt w.}
\tag{13}
\]
The finite positive-mass moments justify all spectral sums above. These statements hold for each spinor index, so averaging introduces no additional factor.

## Uniform positive current at fixed mass

The ambient Cartesian uncertainty inequality remains valid on singlet wavefunctions and for the mixed Gibbs state. There are \(9(N^2-1)\) bosonic coordinates, so
\[
\boxed{
\tau w
\ge\frac{81}{16}(1-N^{-2})^2
\ge a,\qquad a=\frac{729}{256}.}
\tag{14}
\]
For example, optimize the nonnegative expectation of
\(\sum_\mu(p_\mu-i\eta x_\mu)^\dagger(p_\mu-i\eta x_\mu)\)
over real \(\eta\), obtaining
\(\langle P^2\rangle\langle X^2\rangle\ge[9(N^2-1)]^2/4\).
The normalizations of \(T,W\) then give (14). No quotient-space coordinate count is substituted.

Using the bound \(A=A_I(s)\) from (5), define
\[
w_0=\frac{a}{\,4+\frac23A\,}<1.
\tag{15}
\]
If \(w\le1\), (13) implies \(\tau\le2A/3+4\), and (14) gives \(w\ge w_0\). If \(w\ge1\), the same conclusion is immediate. Moreover,
\[
\frac{h_\alpha}{w}
\le\frac{2A}{w}+\frac{36}{\sqrt w}
\le\frac{2A}{w_0}+\frac{36}{\sqrt{w_0}}
=:\Omega_I(s)^2.
\tag{16}
\]
This bounds the moment ratio; it does not assert that the separate numerator \(h_\alpha\) is bounded by its expression evaluated at \(w_0\).

Since \(\beta/\sqrt{1+\beta^2z}\) is increasing for every \(z\ge0\), (2), (10), and (15)–(16) prove
\[
\boxed{
j_N(\beta,s)\ge c_I(s):=
\frac{\beta_0s\,w_0}
{\sqrt{1+\beta_0^2\Omega_I(s)^2/4}}
>0,
\qquad N\ge2,\quad\beta\in I.}
\tag{17}
\]
This is a uniform lower bound for the full actual current at every fixed positive mass.

For sufficiently small \(s\), the established energy estimate allows
\(A_I(s)\le C_I\ell(s)\), where \(\ell(s)=\log(e/s)\ge1\). Then
\(w_0\ge c_I'/\ell(s)\) and
\(\Omega_I(s)^2\le C_I'\ell(s)^2\). Consequently,
\[
\boxed{
j_N(\beta,s)\ge c_I''\,\frac{s}{\ell(s)^2}
\qquad(0<s<s_I,\ \beta\in I,\ N\ge2).}
\tag{18}
\]
The constants in this last bound depend on \(I\), not on rank or mass. Its decay as \(s\downarrow0\) is compatible with mass integrability after division by \(s\); no infrared obstruction is inferred from (18).

## Discarded current

Combining (6) with (17) gives, at each fixed \(s>0\),
\[
\boxed{
\inf_{\beta\in I}j_{N,>b_N}(\beta,s)
\ge c_I(s)-\frac{\beta_1A_I(s)}s\,b_N^2,
\qquad
\liminf_{N\to\infty}\inf_{\beta\in I}
j_{N,>b_N}(\beta,s)\ge c_I(s)>0.}
\tag{19}
\]
More strongly,
\[
\sup_{\beta\in I}
\frac{j_{N,\le b_N}(\beta,s)}{j_N(\beta,s)}
\le\frac{\beta_1A_I(s)}{s\,c_I(s)}\,b_N^2
\longrightarrow0.
\tag{20}
\]
Thus a shrinking band of the complete source contains a vanishing fraction of its absolute Ward current. No existence of a rank limit for the full current is needed for this conclusion.

The theorem applies to \(\Pi_{\le b}(\sqrt W\,U)\). A cutoff of \(U\) followed by multiplication by \(\sqrt W\) requires separate control of the difference
\[
\sqrt W\,\Pi_{\le b}U-\Pi_{\le b}(\sqrt W\,U),
\]
because the radius does not commute with \(H_s\). Such a control cannot be replaced by the low-band estimate (4).

Finally, positivity of the discarded current at both temperatures does not lower-bound their signed difference. The unresolved response can still involve cancellation of
\[
j_{N,>b_N}(\beta,s)-j_{N,>b_N}(\beta_*,s).
\]
A successful shrinking-band argument therefore needs an actual estimate for this discarded signed temperature variation, or a justified reconstruction of its contribution. The present result rules out discarding its absolute current at fixed mass; it makes no rank-first mass-removal claim.
