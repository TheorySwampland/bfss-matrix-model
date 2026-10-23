# Single-supercharge tube localization

The ordinary heat trace of one actual positive angular supercharge square reduces to a family of gauge-invariant Dirichlet restrictions near commuting orbits. The family has only \(y^{O(N)}\) members and includes every commuting collision stratum. The localization error is \(O(y^{-2+1/8748})\), uniformly in rank. Every local operator retains the whole original Dirac square; no normal zero-point energy is subtracted.

The reduction has two parts. Positivity of the single square permits low-energy spectral compression into a shrinking neighborhood of the full commuting cone. A quotient-space partition then resolves that neighborhood into only \(C^N y^{(9N-10)/17496}\) orbit neighborhoods. The actual high-energy heat tail is bounded separately by \(e^{C_I N^2}\). A uniform heat estimate for the remaining local restrictions is still needed; no oscillator replacement or angular heat-bound closure is asserted.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. Inputs are the individual physical supercharge identities in [polar supercharge form](polar-supercharge-form.md), the finite-matrix commuting approximation recorded in [commuting probe reduction](commuting-probe-reduction.md#geometric-field), and the collision-inclusive spectral-localization architecture in [angular cluster localization](angular-cluster-localization.md). The quotient net and the partition below are constructed directly, without a minimum joint gap.

## Single positive square

Fix \(N\ge2\), a spinor index \(\alpha\), and \(y\ge1\). Write

\[
d=N^2-1,\qquad n=9d,\qquad
c=(2N)^{-1/2},\qquad r=\sqrt{2N}\,y,
\qquad q_n=\frac{(n-1)(n-3)}4.
\tag{1}
\]

The physical angular Hilbert space is

\[
\mathscr H_{\rm ang,N}
=\left[L^2(S^{n-1})\otimes\mathscr F_N\right]^{SU(N)}.
\]

Suppress \(\alpha\) temporarily. On this space use the actual angular supercharge

\[
A=A_{\rm kin}+L,\qquad
P_\alpha(y):=A_\alpha(y)^2\succeq0,
\]

and the scalar angular kinetic operator

\[
K
=\frac{-\Delta_S+q_n}{4N^2y^2}
=\frac{c^2}{r^2}(-\Delta_S+q_n).
\tag{2}
\]

The physical square and Gauss identities give, for each spinor index separately,

\[
\begin{aligned}
K&=A_{\rm kin}^2+\frac{ic}{r}UA_{\rm kin},\\
P_\alpha&=A_{\rm kin}^2+V+F+\frac{2ic}{r}UL,\\
L^2&=V,\qquad U^2=1,\qquad
\{U,A_{\rm kin}\}=\{U,L\}=0.
\end{aligned}
\tag{3}
\]

Here \(V\) is the full quartic BFSS multiplication potential, and \(F\) is the original Yukawa multiplication operator. In particular,

\[
\|F(X)\|\le f_Nr,\qquad
f_N=\sqrt{32Nd},\qquad
f_Nr=8N\sqrt d\,y\le8N^2y.
\tag{4}
\]

Two consequences of (3) will be used:

\[
\boxed{
P_\alpha\succeq\frac13K-f_Nr,
\qquad
V\preceq2P_\alpha+2f_Nr+\frac{4c^2}{r^2}.
}
\tag{5}
\]

For the first inequality, on a normalized angular vector put \(a=\|A_{\rm kin}\psi\|^2\) and \(k=\langle K\rangle_\psi\). Then

\[
k\le a+\frac cr\sqrt a
\le2a+\frac{c^2}{4r^2}.
\]

Also \(V-2c\sqrt V/r\ge-c^2/r^2\), so

\[
\langle P_\alpha\rangle_\psi
\ge\frac k2-\frac{9c^2}{8r^2}-f_Nr
\ge\frac k3-f_Nr.
\]

The last step uses \(K\succeq q_nc^2/r^2\) and \(q_n\ge156\). For the second inequality in (5), use

\[
V-\frac{2c}{r}\sqrt V
\ge\frac V2-\frac{2c^2}{r^2}
\]

and drop the nonnegative \(A_{\rm kin}^2\). These are form inequalities on the physical angular space. No averaging over \(\alpha\) is necessary.

## Uniform rough counting

Let

\[
\mathcal N_\alpha(E;y)
=\operatorname{Tr}_{\rm ang}
\mathbf1_{[0,E]}(P_\alpha(y)).
\]

The fermion Hilbert space has dimension \(2^{8d}\). The scalar spherical harmonics of degree \(l\) have eigenvalue \(l(l+n-2)\), with multiplicity \(h_{n,l}\). Min-max applied to (5), followed only here by enlargement from the singlet space to the full angular and fermion space, gives

\[
\mathcal N_\alpha(E;y)
\le2^{8d}
\sum_{\substack{l\ge0:\\
[l(l+n-2)+q_n]/(4N^2y^2)
\le3(E+f_Nr)}}h_{n,l}.
\tag{6}
\]

For \(E=N^2e\), the displayed constraint implies

\[
l\le C N^2y\sqrt{e+y}.
\]

The cumulative harmonic multiplicity satisfies

\[
\sum_{l=0}^Lh_{n,l}
=\binom{L+n-1}{n-1}+\binom{L+n-2}{n-1}
\le2\binom{L+n}{n}
\le2\left[\mathrm e\left(1+\frac Ln\right)\right]^n.
\]

Since \(n\) is bounded above and below by fixed positive multiples of \(N^2\), (6) yields

\[
\boxed{
\mathcal N_\alpha(N^2e;y)
\le e^{CN^2}(1+y)^{3n/2}(1+e)^{n/2},
\qquad e\ge0,\quad y\ge1.
}
\tag{7}
\]

The constant has no \(N^2\log N\) contribution. For every compact positive inverse-temperature interval \(J\), integration of the counting function proves

\[
\boxed{
Z_\alpha(\beta,y)
:=\operatorname{Tr}_{\rm ang}e^{-\beta P_\alpha(y)}
\le e^{C_JN^2}(1+y)^{3n/2},
\qquad \beta\in J.
}
\tag{8}
\]

Indeed,

\[
Z_\alpha
=\beta N^2\int_0^\infty
e^{-\beta N^2e}\mathcal N_\alpha(N^2e;y)\,de.
\]

The factor \((1+e)^{n/2}e^{-\beta N^2e/2}\) is bounded by \(e^{C_JN^2}\), because \(n/(2N^2)\le9/2\). The remaining integral is elementary. This rough bound has an extensive power of \(y\); it is used only to control the high-energy tail.

## Low-spectrum distance compression

Let \(\mathcal M\subset\mathfrak{su}(N)_{\rm Herm}^{\,9}\) be the cone of commuting traceless Hermitian tuples, with the Euclidean Hilbert–Schmidt metric. On the unit sphere put

\[
d_{\mathcal M}(\omega)=\operatorname{dist}(\omega,\mathcal M),
\qquad
a_0=\frac1{13122}.
\]

The recorded finite-matrix approximation gives

\[
\boxed{
d_{\mathcal M}(\omega)^2
\le4096\left(\frac{V(\sqrt{2N}\,y\omega)}{N^2y^4}\right)^{a_0}.
}
\tag{9}
\]

This applies to the full commuting cone, including all singular strata. If

\[
\Pi_e=\mathbf1_{[0,N^2e]}(P_\alpha(y)),
\]

then every normalized vector in its range satisfies, by (5),

\[
\frac{\langle V\rangle}{N^2}
\le2e+16y+\frac1{N^4y^2}.
\]

Using concavity of \(x^{a_0}\) in (9), for every such vector and hence as an operator compression,

\[
\boxed{
\Pi_e d_{\mathcal M}^2\Pi_e
\preceq
4096\left(
\frac{2e+16y+N^{-4}y^{-2}}{y^4}
\right)^{a_0}\Pi_e.
}
\tag{10}
\]

Fix \(I=[\beta_0,\beta_1]\subset(0,\infty)\), and choose the low-energy threshold

\[
E_0(y)=N^2e_0(y),\qquad
e_0(y)=\frac{32}{\beta_0}\log(\mathrm e+y).
\tag{11}
\]

For \(y\ge1\), the numerator in (10) is at most \(C_Iy\). Thus, with

\[
\gamma=3a_0=\frac1{4374},
\]

there is \(C_{\rm dist,I}\), independent of \(N,\alpha,y\), such that

\[
\boxed{
\Pi_{e_0}d_{\mathcal M}^2\Pi_{e_0}
\preceq C_{\rm dist,I}y^{-\gamma}\Pi_{e_0}.
}
\tag{12}
\]

The inequality controls the entire low spectral subspace, not only individual eigenvectors or one Gibbs density.

## Commuting quotient metric

Let

\[
\mathcal S=\mathcal M\cap S^{n-1},
\qquad k=9(N-1).
\]

A commuting tuple is simultaneously diagonalizable. Its joint diagonal entries are vectors \(c_a\in\mathbb R^9\) satisfying

\[
\sum_{a=1}^Nc_a=0,\qquad
\sum_{a=1}^N|c_a|^2=1.
\]

They form a sphere \(S^{k-1}\) in the centered Cartan tuple space. For two such diagonal tuples \(C,D\), their gauge-orbit distance is exactly

\[
\boxed{
d_{\rm orb}(C,D)^2
:=\min_{U\in SU(N)}\sum_i\|C_i-UD_iU^\dagger\|_{\rm HS}^2
=\min_{\pi\in S_N}\sum_a|c_a-d_{\pi(a)}|^2.
}
\tag{13}
\]

To prove this, expand the squared distance as

\[
2-2\sum_{a,b}|U_{ab}|^2\,c_a\cdot d_b.
\]

The matrix \((|U_{ab}|^2)\) is bistochastic. The maximum of the displayed linear pairing over all bistochastic matrices occurs at a permutation matrix, and permutation matrices are unitary. Its determinant can be corrected to one by a diagonal phase that leaves conjugation of \(D\) unchanged. Thus enlarging from unistochastic to bistochastic matrices changes neither optimum, proving (13).

Consequently \(\mathcal S/SU(N)\) is isometric to \(S^{k-1}/S_N\), including every collided configuration. No choice of regular eigenvectors or labeling near a collision is used.

## Quotient net and local packing

For \(0<\delta\le1\), choose a maximal \(\delta\)-separated net of \(\mathcal S/SU(N)\), and representatives \(C_1,\ldots,C_m\in\mathcal S\). It is a \(\delta\)-cover. Arbitrary centered diagonal representatives are also \(\delta\)-separated in Euclidean distance, because Euclidean distance is at least the minimum-permutation distance.

The disjoint Euclidean balls of radius \(\delta/2\) around these representatives lie in the Cartan annulus with radii \(1\pm\delta/2\). Volume comparison gives

\[
m
\le2k(2+\delta)^{k-1}\delta^{-(k-1)}
\le6^k\delta^{-(k-1)}.
\tag{14}
\]

There is also a local packing bound. For centers whose quotient distance from a fixed \(C\in\mathcal S\) is at most \(R\delta\), choose permutations aligning their representatives with \(C\). The resulting representatives remain pairwise \(\delta\)-separated and lie in a Euclidean ball of radius \(R\delta\). Therefore

\[
\boxed{
\#\{j:d_{\rm orb}(C_j,C)\le R\delta\}
\le(1+2R)^k.
}
\tag{15}
\]

The count depends on the Cartan dimension \(k\), not on the gauge-orbit dimension.

To pass from the cone tube to \(\mathcal S\), let \(|\omega|=1\) and let \(C\) be any nearest commuting cone point. Radial stationarity in the cone gives

\[
\langle\omega,C\rangle=|C|^2,\qquad
d_{\mathcal M}(\omega)^2=1-|C|^2.
\]

If \(d_{\mathcal M}(\omega)<1\), then \(\widehat C=C/|C|\in\mathcal S\), and

\[
\boxed{
|\omega-\widehat C|^2
=2\left(1-\sqrt{1-d_{\mathcal M}(\omega)^2}\right)
\le2d_{\mathcal M}(\omega)^2.
}
\tag{16}
\]

In particular, \(d_{\mathcal M}\le2\delta\) implies distance less than \(3\delta\) from \(\mathcal S\). This requires neither uniqueness of the nearest point nor regularity of its stratum.

## Invariant power-bump partition

Assume \(0<\delta\le1/16\). In the ambient tuple space, let

\[
d_j(X)=\operatorname{dist}(X,SU(N)\cdot C_j),
\qquad d_{\mathcal S}(X)=\operatorname{dist}(X,\mathcal S).
\]

These functions are gauge invariant and one-Lipschitz. Convolve them with a smooth radial probability kernel supported in a ball of radius \(\delta/16\). Denote the resulting smooth functions by \(\widetilde d_j,\widetilde d_{\mathcal S}\). Orthogonal invariance of the kernel preserves gauge invariance, and

\[
|\widetilde d-d|\le\delta/16,\qquad
|\nabla\widetilde d|\le1.
\tag{17}
\]

Choose a smooth rounded positive-part function \(h_\delta\) such that

\[
h_\delta(t)=0\quad(t\le0),\qquad
0\le h_\delta'(t)\le1,\qquad
t-\delta/16\le h_\delta(t)\le t
\quad(t\ge\delta/16).
\]

Put

\[
b_j=h_\delta(8\delta-\widetilde d_j),\qquad
\chi_j=\frac{b_j^k}{\left(\sum_l b_l^{2k}\right)^{1/2}}.
\tag{18}
\]

On \(d_{\mathcal S}(X)<4\delta\), a nearest point of \(\mathcal S\), followed by the net cover, gives some \(d_j(X)<5\delta\). Equations (17)–(18) then give \(\max_jb_j\ge\delta\), so the denominator is nonzero there.

If \(b_j(X)>0\), then \(d_j(X)<9\delta\). Choose a nearest \(C\in\mathcal S\) to \(X\). For \(d_{\mathcal S}(X)<4\delta\), every active center has quotient distance less than \(13\delta\) from \(C\). By (15), at most \(27^k\) bumps are active at \(X\).

Differentiating the normalized vector in (18) and dropping a nonnegative square gives

\[
\begin{aligned}
\sum_j|\nabla\chi_j|^2
&\le
\frac{\sum_j|\nabla(b_j^k)|^2}{\sum_jb_j^{2k}}\\
&\le
k^2\frac{\sum_jb_j^{2k-2}}{\sum_jb_j^{2k}}\\
&\le
k^2(27^k)^{1/k}
\left(\sum_jb_j^{2k}\right)^{-1/k}
\le\frac{27k^2}{\delta^2}.
\end{aligned}
\tag{19}
\]

The third line is Hölder's inequality, and the last line uses \(\max b_j\ge\delta\). This is the reason for taking the power \(k\): the exponential overlap becomes a fixed constant in the derivative estimate.

Choose a smooth angle \(\vartheta(X)\), depending only on \(\widetilde d_{\mathcal S}(X)/\delta\), with

\[
\vartheta=0\ \text{when }\widetilde d_{\mathcal S}\le13\delta/4,
\qquad
\vartheta=\pi/2\ \text{when }\widetilde d_{\mathcal S}\ge15\delta/4,
\qquad
|\nabla\vartheta|\le C/\delta.
\]

Define

\[
\zeta_j=\cos\vartheta\,\chi_j\quad(1\le j\le m),
\qquad
\zeta_0=\sin\vartheta.
\tag{20}
\]

The near functions are extended by zero outside \(d_{\mathcal S}<4\delta\). They are smooth because \(\cos\vartheta\) vanishes before that boundary. Restricted to the angular unit sphere, they satisfy

\[
\boxed{
\begin{gathered}
\sum_{j=0}^m\zeta_j^2=1,\qquad
\sum_{j=0}^m|\nabla_S\zeta_j|^2
\le\frac{Ck^2}{\delta^2},\\
\zeta_0=0\quad\text{if }d_{\mathcal M}\le2\delta,\qquad
\operatorname{supp}\zeta_j\subset\{d_j\le9\delta\}
\quad(j\ge1).
\end{gathered}
}
\tag{21}
\]

For the derivative bound, the cross terms vanish because \(\sum_j\chi_j\nabla\chi_j=0\). The exterior-vanishing assertion follows from (16), the smoothing error in (17), and \(2\sqrt2+1/16<13/4\). Every cutoff is gauge invariant and therefore preserves physical singlets.

## Exact Dirac IMS

The principal symbol of the actual angular supercharge is the tangential Clifford symbol. For a real smooth scalar angular function \(\zeta\),

\[
[A_\alpha,\zeta]
=-\frac{ic}{r}\gamma_{\alpha,\rm tan}\cdot\nabla_S\zeta,
\qquad
[A_\alpha,\zeta]^*[A_\alpha,\zeta]
=\frac1{4N^2y^2}|\nabla_S\zeta|^2.
\tag{22}
\]

The quadratic potential supercharge commutes with \(\zeta\). Hence the partition (21) gives the exact form identity

\[
\boxed{
\sum_{j=0}^m\|A_\alpha(\zeta_j\psi)\|^2
=\|A_\alpha\psi\|^2
+\frac1{4N^2y^2}
\int\left(\sum_{j=0}^m|\nabla_S\zeta_j|^2\right)|\psi|^2.
}
\tag{23}
\]

It follows that the total IMS error is at most

\[
\boxed{
\kappa_N(y,\delta)
\le\frac{Ck^2}{N^2y^2\delta^2}
\le\frac{C}{y^2\delta^2}.
}
\tag{24}
\]

For each \(j\ge1\), let

\[
\Omega_j=\{\omega\in S^{n-1}:d_j(\omega)<10\delta\},
\]

and let \(P_{\alpha,j}^D(y)\) be the physical Dirichlet form restriction of \(P_\alpha(y)\) to \(\Omega_j\): its closed form is the closure of \(\|A_\alpha\phi\|^2\) on smooth physical angular spinors compactly supported in \(\Omega_j\). The support margin in (21) ensures that \(\zeta_j\psi\) belongs to this form domain.

These local operators are nonnegative and have compact resolvent. Their entire original kinetic, potential, fermion, and connection content remains inside the same square. In particular, (23) introduces no loss proportional to a normal oscillator zero-point sum. The sets \(\Omega_j\) are invariant orbit neighborhoods; at a collided center they are not asserted to be smooth normal-coordinate charts.

## Compressed counting comparison

Let

\[
\Pi_0=\mathbf1_{[0,E_0(y)]}(P_\alpha(y)).
\]

From (12) and the exterior property in (21),

\[
\boxed{
\|\zeta_0\Pi_0\|^2
\le\eta(y,\delta)
:=\frac{C_{\rm dist,I}}{4\delta^2}y^{-\gamma}.
}
\tag{25}
\]

Suppose \(\eta<1\). On \(\operatorname{ran}\Pi_0\), the map

\[
\mathcal J_{\rm near}\psi=(\zeta_1\psi,\ldots,\zeta_m\psi)
\]

is injective and satisfies

\[
\|\mathcal J_{\rm near}\psi\|^2
\ge(1-\eta)\|\psi\|^2.
\]

For \(0\le E\le E_0(y)\) and \(\psi\in\operatorname{ran}\mathbf1_{[0,E]}(P_\alpha)\), positivity of the exterior square and (23) imply

\[
\sum_{j=1}^m\|A_\alpha(\zeta_j\psi)\|^2
\le(E+\kappa_N)\|\psi\|^2.
\]

Min-max on this linear image therefore gives

\[
\boxed{
\mathcal N_\alpha(E;y)
\le
\sum_{j=1}^m
\operatorname{Tr}
\mathbf1_{\left[0,\,(E+\kappa_N)/(1-\eta)\right]}
\left(P_{\alpha,j}^D(y)\right),
\qquad E\le E_0(y).
}
\tag{26}
\]

There is no additive negative-angular-energy remainder in (26), because the exterior operator is the positive single square \(P_\alpha\).

The exterior branch cannot be dropped in an unconditional IMS heat comparison. Its removal in (26) uses precisely the low-spectrum norm estimate (25). The actual high spectrum is handled separately below.

## Ordinary heat comparison

Let \(\lambda_l\) be the ordered eigenvalues of \(P_\alpha(y)\), and let \(\mu_l\) be the ordered union of the eigenvalues of the local direct sum \(\bigoplus_{j=1}^mP_{\alpha,j}^D(y)\). Equation (26) implies

\[
\mu_l\le\frac{\lambda_l+\kappa_N}{1-\eta}
\qquad\text{whenever }\lambda_l\le E_0(y).
\]

Consequently

\[
\boxed{
\operatorname{Tr}\left(
\Pi_0e^{-\beta P_\alpha(y)}
\right)
\le e^{\beta\kappa_N}
\sum_{j=1}^m
\operatorname{Tr}
e^{-\beta(1-\eta)P_{\alpha,j}^D(y)}.
}
\tag{27}
\]

For the actual high-energy tail, apply (8) at \(\beta/2\):

\[
\begin{aligned}
\operatorname{Tr}\left(
(1-\Pi_0)e^{-\beta P_\alpha(y)}
\right)
&\le e^{-\beta E_0(y)/2}Z_\alpha(\beta/2,y)\\
&\le e^{C_IN^2}
(1+y)^{3n/2}(\mathrm e+y)^{-16N^2}\\
&\le e^{C_IN^2},
\qquad \beta\in I.
\end{aligned}
\tag{28}
\]

Here \(3n/2\le(27/2)N^2<16N^2\), and the rough heat bound is used on the expanded positive interval containing \(\beta/2\). Combining (27) and (28) proves

\[
\boxed{
Z_\alpha(\beta,y)
\le e^{C_IN^2}
+e^{\beta\kappa_N(y,\delta)}
\sum_{j=1}^m
\operatorname{Tr}
e^{-\beta(1-\eta(y,\delta))P_{\alpha,j}^D(y)}.
}
\tag{29}
\]

All traces in (27)–(29) are ordinary positive heat traces on physical singlet spaces. The local inverse temperature is displayed explicitly.

## Shrinking tube scale

Choose \(D_I\ge1\) with \(D_I^2\ge C_{\rm dist,I}\), and set

\[
\boxed{
\delta(y)=D_Iy^{-\gamma/4}
=D_Iy^{-1/17496}.
}
\tag{30}
\]

For \(y\ge y_I\), with \(y_I\) fixed independently of rank and large enough that \(\delta(y)\le1/16\), equations (25) and (30) give

\[
\eta(y,\delta(y))
\le\frac14y^{-\gamma/2}
=\frac14y^{-1/8748}
\le\frac14.
\tag{31}
\]

The fourth root in (30) has a specific origin: the distance-squared compression is \(O(y^{-\gamma})\), and dividing by the tube radius squared leaves a norm defect \(O(y^{-\gamma/2})\).

The covering and localization costs become

\[
\boxed{
\begin{aligned}
m
&\le6^{9(N-1)}\delta(y)^{-(9N-10)}
\le e^{C_IN}\,
y^{(9N-10)/17496},\\
\kappa_N(y,\delta(y))
&\le C_Iy^{-2+1/8748}.
\end{aligned}
}
\tag{32}
\]

Thus the localization cost decays, while the total number of orbit neighborhoods has a rank-linear power of \(y\). All coincident-center patterns are already present in this cover. Neither the multiplicity nor the IMS error contains the gauge-orbit dimension, a minimum-gap denominator, or a repeated cluster-depth charge.

The bounded range \(1\le y<y_I\) requires no tube construction for a heat upper bound: (8) absorbs its entire contribution into \(e^{C_IN^2}\), after enlarging the constant.

## Remaining local heat estimate

The actual unresolved estimate is now localized. A sufficient statement would be that the Dirichlet restrictions constructed above obey, uniformly over their commuting orbit centers and all their collision types,

\[
\operatorname{Tr}
e^{-\beta'P_{\alpha,j}^D(y)}
\le e^{C_IN^2}(1+y)^{c_IN},
\qquad
\beta'\in[\beta_0/2,\beta_1],
\quad y\ge y_I.
\tag{33}
\]

If (33) were proved, (29)–(32) would give the desired global form

\[
\operatorname{Tr}_{\rm ang}e^{-\beta A_\alpha(y)^2}
\le e^{C'_IN^2}(1+y)^{c'_IN}.
\tag{34}
\]

Equation (33) is not established here. Each local restriction still contains the complete interacting normal dynamics and any unresolved internal block dynamics. The cover does not identify it with a product of harmonic oscillators, does not impose a balanced fast vacuum, and does not assert a uniform normal gap across collided centers.

The new result is the global reduction (29) with the costs (32). It supplies a collision-compatible, physical Dirac localization whose heat-counting complexity is already rank-linear in the radius exponent, while leaving the whole fast supersymmetric square available for the remaining local analysis.
