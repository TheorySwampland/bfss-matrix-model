# Interacting rank control

This note proves a rank comparison for the **actual interacting singlet Gibbs state** of [the problem](../input/problem.md). Removing \(k\) colors costs at most \(O_{m,I}(kN)\) in expected energy and boundary entropy, uniformly for fixed positive mass and inverse temperature in a compact interval. The reduced state is generally charged. Keeping that charge exactly gives the comparison (3), involving the charged multiplicity partition functions divided by representation dimension. Closing that charged-sector comparison, and then obtaining a comparison strong enough to force unique rank envelopes, remain open.

A second result shows that the one-matrix Gram witnesses in [cutoff-rank-comparison.md](cutoff-rank-comparison.md) lie in a Gibbs-negligible exceptional subspace at sufficiently small fixed mass. Consequently their worst-case norm distortion does not itself obstruct a comparison restricted to thermally relevant states. No planar limit, mass-removal limit, or low-temperature coefficient is inferred here.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read. The proof uses the established [finite-mass pressure estimate](pressure-limit.md), [uniform Galerkin theorem](planar-variational-route.md), and [multi-block entropy lower bound](multi-block-entropy.md). Independent calculations checked the radial moment argument, the Haar corner coefficients, the entropy decomposition, and the exceptional-sector deletion argument.

## Statement

Write

\[
H_{N,m}=T_N+V_N+F_N+M_N,\qquad
r^2=\sum_I\operatorname{Tr}X_I^2,\qquad
M_N=\frac{Nm^2}{2}r^2,
\]

\[
d=N^2-1,\qquad D=9d,\qquad
Q_N=T_N+\frac N2r^2-\frac D2.
\]

Here \(M_N\) denotes the mass potential only in this note. Fix \(m>0\), \(I=[\beta_0,\beta_1]\Subset(0,\infty)\), and let \(\rho_N=e^{-\beta H_{N,m}}/Z^s_{N,m}(\beta)\) on the complete singlet space, embedded by zero in the ambient Hilbert space. For \(n=N-k\ge2\), split the ambient bosonic and fermionic mode spaces into the embedded \(\mathfrak{su}(n)\) color space \(A\) and its orthogonal complement \(B\), and put \(\rho_A=\operatorname{Tr}_B\rho_N\), \(\rho_B=\operatorname{Tr}_A\rho_N\). The fermion tensor product uses a fixed ordering of complex fermion modes; the gauge transformations and states involved are even.

**Theorem.** There is a finite \(C_{m,I}\), independent of \(N,n,\beta\in I\), such that

\[
\langle r^4\rangle_{\rho_N}\le C_{m,I}N^2,
\qquad
\operatorname{Tr}\rho_AH_{n,m}
\le\operatorname{Tr}\rho_NH_{N,m}+C_{m,I}kN,
\tag{1}
\]

\[
S(\rho_B)\le C_{m,I}(N^2-n^2)\le2C_{m,I}kN.
\tag{2}
\]

In (1), \(H_{n,m}\) is the same polynomial Hamiltonian acting on the ambient rank-\(n\) space, before imposing its Gauss constraint. Decompose it under \(SU(n)\) as

\[
\mathcal H_n=\bigoplus_\lambda V_\lambda\otimes\mathcal M_\lambda,
\qquad
H_{n,m}=\bigoplus_\lambda 1_{V_\lambda}\otimes H_{n,m,\lambda},
\qquad
Z_{n,m,\lambda}^{\mathrm{mult}}(\beta)
=\operatorname{Tr}_{\mathcal M_\lambda}e^{-\beta H_{n,m,\lambda}}.
\]

Then

\[
\boxed{\quad
\log Z^s_{N,m}(\beta)
\le\sup_{\lambda:\,\mathcal M_\lambda\ne0}
\log\frac{Z_{n,m,\lambda}^{\mathrm{mult}}(\beta)}{\dim V_\lambda}
+C_{m,I}kN.
\quad}
\tag{3}
\]

The ambient regulated operator is bounded below and has finite heat trace by the oscillator comparison used in [pressure-limit.md](pressure-limit.md). Positivity \(H_{N,m}\ge0\) is used only on the original singlet space; no positivity of the charged rank-\(n\) operator is assumed.

## Gibbs moment

The established pressure bounds and convex secants give, on an enlarged compact interval containing \(I\),

\[
\langle H_{N,m}\rangle\le A N^2,
\qquad
\langle Q_N\rangle\le A_QN^2.
\tag{4}
\]

First obtain a second energy moment without squaring a form inequality. Set \(c=\min\{\beta_0/2,1\}\) and \(\delta=c/N^2\). Since \(H_{N,m}\ge0\) on singlets,

\[
\left\langle e^{\delta H_{N,m}}\right\rangle_\beta
=\frac{Z^s_{N,m}(\beta-\delta)}{Z^s_{N,m}(\beta)}
\le e^{Ac},
\qquad
\langle H_{N,m}^2\rangle_\beta
\le K_2N^4,
\quad K_2=4e^{Ac-2}/c^2.
\tag{5}
\]

The last inequality uses \(u^2\le4e^{u-2}\) for \(u\ge0\).

To control \(r^4\), use the bounded scalar multiplier

\[
f_R(r)=\frac{r^2}{1+r^2/R^2}.
\]

It satisfies \(0\le f_R\le r^2\), \(f_R^2\le f_Rr^2\), and \(\Delta f_R\le2D\). Integration by parts in the kinetic term gives

\[
\operatorname{Re}\langle f_R\psi,T_N\psi\rangle
=\frac1{2N}\int f_R|\nabla\psi|^2
-\frac1{4N}\int(\Delta f_R)|\psi|^2
\ge-\frac D{2N}\|\psi\|^2.
\tag{6}
\]

The pointwise fermion bound is \(\|F_N(x)\|\le c_Nr\), where \(c_N=\sqrt{32Nd}\). For \(a=Nm^2/4\),

\[
f_R(c_Nr-ar^2)
\le\sup_{s\ge0}(c_Ns^3-as^4)
=\frac{6912d^2}{Nm^6}.
\tag{7}
\]

Indeed, if the factor in parentheses is positive one uses \(f_R\le r^2\); otherwise the bound is immediate. Since \(V_N\ge0\), (6)–(7) and Cauchy–Schwarz in the Gibbs trace imply

\[
\frac{Nm^2}{4}\langle f_Rr^2\rangle
\le\sqrt{\langle H_{N,m}^2\rangle}
\sqrt{\langle f_Rr^2\rangle}
+\frac D{2N}+\frac{6912d^2}{Nm^6}.
\tag{8}
\]

For fixed \(R\), the left side is finite by the already established first radial moment. The multiplier is smooth, bounded, has bounded derivatives, and preserves the invariant form domain. Applying (6) first with compact spatial cutoffs and finite energy spectral sums, then removing those cutoffs, justifies (8) without assuming the desired fourth moment. The bound obtained from (8) is uniform in \(R\); monotone convergence then gives the fourth moment. Explicitly, \(x=\sqrt{\langle r^4\rangle}/N\) satisfies

\[
\frac{m^2}{4}x^2
\le\sqrt{K_2}\,x+\frac98+\frac{6912}{m^6}.
\tag{9}
\]

This proves the first part of (1). It is a fixed-positive-mass estimate; its constant is not uniform as \(m\downarrow0\).

## Haar corner

Let \(R:\mathfrak{su}(N)\to\mathfrak{su}(n)\) be orthogonal projection onto the upper-left traceless corner, and put \(d_n=n^2-1\). For traceless Hermitian matrices \(A,B\), Haar conjugation followed by \(R\) obeys the exact identity

\[
\begin{aligned}
\int_{SU(N)}\|[R(UAU^*),R(UBU^*)]\|_{\mathrm{HS}}^2\,dU
&=a_{N,n}\|[A,B]\|_{\mathrm{HS}}^2\\
&\quad+b_{N,n}
\left[\operatorname{Tr}A^2\operatorname{Tr}B^2-(\operatorname{Tr}AB)^2\right],
\end{aligned}
\tag{10}
\]

where

\[
b_{N,n}=\frac{2n d_n(N-n)}{N d(d-3)},
\qquad
a_{N,n}=\frac{n^2d_n}{N^2d}-\frac{b_{N,n}}N.
\tag{11}
\]

Here \(N\ge3\), as follows from \(2\le n<N\). The case \(n=N\) is the identity with \(a=1,b=0\). In particular,

\[
0\le a_{N,n}\le1,
\qquad
nb_{N,n}\le\frac{2k}{N}.
\tag{12}
\]

For completeness, the representation calculation fixing both coefficients is as follows. Use the real Hilbert space of traceless Hermitian matrices, and define \(L_N:\Lambda^2\mathfrak{su}(N)\to\mathfrak{su}(N)\) by \(L_N(A\wedge B)=i[A,B]\). With the prescribed trace normalization,

\[
L_NL_N^*=N1.
\]

The real orthogonal representation decomposes as

\[
\Lambda^2\mathfrak{su}(N)=\mathfrak{su}(N)\oplus W_N,
\qquad
\dim W_N=\frac{d(d-3)}2.
\]

The second summand is real irreducible; its complexification is the conjugate pair with highest weights \(2\omega_1+\omega_{N-2}\) and \(2\omega_{N-1}+\omega_2\), including \(3\omega_1,3\omega_2\) at \(N=3\). Let

\[
S=(\Lambda^2R)^*L_n^*L_n(\Lambda^2R),
\qquad P_{\mathrm{ad}}=L_N^*L_N/N.
\]

Then

\[
\operatorname{Tr}S=nd_n,
\qquad
L_n(\Lambda^2R)L_N^*=nR,
\qquad
\operatorname{Tr}(P_{\mathrm{ad}}S)=\frac{n^2d_n}{N}.
\]

Consequently the Haar average of \(S\) is \(\alpha P_{\mathrm{ad}}+bP_{W_N}\), with \(\alpha=n^2d_n/(Nd)\) and \(b\) as in (11). Since

\[
\|P_{\mathrm{ad}}(A\wedge B)\|^2=\|[A,B]\|_{\mathrm{HS}}^2/N,
\qquad
\|A\wedge B\|^2=\operatorname{Tr}A^2\operatorname{Tr}B^2-(\operatorname{Tr}AB)^2,
\]

(10) follows. A self-adjoint invariant operator has one real scalar on \(W_N\), even when that real representation is of complex type. The elementary coefficient inequalities in (12) follow directly from (11).

Define

\[
G(X)=\sum_{I,J}\left[
\operatorname{Tr}X_I^2\operatorname{Tr}X_J^2
-(\operatorname{Tr}X_IX_J)^2\right],
\qquad 0\le G(X)\le r^4.
\]

The exact quartic comparison is

\[
\int V_n(R(UXU^*))\,dU
=\frac{na_{N,n}}N V_N(X)+\frac{nb_{N,n}}4G(X),
\]

and hence

\[
\int V_n(R(UXU^*))\,dU-V_N(X)
\le\frac{k}{2N}r^4.
\tag{13}
\]

This averaged identity avoids a pointwise comparison of arbitrary matrix corners.

## Energy deletion

Gauge invariance of \(\rho_N\) allows the fixed corner expectation to be replaced by its Haar average. Orthogonality in the adjoint representation gives

\[
\begin{aligned}
\operatorname{Tr}\rho_AT_n
&=\frac Nn\frac{d_n}{d}\langle T_N\rangle,\\
\operatorname{Tr}\rho_AM_n
&=\frac nN\frac{d_n}{d}\langle M_N\rangle,\\
\operatorname{Tr}\rho_AF_n
&=\frac{nd_n}{Nd}\langle F_N\rangle.
\end{aligned}
\tag{14}
\]

The last equality uses the unique invariant alternating three-tensor \(f^{abc}\). Its projection onto three internal colors has squared norm \(2nd_n\), whereas the full tensor has squared norm \(2Nd\); this fixes the Haar coefficient. The symmetric color invariant cannot contribute because the Yukawa bilinear is alternating in its two color indices.

The coefficients of \(T_N,M_N,V_N\) in (13)–(14) are at most one. Also

\[
0\le1-\frac{nd_n}{Nd}\le\frac{4k}{N}.
\]

Singlet positivity gives \(H_{N,m}\ge M_N\), so (4) yields

\[
\langle r^2\rangle\le\frac{2AN}{m^2},
\qquad
|\langle F_N\rangle|
\le\sqrt{32Nd}\sqrt{\langle r^2\rangle}
\le\frac{8\sqrt A}{m}N^2.
\tag{15}
\]

Combining (9), (13)–(15) proves the energy comparison in (1). No temperature change or bosonic dilation is involved. In particular it uses the actual prescribed \(1/(2n)\) and \(n/4\) corner coefficients, rather than inherited coefficients from rank \(N\).

## Boundary entropy

There are \(b=N^2-n^2\) boundary color directions, with \(9b\) bosonic modes and \(8b\) complex fermionic modes. Define \(Q_B\) using the same mass-\(N\), frequency-one oscillators as in \(Q_N\). Color isotropy gives the exact equality

\[
\langle Q_B\rangle=\frac bd\langle Q_N\rangle
\le\frac{4A_Q}{3}b.
\tag{16}
\]

The entropy maximum at fixed mean total boson occupation is the product thermal state with equal occupations. With

\[
g(u)=(u+1)\log(u+1)-u\log u,
\]

the boson and fermion entropy bounds give

\[
S(\rho_B)
\le b\left[9g(4A_Q/27)+8\log2\right].
\tag{17}
\]

The same oscillator argument proves finiteness of all entropies used below. Equation (17) is an actual Gibbs-state bound, not the logarithm of a boundary occupation cutoff dimension.

## Charge accounting

Under \(SU(n)\), the full rank-\(N\) singlet space lies inside

\[
\bigoplus_\lambda
\mathbb C|\Omega_\lambda\rangle
\otimes\mathcal M_{A,\lambda}\otimes\mathcal M_{B,\bar\lambda},
\tag{18}
\]

where \(\Omega_\lambda\in V_\lambda\otimes V_{\bar\lambda}\) is the normalized invariant maximally entangled vector. Let \(p_\lambda\) be the charge probabilities. The corner marginal has the exact form

\[
\rho_A=\bigoplus_\lambda
p_\lambda\frac{1_{V_\lambda}}{d_\lambda}\otimes\sigma_\lambda,
\qquad d_\lambda=\dim V_\lambda.
\tag{19}
\]

In particular,

\[
H(p)+\sum_\lambda p_\lambda\log d_\lambda\le S(\rho_B).
\tag{20}
\]

There is a stronger entropy inequality retaining the entanglement in (18):

\[
S(\rho_N)
\le S(\rho_B)
+\sum_\lambda p_\lambda
\left[S(\sigma_\lambda)-\log d_\lambda\right].
\tag{21}
\]

To prove it, first pinch \(\rho_N\) in the charge label. Entropy cannot decrease. In the diagonal block \(\lambda\), its remaining density matrix \(\tau_\lambda\) acts on the two multiplicity spaces, so its entropy is at most the sum of the two marginal entropies. On the other hand, tracing to \(B\) gives entropy

\[
S(\rho_B)=H(p)+\sum_\lambda p_\lambda
\left[\log d_\lambda+S(\tau_{B,\bar\lambda})\right].
\]

Subtracting proves (21). The finite entropy bound (17) justifies countable charge labels by finite pinching followed by the limit; no finite representation support is assumed.

Now use the exact Gibbs identity

\[
\log Z^s_{N,m}=S(\rho_N)-\beta\operatorname{Tr}\rho_NH_{N,m}.
\]

Apply (1), (17), and (21), then the Gibbs variational principle on each multiplicity space:

\[
\begin{aligned}
\log Z^s_{N,m}
&\le C_{m,I}kN+
\sum_\lambda p_\lambda\left[
S(\sigma_\lambda)-\beta\operatorname{Tr}\sigma_\lambda H_{n,m,\lambda}
-\log d_\lambda\right]\\
&\le C_{m,I}kN+
\sum_\lambda p_\lambda\log
\frac{Z_{n,m,\lambda}^{\mathrm{mult}}}{d_\lambda}.
\end{aligned}
\tag{22}
\]

This proves (3). Equation (22), retaining the actual charge distribution, is stronger than its supremum version.

### Nonzero charge

The charged support is not only an abstract possibility. Choose three distinct bosonic species and an invariant fermion vacuum. With \([t^a,t^b]=if^{abc}t^c\), the vector

\[
|\Psi\rangle=
\frac{f^{abc}a_{1a}^\dagger a_{2b}^\dagger a_{3c}^\dagger}
{\sqrt{2Nd}}|0\rangle
\tag{23}
\]

is an exact rank-\(N\) singlet. The component with one internal color and two boundary colors has probability

\[
\frac{3k d_n}{Nd}>0.
\tag{24}
\]

Indeed, \(\sum_{a\in A,\,b,c\in B}(f^{abc})^2=2k d_n\); there are three orthogonal choices for the internal species and the total norm squared is \(2Nd\). This component transforms as the corner adjoint. Since the thermal state is faithful on the rank-\(N\) singlet Hilbert space, its corner marginal has nonzero charged support as well. Thus

\[
D(\rho_A\Vert\sigma_s)=\infty
\tag{25}
\]

for every density matrix \(\sigma_s\) supported on the rank-\(n\) singlet sector. A singlet recovery map would have to change the charged support; projection followed by a formal small-relative-entropy argument cannot do that.

### Missing sector estimate

One sufficient extra statement for closing the sector term would be

\[
\sup_\lambda
\frac{Z_{n,m,\lambda}^{\mathrm{mult}}(\beta)}{d_\lambda}
\le e^{o(n^2)}Z^s_{n,m}(\beta).
\tag{26}
\]

An estimate restricted to the \(p_\lambda\)-weighted expression in (22) could suffice instead. The entropy bound (20) does not prove (26): a pure total singlet made by coupling two adjoint representations has \(p_{\mathrm{ad}}=1\) and boundary entropy only \(\log(n^2-1)\), yet its corner singlet probability is zero. More generally, bounds on \(H(p)+\mathbb E\log d_\lambda\) are not energy estimates for neutralizing charge.

A concrete sufficient property for the stronger inequality \(Z_{n,m,\lambda}^{\mathrm{mult}}/d_\lambda\le Z^s_{n,m}\) is **twist positivity** of the integrated heat character:

\[
\Theta_{n,m,\beta}(g)
=\operatorname{Tr}_{\mathcal H_n}\left[U(g)e^{-\beta H_{n,m}}\right]\ge0
\quad\hbox{for every }g\in SU(n).
\tag{27}
\]

Character projection and \(|\chi_\lambda(g)|\le d_\lambda\) then give the claim directly. This property holds for the oscillator reference used in [gibbs-trial.md](gibbs-trial.md#exact-projection); it has not been proved here for the interacting BFSS operator. The nonreal **individual path weight** in [euclidean-sign.md](euclidean-sign.md) does not disprove (27), which integrates the paths before asking for positivity.

Pointwise positivity is stronger than necessary. Define the finite integrated-character defect

\[
\Delta_{n,m}(\beta)
=\log\frac{\int_{SU(n)}|\Theta_{n,m,\beta}(g)|\,dg}
{Z^s_{n,m}(\beta)}\ge0.
\]

The character coefficient bound gives the unconditional reformulation

\[
\log Z^s_{N,m}(\beta)
\le\log Z^s_{n,m}(\beta)+C_{m,I}kN+\Delta_{n,m}(\beta).
\tag{27a}
\]

Controlling \(\Delta_{n,m}\) by \(o(n^2)\) would close the sector comparison (26). This defect concerns the integrated quantum heat character, not the integral of absolute values of individual Euclidean path weights.

The primary twist-positivity literature does not supply the missing BFSS assertion. Jaffe's [*Twist Positivity*](https://arxiv.org/pdf/math-ph/9808011), especially Proposition V.4, treats an allowed scalar potential through a positive bosonic path measure. Grandjean, Jaffe, and Tyson's [*Twist Positivity for Lagrangian Symmetries*](https://arxiv.org/pdf/math-ph/0007018) concerns free bosonic Lagrangians. The fermionic discussion in §V.3 of Grandjean and Jaffe's [*Twist Fields and Broken Supersymmetry*](https://arthurjaffe.net/Assets/pdf/TwistFieldsBreakingSUSY.pdf) explicitly lacks generic fermionic twist positivity. These results neither establish nor refute (27) for the specific interacting sixteen-Majorana adjoint model.

Even a proof of (26) would not, by itself, prove rank convergence from (3). Adjacent normalized pressure increments bounded by \(O(1/N)\) do not force convergence; the explicit oscillating example in [planar-existence.md](planar-existence.md) remains relevant. A further rank comparison with summable error, an appropriate subadditivity structure, or a direct equality of rank envelopes is still required.

### Casimir control

The actual Gibbs charge admits an additional quantitative bound:

\[
\boxed{\quad
\sum_\lambda p_\lambda C_2^{(n)}(\lambda)
\le C_{m,I}kN^2.
\quad}
\tag{27b}
\]

The Casimir normalization is that induced by the prescribed orthonormal Hermitian basis; in particular the \(SU(n)\) adjoint Casimir is \(2n\). The proof uses the same Haar tensor as (10), together with a second oscillator moment.

To obtain that moment, set \(W=V_N+F_N+M_N\) and \(c=16d/m^2\). Minimizing the scalar lower bound \(Nm^2r^2/2-\sqrt{32Nd}\,r\) gives \(W+c\ge0\) pointwise. Direct differentiation gives

\[
\Delta W=16N^2r^2+Nm^2D.
\]

Integration by parts on the invariant smooth compact core yields

\[
\begin{aligned}
\|T_N\psi\|^2+\|(W+c)\psi\|^2
&\le\|(H_{N,m}+c)\psi\|^2
+\frac1{2N}\langle\psi,\Delta W\,\psi\rangle,\\
\langle T_N^2\rangle
&\le\langle(H_{N,m}+c)^2\rangle
+8N\langle r^2\rangle+\frac{m^2D}{2}
=O_{m,I}(N^4).
\end{aligned}
\tag{27c}
\]

The identity behind this estimate is

\[
2\operatorname{Re}\langle T_N\psi,(W+c)\psi\rangle
=\frac1N\int\langle\nabla\psi,(W+c)\nabla\psi\rangle
-\frac1{2N}\langle\Delta W\rangle.
\]

The nonnegative first term can be discarded. To justify its use on a singlet eigenvector \(\psi_j\), first multiply by a smooth radial cutoff \(\chi_R\). The oscillator form estimate supplies \(\nabla\psi_j\in L^2\) and \(r\psi_j\in L^2\), while local elliptic regularity permits the compact calculation. Moreover

\[
H_{N,m}(\chi_R\psi_j)
=E_j\chi_R\psi_j+[T_N,\chi_R]\psi_j
\longrightarrow E_j\psi_j
\quad\hbox{in }L^2.
\]

The commutator is bounded by constants times \(R^{-1}|\nabla\psi_j|+R^{-2}|\psi_j|\). Apply the graph inequality also to \((\chi_R-\chi_S)\psi_j\); its \(\Delta W\) term tends to zero by the known first radial moment. This proves \(T_N\psi_j\in L^2\) and extends (27c) to the eigenvector without assuming that a form inequality can be squared. Summing with Gibbs weights is then legitimate. Equations (5), (9), and (15) now give

\[
\langle Q_N^2\rangle=O_{m,I}(N^4).
\tag{27d}
\]

Let \(J_{ab}\), \(a<b\), generate simultaneous \(SO(d)\) rotations of the color index in all nine bosonic and eight complex fermionic species. Write \(C_{\mathrm{so}}=\sum_{a<b}J_{ab}^2\). On boson occupation \(q\),

\[
C_{\mathrm{so,boson}}\le q(q+d-2).
\]

For an elementary proof, the one-particle Casimir is \(d-1\), and on two distinguishable vector factors the pair contraction is the swap minus the positive contraction onto the trace vector, hence is at most one. Summing over the \(q\) factors gives the displayed estimate; restricting to the bosonic symmetric space does not enlarge it. For each fermion species, the Casimir on exterior degree \(r\) is \(r(d-r)\le d^2/4\). Cauchy–Schwarz over eight species, then over the bosonic and fermionic generators, gives

\[
C_{\mathrm{so,fermion}}\le16d^2,\qquad
C_{\mathrm{so}}\le2Q_N(Q_N+d-2)+32d^2.
\tag{27e}
\]

The embedded corner Casimir is exactly \(J^*SJ\), with the same wedge operator \(S\) used in the proof of (10). Global gauge generators are \(L_NJ\). They annihilate every global singlet, so \(P_{\mathrm{ad}}J\psi=0\) there. Haar averaging and (11) consequently give

\[
\langle C_2^{SU(n)}\rangle_{\rho_A}
=b_{N,n}\langle C_{\mathrm{so}}\rangle_{\rho_N}.
\tag{27f}
\]

There is no extra factor of two in (27f): both \(J\) and \(L_N\) use the orthonormal wedge basis indexed by \(a<b\). One can first perform the calculation with finite \(Q_N\) cutoffs, which commute with both Casimirs, then pass to the limit using (27d)–(27e). Since \(b_{N,n}=O(k/N^2)\), these equations prove (27b). The graph estimate, Fock Casimir bounds, and Haar normalization were independently checked.

### Auxiliary neutralization

For \(n\ge N/2\), (27b) proves that charge can be neutralized in an enlarged theory at cost \(O_{m,I}(kN)\), while exactly preserving the corner entropy and energy. Add a rotor

\[
\mathcal R_n=L^2(SU(n))
=\bigoplus_\lambda V_{\bar\lambda}^{\mathrm{left}}
\otimes V_\lambda^{\mathrm{right}},
\qquad H_{\mathrm{rot}}=C_2/n,
\]

and let the gauge group act on the corner and the left rotor index. In each block of (19), replace

\[
\frac{1_{V_\lambda}}{d_\lambda}\otimes\sigma_\lambda
\quad\longmapsto\quad
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\frac{1_{V_\lambda^{\mathrm{right}}}}{d_\lambda}
\otimes\sigma_\lambda.
\tag{27g}
\]

Keep the same classical weights \(p_\lambda\). The output is a true singlet, has entropy exactly \(S(\rho_A)\), and has corner energy exactly \(\operatorname{Tr}\rho_AH_{n,m}\). Its extra rotor energy is

\[
\frac1n\sum_\lambda p_\lambda C_2^{(n)}(\lambda)
\le C_{m,I}kN.
\tag{27h}
\]

The right rotor index retains the carrier entropy that would otherwise be lost on forming the singlet pair. Thus boundary charge is controlled strongly enough for this precise auxiliary construction. Realizing those rotor carriers and multiplicities **inside the actual rank-\(n\) BFSS space**, with comparable energy and preserved orthogonality, is the unresolved step. Introducing the rotor changes the model and is not a proof of (26) for the prescribed trace.

## Exceptional sector

**Deletion lemma.** Let \(H\ge E_{\mathrm{lb}}\) have compact resolvent and finite heat trace, and let \(B\) be an orthogonal projector of finite rank \(r\). Restrict the closed quadratic form of \(H\) to \(B^\perp\), and denote its operator by \(H_{B^\perp}\). Then

\[
\operatorname{Tr}\rho_HB
\le\frac{r e^{-\beta E_{\mathrm{lb}}}}{Z_H},
\qquad
Z_H-r e^{-\beta E_{\mathrm{lb}}}
\le\operatorname{Tr}e^{-\beta H_{B^\perp}}\le Z_H.
\tag{28}
\]

The first estimate uses \(e^{-\beta H}\le e^{-\beta E_{\mathrm{lb}}}1\). For the second, the min–max principle gives eigenvalue interlacing

\[
\lambda_j(H)\le\lambda_j(H_{B^\perp})\le\lambda_{j+r}(H).
\]

The restricted form is closed and densely defined on \(B^\perp\). For density, the image of the original form domain under \(B\) is its entire finite-dimensional range; choose a finite-dimensional right inverse in the form domain and subtract it from an approximating sequence. This also shows that \(\operatorname{Ran}B\) need not itself be in the form domain. The lemma deletes a finite-dimensional space at each rank, leaving a space of finite codimension; it does not cover arbitrary infinite-rank deletion. No commutation of \(B\) with \(H\), nor an energy estimate for a normalized postselected state, is required.

For the actual singlet BFSS operator one may take \(E_{\mathrm{lb}}=0\). Suppose

\[
\liminf_{N\to\infty}p_{N,m}(\beta)>a,
\qquad
\limsup_{N\to\infty}N^{-2}\log\operatorname{rank}B_N\le a.
\tag{29}
\]

Then (28) shows both exponentially vanishing Gibbs weight and exponentially vanishing change in normalized pressure after deleting \(B_N\). This is an interacting statement because its denominator is the actual \(Z^s_{N,m}\).

The hypothesis holds with \(a=0\) for every fixed \(\beta>0\) and all sufficiently small fixed \(m>0\). Indeed, with the exact constant \(C_9=13149642707/3273098400\), [multi-block-entropy.md](multi-block-entropy.md) proves

\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}p_{N,m}(\beta)
\ge B_\beta:=\frac{C_9}{4[1+(9\beta/C_9)^3]}>0.
\tag{30}
\]

For any \(0<\gamma<B_\beta\), the definition of the outer lower limit gives an \(m_0(\beta,\gamma)>0\) such that \(\liminf_Np_{N,m}(\beta)\ge\gamma\) for every \(0<m<m_0\). This uses fixed masses in the inner rank limit and does not interchange the two limits.

### Gram witness

Let \(B_{N,K}\) project onto the space generated by invariant polynomials in **one** bosonic creation matrix, of total degree at most \(KN^2\), with the other eight species in their oscillator vacua and with the invariant fermion vacuum. This space contains the radial repeated-trace and matching-polynomial Gram witnesses in [cutoff-rank-comparison.md](cutoff-rank-comparison.md).

The invariant ring of one traceless matrix is generated in degrees \(2,\ldots,N\). Thus, with \(p(q)\) the ordinary partition number,

\[
\operatorname{rank}B_{N,K}
\le\sum_{q\le KN^2}p(q)
\le\exp\left[\pi\sqrt{2K/3}\,N+o_K(N)\right].
\tag{31}
\]

One may obtain this bound directly from \(\prod_{j\ge1}(1-e^{-sj})^{-1}\le e^{\pi^2/(6s)}\), followed by optimization over \(s>0\); no detailed partition asymptotic is needed. Equations (28)–(31) prove that deleting this entire witness space has exponentially small thermal effect in the small-mass regime described above. The same conclusion holds inside any fixed Galerkin cutoff large enough that its uniform pressure error is less than \(\gamma\).

This does not control the dimension of all directions with poor rank-map conditioning. It instead identifies a necessary refinement: a negative conclusion about a Gibbs-adapted rank map needs exponentially many bad directions at the relevant Gibbs entropy scale, or a lower bound on their actual thermal weight. A worst-case vector in the space (31) is insufficient.

### Complete witness deletion

The uniform Galerkin theorem extends this conclusion to the entire infinite-rank one-matrix witness sector. More generally, let \(B_N\) be a singlet projector commuting with \(Q_N\), and suppose

\[
\operatorname{rank}(B_NP_{N,K})=\exp[o(N^2)]
\quad\hbox{for every fixed }K,
\qquad
\liminf_Np_{N,m}(\beta)\ge\gamma>0.
\tag{31a}
\]

Let \(H_{N,m;\mathrm{good}}\) be the form restriction to \(\ker B_N\). It is densely defined: its finite Hermite sections lie in the original form domain and exhaust \(\ker B_N\). Choose \(K\) such that the rank-uniform Galerkin error \(\varepsilon_K=C_{m,I}(1+\log K)/K\) is less than \(\gamma/2\). Inside the cutoff, deleting \(B_NP_{N,K}\) has exponentially small normalized pressure cost by (28). The surviving finite-dimensional space is contained in \(\ker B_N\), so min–max gives

\[
0\le\limsup_N
\left[p_{N,m}(\beta)-p_{N,m;\mathrm{good}}(\beta)\right]
\le\varepsilon_K.
\]

Taking \(K\to\infty\) proves zero limiting pressure-density cost. Also

\[
\operatorname{Tr}\rho_NB_N
\le\frac{\operatorname{rank}(B_NP_{N,K})}{Z^s_{N,m}}
+\operatorname{Tr}\rho_N\mathbf1_{(KN^2,\infty)}(Q_N)
\le e^{-c_KN^2}+\frac{A_Q}{K}
\tag{31b}
\]

for all sufficiently large \(N\), hence the actual Gibbs weight tends to zero by taking \(N\) first and then \(K\to\infty\). No exponential rate is claimed for the whole infinite-rank sector.

For the one-matrix sector with one fixed fermion vacuum, its exact cumulative occupation count at integer \(L\) is

\[
\operatorname{rank}(B_N\mathbf1_{[0,L]}(Q_N))
=[z^L]\prod_{j=1}^N(1-z^j)^{-1}
\le p(L)\le e^{\pi\sqrt{2L/3}}.
\tag{31c}
\]

The degree-one factor accounts for the cumulative sum of the invariant ring with generators of degrees \(2,\ldots,N\). Thus (31a) applies to the whole sector, and to the span of finitely many such one-matrix sectors. It does not apply to the larger space retaining every compatible fermion state on the basis of this dimension calculation.

### Reference tail transfer

There is a quantitative version using the known singlet oscillator reference. Set

\[
\sigma_{\lambda,N}^s
=\frac{e^{-\lambda Q_N}P_s}{\mathcal D_N(e^{-\lambda})},
\qquad
d_s(\lambda)=\lim_{N\to\infty}N^{-2}\log\mathcal D_N(e^{-\lambda}),
\quad \lambda>0.
\]

The reference limit exists by [cutoff-rank-comparison.md](cutoff-rank-comparison.md#reference-entropy). For any projector \(B_N\le P_s\mathbf1_{[0,KN^2]}(Q_N)\),

\[
\operatorname{rank}B_N
\le e^{\lambda KN^2}\mathcal D_N(e^{-\lambda})
\operatorname{Tr}\sigma_{\lambda,N}^sB_N,
\]

\[
\operatorname{Tr}\rho_NB_N
\le\frac{e^{\lambda KN^2}\mathcal D_N(e^{-\lambda})}{Z^s_{N,m}(\beta)}
\operatorname{Tr}\sigma_{\lambda,N}^sB_N.
\tag{32}
\]

Hence a reference probability bound \(\operatorname{Tr}\sigma_{\lambda,N}^sB_N\le e^{-(a+o(1))N^2}\) is sufficient for actual Gibbs negligibility and pressure-preserving deletion whenever

\[
a>\lambda K+d_s(\lambda)-\liminf_Np_{N,m}(\beta).
\tag{33}
\]

An \(O(N^2)\) relative-entropy bound alone would only give a constant probability estimate for an event of reference probability \(e^{-aN^2}\). Equation (32) states the stronger tail rate actually needed for this route.

## Remaining comparison

Equations (1)–(3) control the interacting Gibbs state across rank, including the quartic and Yukawa terms and the exact Gauss-law entanglement. Equations (28)–(33) permit removal of small exceptional subspaces without a postselection-energy estimate. The unresolved mathematical work is to bound the charged multiplicity contribution in (22), or to construct a singlet recovery operation with controlled energy and entropy, and then obtain a rank relation that forces equality of the extensive-cutoff pressure envelopes. Neither finite dimension nor a limsup-defined variational pressure provides that missing relation.

The subsequent [screening analysis](screening-control.md) sharpens the available charge control: for \(n\ge N/2\), it proves \(\langle Q_B^2\rangle=O(k^2N^2)\) and first and second tensor-length moments \(O(kN)\), \(O(k^2N^2)\). A specified complex-vector angular screen nevertheless has mixed quartic plus angular kinetic cost of order \(N^{3/2}\) after radius optimization, because singlet coupling correlates its orientation with the corner. This precisely scoped channel calculation shows why separate marginal moments do not yet realize the auxiliary rotor inside BFSS; it is not a Gibbs-state counterexample or a bound on all recovery constructions.
