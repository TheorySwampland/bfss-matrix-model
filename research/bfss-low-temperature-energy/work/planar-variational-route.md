# Planar variational route

This note proves a rank-uniform finite-dimensional approximation of the **actual full-singlet quantum pressure** in [the problem](../input/problem.md). For every fixed positive scalar mass and compact positive inverse-temperature interval, truncating the total bosonic oscillator occupation at \(K N^2\) changes the normalized pressure by at most \(C_{m,I}(1+\log K)/K\). Thus a planar limit for these finite singlet compressions, with an error vanishing as \(K\to\infty\), would establish the continuum pressure limit without interchanging a Trotter limit and the rank limit. The finite-compression planar limit and the differentiability needed for an energy limit remain unproved.

The entry and complete problem were read. The derivation below uses the established finite-mass form and thermal bounds in [pressure-limit.md](pressure-limit.md); it does not assume gauge/gravity duality, phase quenching, a pressure limit, or a mass-removal limit. Independent subagents checked the localization estimate, the entropy argument, the singlet restriction, and the sign of the pressure rearrangement; a separate final audit is recorded in [galerkin-review.md](galerkin-review.md).

## Finite compression

Write \(d=N^2-1\), \(D=9d\), and use the mass-\(N\), frequency-one oscillator

\[
Q_N=\frac{P^2}{2N}+\frac N2 r^2-\frac D2.
\]

Its eigenvalues are the nonnegative integers. It commutes with the gauge action. On the full singlet Hilbert space set

\[
P_{N,K}=\mathbf1_{[0,K N^2]}(Q_N),\qquad
H_{N,m}^{(K)}=P_{N,K}H_{N,m}P_{N,K}\big|_{\operatorname{Ran}P_{N,K}},
\]

\[
Z_{N,m}^{(K)}(\beta)=\operatorname{Tr}_{\operatorname{Ran}P_{N,K}}
e^{-\beta H_{N,m}^{(K)}},\qquad
p_{N,m}^{(K)}(\beta)=N^{-2}\log Z_{N,m}^{(K)}(\beta).
\tag{1}
\]

The projection in (1) includes every fermionic singlet-compatible state; there is no fermionic occupation restriction. Hermite functions tensored with the finite fermion space belong to the operator domain of the polynomial Schrödinger operator, so the finite compression is unambiguous.

**Theorem.** Fix \(m>0\) and a compact interval \(I\subset(0,\infty)\). There are finite constants \(C_{m,I}\) and \(K_{m,I}\), independent of \(N\ge2\), such that

\[
0\le p_{N,m}(\beta)-p_{N,m}^{(K)}(\beta)
\le C_{m,I}\frac{1+\log K}{K},
\qquad \beta\in I,\quad K\ge K_{m,I}.
\tag{2}
\]

The lower inequality follows from the min–max principle for compression. The proof of the upper inequality follows in the next three subsections.

### Moment control

The previously proved form bound is

\[
H_{N,m}\ge T+\frac{Nm^2}{4}r^2-\frac{32d}{m^2}
\ge c_m\left(Q_N+\frac D2\right)-\frac{32d}{m^2},
\qquad c_m=\min\{1,m^2/2\}.
\tag{3}
\]

The finite-mass pressure bound and convex secants give \(\langle H_{N,m}\rangle_{\beta,m}\le B_{m,I}N^2\), uniformly for \(\beta\in I\). Hence the singlet Gibbs state \(\rho=Z^{-1}e^{-\beta H_{N,m}}\) satisfies

\[
\operatorname{Tr}\rho Q_N\le A_{m,I}N^2.
\tag{4}
\]

Only this first oscillator moment will be used. No inference that powers preserve the form inequality (3) is needed.

### Oscillator localization

Let \(P_L=\mathbf1_{[0,L]}(Q_N)\). Every term of \(H_{N,m}\) changes total oscillator occupation by at most four. Moreover,

\[
\|P_LH_{N,m}P_L\|
\le C_m\left[L+N^2+\frac{(L+N^2)^2}{N}\right].
\tag{5}
\]

Here and below the operator norm may be taken before restricting to singlets, which only makes the estimate stronger. To verify (5), the quadratic terms have norm \(O_m(L+D)\). The pointwise Yukawa norm is at most \(\sqrt{32Nd}\,r\), whose compression has norm at most \(C\sqrt{d(L+D)}\le C(L+N^2)\). The quartic potential satisfies \(0\le V\le Nr^4\). A direct radial estimate controls its compression: put \(M_1=Nr^2/2\) and \(Q_1=T+M_1=Q_N+D/2\). Integration by parts gives

\[
2\operatorname{Re}\langle T\psi,M_1\psi\rangle
=\frac12\int r^2|\nabla\psi|^2-\frac D2\|\psi\|^2
\ge-\frac D2\|\psi\|^2.
\]

Consequently \(\|M_1\psi\|^2\le\|Q_1\psi\|^2+(D/2)\|\psi\|^2\), and

\[
\|r^2P_L\|\le\frac2N\sqrt{(L+D/2)^2+D/2}.
\]

It follows that \(\|P_LVP_L\|\le N\|r^2P_L\|^2\le C(L+N^2)^2/N\), establishing (5). In particular, the estimate keeps the actual rank dependence of the BFSS coefficients; degree and coercivity alone would not suffice.

Choose a fixed Lipschitz function \(\theta\) equal to zero on \(( -\infty,1]\) and \(\pi/2\) on \([2,\infty)\). With \(W=K N^2\), define

\[
f=\cos\theta(Q_N/W),\qquad g=\sin\theta(Q_N/W),\qquad f^2+g^2=1.
\]

The operator \(f\) has finite range contained in \(P_{N,2K}\); \(g-1\) also has finite range. Define the localization error

\[
R=fH_{N,m}f+gH_{N,m}g-H_{N,m}.
\]

If \(\Pi_n=\mathbf1_{\{n\}}(Q_N)\), its exact occupation blocks are

\[
\Pi_nR\Pi_\ell
=-\frac12\left[(f_n-f_\ell)^2+(g_n-g_\ell)^2\right]
\Pi_nH_{N,m}\Pi_\ell.
\tag{6}
\]

These blocks vanish unless \(|n-\ell|\le4\), and unless both indices lie in the enlarged transition shell \([W-4,2W+4]\). Their scalar multipliers have magnitude at most \(C/W^2\). There are at most nine occupation diagonals; each diagonal has norm bounded by the largest corresponding block norm because its input and output sectors are orthogonal. Thus (5) gives

\[
\|R\|\le\frac{C}{W^2}\|P_{2W+4}H_{N,m}P_{2W+4}\|
\le\frac{C_m}{N},\qquad K\ge2.
\]

The shell has \(Q_N\ge W/2\). Equation (4) therefore improves its Gibbs expectation to

\[
|\operatorname{Tr}\rho R|
\le\|R\|\operatorname{Tr}\rho\mathbf1_{[W-4,2W+4]}(Q_N)
\le\frac{C_{m,I}}{KN}.
\tag{7}
\]

This is an exact quantum localization argument, not a semiclassical approximation. Since \(f\) and \(g-1\) have finite Hermite range, (6) first holds on the operator core and extends with a bounded finite-rank remainder. Applying it to finite spectral truncations of \(\rho\) and then taking their limit justifies (7) and the associated energy traces.

### Entropy control

Set

\[
r=\operatorname{Tr}(g\rho g)\le\frac{A_{m,I}}K,
\qquad
\sigma=\frac{f\rho f}{1-r},\qquad
\tau=\frac{g\rho g}{r}.
\]

The case \(r=0\) follows by omitting \(\tau\). For sufficiently large \(K\), \(0\le r\le1/2\). The isometry \(\psi\mapsto f\psi\otimes|0\rangle+g\psi\otimes|1\rangle\), followed by dephasing the two-dimensional flag, gives

\[
S(\rho)\le h_2(r)+(1-r)S(\sigma)+rS(\tau).
\tag{8}
\]

Both branches remain singlets. Since \(g\) commutes with \(Q_N\), \(r\operatorname{Tr}\tau Q_N\le A_{m,I}N^2\). The entropy variational bound against the **unrestricted** oscillator Gibbs state, at inverse temperature \(r\), gives

\[
\begin{aligned}
S(\tau)
&\le r\operatorname{Tr}\tau Q_N
+8d\log2-D\log(1-e^{-r})\\
&\le N^2\left[B_{m,I}+9\log(1/r)\right].
\end{aligned}
\tag{9}
\]

Enlarging the comparison trace in (9) does not change the support of \(\tau\) or of the trial state \(\sigma\). It merely supplies an entropy upper bound. In particular, no assertion that gauge projection has negligible entropy cost is made.

Supersymmetric positivity gives \(H_{N,m}\ge0\) on singlets. Using (7),

\[
(1-r)\operatorname{Tr}\sigma H_{N,m}
\le\operatorname{Tr}\rho H_{N,m}+\frac{C_{m,I}}{KN}.
\tag{10}
\]

The Gibbs variational principle for the finite compression, together with (8)–(10), yields

\[
\log Z_{N,m}
\le(1-r)\log Z_{N,m}^{(2K)}
+h_2(r)+rS(\tau)+\frac{C_{m,I}}{KN}.
\tag{11}
\]

It is necessary to retain the factor \(1-r\); the pressure need not be nonnegative. The oscillator vacuum tensored with an invariant fermion vacuum belongs to every cutoff and has energy

\[
d\left[\frac94(1+m^2)+9\right].
\]

Therefore \(\log Z_{N,m}^{(2K)}\ge-\beta d[9(1+m^2)/4+9]\). Subtracting this logarithm from (11), using (9) and \(r\le A_{m,I}/K\), proves (2), after renaming \(2K\) as \(K\).

## Planar consequence

For fixed \(K\), the matrix in (1) is finite. Its ambient dimension obeys

\[
\dim\operatorname{Ran}P_{N,K}
\le2^{8d}\binom{\lfloor KN^2\rfloor+9d}{9d},
\]

so

\[
\limsup_{N\to\infty}N^{-2}\log\dim\operatorname{Ran}P_{N,K}
\le8\log2+(K+9)\log(K+9)-K\log K-9\log9.
\tag{12}
\]

The singlet compression retains its exact interacting matrix elements; (12) does not replace it with independent oscillators.

Write \(p_K^+(\beta)=\limsup_Np_{N,m}^{(K)}(\beta)\) and \(p_K^-(\beta)=\liminf_Np_{N,m}^{(K)}(\beta)\). The theorem proves the exact envelope identities

\[
\limsup_Np_{N,m}(\beta)=\lim_{K\to\infty}p_K^+(\beta),\qquad
\liminf_Np_{N,m}(\beta)=\lim_{K\to\infty}p_K^-(\beta).
\tag{13}
\]

Both limits in \(K\) are monotone, since nested Galerkin spaces increase the heat trace. In particular, existence of the full-sequence rank limit for every fixed \(K\) suffices for existence of the continuum full-sequence pressure. More generally it is enough to prove \(p_K^+-p_K^-\to0\). This removes the ultraviolet approximation issue from that strategy. It does not prove the remaining rank comparison inside a fixed oscillator window.

Even if that rank comparison is established, an energy limit at **every** inverse temperature still requires a differentiability argument or a separate control of the energy. The convex derivative criterion in [pressure-limit.md](pressure-limit.md#derivative-criterion) only gives energy convergence at differentiability points. Constants in (2) are allowed to diverge as \(m\downarrow0\); the theorem does not exchange rank and mass removal.

## Applicable literature boundary

Primary sources were checked directly, including the newer results that relax ordinary convexity. They do not presently supply the missing fixed-window or continuum BFSS rank comparison.

* [Guionnet–Maurel-Segala, *Combinatorial aspects of matrix models*, Theorems 1.1, 1.2 and 3.3](https://arxiv.org/abs/math/0503064) proves uniqueness and free-energy convergence in a small perturbation regime, with additional convexity or cutoff hypotheses. Positive scalar mass does not make the BFSS quartic globally convex, as the explicit two-matrix Hessian in [planar-existence.md](planar-existence.md#why-a-direct-convexity-route-fails) shows.
* [Dabrowski, *A Laplace Principle for Hermitian Brownian Motion and Free Entropy I*, Theorem A and the introductory definition of its potential class](https://arxiv.org/abs/1604.06420) uses bounded-below convex subquadratic functionals with Lipschitz derivative and a noncommutative approximation condition. The BFSS quartic action fails these hypotheses. The paper distinguishes upper and lower rate functions outside the class where equality is proved; invoking a free-entropy variational principle does not by itself remove their gap.
* [Guionnet–Maurel-Segala, *Matrix models at low temperature*, Theorems 2.2, 2.5 and 2.7](https://arxiv.org/abs/2210.05239) does cover adding negative commutator squares to suitable trapping potentials. Those statements give spectral tightness and Schwinger–Dyson equations for limit points, rather than a general uniqueness theorem. Its special strong-commutator analysis concerns two matrices with separate one-variable potentials. It does not establish the nine-matrix quantum singlet pressure. The introduction of the January 2025 version explicitly distinguishes these special cases from the unresolved general multimatrix free-energy limit.
* [Parraud–Schnelli, *The free energy of matrix models*, Theorem 1.1 and Assumption 3.2](https://arxiv.org/abs/2310.12948) weakens convexity to a uniform moment condition satisfied by trapping potentials, but its expansion still requires \(0\le\lambda\le c_V\), a small perturbation of independent GUE matrices. The July 2025 version does not extend this conclusion to arbitrary strong coupling. Introducing more time slices is also not a proof that its constants remain uniform in the time discretization.

These scope checks do not prove that no different planar-limit theorem can apply. They identify the precise hypotheses absent from the direct proposed applications. The finite-singlet compression theorem above is independent of those external results.

## Remaining variational task

The conventional Euclidean representation has genuinely complex weights, as proved by the explicit finite-rank certificate in [euclidean-sign.md](euclidean-sign.md). Replacing that fermion factor by its modulus would introduce a separate average-phase problem.

The compression theorem gives a distinct route with neither a sign replacement nor a Trotter exchange: prove a unique normalized Gibbs variational value in the finite spaces (1), or a rank comparison whose error vanishes as their occupation parameter increases. Such a theorem would resolve fixed-mass pressure existence. Its hypotheses must control the exact singlet entropy and the interacting compressed Hamiltonian; finite dimensionality alone does not do this. Mass removal, differentiability at every required temperature, and the low-temperature coefficient would remain separate requirements.

The subsequent [interacting rank control](interacting-rank-control.md) supplies an actual Gibbs comparison before truncation: deleting \(k\) colors costs \(O(kN)\) in expected energy and boundary entropy. The corner state carries nontrivial \(SU(N-k)\) representations, yielding a charged multiplicity partition function divided by representation dimension rather than the smaller-rank singlet trace. A quantitative Casimir bound controls an auxiliary rotor neutralization, but no such operation inside BFSS is established. The same note uses this Galerkin theorem to remove the entire one-matrix Gram witness sector with vanishing pressure-density cost. These results isolate the remaining charged-sector and rank-uniqueness tasks without assuming either one solved.
