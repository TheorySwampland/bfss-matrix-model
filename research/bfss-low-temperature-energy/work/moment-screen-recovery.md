# Moment screen recovery

A charge-by-charge choice of Gaussian frequency gives physical singlet recovery under charge and occupation moment bounds, without a hard Casimir cutoff. Every charge and flavor branch uses its own exact operator Gram normalization and the same full-normal state for every energy term. Mixing the charge branches costs at most their classical charge entropy in addition to the usual representation entropy. This permits a countable charge distribution with finite moments.

The complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), [growing rank recovery](growing-rank-recovery.md), and the four source–review pairs for the [full normal cutoff](mesoscopic-screen-cutoff.md), [corner derivative](mesoscopic-corner-derivative.md), [orbit and geometric kinetic form](mesoscopic-orbit-kinetic.md), and [multiplication comparison](mesoscopic-screen-potential.md) were read. The carrier is the clipping construction of [Adaptive partial screen](radial-screen-control.md#representation). All twenty-three equations and the complete proof passed [independent review](moment-screen-recovery-review.md). A separate Gibbs application must verify its shape and moment hypotheses.

## Input and statement

Fix \(m,K,E_0>0\), and let \(n,q\) be integers with \(1\le q\) and \(9q\le n\), \(M=n+q\). Let \(\rho\) be an \(SU(n)\)-invariant density matrix on the complete ambient corner Hilbert space. Assume finite entropy, finite Hamiltonian form expectation, and

\[
\rho=\mathbf1_{\{R_A^2\le Kn\}}\rho\mathbf1_{\{R_A^2\le Kn\}},
\qquad
R_A^2=\sum_I\operatorname{Tr}A_I^2,
\qquad
\operatorname{Tr}\rho H_{n,m}\le E_0n^2.
\tag{1}
\]

The input Hamiltonian is the ambient corner form of the prescribed BFSS differential expression with coupling \(g_n^2=1/n\) and the same positive regulator. It is not restricted to singlets; the output Hamiltonian will be the prescribed physical singlet restriction. All original corner fermions are retained.

The corner representation is center neutral. Use its decreasing integral zero-sum highest weights \(\lambda=(\lambda_1,\ldots,\lambda_n)\), probabilities \(p_\lambda\), and dimensions \(d_\lambda\). Require, for every charge with \(p_\lambda>0\),

\[
\lambda_{4q+1}\le8q,\qquad
-\lambda_{n-4q}\le8q.
\tag{2}
\]

Define the clipped bosonic degree, trace-normalized Casimir, and moments by

\[
\begin{aligned}
L_\lambda&=\sum_{i=1}^n(|\lambda_i|-8q)_+,\\
C_\lambda&=\sum_i\lambda_i^2+\sum_i(n+1-2i)\lambda_i,\\
\overline L&=\sum_\lambda p_\lambda L_\lambda,
\qquad \overline C=\sum_\lambda p_\lambda C_\lambda,
\qquad \overline{L^2}=\sum_\lambda p_\lambda L_\lambda^2.
\end{aligned}
\tag{3}
\]

Assume \(\overline C,\overline{L^2}<\infty\). In particular \(\overline L<\infty\). Put

\[
\mathfrak B
=1+\frac{\overline L}{n}
+\frac{\overline C}{nq^2}
+\frac{\overline{L^2}}{n^2q}.
\tag{4}
\]

For \(0<\kappa,\delta,\eta<1/2\), \(\Lambda\ge1\), use

\[
\begin{aligned}
p&=\frac{1+\delta}{(1-\kappa)^2},\qquad
k=p(1+\eta),\\
\mathcal C&=\kappa^{-2}+p(2+\eta^{-1})
+1+\frac{1+\delta^{-1}}{(1-\kappa)^2}.
\end{aligned}
\tag{5}
\]

There is a finite-energy, finite-entropy density matrix \(\sigma\) in the full rank-\(M\) singlet Hilbert space such that

\[
\boxed{\quad
\begin{aligned}
\operatorname{Tr}\sigma H_{M,m}
&\le\operatorname{Tr}\rho H_{n,m}
+(k-1)\operatorname{Tr}\rho T_n
+C\mathfrak B\mathcal C\frac{n^2}{\Lambda^2}
+C_{m,K,E_0}\Lambda^4nq,\\
S(\sigma)
&\ge S(\rho)-H(p_\lambda)
-\sum_\lambda p_\lambda\log d_\lambda
-\log(256n/q).
\end{aligned}
\quad}
\tag{6}
\]

Here \(H(p_\lambda)=-\sum_\lambda p_\lambda\log p_\lambda\). The constants are independent of the ranks, all displayed construction parameters, the state, the number of charges, and the magnitudes of the finite moments. They include fixed constants of the same uniformly bounded positive-gap spectator family used in [growing rank recovery](growing-rank-recovery.md). Its adjoint-gap requirement is vacuous at \(q=1\). Both entropy terms in (6) are finite because the invariant input has finite entropy.

## Carrier and branch

Clip the signed weight into

\[
\mu_i=\operatorname{sgn}(\lambda_i)(|\lambda_i|-8q)_+,
\qquad
\nu_i=\operatorname{sgn}(\lambda_i)\min\{|\lambda_i|,8q\}.
\tag{7}
\]

The two inequalities in (2) say that the positive and negative partitions of \(\mu\) each have at most \(4q\) rows. The partitions of \(\nu\) have width at most \(8q\). Thus the established boson and fermion clipping construction supplies one conjugate screen carrier \(E_\lambda\simeq V_{\bar\lambda}\) in the eight complex normal cross directions and actual cross fermions. Its bosonic polynomial is harmonic of exact degree \(L_\lambda\), and the sum of its positive and negative bosonic color Casimirs is at most \(C_\lambda\). Total fundamental and antifundamental degrees, including the fermions, are equal, so the required relative \(U(1)\) charge is zero. No hard upper bound on \(C_\lambda\) or \(L_\lambda\) is used.

Decompose the invariant input into its charge blocks. For each block, pair the maximally mixed charge factor with \(E_\lambda\), preserving that block's complete corner marginal. Use the fixed translated spectator family and its \(J\le256n/q\) invariant localization cutoffs. These cutoffs commute with every charge isotypic projection. They consequently preserve the averaged moments in (3), as well as the radial support.

Use common conservative bounds and a common radius across all charges and localization branches:

\[
c=c_0\Lambda^2q/n,\qquad
g=g_0\Lambda^2,\qquad
0<c_0\le g_0,\qquad
h=\min(c,g)=c,\qquad
a=\frac{\kappa\sqrt h}{24}.
\tag{8}
\]

The actual inertia operators exceed these fixed bounds; a larger actual gap does not enlarge the chosen radius. Both spectator regularity and the cross gap are required. The full normal dimension \(D=16nq+8(q^2-1)+9\) is independent of the charge, and \(D/2\le Cnq\) throughout \(9q\le n\).

For the charge \(\lambda\), choose the common physical precision on all normal coordinates at frequency

\[
\omega_\lambda
=\frac{32}{a^2}
\left(\frac{L_\lambda}{n}\log3+2\log9+4\right)
\le\frac{C}{a^2}\left(1+\frac{L_\lambda}{n}\right).
\tag{9}
\]

The spectator and relative normal oscillators begin in their vacua at this same precision. Let \(J_{\lambda,u}(A)\) be the uncut carrier isometry after a common right coordinate rotation \(u\in U(8q)\). In each localization branch define

\[
\begin{aligned}
\chi_A(Y)&=\vartheta\!\left(\max_I\|Y_I^{\rm full}\|_{\rm op}/a\right),\\
G_{\lambda,u}(A)&=J_{\lambda,u}(A)^*\chi_A^2J_{\lambda,u}(A),\\
I_{\lambda,u}(A)&=\chi_AJ_{\lambda,u}(A)G_{\lambda,u}(A)^{-1/2},\\
\varepsilon&=e^{-2n},\qquad s_0=1-\varepsilon,
\qquad s_0I\le G_{\lambda,u}\le I,
\qquad I_{\lambda,u}^*I_{\lambda,u}=I.
\end{aligned}
\tag{10}
\]

Here \(0\le\vartheta\le1\), it equals one on \([0,1/2]\), vanishes on \([1,\infty)\), and has almost-everywhere derivative bounded by three. The occupation-band tail proof applies with \(L_*=L_\lambda\), and (9) compensates for its polynomial tail factor at every finite degree. Therefore (10) has the same lower bound for all charges, without summing over their number or carrier dimensions.

The frequency varies only with the charge, not with the corner position. Every metric-compatible normal rotation annihilates the common Gaussian separately in each charge branch. On the original corner fermion factor the maps are \(1_{\mathcal F_n}\otimes I_{\lambda,u}(A)\), so their pointwise isometry preserves every corner multiplication observable, including the original Yukawa operator. Each branch is residual-equivariant and is sent by the exact tube half-density and orbit extension to a full \(SU(M)\)-singlet. No coherent isometry between different charge-dependent Gaussian spaces is assumed. The final construction mixes the separate charge branches.

## All-degree kinetic estimate

The full oscillator energy must retain its degree term when \(L_\lambda\) is unbounded. Equations (9)–(10) and the full normal cutoff theorem give

\[
\begin{aligned}
T_{{\rm normal},\lambda}
&\le\frac{C}{a^2}
\left(1+\frac{L_\lambda}{n}\right)(nq+L_\lambda),\\
\sum_\lambda p_\lambda T_{{\rm normal},\lambda}
&\le\frac{C}{\kappa^2\Lambda^2}
\left[n^2+(n+n/q)\overline L
+\frac{\overline{L^2}}q\right]
\le C\mathfrak B\frac{n^2}{\kappa^2\Lambda^2}.
\end{aligned}
\tag{11}
\]

This is the source of the second degree moment in (4). The estimate already includes the cutoff-gradient term and the Gram inverse. In the last inequality, \(1+q^{-1}\le2\) is sufficient.

The leading flavor-averaged corner derivative estimate is valid for every selected \(E_\lambda\), because each bosonic partition has at most \(4q\) rows. Its physical allowance, averaged over charges, is

\[
\frac1{2M}\,C\frac{n\overline C}{qc}
\le C\frac{n\overline C}{\Lambda^2q^2}
\le C\mathfrak B\frac{n^2}{\Lambda^2}.
\tag{12}
\]

The per-branch scalar Gram and cutoff errors use the unrestricted constants

\[
B_{*,\lambda}\le C\frac nc L_\lambda^2,
\qquad B_0\le C\frac{nq}{c},
\qquad B_h\le C\frac{\kappa^2}{a^2}.
\tag{13}
\]

The noncommuting inverse-Gram derivative and the decomposition \(G_{\lambda,u}^{-1/2}=I+(G_{\lambda,u}^{-1/2}-I)\) are exactly those in the corner derivative source. After the physical factor and charge average they yield

\[
\begin{aligned}
\overline{\mathcal E}_{\rm G}
&\le\frac{C}{\Lambda^2}
\left[
\left(\frac{n\overline{L^2}}q+n\right)e^{-4n}
+q^{-1}e^{-2n}
\right]\\
&\le C\mathfrak B\frac{n^2}{\Lambda^2}.
\end{aligned}
\tag{14}
\]

The degree-dependent term divided by \(n^2/\Lambda^2\) is \(n e^{-4n}\,\overline{L^2}/(n^2q)\), and \(ne^{-4n}\) is uniformly bounded. Thus an unbounded charge support introduces no lost supremum of \(L_\lambda\). The original corner kinetic coefficient remains \(1+\eta\), and the combined corner allowance is at most \(C(1+\eta^{-1})\mathfrak B n^2/\Lambda^2\).

The unspecialized orbit estimate retains the entire normal angular generator and the complete ambient fermion representation. With (8), it gives

\[
\begin{aligned}
\overline{\mathcal E}_{\rm orb}
&\le\frac{C}{\Lambda^2}
\left[n^2+nq+
\frac{\overline{L^2}+n\overline L}{q}
+q^{-1}\right]\\
&\le C\mathfrak B\frac{n^2}{\Lambda^2}.
\end{aligned}
\tag{15}
\]

The bosonic contribution is the charge average of \(L_\lambda(L_\lambda+M-1)/(Mh)\). The fermionic contributions are bounded before averaging on the full physical Fock space by the fixed cross and spectator constants from the orbit source. They do not depend on \(L_\lambda\). The connection may mix cross, spectator, and relative normal coordinates, but preserves total degree at the common precision within each branch. The branch Gram is fixed along the moving block representative's orbit curve.

The base density, normal Jacobian, and translation localization depend only on the geometry, not on the charge. Their bounds remain

\[
\mathcal R\le\frac{2nq}{c}+\frac{q^2-1}{g}
\le C\frac{n^2}{\Lambda^2},
\qquad
W_{\rm loc}\le C\frac{n}{\Lambda^2q^2}.
\tag{16}
\]

Combining their reviewed half-density estimates with (11)–(15), and using \(\mathfrak B\ge1\), proves

\[
\operatorname{Tr}\sigma T_M
\le k\operatorname{Tr}\rho T_n
+C\mathfrak B\mathcal C\frac{n^2}{\Lambda^2}.
\tag{17}
\]

The factor \(n/M\) has again been discarded favorably. Both localization and charge averages are taken before invoking any bound on the original corner energy. The charge functions in (3) commute with the invariant localization cutoffs, so their weighted averages in this calculation are exactly the original moments.

## Multiplication and countable mixture

The pointwise block estimates apply to the same cutoff (10) and every frequency. They use only its deterministic support and its pointwise isometry. Equation (8) gives the necessary upper radius bound, while (1) gives

\[
\|F_n(A)\|\le24\sqrt K\,n^2,\qquad
\operatorname{Tr}\rho(T_n+V_n+\mathsf M_{n,m})
\le(E_0+24\sqrt K)n^2.
\tag{18}
\]

The rank-factor error in the positive corner multiplication terms is \(q/n\) times their expectation. Their charge and localization averages return exactly to the original expectation in (18). The complete multiplication comparison is therefore

\[
\operatorname{Tr}\sigma(V_M+\mathsf M_{M,m}+F_M)
\le\operatorname{Tr}\rho(V_n+\mathsf M_{n,m}+F_n)
+C_{m,K,E_0}\Lambda^4nq.
\tag{19}
\]

No charge-conditioned or localization-conditioned input is assumed to have a uniformly bounded normalized energy. Equations (17) and (19) prove the energy part of (6) after averaging those conditional states.

For a precise entropy calculation, write the original invariant state as

\[
\rho=\bigoplus_\lambda p_\lambda
\frac{I_{V_\lambda}}{d_\lambda}\otimes\rho_\lambda^{\rm mult},
\qquad
S(\rho)=H(p_\lambda)
+\sum_\lambda p_\lambda
\left(\log d_\lambda+S(\rho_\lambda^{\rm mult})\right).
\tag{20}
\]

All summands are nonnegative, and finite input entropy makes every displayed weighted sum finite. For each normalized charge block, the singlet pairing removes exactly \(\log d_\lambda\); the finite localization partition loses at most \(\log J\); and each subsequent normal and geometric branch isometry preserves the spectrum. Concavity of the flavor mixture then gives a physical charge-branch state \(\sigma_\lambda\) satisfying

\[
S(\sigma_\lambda)
\ge S(\rho_\lambda^{\rm mult})-\log J,
\qquad
\sigma=\sum_\lambda p_\lambda\sigma_\lambda,
\qquad
S(\sigma)\ge\sum_\lambda p_\lambda S(\sigma_\lambda).
\tag{21}
\]

Distinct \(\sigma_\lambda\) need not have orthogonal ranges because their frequencies differ. Accordingly (21) does not retain the classical term \(H(p_\lambda)\). Combining (20)–(21) proves exactly the entropy statement in (6), without assuming a common Gram or a coherent direct-sum isometry across different frequencies.

The countable construction is well defined. Every individual charge carrier is finite dimensional and has a finite degree, so its same-state form-domain argument is the reviewed one. The charge mixture converges in trace norm because its positive summands have traces \(p_\lambda\). Equations (11)–(19), interpreted first on finite charge sums without renormalizing their weights, bound the total positive kinetic and multiplication expectations by the finite input positive forms and moments. For the positive multiplication terms, use the separate deterministic quartic and scalar mass inequalities underlying (19); the complete Yukawa operator is also uniformly bounded on the common compact support at each fixed \(n,q,\Lambda,a\). Hence the resulting mixture has finite physical form expectation. The full singlet subspace is closed, and each summand lies in it. The zero-trace normal cutoff, localized Dirichlet approximation, and geometric half-density bounds put each summand in the prescribed physical form domain before mixing.

Finite positive-mass oscillator expectation gives finite entropy of \(\sigma\). Countable entropy concavity in (21) can also be reduced to finite concavity: group all omitted labels into one normalized remainder state, discard its nonnegative entropy, and increase the retained finite set. All charge and localization estimates above remain averaged before using (18). No interchange of an uncontrolled infinite-degree supremum with the Gram or derivative estimate is made.

## Parameter consequence

Let \(b\ge1\) satisfy \(\mathfrak B\le C_0b\) with a fixed constant \(C_0\), and put

\[
z_b=\frac qn b^2,\qquad
0<z_b\le1,\qquad
\kappa=\delta=\eta=\frac14z_b^{1/7},
\qquad
\Lambda^2=bz_b^{-3/7}.
\tag{22}
\]

The coefficient loss is \(O(z_b^{1/7})\), \(\mathfrak B\mathcal C/\Lambda^2\le C C_0z_b^{1/7}\), and \(\Lambda^4q/n=z_b^{1/7}\). Therefore (6) and (18) give

\[
\boxed{\quad
\begin{aligned}
\operatorname{Tr}\sigma H_{n+q,m}
&\le\operatorname{Tr}\rho H_{n,m}
+C_{m,K,E_0,C_0}n^2z_b^{1/7},\\
S(\sigma)
&\ge S(\rho)-H(p_\lambda)
-\sum_\lambda p_\lambda\log d_\lambda
-\log(256n/q).
\end{aligned}
\quad}
\tag{23}
\]

Thus \((q/n)b^2\to0\), together with subquadratic charge and localization entropy terms, suffices for a recovery with both energy allowance and entropy loss \(o(n^2)\). One may take \(b=\mathfrak B\), or a simpler uniform bound on it. The moment and shape assumptions have been left explicit; verifying them for a reduced Gibbs state, and drawing any pressure comparison from that application, are separate tasks. This theorem alone proves no rank, mass-removal, or low-temperature limit.
