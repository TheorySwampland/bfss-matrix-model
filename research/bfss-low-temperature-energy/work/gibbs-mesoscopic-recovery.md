# Gibbs mesoscopic recovery

The actual full-singlet Gibbs state at fixed positive mass and temperature can be recovered through its charged corner into a full singlet at a slightly larger rank, retaining every corner charge. Each charge uses its own fixed Gaussian frequency on the complete normal space. The actual first and second screening-degree moments control the resulting kinetic cost, while the original boundary entropy controls the entropy lost by mixing the charge branches. For deletion of \(k=o(n^{1/4})\) colors, adding \(\lceil\sqrt n\rceil\) colors gives the same-temperature comparison below. It does not prove convergence of the full rank sequence.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The actual Gibbs estimates are [Interacting rank control](interacting-rank-control.md) and [Screening control](screening-control.md). Radial localization is the actual Gibbs construction in [Radial core reduction](radial-core-reduction.md), with its [review](radial-core-review.md). Representation support and degree moments come from [Deleted-corner charge shape](deleted-corner-charge-shape.md). The complete physical construction is [Moment screen recovery](moment-screen-recovery.md); its finite-degree cutoff, corner, orbit, multiplication, and geometric estimates apply to one and the same state in each charge branch. The earlier actual-input accounting was also checked against [Adaptive partial screen](radial-screen-control.md) and its [review](radial-screen-review.md).

The complete equations (1)–(23), actual Gibbs preprocessing, countable physical mixture, uniform parameter choice, and pressure normalization pass the [independent review](gibbs-mesoscopic-recovery-review.md).

## Statement

Fix \(m>0\) and a compact inverse-temperature interval \(I\Subset(0,\infty)\). For \(\beta\in I\), let
\[
\rho_N=\frac{e^{-\beta H_{N,m}}}{Z^s_{N,m}(\beta)},
\qquad n=N-k\ge N/2,
\qquad k\ge1,
\qquad M=n+q.
\tag{1}
\]
The input and output density matrices are in their complete physical singlet spaces. A corner Hamiltonian \(H_{n,m}\) denotes the same BFSS differential expression and closed quadratic form on the ambient rank-\(n\) space before its Gauss constraint. Its nonnegativity follows from the ambient spin-traced identity in [Operator audit](operator-audit.md#positivity). All original corner fermions and every added fermion mode remain present.

Write
\[
\mathcal F_{r,\beta}(\tau)=S(\tau)-\beta\operatorname{Tr}(\tau H_{r,m}),
\qquad
B_{n,k,q}=1+k+\frac{kn}{q^2}+\frac{k^2}{q},
\qquad
z_{n,k,q}=\frac qn B_{n,k,q}^2.
\tag{2}
\]
The dimensionless functional \(\mathcal F\) is the negative of \(\beta\) times the usual free energy. Its Hamiltonian form is ambient or physical according to the state's space.

Suppose the integers satisfy
\[
q\ge\left\lceil\frac{9k}{4}\right\rceil,
\qquad
9q\le n,
\qquad
z_{n,k,q}\le1.
\tag{3}
\]
For all sufficiently large \(N\), there is one full \(SU(M)\)-singlet state \(\sigma=\sigma_{N,k,q,\beta}\) of finite entropy and energy satisfying
\[
\boxed{\quad
\begin{aligned}
\operatorname{Tr}(\sigma H_{M,m})
&\le\operatorname{Tr}(\rho_NH_{N,m})
+C_{m,I}\left[kn+n^2z_{n,k,q}^{1/7}+n^2e^{-\gamma n^2}\right],\\
S(\sigma)&\ge S(\rho_N)-C_{m,I}kn
-\log(256n/q)-C_{m,I}n^2e^{-\gamma n^2},\\
\mathcal F_{M,\beta}(\sigma)
&\ge\log Z^s_{N,m}(\beta)
-C_{m,I}\left[kn+n^2z_{n,k,q}^{1/7}
+\log(256n/q)+n^2e^{-\gamma n^2}\right].
\end{aligned}
\quad}
\tag{4}
\]
Here \(\gamma>0\) and all constants depend only on \(m,I\), including the fixed spectator-family constants. In particular they are independent of the conditional energy of an individual charge branch. Every charge of the actual corner is retained.

For an explicit consequence, let \(k=k_N\ge1\) satisfy \(k=o(n^{1/4})\), and set
\[
q=\lceil\sqrt n\rceil,
\qquad M_N=N-k+\lceil\sqrt{N-k}\rceil,
\qquad
\theta_N=\left(\frac{(1+k)^4}{n}\right)^{1/14}.
\tag{5}
\]
Then (3) holds eventually, \(M_N>N\), and \(M_N/N\to1\). The same output state obeys, uniformly for \(\beta\in I\),
\[
\boxed{\quad
\begin{aligned}
\operatorname{Tr}(\sigma H_{M_N,m})
&\le\operatorname{Tr}(\rho_NH_{N,m})+C_{m,I}n^2\theta_N,\\
S(\sigma)&\ge S(\rho_N)-C_{m,I}kn,\\
\log Z^s_{M_N,m}(\beta)
&\ge\mathcal F_{M_N,\beta}(\sigma)
\ge\log Z^s_{N,m}(\beta)-C_{m,I}n^2\theta_N.
\end{aligned}
\quad}
\tag{6}
\]
Writing \(p_{r,m}(\beta)=r^{-2}\log Z^s_{r,m}(\beta)\), the actual same-temperature pressure comparison is
\[
\boxed{\qquad
p_{M_N,m}(\beta)\ge p_{N,m}(\beta)-C_{m,I}\theta_N.
\qquad}
\tag{7}
\]
For one-color deletion the pressure error is \(O(n^{-1/14})\), and the entropy loss is \(O(n)\). Equation (6) controls a variational state's energy; it does not compare the two Gibbs energy expectations.

## Actual radial state

Choose one radial IMS pair \(\chi_{\mathrm c},\chi_{\mathrm o}\) from the radial-core source, with radius coefficient \(K=K(m,I)\) fixed throughout the proof. The interior cutoff is one on \(R^2\le KN\) and zero on \(R^2\ge2KN\). Write
\[
\begin{aligned}
u&=\operatorname{Tr}(\rho_N\chi_{\mathrm o}^2),
\qquad p=1-u,
\qquad \tau_N=\chi_{\mathrm c}\rho_N\chi_{\mathrm c}/p,\\
u&\le e^{-\gamma_0N^2},
\qquad
w:=\operatorname{Tr}(\rho_NW_{\mathrm{IMS}})
\le\frac{C}{KN^2}e^{-\gamma_0N^2}.
\end{aligned}
\tag{8}
\]
This is the localized actual Gibbs state. No charge-moment estimate for the distinct Dirichlet Gibbs state is used. The radial cutoff preserves full \(SU(N)\)-singlet support.

For the exterior conditional state \(\tau_{N,\mathrm o}\), IMS gives
\(p\operatorname{Tr}(\tau_NH_{N,m})+u\operatorname{Tr}(\tau_{N,\mathrm o}H_{N,m})
=\operatorname{Tr}(\rho_NH_{N,m})+w\).
Both energies are nonnegative. The radial entropy localization argument, using the exterior Gibbs variational bound, gives
\[
\begin{aligned}
\operatorname{Tr}(\tau_NH_{N,m})
&\le\frac{\operatorname{Tr}(\rho_NH_{N,m})+w}{p},\\
\mathcal F_{N,\beta}(\tau_N)
&\ge\log Z^s_{N,m}(\beta)-\frac{h(u)+\beta w}{p},
\end{aligned}
\tag{9}
\]
where \(h\) is binary entropy. Thus the one-sided energy change and the functional loss are exponentially small on the \(N^2\) scale.

For the separate entropy estimate, put \(D_N=9(N^2-1)\), \(d_N=N^2-1\), and \(g(v)=(v+1)\log(v+1)-v\log v\). The nonnegative oscillator occupation \(Q_N\) has the same kinetic coefficient, hence the same IMS error \(w\). With \(\overline Q_N=\operatorname{Tr}(\rho_NQ_N)\le CN^2\),
\[
\begin{aligned}
u\operatorname{Tr}(\tau_{N,\mathrm o}Q_N)&\le\overline Q_N+w,\\
S(\tau_N)&\ge S(\rho_N)
-\frac{h(u)+u\left[D_Ng\!\left(\frac{\overline Q_N+w}{D_Nu}\right)+8d_N\log2\right]}p\\
&\ge S(\rho_N)-CN^2e^{-\gamma_1N^2}
\end{aligned}
\tag{10}
\]
for some \(\gamma_1>0\). The case \(u=0\) uses the continuous limit. Before the last line, the error is at most \(CN^2u\log(e/u)\); its polynomial factor is absorbed by decreasing the positive exponent. This proves the required entropy estimate without a continuity claim for unbounded energy.

## Corner deletion

Take the actual corner and boundary marginals \(\tau_A=\operatorname{Tr}_B\tau_N\) and \(\tau_B=\operatorname{Tr}_A\tau_N\). Invariance of the full radial cutoff permits the exact Haar identities in the rank-control source to be applied to \(\tau_N\). Its full kinetic and oscillator expectations are \(O(N^2)\), and \(R^2<2KN\). The Haar quartic identity, Yukawa coefficient, and boundary oscillator entropy estimate give
\[
\begin{aligned}
\operatorname{Tr}(\tau_AH_{n,m})
&\le\operatorname{Tr}(\tau_NH_{N,m})+CkN,\\
S(\tau_B)&\le CkN,\\
S(\tau_A)&\ge S(\tau_N)-CkN,\\
\mathcal F_{n,\beta}(\tau_A)
&\ge\mathcal F_{N,\beta}(\tau_N)-CkN.
\end{aligned}
\tag{11}
\]
The entropy line follows from subadditivity. For the energy line, the quartic correction is at most \(k\langle R^4\rangle/(2N)=O_K(kN)\), and the Yukawa correction is at most \(4k|\langle F_N\rangle|/N=O_K(kN)\). The kinetic and mass coefficients are at most one. Their constants depend on the single fixed \(K(m,I)\).

The corner has the uniform input bounds
\[
R_A^2<4Kn,
\qquad
\operatorname{Tr}(\tau_AH_{n,m})\le A_Hn^2,
\qquad
\operatorname{Tr}(\tau_AQ_n)\le A_Qn^2.
\tag{12}
\]
These follow from the bounded rank ratio, the full kinetic and radial bounds, and the Haar positive-potential estimates. Here \(A_H,A_Q\) depend only on \(m,I\). No uniform energy assertion is made for separately normalized charge or spatial branches.

## Actual charge and degree

Write the invariant corner's Schur decomposition as
\[
\tau_A=\bigoplus_\lambda
p_\lambda\frac{1_{V_\lambda}}{d_\lambda}\otimes\omega_\lambda.
\tag{13}
\]
Write \(\tau_{A,\lambda}=1_{V_\lambda}/d_\lambda\otimes\omega_\lambda\) for each normalized nonzero charge branch.
The actual boundary shape theorem uses the continuous relative block \(U(1)\) constraint of the original full singlet, so \(\lambda\) is an integral decreasing zero-sum \(U(n)\) highest weight without an unspecified determinant shift. Every charge obeys
\[
\lambda_{9k+1}\le8k,\qquad
-\lambda_{n-9k}\le8k,\qquad
L_q(\lambda):=\sum_i(|\lambda_i|-8q)_+.
\tag{14}
\]
The indices are valid here because (3) implies \(9k<n\). Clipping at \(8q\), the positive and negative bosonic partitions each have at most \(9k\le4q\) rows. The fermionic partitions have width at most \(8q\). Thus the existing eight cross-normal bosonic species and the actual cross fermions realize the selected conjugate carrier for every charge, without a Casimir cutoff. Its harmonic bosonic degree is exactly \(L_q(\lambda)\).

The degree theorem proves \(L_q\le Q_{AB}\le Q_B\) sectorwise on the embedded-\(U(n)\)-invariant subspace, including the corresponding squares, and hence on the smaller full \(SU(N)\)-singlet space. Its original Gibbs moments therefore follow from the actual boundary-occupation estimates. The full radial multiplier commutes with every corner charge projector, with \(C_2^{SU(n)}\), and with \(L_q\) and \(L_q^2\). Each nonnegative charge moment of \(\tau_N\) is at most its original Gibbs moment divided by \(p\). Hence the actual distribution in (13) satisfies
\[
\begin{aligned}
\overline C:=\sum_\lambda p_\lambda C_\lambda&\le Ckn^2,\\
\overline L:=\sum_\lambda p_\lambda L_q(\lambda)&\le Ckn,\\
\overline {L^2}:=\sum_\lambda p_\lambda L_q(\lambda)^2&\le Ck^2n^2,\\
H(p_\lambda)+\sum_\lambda p_\lambda\log d_\lambda&\le S(\tau_B)\le Ckn.
\end{aligned}
\tag{15}
\]
In transferring the second degree moment, no commutation between the radial cutoff and \(Q_B\) is asserted. It is the charge observable \(L_q^2\) that commutes with the cutoff. The first three bounds come from the full Gibbs state and this positive commuting compression. The last is the exact singlet charge-entropy inequality applied after localization; its boundary occupation mean remains \(O(kN)\) by color isotropy.

The moment parameter of the physical recovery consequently satisfies
\[
\mathcal B
:=1+\frac{\overline L}{n}
+\frac{\overline C}{nq^2}
+\frac{\overline {L^2}}{n^2q}
\le C_{m,I}\left(1+k+\frac{kn}{q^2}+\frac{k^2}{q}\right)
=C_{m,I}B_{n,k,q}.
\tag{16}
\]

## Physical recovery and mixture

Apply the moment recovery theorem to \(\tau_A\). For clarity, it processes one charge at a time. For charge \(\lambda\), use one common Gaussian precision on all \(16nq+8(q^2-1)+9\) real normal coordinates, with frequency proportional to \(a^{-2}(1+L_q(\lambda)/n)\). This frequency is fixed in the corner coordinate on every spatial branch. The common Gaussian is therefore annihilated by the skew normal-connection generator, and has no frequency derivative. The branchwise Gram lower bound \(1-e^{-2n}\) is uniform in \(\lambda\). Every branch uses its own exact finite-dimensional Gram inverse and the same full normal operator-norm cutoff.

In each charge, pairing with one conjugate carrier preserves the complete corner marginal before its controlled normal map. The original corner fermions remain an external identity factor, so the original Yukawa expectation has coefficient one. The exact half-density and equivariant tube map put each branch in the full \(SU(M)\)-singlet space. The physical images of distinct charges need not be orthogonal.

Here are the relevant averaged scales, before the geometry and Young factors are inserted:
\[
\begin{aligned}
\frac{T_{\rm normal}}{n^2}
&\le\frac{C}{\kappa^2\Lambda^2}
\left(1+\frac{\overline L}{n}
+\frac{\overline L}{nq}
+\frac{\overline{L^2}}{n^2q}\right),\\
\frac{E_{\rm corner}}{n^2}
&\le\frac{C}{\Lambda^2}
\left(1+\frac{\overline C}{nq^2}
+\frac{\overline{L^2}}{n^2q}\right),\\
\frac{E_{\rm orbit}}{n^2}
&\le\frac{C}{\Lambda^2}
\left(1+\frac{\overline L}{nq}
+\frac{\overline{L^2}}{n^2q}\right).
\end{aligned}
\tag{17}
\]
The leading corner term is \(C\overline C/(\Lambda^2nq^2)\). Its Gram remainder contains an \(e^{-4n}\overline{L^2}\) term and is bounded by the other terms displayed in that line. Thus an arbitrarily large individual charge is permitted; its contribution is estimated through (15), not a worst-case degree.

The complete recovery theorem averages all charge and spatial branches before invoking the global input energy bound. This is essential because \(\operatorname{Tr}(H_{n,m}\tau_{A,\lambda})\) need not be uniformly bounded by \(A_Hn^2\). On the fixed radial support, each branch obeys
\[
\operatorname{Tr}\tau_{A,\lambda}(T_n+V_n+\mathsf M_{n,m})
\le\operatorname{Tr}(\tau_{A,\lambda}H_{n,m})+24\sqrt{4K}\,n^2.
\tag{18}
\]
Summing (18) with the actual probabilities gives the uniform positive-energy bound needed for the complete multiplication estimate and the coefficient error on the original kinetic term.

Use \(B=B_{n,k,q}\), \(z=z_{n,k,q}\), and choose
\[
\kappa=\delta_{\rm geom}=\eta=\frac14z^{1/7},
\qquad
\Lambda^2=Bz^{-3/7}.
\tag{19}
\]
If \(\mathcal C_{\kappa,\delta_{\rm geom},\eta}\) is the recovery theorem's geometric and Young coefficient, then \(\mathcal C\le Cz^{-2/7}\), its original kinetic coefficient differs from one by at most \(Cz^{1/7}\), and
\[
\frac{\mathcal B\mathcal C}{\Lambda^2}\le C_{m,I}z^{1/7},
\qquad
\Lambda^4\frac qn=z^{1/7}.
\tag{20}
\]
Equations (12), (16), and the full recovery energy bound therefore give
\(\operatorname{Tr}(\sigma H_{M,m})\le\operatorname{Tr}(\tau_AH_{n,m})+Cn^2z^{1/7}\).

For entropy, the state paired in a single charge has entropy \(S(\omega_\lambda)\). The spatial localization loses at most \(\log J\), with \(J\le256n/q\); the subsequent maps are isometries followed by mixtures. Countable entropy concavity gives
\[
\begin{aligned}
S(\sigma)
&\ge\sum_\lambda p_\lambda S(\omega_\lambda)-\log J\\
&=S(\tau_A)-H(p_\lambda)-\sum_\lambda p_\lambda\log d_\lambda-\log J\\
&\ge S(\tau_A)-Ckn-\log(256n/q).
\end{aligned}
\tag{21}
\]
There is no entropy cost for an infinite list of Gaussian frequencies beyond the charge Shannon entropy already displayed. Orthogonality of output charges is not used.

The countable mixture is a trace-class state because the probabilities sum to one. Each individual branch is in the actual physical Hamiltonian form domain. The averaged energy bound, including (18), shows that the sum of their nonnegative physical form energies is finite. Positive spectral truncation then identifies this sum with the mixture's form energy. The positive-mass oscillator comparison implies finite output entropy. Equation (21) follows either from relative-entropy concavity or from finite mixtures with the remaining tail grouped into one normalized state; finite \(H(p_\lambda)\), input entropy, and output entropy justify the limit. No infinite-dimensional common Gram inverse is introduced.

Combining (9)–(12), the recovered energy bound, and (21) proves the energy and entropy lines of (4). Their linear combination proves its functional line, since the entropy loss contains no conditioning logarithm. The full singlet Gibbs variational principle then supplies the first inequality in the last line of (6).

## Rank scale and scope

For \(q=\lceil\sqrt n\rceil\), one has \(q\le2\sqrt n\), \(kn/q^2\le k\), and, eventually under \(k=o(n^{1/4})\), \(k^2/q\le k\). Thus
\[
B_{n,k,q}\le3(1+k),
\qquad
z_{n,k,q}\le18\,\frac{(1+k)^2}{\sqrt n},
\qquad
z_{n,k,q}^{1/7}\le18^{1/7}\theta_N.
\tag{22}
\]
The representation and geometric inequalities in (3) also hold eventually. The terms \(k/n\), \(\log(256n/q)/n^2\), and \(e^{-\gamma n^2}\) are absorbed by \(\theta_N\), while \(\log(256n/q)\) and the exponentially small entropy term are absorbed by \(Ckn\). This proves (6).

The fixed-mass pressure satisfies \(|p_{N,m}|\le C_{m,I}\). Dividing the partition-function inequality in (6) by \(M_N^2\), and using
\(|M_N-N|/n\le(q+k)/n\le C\theta_N\), gives (7). This normalization argument also covers negative pressures.

The output rank is larger than \(N\) because \(q\gg k\). The result is therefore a controlled forward comparison between the actual full-singlet partition functions. It does not estimate a reverse comparison, control the sum of errors over many rank steps, or equate the full rank upper and lower envelopes. A bounded nonconvergent sequence such as \(\sin(\log N)\) changes by \(o(1)\) under these relative-rank steps, illustrating why this local control alone is insufficient. No full-sequence pressure or Gibbs-energy limit, mass-removal limit, low-temperature power, or coefficient is inferred. All constants retain their dependence on the fixed positive mass.

## Conditioning estimate

A separate useful improvement concerns any invariant corner state \(\rho_A\) of energy at most \(A_Hn^2\), if a hard Casimir cutoff is desired for another application. Let \(P\) be a Casimir spectral projection, \(\delta=\operatorname{Tr}(\rho_A(1-P))\), \(s=1-\delta>0\), and \(\rho_{\le}=P\rho_AP/s\). Since \(P\) commutes with both the state and Hamiltonian, the exact two-block functional identity and the ambient Gibbs variational principle give
\[
\boxed{\quad
\mathcal F_{n,\beta}(\rho_{\le})
\ge\mathcal F_{n,\beta}(\rho_A)
-\frac{h(\delta)+\delta\left[
\log Z^{\rm amb}_{n,m}(\beta)-\mathcal F_{n,\beta}(\rho_A)\right]}s.
\quad}
\tag{23}
\]
The [ambient oscillator heat bound](pressure-limit.md#bound-at-fixed-mass) gives
\(\log Z^{\rm amb}_{n,m}(\beta)\le C_{m,I}n^2\), while
\(\mathcal F_{n,\beta}(\rho_A)\ge-\beta A_Hn^2\). Thus the functional loss is bounded by
\(C_{m,I,A_H}n^2\delta/s+h(\delta)/s\). Estimating discarded entropy separately instead gives the larger \(\delta\log(e/\delta)\) modulus. The binary entropy must remain explicit for arbitrarily small actual \(\delta\). Equation (23) is independent of the recovery theorem and is not used to truncate charges in (4)–(7).
