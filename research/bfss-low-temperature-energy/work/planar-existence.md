# Planar existence

This note tests a block-comparison route to the full-sequence large-\(N\) pressure for the exact Hamiltonian in [the problem](../input/problem.md). It establishes an explicit Gaussian trial-state identity and several precise obstructions to treating matrix blocks as an ordinary thermodynamic decomposition. It does not establish nonexistence of the planar limit. The block count, Wick coefficient, gauge issue, and separated-center quadratic calculation were independently checked by a second agent.

The [entry](../ENTRY.md) and complete problem were read. The [pressure estimate](pressure-limit.md) already supplies fixed-mass compactness; the issue here is uniqueness of the subsequential limit.

Subsequent work in [dilute-block.md](dilute-block.md) and [multi-block-entropy.md](multi-block-entropy.md) supplies a genuine singlet block embedding for specific low-energy trial subspaces, including the gauge-orbit kinetic term, harmonic Jacobian cancellation, every interface interaction, and a uniform compression estimate. It yields positive low-energy entropy and pressure lower envelopes after rank-first mass removal. The obstructions below concern the original linear product trial and an unsupported thermodynamic comparison; they do not rule out the newer construction. That construction still does not compare arbitrary block thermal states or prove uniqueness of the fixed-mass planar pressure.

The independent [finite-compression route](planar-variational-route.md) now proves that the exact singlet pressure can be approximated by total-occupation cutoffs \(Q_N\le KN^2\), with error \(O_{m,I}((1+\log K)/K)\) uniformly in rank. It reduces continuum pressure existence to a rank comparison for these finite interacting singlet spaces. The cutoff rank limit is still open. The [Euclidean sign certificate](euclidean-sign.md) also rules out assuming pointwise positivity of the conventional holonomy integrand: an explicit \(N=5\) configuration has a nonreal ordinary fermion weight. This finite-rank fact proves no extensive phase penalty and does not exclude a different positive representation.

The subsequent [cutoff rank comparison](cutoff-rank-comparison.md) supplies a full-sequence limit for the exact positive oscillator reference trace and the fermion-singlet entropy. Actual BFSS windows \(Q_N\le L_N=o(\sqrt N)\) also have a pressure limit, but a strict pressure gap proves that they miss the full trace. At occupation of order \(N^2\), explicit invariant states show exponentially large Gram corrections and exponential conditioning of the natural rank-restriction map, even with the physical Gaussian normalization. Those exceptional directions obstruct a uniform near-isometry shortcut; they do not determine their thermal weight or disprove the planar limit. The interacting extensive-window comparison remains open.

The later [interacting rank theorem](interacting-rank-control.md) proves actual Gibbs energy and boundary-entropy costs \(O(kN)\) upon deleting \(k\) colors. Its precise charged multiplicity comparison retains the representation-dimension denominator imposed by singlet entanglement. It also proves that the entire one-matrix, fixed-fermion-vacuum sector containing the Gram witnesses has vanishing thermal weight and pressure-density deletion cost at sufficiently small fixed mass. Charged-sector neutralization within BFSS and a rank relation forcing uniqueness remain unresolved; the theorem's auxiliary rotor construction changes the Hilbert space and supplies neither missing conclusion.

## Block scaling

Let \(N=n+k\), with \(n,k\geq2\), and let \(x=n/N\), \(y=k/N\). In the fixed linear decomposition

\[
\mathfrak{su}(N)=\mathfrak{su}(n)\oplus\mathfrak{su}(k)\oplus\mathbb R t_0\oplus\mathfrak m,
\qquad \dim_{\mathbb R}\mathfrak m=2nk,
\]

use the normalized Hermitian generator

\[
t_0=\operatorname{diag}\left(\sqrt{\frac{k}{nN}}\,1_n,-\sqrt{\frac{n}{kN}}\,1_k\right).
\]

Write \(X_I=D_I+Y_I\), where

\[
D_I=\operatorname{diag}(A_I,B_I)+h_I t_0,
\qquad
Y_I=\begin{pmatrix}0&Z_I\\ Z_I^\dagger&0\end{pmatrix},
\qquad \operatorname{Tr}A_I=\operatorname{Tr}B_I=0.
\]

The inherited internal \(n\)-block Hamiltonian has kinetic coefficient \(1/(2N)\), quartic coefficient \(N/4\), and scalar-mass coefficient \(Nm^2/2\). Its 't Hooft coupling is \(x\), not one. The unitary dilation \(A_I=x^{1/3}\widetilde A_I\) gives the exact internal identity

\[
H^{\mathrm{internal}}_{n;N,m}
\cong x^{1/3}H_{n,m/x^{1/3}}.
\tag{1}
\]

Thus even a hypothetical perfect factorization would compare \((\beta,m)\) at size \(N\) with \((\beta x^{1/3},m/x^{1/3})\) at size \(n\). It would not be an inequality at the same temperature and mass. The analogous relation holds for the \(k\)-block.

The nine relative-center coordinates \(h_I\) are additional degrees of freedom. Fixing them to zero defines a slice rather than a normalized quantum trial state.

## Gaussian insertion

Take any normalized internal block density matrices \(\rho_A,\rho_B\) having finite energy and radius moments. They may be the singlet Gibbs states of the corresponding internal Hamiltonians. Add a normalized Gaussian in the \(18nk\) real off-diagonal bosonic coordinates, of frequency \(\omega>0\) and kinetic mass \(N\), and a normalized Gaussian of frequency \(\nu>0\) in the nine relative-center coordinates. Then each real off-diagonal coordinate has variance

\[
v=\frac1{2N\omega},
\qquad \mathbb E |(Z_I)_{ab}|^2=v,
\qquad \mathbb E h_I^2=\frac1{2N\nu}.
\]

Pair the sixteen real fermion species into eight complex species and take the exterior vacuum in the relative-center and off-diagonal color subspaces. This supplies all missing Clifford modes. Denote the resulting full-space product density matrix by \(\rho\), and put \(r_A^2=\sum_I\operatorname{Tr}A_I^2\), with \(r_B^2\) defined similarly. Direct expectation gives

\[
\begin{aligned}
\operatorname{Tr}(\rho H_{N,m})={}&
\operatorname{Tr}(\rho_A H^{\mathrm{internal}}_{n;N,m})
+\operatorname{Tr}(\rho_B H^{\mathrm{internal}}_{k;N,m})\\
&+nk\left[\frac92\left(\omega+\frac{m^2}{\omega}\right)+\frac9{\omega^2}\right]\\
&+\frac4\omega\left(k\langle r_A^2\rangle+n\langle r_B^2\rangle\right)
+\frac94\left(\nu+\frac{m^2}{\nu}\right)+\frac{18}{\omega\nu}.
\end{aligned}
\tag{2}
\]

This is an identity for the full-space trial state. It is not yet a singlet variational inequality.

### Wick calculation

For \(I\ne J\), independence and complex Gaussian contraction give

\[
\mathbb E\operatorname{Tr}(Y_I^2Y_J^2)=Nnk v^2,
\qquad
\mathbb E\operatorname{Tr}(Y_IY_JY_IY_J)=0,
\]

and therefore

\[
\mathbb E\|[Y_I,Y_J]\|_{\mathrm{HS}}^2=2Nnk v^2.
\]

The 72 ordered unequal pairs in \((N/4)\sum_{I,J}\|[X_I,X_J]\|_{\mathrm{HS}}^2\) yield the pure off-diagonal quartic term \(9nk/\omega^2\).

For fixed block matrices \(C,E\),

\[
\mathbb E\left\|\left[\operatorname{diag}(C,E),Y_I\right]\right\|_{\mathrm{HS}}^2
=2v\left(k\operatorname{Tr}C^2+n\operatorname{Tr}E^2-2\operatorname{Tr}C\operatorname{Tr}E\right).
\]

Applying this to \(D_I\) turns the parenthesis into

\[
k\operatorname{Tr}A_I^2+n\operatorname{Tr}B_I^2+Nh_I^2.
\]

Each direction occurs sixteen times in the two mixed commutator terms, giving \((4/\omega)(kr_A^2+nr_B^2+N|h|^2)\) before the center expectation. The cross terms between block commutators and \([Y_I,Y_J]\) have zero mean.

The Yukawa term contributes only the two internal block expectations. Terms linear in \(Y\) average to zero. Ancilla fermion bilinears have color covariance proportional to the identity, whose contraction with the antisymmetric adjoint color matrix is zero. Mixed block/ancilla fermion terms have zero ancilla odd expectation. This does not assume the block fermion states are vacua.

### Size of the cost

Let

\[
d_m(\omega)=\frac92\left(\omega+\frac{m^2}{\omega}\right)+\frac9{\omega^2}.
\]

For every \(\omega>0\),

\[
d_m(\omega)\geq9m,
\qquad
d_m(\omega)\geq d_0(4^{1/3})=\frac{27}{4}\,4^{1/3}>0.
\tag{3}
\]

Every extra term in (2) is nonnegative. Consequently this product construction has at least \(nk\inf_\omega d_m(\omega)\) extra energy, even after allowing \(\omega\) to depend on \(N\). For a macroscopic split \(n/N\to x\in(0,1)\), this is of order \(N^2\), not a negligible boundary error. Sending \(\omega\to\infty\) suppresses the mixed quartic term but increases the kinetic cost; sending \(\omega\to0\) increases the mass and quartic cost.

There is also an exact statement that does not require Gaussianity. If \(q=18nk\) and \(\sigma^2=\langle|Y|^2\rangle\), vector-valued uncertainty gives

\[
\left\langle\frac{P_Y^2}{2N}\right\rangle\geq\frac{q^2}{8N\sigma^2},
\qquad
\left\langle\frac{P_Y^2}{2N}+\frac{Nm^2}{2}|Y|^2\right\rangle
\geq\frac{qm}{2}=9nkm.
\tag{4}
\]

This bound holds on every normalized form-domain vector, including singlets, when the operator pieces refer to the fixed linear block coordinates. It does **not** lower-bound the net interacting energy needed to insert a block: fermions can contribute negatively, projection changes the other expectations, and a gauge-orbit coordinate system is different from the fixed linear decomposition.

Indeed, adjoint irreducibility implies the following identity in every singlet state with finite kinetic and radius moments:

\[
\left\langle T_Y+V_{m,Y}\right\rangle
=\frac{2nk}{N^2-1}\left\langle T+V_m\right\rangle.
\]

The color covariance of each gauge-invariant quadratic expectation is proportional to the identity. Thus the singlet version of (4) is a fixed fraction of the universal bosonic oscillator bound; it is not a separately established interface-energy estimate.

## A valid full-space inequality

For clarity, (2) does produce a concrete variational inequality for the unrestricted trace. Define

\[
\mu_A^2=m^2+\frac{8k}{N\omega},\qquad
\mu_B^2=m^2+\frac{8n}{N\omega},\qquad
\nu=\sqrt{m^2+\frac8\omega}.
\]

Absorb the mixed-radius terms into these block masses and take \(\rho_A,\rho_B\) to be the internal singlet Gibbs states at those masses. All ancillas are pure, so the entropy of \(\rho\) is exactly the sum of the block entropies. The quantum Gibbs variational principle gives

\[
\begin{aligned}
\log Z^{\mathrm{full}}_{N,m}(\beta)\geq{}&
\log Z^{\mathrm{singlet}}_{n,\mu_A/x^{1/3}}(\beta x^{1/3})
+\log Z^{\mathrm{singlet}}_{k,\mu_B/y^{1/3}}(\beta y^{1/3})\\
&-\beta nk\,d_m(\omega)
-\frac{9\beta}{2}\sqrt{m^2+\frac8\omega}.
\end{aligned}
\tag{5}
\]

The trace on the left is deliberately the full, unprojected trace. Its finite-temperature existence follows from the same oscillator comparison used in [the pressure estimate](pressure-limit.md). The effective masses on the right have a nonvanishing shift for macroscopic blocks and fixed \(\omega\). Neither the trace sector nor the error size in (5) is suitable for proving the requested singlet planar pressure.

## Singlet projection

The product trial is invariant under \(S(U(n)\times U(k))\), provided the blocks are singlets. It need not be supported in the full \(SU(N)\)-singlet space. Haar twirling,

\[
\rho\longmapsto\int U(g)\rho U(g)^\dagger\,dg,
\]

produces a density matrix commuting with the gauge action, not a density matrix supported on the trivial representation. It therefore cannot fix (5). If \(P\) is the singlet orthogonal projection, the actual projected state is

\[
\rho_{\mathrm{s}}=\frac{P\rho P}{\operatorname{Tr}(P\rho)},
\]

when its denominator is nonzero. Its energy, entropy, and normalization require new estimates; (2) alone supplies none of them.

Compactness of the gauge group does not make the entropy loss subplanar. An elementary comparison is one traceless Hermitian adjoint harmonic oscillator of frequency \(m\), without fermions. With \(q=e^{-\beta m}\),

\[
Z_N^{\mathrm{full}}=e^{-\beta m(N^2-1)/2}(1-q)^{-(N^2-1)},
\]

whereas

\[
Z_N^{\mathrm{singlet}}=e^{-\beta m(N^2-1)/2}\prod_{j=2}^{N}(1-q^j)^{-1}.
\tag{6}
\]

To see the second formula, identify oscillator creation states with polynomials on one traceless complex matrix. The invariant polynomial algebra is freely generated by the characteristic coefficients of degrees \(2,\ldots,N\); diagonalization on the dense regular set reduces this assertion to symmetric polynomials with vanishing first elementary symmetric polynomial. Thus

\[
\frac1{N^2}\log\frac{Z_N^{\mathrm{full}}}{Z_N^{\mathrm{singlet}}}
\longrightarrow-\log(1-q)>0.
\tag{7}
\]

This example does not compute the BFSS projection loss. It disproves the general inference that projection onto invariants of a compact gauge group costs only \(o(N^2)\) entropy.

For the entropy statement itself, \(S=(1-\beta\partial_\beta)\log Z\) gives \(S_N^{\mathrm{singlet}}/N^2\to0\) and

\[
\frac{S_N^{\mathrm{full}}}{N^2}\longrightarrow
-\log(1-q)+\frac{\beta m q}{1-q}>0.
\]

The vacuum-energy terms in (6) cancel from both entropies.

The gauge-saturated generic two-block locus has \(2nk\) orbit directions that were off-diagonal in the fixed linear coordinates. Its normal codimension is consequently \(16nk\), not \(18nk\). Along a curved gauge orbit the scalar radius is constant: the apparent mass increase from the linear off-diagonal displacement is canceled by the quadratic change in the block-diagonal coordinates. For this reason (4) should not be transplanted unchanged into a gauge-fixed normal-mode argument.

## Separated-center test

The familiar supersymmetric cancellation can be tested in the quadratic approximation around

\[
X_9=\operatorname{diag}\left(\frac{k}{N}r\,1_n,-\frac nN r\,1_k\right),
\qquad X_1=\cdots=X_8=0,\qquad r>0.
\]

After fixing the off-diagonal \(X_9\) gauge directions, each cross-block pair has sixteen real transverse bosonic oscillators of frequency \(\Omega=\sqrt{r^2+m^2}\). The corresponding thirty-two real fermions have ground energy \(-8r\). The fast quadratic ground energy and the exact scalar energy of the background are

\[
E_{\mathrm{fast}}^{(2)}=8nk\left(\sqrt{r^2+m^2}-r\right),
\qquad
V_{\mathrm{center}}=\frac{nk m^2r^2}{2}.
\tag{8}
\]

The first term has leading large-\(r\) value \(4nk m^2/r\); its massless cancellation is not exact at positive scalar mass. For fixed \(m>0\), the sum of the two displayed terms divided by \(nk\) has a strictly positive minimum when its formula is extended continuously to \(r\geq0\): it is positive at finite \(r\) and diverges as \(r\to\infty\). The gauge-fixed derivation itself assumes \(r>0\). Thus separation cannot simultaneously suppress these two terms to \(o(nk)\) within this quadratic ground-state model.

Equation (8) is not a bound on the full interacting insertion. Higher interactions, block backgrounds, the gauge measure, kinetic corrections, and thermal entropy remain unaccounted for. In particular a zero-point calculation is insufficient for a finite-temperature pressure comparison. This distinction prevents an obstruction to one trial family from being presented as a negation of the BFSS limit.

## Why a direct convexity route fails

The positive scalar regulator does not make the matrix potential globally convex for any finite \(m\). In an embedded \(2\times2\) subspace take \(X_1=a\sigma_1/\sqrt2\), \(X_2=b\sigma_2/\sqrt2\), and all other matrices zero. The bosonic potential restricts to

\[
V(a,b)=N a^2b^2+\frac{Nm^2}{2}(a^2+b^2).
\]

At \(a=b=R\), its Hessian eigenvalues are \(N(m^2+6R^2)\) and \(N(m^2-2R^2)\). The latter is negative when \(R>m/\sqrt2\). Accordingly a theorem whose hypothesis is global convexity of the bare matrix potential cannot be applied merely because the scalar mass is positive. This does not exclude more sophisticated uniqueness or interpolation estimates.

## Remaining route

These calculations identify three distinct ingredients that a useful block proof must add: control of a full singlet construction, an interaction/entropy comparison accurate on the \(N^2\) scale, and an argument that accommodates the coupling and mass changes in (1). The explicit product construction supplies none of the needed small errors.

There is also a normalization issue with a bare invocation of Fekete's lemma. If \(a_N=\log Z_N\) were superadditive in \(N\), the standard conclusion concerns \(a_N/N\), whereas the requested pressure is \(a_N/N^2\). One must prove a comparison adapted to the matrix degrees of freedom. The missing \(2nk\) color directions in a macroscopic split have precisely the same order as the total degrees of freedom; they do not constitute an ordinary negligible surface.

An explicit counterexample makes the normalization issue decisive. Set

\[
a_N=N^2\left(1+\frac12\sin(\log N)\right).
\]

The continuous extension \(a(s)=s^2[1+\tfrac12\sin(\log s)]\), with \(a(0)=0\), is convex because

\[
a''(s)=2+\frac12\sin(\log s)+\frac32\cos(\log s)
\geq2-\frac{\sqrt{10}}2>0.
\]

Convexity and \(a(0)=0\) imply \(a(s+t)\geq a(s)+a(t)\). Thus \(a_N\) is superadditive and bounded between \(N^2/2\) and \(3N^2/2\), while \(a_N/N^2\) does not converge. This is an abstract sequence, not a proposed BFSS pressure.

For a microscopic split \(k\) fixed, the insertion terms can be \(O(N)\), but even a bound \(|p_{N+1}-p_N|\leq C/N\) would not imply convergence: the bounded sequence \(\sin(\log N)\) is a counterexample. A summable increment estimate or a genuinely global Cauchy/variational comparison would suffice to address this issue. Establishing such a comparison for the regulated full-singlet BFSS trace remains unresolved by this route.
