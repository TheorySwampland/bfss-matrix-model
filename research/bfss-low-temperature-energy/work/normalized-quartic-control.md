# Normalized quartic control

This note proves a quadratic-in-tilt change of the quartic expectation for the full nine-matrix Yukawa tilt, with any initial fermion density supported on gauge singlets. A sharper estimate for the pure Gaussian vacuum, combined with the established Yukawa gain, gives a strictly smaller total variational energy at a fixed positive tilt independent of rank. The proof uses normalized spectral moments from [quartic transport](quartic-transport-bound.md), a singlet Ward identity, and a Gaussian Poisson identity.

The general Ward argument, quadratic Clifford bound, pure determinant estimate, explicit constants, energy estimate, and spectral-count corollary passed an [independent review](quartic-transport-review.md).

The [entry](../ENTRY.md), [complete problem](../input/problem.md), and [correlated control](correlated-control.md) were read. Write \(d=N^2-1\). Let \(\rho_*\) be any positive unit-trace fermion density supported on gauge singlets, and set

\[
w_\tau(X)=\operatorname{Tr}(\rho_*e^{-\tau F(X)}),
\qquad f_\tau=\log w_\tau,
\qquad d\nu_\tau=Z_\tau^{-1}w_\tau\,d\mu_\omega.
\]

The allowed density includes \(P_s/M_N\), the complete fermion-singlet mixture, and the pure Gaussian vacuum \(|0_J\rangle\) with \(J=\Gamma^1\Gamma^2\). All energy expectations use the exact BFSS Hamiltonian and the corresponding normalized tilted state. No scalar regulator or vacuum-energy convention is changed.

**Theorem.** For all \(N\ge2\), \(\omega>0\), and \(|\tau|\le\sqrt\omega/144\),

\[
\boxed{\quad
\left|\mathbb E_{\nu_\tau}V_B-\frac{9d}{\omega^2}\right|
\le\frac{C_*}{\omega^3}\,d\tau^2,
\qquad
C_*=\begin{cases}
2\cdot10^{11},&\text{any initial singlet density},\\
2\cdot10^8,&\rho_*=|0_J\rangle\langle0_J|.
\end{cases}
\quad}
\tag{1}
\]

The numerical constants are deliberately loose. Their role is to make the rank-independent interval and error estimate explicit. The general case does not assume that the fermion density is quasi-free.

## Relative normalization input

The [relative spin estimate](quartic-transport-bound.md#relative-spin-estimate) applies to every positive initial fermion density, including rank-deficient projections. With Majoranas \(c=\sqrt2\psi\), write \(F=q(h)=\tfrac14c^{\mathsf T}hc\). If \(h_0\) is Hermitian and skew under transpose, \(\|h_0\|\le B\), and \(h-h_0\) is unrestricted, that estimate is

\[
|\log w_\tau(h)-\log w_\tau(h_0)|
\le\frac{e^{|\tau|B}-1}{2B}\|h-h_0\|_1.
\tag{2}
\]

For clarity, (2) is a ratio estimate for the actual initial density, not a bound using the full fermion trace. The relative operator \(U(s)=e^{s\eta q(h)}e^{-s\eta q(h_0)}\), with \(\eta=\pm1\), obeys \(U'=UK\), where

\[
K(s)=\eta q(e^{s\eta h_0}(h-h_0)e^{-s\eta h_0}),
\qquad
\|K(s)\|\le\tfrac12e^{2sB}\|h-h_0\|_1.
\]

Gronwall bounds both \(U\) and its inverse, and applying them to every initial vector proves (2). Thus only the bounded one-particle reference norm enters, not its extensive many-body norm.

The transport argument uses (2) to extend \(f_\tau\) from a bounded matrix region to a globally Lipschitz scalar potential in the sum of matrix trace norms. A bounded-drift Gaussian coupling then controls the auxiliary normalized measure. Equality of the extension and the actual potential on a set of auxiliary probability at least one half gives a comparison of normalized measures. We use its proved consequence below.

Adjoin independent Gaussian scalar centers to all nine matrices, as in that proof. The physical fermions remain in the traceless adjoint representation, and \(F,V_B,w_\tau\) are independent of the centers. Let

\[
X_I^0=X_I-\frac{\operatorname{Tr}X_I}{N}1,
\qquad r^2=\sum_I\operatorname{Tr}(X_I^0)^2,
\qquad M=\max_I\|X_I\|_{\rm op},
\qquad u=\sqrt\omega M.
\]

The normalized transport comparison and Gaussian net bound imply

\[
\boxed{\quad
\mathbb P_{\nu_\tau}(u>s)
\le36e^{-(s-1/2)^2/4},
\qquad s\ge7,\quad |\tau|\le\sqrt\omega/144.
\quad}
\tag{3}
\]

Indeed, the auxiliary matrix tuple differs from a Gaussian tuple in each operator norm by less than \(1/(2\sqrt\omega)\), the actual normalized measure is bounded by twice the auxiliary one, and the Gaussian net tail is at most \(18e^{-v^2/4}\) for dimensionless \(v\ge6\), uniformly for \(N\ge2\). This supplies every fixed exponential spectral moment needed below.

## Singlet score

Let \(G_a\) be the total Hermitian gauge generators, and write \(B(v)=\sum_{I,a}v_I^aB_{Ia}\) for a real coordinate direction \(v\). Define the anti-Hermitian quadratic fermion operators

\[
K_a(v)=[G_a,B(v)].
\]

Gauge covariance and the adjoint Casimir in the specified normalization imply

\[
\sum_a[G_a,K_a(v)]=2N B(v),
\qquad G_a\rho_*=\rho_*G_a=0.
\tag{W1}
\]

Three estimates turn this Ward identity into a normalized score bound.

### Color row

The [fundamental insertion estimate](quartic-tilt-bound.md#fundamental-insertion) gives

\[
\|D_I\|,\ \|D_I^{\mathsf T}\|\le b,
\qquad D_I=\sum_a t^a\otimes B_{Ia},
\qquad b=10(N-1).
\]

Here \(\mathsf T\) acts only on the fundamental color factor. Put \(V_I=\sum_av_I^at^a\). Gauge covariance gives

\[
\sum_a t^a\otimes K_a(v)=\sum_I[V_I,D_I].
\]

For one Hermitian color matrix \(V\), the entrywise Hilbert-space norm of \(DV\) is at most \(\|D\|\|V\|_{\rm HS}\), whereas that of \(VD\) is at most \(\|D^{\mathsf T}\|\|V\|_{\rm HS}\), by transposing the color entries. Equivalently, these assertions are operator bounds on the partial color trace of the respective squared norms. The triangle inequality, followed by Cauchy–Schwarz over the nine spatial indices, proves

\[
\left\|\sum_aK_a(v)^*K_a(v)\right\|^{1/2}
\le6b|v|=60(N-1)|v|.
\tag{W2}
\]

The same row bound with \(K_a(v)K_a(v)^*\) holds because every \(K_a(v)\) is anti-Hermitian. The argument uses both representation bounds on \(D_I\); it does not claim that a general partial transpose preserves operator norm.

### Quadratic Clifford conjugation

On homogeneous quadratic Clifford operators, the map induced by a complex linear change of Majoranas \(c\mapsto Sc\) has completely bounded norm at most \(4\|S\|^2\). Here completely bounded means that the same bound holds with an arbitrary matrix-valued spectator factor, including rectangular row and column arrays of operators.

To verify this, first take a real contraction \(T\). Complete it to a real orthogonal matrix on the system plus an auxiliary Majorana space. The corresponding Clifford unitary, followed by the normalized trace over the auxiliary space, defines a unital completely positive map. On antisymmetric homogeneous degree-two expressions it acts exactly as \(\bigwedge^2T\); the auxiliary contractions contribute only symmetric scalar coefficients, which cancel against antisymmetry. Thus this degree-two map has completely bounded norm at most one. Scaling gives the bound \(\|T\|^2\) for arbitrary real \(T\).

For complex \(S\), let \(T_\theta=\operatorname{Re}(e^{i\theta}S)\). Then \(\|T_\theta\|\le\|S\|\), and Fourier extraction of the homogeneous quadratic term gives

\[
\bigwedge^2S
=4\int_0^{2\pi}e^{-2i\theta}
\bigwedge^2T_\theta\,\frac{d\theta}{2\pi}.
\]

This proves the asserted factor four. In particular, since conjugation by \(e^{sF}\) transforms Majoranas by \(e^{-sh}\),

\[
\|\operatorname{Ad}_{e^{sF}}\|_{{\rm cb},\,\mathrm{degree}\,2}
\le4e^{2|s|\|h\|}.
\tag{W3}
\]

Only the quadratic subspace is being bounded; no dimension-independent assertion is made for conjugation on the full Clifford algebra.

### Ward normalization

Set \(E_s=e^{-s\tau F}\). Duhamel differentiation and (W1) give

\[
D_vw_\tau
=-\frac{\tau}{2N}\sum_a\int_0^1
\operatorname{Tr}\bigl(\rho_*E_s[G_a,K_a(v)]E_{1-s}\bigr)\,ds.
\]

Move the outer gauge commutator onto the exponentials, using \(G_a\rho_*=\rho_*G_a=0\), and then use

\[
[G_a,E_s]
=-\tau\int_0^sE_uK_a(x)E_{s-u}\,du.
\]

The result is

\[
\begin{aligned}
D_vw_\tau=-\frac{\tau^2}{2N}\sum_a\Bigg[&
\int_0^1\!ds\int_0^s\!du\,
\operatorname{Tr}(\rho_*E_uK_a(x)E_{s-u}K_a(v)E_{1-s})\\
&+\int_0^1\!ds\int_0^{1-s}\!du\,
\operatorname{Tr}(\rho_*E_sK_a(v)E_uK_a(x)E_{1-s-u})
\Bigg].
\end{aligned}
\tag{W4}
\]

The two integration triangles have total area one. Every word in (W4) can be rewritten against the normalized positive midpoint density

\[
\rho_{\tau,x}=w_\tau(x)^{-1}E_{1/2}\rho_*E_{1/2}.
\]

For example, if \(a+b+c=1\), then

\[
\frac{\operatorname{Tr}(\rho_*E_aKE_bLE_c)}{w_\tau}
=\operatorname{Tr}\left[
\rho_{\tau,x}
\operatorname{Ad}_{E_{a-1/2}}(K)
\operatorname{Ad}_{E_{a+b-1/2}}(L)
\right].
\tag{W5}
\]

Both conjugation parameters have modulus at most \(1/2\). Operator row-column Cauchy–Schwarz, (W2), and the amplified bound (W3) therefore bound either summed normalized integrand in (W4) by

\[
16e^{2|\tau|\|h\|}
[60(N-1)]^2 r|v|.
\]

The midpoint density is positive and has trace one; no cyclic trace inequality with a noncommuting singlet projection is needed. Combining this bound with the triangle area and \((N-1)^2/N\le N\) proves

\[
\boxed{\quad
\|\nabla f_\tau(X)\|_2
\le28800N\tau^2r\,e^{2|\tau|\|h(X)\|}
\le28800N\tau^2r\,e^{36|\tau|M}.
\quad}
\tag{W6}
\]

This estimate applies to every initial density supported on fermion singlets. The Ward identity supplies the second factor of \(\tau\), and quadratic Clifford conjugation controls the intermediate exponentials relative to the actual pointwise weight.

## Pure Gaussian score

For the sharper pure-vacuum constant, specialize to \(\rho_*=|0_J\rangle\langle0_J|\). Let \(P\) denote its generalized one-particle covariance projector, distinct from the many-body singlet projection. The determinant identity in [correlated control](correlated-control.md#uniform-yukawa-gain) gives

\[
f_\tau(h)=\frac12\operatorname{Tr}_{\operatorname{ran}P}\log C(h),
\qquad C(h)=Pe^{-\tau h}P\big|_{\operatorname{ran}P}.
\tag{4}
\]

One can fix the projector convention directly from the squared trace-product identity in [Klich, equation (37)](https://arxiv.org/html/1403.7824v2#S4). Set \(h_0=1-2P\) and normalize \(e^{-\beta q(h_0)}\) by its trace. Squaring the expectation of \(e^{-\tau q(h)}\) gives

\[
\frac{\det(1+e^{-\beta h_0}e^{-\tau h})}
{\det(1+e^{-\beta h_0})}
=\det(1-n_\beta+n_\beta e^{-\tau h}),
\qquad n_\beta=(1+e^{\beta h_0})^{-1}.
\]

As \(\beta\to\infty\), \(n_\beta\to P\) and the fermion density tends to the chosen pure Gaussian vacuum. The limiting determinant is that of the positive compression \(C(h)\); its positive square root gives (4). This derivation fixes the occupation-projector convention without importing a thermal-sign convention from another formula.

For Hermitian \(h\) with \(\|h\|\le H\), the compression is strictly positive and \(\|C^{-1}\|\le e^{|\tau|H}\). Duhamel differentiation, the ideal property of Schatten norms, and \(\|AB\|_1\le\|A\|_2\|B\|_2\) give, for Hermitian directions \(k,\ell\),

\[
\begin{aligned}
\|DC(h)[k]\|_2
&\le|\tau|e^{|\tau|H}\|k\|_2,\\
\|D^2C(h)[k,\ell]\|_1
&\le\tau^2e^{|\tau|H}\|k\|_2\|\ell\|_2.
\end{aligned}
\tag{5}
\]

The second derivative has two ordered integrals over a simplex of area \(1/2\), so no additional combinatorial factor is needed. Differentiating \(\operatorname{Tr}\log C\), then using (5), yields

\[
\begin{aligned}
|D^2 f_\tau(h)[k,\ell]|
&\le\frac{\tau^2}{2}
\left(e^{2|\tau|H}+e^{4|\tau|H}\right)
\|k\|_2\|\ell\|_2\\
&\le\tau^2e^{4|\tau|H}\|k\|_2\|\ell\|_2.
\end{aligned}
\tag{6}
\]

This is a local estimate retaining its explicit exponential dependence on \(H\). It is compatible with the unbounded spatial Hessian found in the \(SU(2)\) example.

For each physical coordinate direction, \(Df_\tau(0)[k]=-\tfrac\tau2\operatorname{Tr}(Pk)=0\), because the adjoint-color coefficient has zero trace. Integrating (6) along the segment from zero to \(h(X)\), and using

\[
\|h(X)\|_2^2=32Nr^2,
\qquad
\|h(\delta X)\|_2^2\le32N\sum_I\|\delta X_I\|_{\rm HS}^2,
\qquad
\|h(X)\|\le18M,
\]

proves the score bound

\[
\boxed{\quad
\|\nabla f_\tau(X)\|_2
\le32N\tau^2r\,e^{72|\tau|M}.
\quad}
\tag{7}
\]

The gradient here is taken in the full Hermitian coordinates; its scalar-center components vanish.

## Gaussian Poisson identity

Use the Gaussian generator

\[
\mathcal L=\frac1{2N\omega}\Delta-x\cdot\nabla,
\qquad Q(X)=\frac14V_B(X)+\frac N\omega r^2.
\]

The exact identities \(\Delta V_B=16N^2r^2\), \(x\cdot\nabla V_B=4V_B\), and \(\Delta r^2=18d\) give

\[
-\mathcal LQ=V_B-\frac{9d}{\omega^2}.
\tag{8}
\]

These Laplacians may be computed in the full matrix space: all derivatives in the added scalar directions vanish. Gaussian integration by parts against \(w_\tau\), followed by division by its actual normalization, now gives the exact identity

\[
\boxed{\quad
\mathbb E_{\nu_\tau}V_B-\frac{9d}{\omega^2}
=\frac1{2N\omega}
\mathbb E_{\nu_\tau}[\nabla Q\cdot\nabla f_\tau].
\quad}
\tag{9}
\]

At fixed \(N,\tau\), the original matrix exponential and its spatial derivatives grow at most as a polynomial times \(e^{C_{N,\tau}|x|}\). Gaussian decay therefore justifies the integrations by parts directly; no rank-uniform domination is assumed in this justification.

For the full potential,

\[
\nabla_{X_I}V_B=N\sum_J[X_J,[X_J,X_I]].
\]

The Hilbert–Schmidt commutator bound gives \(\|\nabla V_B\|_2\le36NM^2r\), using \(36\) in place of the slightly sharper \(32\). Consequently,

\[
\|\nabla Q\|_2\le N(9M^2+2/\omega)r,
\qquad
r^2\le\sum_I\operatorname{Tr}X_I^2\le9NM^2.
\tag{10}
\]

Combining (7), (9), and (10) yields

\[
\left|\mathbb E_{\nu_\tau}V_B-\frac{9d}{\omega^2}\right|
\le\frac{144N^2\tau^2}{\omega^3}
\mathbb E_{\nu_\tau}\left[u^2(9u^2+2)e^{u/2}\right],
\quad |\tau|\le\sqrt\omega/144.
\tag{11}
\]

Thus the needed estimate is a normalized spectral moment, rather than a normalized interleaved fermion trace.

## Explicit constant

Set \(A(s)=s^2(9s^2+2)e^{s/2}\). This function is increasing on the nonnegative half-line, and for \(s\ge7\), \(A'(s)\le10s^4e^{s/2}\). Equation (3) gives

\[
\begin{aligned}
\mathbb E_{\nu_\tau}A(u)
&\le A(7)+36\int_7^\infty A'(s)e^{-(s-1/2)^2/4}\,ds\\
&\le A(7)+360e^{17/16}
\int_0^\infty s^4e^{-s^2/8}\,ds\\
&<10^6.
\end{aligned}
\tag{12}
\]

The second line uses \(s/2-(s-1/2)^2/4\le17/16-s^2/8\). To check the last line without numerical integration, use \(A(7)=21707e^{7/2}<21707\cdot34\), \(e^{17/16}<3\), and \(\int_0^\infty s^4e^{-s^2/8}ds=48\sqrt{2\pi}<121\). Finally \(N^2\le4d/3\). Substituting (12) into (11) proves the pure-vacuum case of (1).

For an arbitrary initial singlet density, use (W6) instead of (7) in the same Poisson identity. Its prefactor is \(28800/32=900\) times larger, while its exponential factor is smaller. The same moment bound (12) therefore gives a constant \(900\cdot192\cdot10^6<2\cdot10^{11}\), proving the general case of (1).

## Full mixed-state estimate

For the complete initial fermion-singlet mixture, write \(L_N(\tau)=\log(Z_\tau/M_N)\) when \(Z_\tau\) is defined with the unnormalized projection \(P_s\), as in [Gram entropy](gram-entropy.md). This is the same logarithm as the unit-trace convention used above. The existing entropy, kinetic, radius, and Yukawa identities, together with (1), give, for \(0\le\tau\le\sqrt\omega/144\),

\[
\boxed{\begin{aligned}
S(\rho_\tau)
&\ge\log M_N-\frac{60\tau^2d}{\omega},\\
\langle H_{N,m}\rangle_{\rho_\tau}
&\le d\,c_m(\omega)+C^{\rm mix}_{m,\omega}d\tau^2
-\left(1+\frac{\tau\omega}{4}\right)L_N'(\tau),\\
c_m(\omega)
&=\frac94\left(\omega+\frac{m^2}{\omega}\right)
+\frac9{\omega^2},\\
C^{\rm mix}_{m,\omega}
&=30(1+e)+\frac{60m^2}{\omega^2}
+\frac{2\cdot10^{11}}{\omega^3}.
\end{aligned}}
\tag{M1}
\]

In deriving the energy bound, the exact regulator increment is \(m^2\tau L_N'(\tau)/(4\omega)\), bounded by \(60m^2d\tau^2/\omega^2\) using \(0\le L_N'(\tau)\le240\tau d/\omega\). The negative kinetic derivative term is retained. Equation (M1) controls the normalized full mixed family at a fixed tilt independent of rank. An extensive finite-tilt lower bound on \(L_N'\) has not been established here, so a strict energy improvement is not inferred for this mixture.

Two subsequent constructions establish strict mixed-state energy improvements for different families. The [single-matrix orbital argument](mixed-yukawa-gain.md) proves its own finite-tilt Yukawa lower bound, and the [momentum-unitary construction](unitary-momentum-trial.md) preserves the entropy \(\log M_N\) exactly while lowering the Gaussian energy. Neither result is a lower bound on the original full nine-matrix exponential normalization \(L_N'\) in (M1).

There is nevertheless an actual spectral-count consequence that does not require every tilted vector to have small energy. Put \(B=c_m(\omega)+C^{\rm mix}_{m,\omega}\tau^2\). The Gram estimate gives \(\|\rho_\tau\|_{\rm op}\le e^{60\tau^2d/\omega}/M_N\). The established [positivity of \(H_{N,m}\)](operator-audit.md#positivity), together with (M1), implies for every \(u>B\),

\[
\operatorname{Tr}\bigl(\rho_\tau\mathbf1_{[0,du]}(H_{N,m})\bigr)
\ge1-\frac Bu.
\]

Bounding this trace by \(\|\rho_\tau\|_{\rm op}\) times the spectral rank proves

\[
\boxed{\quad
\operatorname{rank}\mathbf1_{[0,du]}(H_{N,m})
\ge\left(1-\frac Bu\right)M_Ne^{-60\tau^2d/\omega}.
\quad}
\tag{M2}
\]

For the regulated operator this rank is finite. With the established \(\log M_N\ge(7/4-o(1))N^2\), (M2) retains an exponential spectral count at the positive threshold \(u\). It does not move that threshold to zero.

## Strict pure-state improvement

The pure-state kinetic bound, regulator increment, and finite-parameter Yukawa gain in [correlated control](correlated-control.md) combine with (1). Define

\[
\begin{aligned}
c_m(\omega)&=\frac94\left(\omega+\frac{m^2}{\omega}\right)
+\frac9{\omega^2},\\
C_{m,\omega}&=30(1+e)+\frac{18m^2}{\omega^2}
+\frac{2\cdot10^8}{\omega^3}.
\end{aligned}
\]

For \(0<\tau\le\sqrt\omega/5000\), the regulator bound is at most \(18dm^2\tau^2/\omega^2\), and the Yukawa expectation is at most \(-2d\tau/\omega\). Hence

\[
\boxed{\quad
\langle H_{N,m}\rangle_\tau
\le d\,c_m(\omega)-\frac{2d\tau}{\omega}
+C_{m,\omega}d\tau^2.
\quad}
\tag{13}
\]

In particular, every fixed choice

\[
0<\tau\le\min\left\{
\frac{\sqrt\omega}{5000},\frac1{\omega C_{m,\omega}}
\right\}
\]

gives the rank-uniform strict improvement

\[
\langle H_{N,m}\rangle_\tau
\le d\,c_m(\omega)-\frac{d\tau}{\omega}.
\tag{14}
\]

For a prescribed bounded mass interval, replacing \(m\) in \(C_{m,\omega}\) by its upper endpoint makes the same tilt work uniformly throughout that interval. This is a finite-parameter improvement for the full nine-matrix correlated trial state. Its small numerical size and positive reference energy do not imply a vanishing energy threshold, a low-energy entropy law, or any of the full thermal limits requested in the problem.
