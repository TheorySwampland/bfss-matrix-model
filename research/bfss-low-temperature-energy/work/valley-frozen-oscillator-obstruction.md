# Frozen oscillator obstruction

The [quantum orbit localization](valley-quantum-localization.md) retains the complete original Hamiltonian in each orbit tube. This note proves why a tube defined only by relative normalized Hilbert–Schmidt distance does not justify replacing its quartic potential by a fixed positive fraction of the quadratic oscillator potential frozen at the tube center, with an \(O_m(N^2R^2)\) scalar repair.

The obstruction uses genuine normalized full-singlet quantum states supported entirely inside both the actual [global valley](cluster-global-control.md) and the orbit tube. It has a unique nearest commuting orbit representative. It therefore does not rest on an arbitrary gauge choice at a degenerate nearest point or on a pointwise potential comparison alone.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The geometry, sign-projector bound, invariant Dirichlet ground state, and kinetic normalization were independently checked; a separate [review](valley-frozen-oscillator-review.md) records the audit. This result excludes the specified frozen-reference comparison. It does not exclude a comparison using physical configuration-dependent fast modes, an adaptive cluster decomposition, or a different full-trace argument.

## Tube and frozen potential

For a tuple \(X\), distinguish the ordinary and normalized Hilbert–Schmidt norms:

\[
|X|_{\rm HS}^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,
\qquad
\|X\|_2^2=N^{-1}|X|_{\rm HS}^2.
\]

Let \(N\) be even. Write \(S_0=\operatorname{diag}(1_{N/2},-1_{N/2})\), and define a commuting traceless center

\[
C^{(R)}_1=RS_0,\qquad C^{(R)}_I=0\quad(I\ge2),
\qquad \|C^{(R)}\|_2=R.
\]

Its gauge orbit is \(\mathcal O_R=\{UC^{(R)}U^\dagger:U\in SU(N)\}\). The tube has normalized radius \(hR\):

\[
\mathcal T_{R,h}
=\{X:\operatorname{dist}_2(X,\mathcal O_R)<hR\}.
\tag{1}
\]

On the open chart where \(X_1\) has exactly \(N/2\) positive and \(N/2\) negative eigenvalues, the unique closest orbit representative is

\[
C_R(X)_1=R\operatorname{sign}(X_1),\qquad
C_R(X)_I=0\quad(I\ge2).
\tag{2}
\]

Indeed, minimizing the squared distance is equivalent to maximizing \(\operatorname{Tr}(X_1US_0U^\dagger)\). The strict spectral gap between the positive and negative halves uniquely selects the positive spectral projection. Degeneracies within either half leave the matrix \(R\operatorname{sign}(X_1)\) unchanged.

Define the frozen transverse quadratic potential on this chart by

\[
\boxed{
Q_R(X)=\frac N2\sum_{I=2}^9
\|[R\operatorname{sign}(X_1),X_I]\|_{\rm HS}^2.
}
\tag{3}
\]

This is smooth and gauge invariant on the chart. It is the transverse bosonic quadratic potential about the nearest orbit point (2). The residual tuple \(E=X-C_R(X)\) obeys the normal-slice condition
\(\sum_I[C_R(X)_I,E_I]=0\), since \(\operatorname{sign}(X_1)\) commutes with \(X_1\).

## Near-collision center

Choose one color from each sign sector of \(S_0\), and identify their two-dimensional subspace with Pauli matrices. Put

\[
\alpha=R^{-3/2}.
\]

Define \(X^{(0)}\) by leaving \(X^{(0)}_1=RS_0\) on the other colors and setting, on the chosen pair,

\[
X^{(0)}_1=\alpha R\sigma_3,\qquad
X^{(0)}_2=R\sigma_1.
\tag{4}
\]

All other entries of \(X^{(0)}_2\), and all matrices \(X^{(0)}_I\) for \(I\ge3\), vanish. For \(R\ge1\), this tuple has

\[
\begin{aligned}
\operatorname{dist}_2(X^{(0)},\mathcal O_R)^2
&=\frac{2R^2}{N}\bigl[(1-\alpha)^2+1\bigr]
\le\frac{4R^2}{N},\\
|X^{(0)}|_{\rm HS}^2&=NR^2+2R^{-1},\\
Q_R(X^{(0)})&=4NR^4,\\
V(X^{(0)})&=\alpha^2Q_R(X^{(0)})=4NR.
\end{aligned}
\tag{5}
\]

The actual spectral gap on the chosen pair is \(2R^{-1/2}\), whereas the nearest commuting reference assigns gap \(2R\). Both the nearest representative and the normal-slice condition are unambiguous because \(\alpha>0\). Thus a small normalized Hilbert–Schmidt tube can contain an almost collapsed pair that the fixed reference regards as widely separated.

## Open quantum region

Fix \(0<h\le1\), and choose

\[
N=2\lceil8/h^2\rceil,\qquad
R\ge\max\{100,18N\},\qquad
\delta=\frac{\sqrt N}{R}.
\tag{6}
\]

Then \(16/h^2\le N\le18/h^2\). Let

\[
\Omega_{R,h}
=\{X:\operatorname{dist}_{\rm HS}
(X,SU(N)\cdot X^{(0)})<\delta\}.
\tag{7}
\]

The radius \(\delta\) in (7) is in the ordinary Hilbert–Schmidt metric, in contrast with (1). The region is bounded, connected, open, gauge invariant, and contains the ordinary Euclidean ball of radius \(\delta\) about \(X^{(0)}\) in the \(D=9(N^2-1)\)-dimensional traceless configuration space.

For \(X\in\Omega_{R,h}\), rotate it so \(X=X^{(0)}+E\) with \(|E|_{\rm HS}<\delta\). The tube triangle inequality and (5) give

\[
\operatorname{dist}_2(X,\mathcal O_R)
\le\frac{2R}{\sqrt N}+\frac1R
\le\frac{hR}{2}+\frac1R<hR.
\tag{8}
\]

The last strict inequality follows from (6). Thus \(\Omega_{R,h}\subset\mathcal T_{R,h}\).

The smallest absolute eigenvalue of \(X^{(0)}_1\) is \(R^{-1/2}\). Since \(R\ge4N\), one has \(\delta\le R^{-1/2}/2\). Weyl's eigenvalue bound therefore keeps the entire region in the sign chart of (2). The Hilbert–Schmidt divided-difference bound for the sign function, between spectra lying outside \((-R^{-1/2}/2,R^{-1/2}/2)\), gives

\[
\|\operatorname{sign}(X_1)-S_0\|_{\rm HS}
\le2\sqrt R\,\|E_1\|_{\rm HS}.
\tag{9}
\]

This follows directly by using an eigenbasis of each of the two Hermitian matrices: the divided difference is zero on equal-sign pairs and at most \(2\sqrt R\) on opposite-sign pairs.

Because \(\|X^{(0)}_2\|_{\rm op}=R\), equations (9) and (6) give

\[
\begin{aligned}
&\|[R\operatorname{sign}(X_1),X_2]
-[RS_0,X^{(0)}_2]\|_{\rm HS}\\
&\qquad\le4R^{5/2}\delta+2R\delta
\le6\sqrt N\,R^{3/2}.
\end{aligned}
\tag{10}
\]

The reference commutator at the center has norm \(\sqrt8\,R^2\). Since \(R\ge18N\), the error in (10) is at most half that norm. Consequently, throughout the entire open region,

\[
\boxed{
Q_R(X)\ge NR^4
\ge\frac{h^2}{18}N^2R^4.
}
\tag{11}
\]

## Actual valley inclusion

The complete quartic potential, including its nonlinear cancellation, remains small on this same region. Write the unordered commutator tuple as

\[
[X_I,X_J]=[X^{(0)}_I,X^{(0)}_J]
+[X^{(0)}_I,E_J]+[E_I,X^{(0)}_J]+[E_I,E_J].
\]

The three contributions have squared Hilbert–Schmidt sums bounded respectively by

\[
8R,\qquad 16R^2\delta^2=16N,\qquad\delta^4.
\tag{12}
\]

For the middle term, only two background matrices are nonzero and each has operator norm at most \(R\); use the commutator product bound and sum the unordered pairs. For the last term, \(\|[A,B]\|_{\rm HS}^2\le2\|A\|_{\rm HS}^2\|B\|_{\rm HS}^2\), followed by summation, gives the displayed bound. The inequality \(\|a+b+c\|^2\le3(\|a\|^2+\|b\|^2+\|c\|^2)\) now yields

\[
V(X)\le12NR+24N^2+\frac{3N^3}{2R^4}
\le32N^2R.
\tag{13}
\]

Let \(a_N=\sqrt{32N(N^2-1)}\) and
\(\rho_N(X)=\sqrt{|X|_{\rm HS}^2+N}\), as in the global valley definition
\(\mathcal V_N=\{V<16a_N\rho_N\}\).
The radius estimate

\[
|X|_{\rm HS}\ge\sqrt N(R-1/R)\ge\frac{\sqrt N R}{2}
\]

gives

\[
16a_N\rho_N(X)\ge16\sqrt6\,N^2R>39N^2R.
\tag{14}
\]

Equations (13)–(14) prove \(\Omega_{R,h}\subset\mathcal V_N\), with a strict margin. These are the actual global valley and complete quartic potential used in the research problem.

Also, directly from (5)–(6),

\[
M_m(X)=\frac{Nm^2}{2}|X|_{\rm HS}^2
\le2m^2N^2R^2
\quad(X\in\Omega_{R,h}).
\tag{15}
\]

## Singlet state

Let \(\varphi_{R,h}\) be the positive normalized ground state of the scalar Dirichlet Laplacian on \(\Omega_{R,h}\). The bounded connected domain has a simple positive first eigenfunction. Gauge rotations preserve the domain and Laplacian, so uniqueness and positivity imply that \(\varphi_{R,h}\) is gauge invariant.

The domain contains a Euclidean \(D\)-ball of radius \(\delta\). The trial function \(f(x)=(1-|x|^2/\delta^2)_+\) on that ball has Laplacian Rayleigh quotient \(D(D+4)/(2\delta^2)\), by elementary radial integration. Domain monotonicity therefore gives

\[
\begin{aligned}
\langle\varphi_{R,h},T\varphi_{R,h}\rangle
&\le\frac{D(D+4)}{4N\delta^2}\\
&\le\frac{81}{4}N^2R^2.
\end{aligned}
\tag{16}
\]

The last inequality uses \(D=9N^2-9\), \(D+4=9N^2-5\), and \(\delta^2=N/R^2\).

Choose a constant gauge-invariant fermion vacuum \(|0\rangle\) in the realization with eight complex adjoint species. Its color covariance is proportional to the identity, so the antisymmetric structure-constant contraction gives
\(\langle0|F(X)|0\rangle=0\) for every \(X\).
The normalized state

\[
\Psi_{R,h}(X)=\varphi_{R,h}(X)|0\rangle
\]

is therefore a genuine full \(SU(N)\)-singlet in the Dirichlet form domain of the original regulated Hamiltonian on \(\Omega_{R,h}\). No fermion sector has been deleted from the physical Hilbert space; this is a permitted trial vector in its complete singlet space.

Combining (13), (15), and (16), and using \(R\ge100\), proves

\[
\boxed{
\begin{aligned}
\langle H_{N,m}\rangle_{\Psi_{R,h}}
&\le(21+2m^2)N^2R^2,\\
\langle Q_R\rangle_{\Psi_{R,h}}
&\ge\frac{h^2}{18}N^2R^4.
\end{aligned}}
\tag{17}
\]

## Excluded comparison

Fix \(m>0\), and let \(h=h(R)\in(0,1]\) obey

\[
h(R)^2R\longrightarrow\infty.
\tag{18}
\]

The ranks in (6) then satisfy \(R\ge18N\) eventually. For any constants \(c>0\) and \(A_m<\infty\), equation (17) contradicts the proposed rank-uniform form comparison

\[
H_{N,m}\ge cQ_R-A_mN^2R^2
\tag{19}
\]

on all singlet states supported in the valley orbit tubes: its right side divided by \(N^2R^2\) grows at least as \(ch(R)^2R^2/18-A_m\), while the left side stays bounded by \(21+2m^2\).

The reviewed cover width \(h_R=\min\{1,65R^{-1/8748}\}\), or any fixed positive fraction of that width, satisfies (18). Thus the obstruction applies to the relative scale furnished by the complete commuting cover. The construction is a family of form tests at allowed ranks and radii, not a claim about the ordered Gibbs limits.

A frozen fast operator whose bosonic part contains \(Q_R\), whose kinetic part is nonnegative, and whose fermionic part is bounded below by \(-B N^2R\), obeys \(H_{\rm fast}^{\rm frozen}\ge Q_R-BN^2R\). Hence retaining a fixed positive fraction of that operator with only an \(O_m(N^2R^2)\) repair would imply a comparison of the excluded form (19). The actual BFSS Yukawa term frozen at \(C^{(R)}\) has such a linear bound by the established fermion norm estimate.

The conclusion is limited to freezing the restoring quadratic term at the metric tube center. It supplies no obstruction to preserving the full nonlinear potential and Yukawa operator in the tube, to following the actual near-colliding pair with an adaptive fast–slow decomposition, or to another trace estimate that accounts for these configurations.
