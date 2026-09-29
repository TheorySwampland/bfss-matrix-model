# Gram entropy

This note proves a rank-uniform entropy bound for the full Yukawa-tilted singlet mixture in [Gibbs trial](gibbs-trial.md#correlated-fermion-gaussian). At fixed oscillator frequency \(\omega>0\), the entropy density remains positive for every sufficiently small fixed tilt \(\tau\), independently of \(N\). It also bounds the normalized Yukawa expectation, radius, and kinetic energy. The subsequent [normalized quartic theorem](normalized-quartic-control.md) completes the energy estimate on a rank-independent tilt interval. A single-matrix specialization below has a simpler exact quartic identity. The Gaussian operator lemma, color Casimir estimate, and kinetic estimate have passed an [independent review](correlated-review.md).

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read. All states below belong to the exact gauge-singlet space of that problem. Write \(d=N^2-1\), \(D=9d\), \(F(x)=V_F(x)\), and

\[
F(x)=\sum_{I,a}x_I^a B_{Ia},\qquad
d\mu_\omega(x)=|\phi_\omega(x)|^2dx,
\qquad
\mathbb E_\omega x_I^a x_J^b
=\frac{\delta_{IJ}\delta_{ab}}{2N\omega}.
\]

Let \(P_s\) be the projection onto the fermion singlets \(\mathcal F_s\), with dimension \(M_N\). Define

\[
G_\tau=P_s\mathbb E_\omega e^{-\tau F(x)}P_s\big|_{\mathcal F_s},
\qquad Z_\tau=\operatorname{Tr}_{\mathcal F_s}G_\tau.
\]

The nonzero eigenvalues of the correlated state \(\rho_\tau\) are exactly those of \(G_\tau/Z_\tau\).

## Gaussian operator lemma

**Lemma.** For self-adjoint matrices \(A_1,\ldots,A_n\), independent standard real Gaussian variables \(g_i\), and \(X=\sum_i g_iA_i\), put \(\sigma^2=\|\sum_iA_i^2\|\). Then, for every real \(u\),

\[
I\preceq\mathbb E e^{uX}
\preceq e^{u^2\sigma^2/2}I.
\tag{1}
\]

**Proof.** Symmetry gives \(\mathbb E e^{uX}=\mathbb E\cosh(uX)\succeq I\). The upper bound follows from an operator-valued Gaussian moment bound, proved here to avoid an invalid appeal to operator convexity of the exponential.

Represent scalar Gaussian multiplication on symmetric Fock space, equivalently the orthogonal Hermite-chaos decomposition of \(L^2\) of the Gaussian measure. On the degree-\(k\) subspace, the raising block of \(X\) is

\[
C_k\xi=\sqrt{k+1}\,\operatorname{Sym}
\left(\sum_i e_i\otimes A_i\xi\right).
\]

The symmetrization is an orthogonal projection, and

\[
\left\|\sum_i e_i\otimes A_i\xi\right\|^2
=\left\langle\xi,\sum_iA_i^2\xi\right\rangle
\le\sigma^2\|\xi\|^2.
\]

Thus \(\|C_k\|\le\sqrt{k+1}\sigma\); the lowering block is \(C_k^*\). A vacuum-to-vacuum product of \(2p\) blocks is indexed by a nonnegative up/down path. Bounding every block by its norm, and summing the paths, gives exactly the scalar Gaussian moment:

\[
\|\mathbb E X^{2p}\|
\le(2p-1)!!\,\sigma^{2p}.
\]

Indeed, the scalar one-mode raising and lowering coefficients are \(\sqrt{k+1}\) and \(\sqrt{k}\), so the sum of these path weights is the vacuum expectation of \((a+a^*)^{2p}\), namely \((2p-1)!!\). Odd moments vanish. Summing the exponential series proves the upper bound in (1). All series and integrals converge: in finite dimension \(\|X\|\) is bounded by a constant times \(|g|\), whose exponential moments are finite. \(\square\)

The statement in (1) uses the scalar norm \(\sigma^2\). It does not assert the generally stronger matrix-valued comparison \(\mathbb E e^{uX}\preceq\exp((u^2/2)\sum_iA_i^2)\).

## Color Casimir bound

For \(k\) complex adjoint fermion species, the gauge representation is

\[
\mathcal R_k=\bigwedge(\mathbb C^k\otimes\mathfrak{sl}_N\mathbb C).
\]

With the generator normalization \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), every irreducible component of this representation has quadratic Casimir bounded by

\[
C_2\big|_{\mathcal R_k}
\preceq\frac{k(k+1)}3Nd\,I.
\tag{2}
\]

To prove (2), use roots of squared length \(2\) and let \(\rho\) be the Weyl vector. Every weight \(\mu\) of \(\mathcal R_k\) satisfies \(\mu\le2k\rho\) in the root order: for every positive root \(\alpha\), the difference between its positive and negative occupation numbers is at most \(k\), while \(\sum_{\alpha>0}\alpha=2\rho\). In particular, every dominant highest weight \(\lambda\) satisfies this inequality. The Casimir is \((\lambda,\lambda+2\rho)\), which is monotone in the dominant root order, because

\[
C_2(\nu)-C_2(\lambda)
=(\nu-\lambda,\nu+\lambda+2\rho)\ge0
\quad\text{if }\nu\ge\lambda\text{ are dominant}.
\]

Finally \(\|\rho\|^2=Nd/12\), so \(C_2(2k\rho)=k(k+1)Nd/3\). This convention gives \(C_2(\mathrm{adj})=2N\), agreeing with the structure-constant identity in the [fermion estimate](pressure-limit.md#fermion-estimate).

For each fixed spatial index \(I\), diagonalize the real symmetric matrix \(\Gamma^I\). Its eigenvalues are eight copies of \(+1\) and eight copies of \(-1\). The corresponding two sets of eight real adjoint fermion species each carry \(\mathcal R_4\); write their commuting gauge generators as \(Q_+^a,Q_-^a\). Up to a common sign fixed by the convention for the gauge generator,

\[
B_{Ia}=Q_+^a-Q_-^a.
\]

The exact coefficient has no additional factor: both the Yukawa coefficient and a real-fermion gauge generator are \(\pm(i/2)f^{abc}\psi^b\psi^c\). For self-adjoint \(Q_+^a,Q_-^a\),

\[
\begin{aligned}
\sum_a B_{Ia}^2
&\preceq2\sum_a(Q_+^a)^2+2\sum_a(Q_-^a)^2\\
&\preceq\frac{80}{3}Nd\,I.
\end{aligned}
\]

Summing the nine indices gives the full fermion-space bound

\[
\boxed{\quad\sum_{I,a}B_{Ia}^2\preceq240Nd\,I.\quad}
\tag{3}
\]

The diagonalization of \(\Gamma^I\) can be chosen separately for each \(I\); only the bound on each positive sum is used.

## Entropy theorem

Apply (1) with \(A_{Ia}=B_{Ia}/\sqrt{2N\omega}\), and then compress to \(\mathcal F_s\). Equation (3) yields

\[
\boxed{\qquad
I_{\mathcal F_s}\preceq G_\tau
\preceq\exp\!\left(\frac{60\tau^2d}{\omega}\right)I_{\mathcal F_s}.
\qquad}
\tag{4}
\]

In particular the tilted vectors are linearly independent for every real \(\tau\), and

\[
\log\operatorname{cond}(G_\tau)
\le\frac{60\tau^2d}{\omega}.
\tag{5}
\]

If \(\lambda_j\) are its eigenvalues, then

\[
\begin{aligned}
S(\rho_\tau)
&=\log Z_\tau-\frac1{Z_\tau}\sum_j\lambda_j\log\lambda_j\\
&\ge\log M_N-\frac{60\tau^2d}{\omega}.
\end{aligned}
\tag{6}
\]

Combining this with the established singlet count gives

\[
\boxed{\quad
\liminf_{N\to\infty}\frac{S(\rho_\tau)}{N^2}
\ge\frac74-\frac{60\tau^2}{\omega}.
\quad}
\tag{7}
\]

This is strictly positive whenever \(\tau^2<7\omega/240\), with \(\tau\) fixed independently of \(N\). The scalar regulator does not appear in this entropy bound.

The subsequent [exact reference entropy](cutoff-rank-comparison.md#explicit-entropy-witness) strengthens the coefficient in (7). Since \(N^{-2}\log M_N\to s_F\), equation (6) gives \(\liminf_N S(\rho_\tau)/N^2\ge s_F-60\tau^2/\omega\), and \(s_F\ge C_9=13149642707/3273098400\). Thus the sufficient entropy range improves to \(\tau^2<C_9\omega/60\). This change alone gives no additional control of the energy or its small-energy scale; those estimates retain their separate parameter restrictions.

There is also a simpler bound independent of (1) and (3). The global estimate \(\|F(x)\|\le\sqrt{32Nd}\,|x|\), together with Gaussian concentration for the radius, gives

\[
\log\|G_\tau\|
\le\frac{12|\tau|d}{\sqrt\omega}
+\frac{8\tau^2d}{\omega}.
\]

Its linear term already preserves positive entropy for sufficiently small fixed \(\tau\), but (4) supplies the requested quadratic control.

## Normalized moment

Put \(L_N(\tau)=\log(Z_\tau/M_N)\). A scalar positive spectral measure represents \(Z_\tau\): at each \(x\), use the spectral measure of \(F(x)\) weighted by the positive projection \(P_s\), and integrate in \(x\). Gaussian parity makes this measure symmetric. Therefore \(L_N\) is even and convex. Equation (4) implies

\[
0\le L_N(\tau)\le\frac{60\tau^2d}{\omega}.
\]

For \(\tau>0\), convexity and the secant from \(\tau\) to \(2\tau\) give

\[
0\le L_N'(\tau)
\le\frac{L_N(2\tau)-L_N(\tau)}\tau
\le\frac{240\tau d}{\omega}.
\tag{8}
\]

The physical mixed state has Yukawa expectation

\[
\langle V_F\rangle_{\rho_\tau}=-L_N'(\tau),
\qquad
-\frac{240\tau d}{\omega}
\le\langle V_F\rangle_{\rho_\tau}\le0.
\tag{9}
\]

Gaussian integration by parts and the linear homogeneity of \(F\) give the exact radius identity

\[
\langle r^2\rangle_{\rho_\tau}
=\frac{9d+\tau L_N'(\tau)}{2N\omega}
\le\frac{d}{2N\omega}
\left(9+\frac{240\tau^2}{\omega}\right).
\tag{10}
\]

Thus the regulator contribution satisfies

\[
\left\langle\frac{Nm^2}{2}r^2\right\rangle_{\rho_\tau}
\le\frac{m^2d}{4\omega}
\left(9+\frac{240\tau^2}{\omega}\right).
\tag{11}
\]

These estimates control normalized expectations directly; they do not demand that every tilted vector have the same norm or energy.

## Kinetic estimate

Writing \(f_\tau(x)=e^{-\tau F(x)/2}P_s\), the kinetic energy has the exact identity

\[
\langle T\rangle_{\rho_\tau}
=\frac{9d\omega}{4}
-\frac{\tau\omega}{4}L_N'(\tau)
+\frac1{2NZ_\tau}
\mathbb E_\omega\sum_{I,a}
\|\partial_{x_I^a}f_\tau(x)\|_{\mathrm{HS}}^2.
\tag{12}
\]

The derivative term in (12) is also bounded using the Gaussian Fock-space argument. Let \(\mathcal N\) denote the Hermite-chaos number operator, and regard \(f_\tau\) as a vector-valued Gaussian function. The standard Gaussian Dirichlet-form identity gives

\[
\frac1{2NZ_\tau}\mathbb E_\omega
\sum_{I,a}\|\partial_{x_I^a}f_\tau\|_{\mathrm{HS}}^2
=\omega\langle\mathcal N\rangle_{f_\tau},
\tag{13}
\]

where the right side is normalized by \(Z_\tau\). Set \(\sigma^2=\|\sum_{I,a}B_{Ia}^2/(2N\omega)\|\le120d/\omega\). For a unit fermion vector \(\chi\), the degree-\(k\) component obeys

\[
\left\|\Pi_k e^{-\tau X/2}(\Omega\otimes\chi)\right\|
\le e^{\tau^2\sigma^2/8}
\frac{(|\tau|\sigma/2)^k}{\sqrt{k!}}.
\tag{14}
\]

Here \(X=\sum g_iA_i\) is the operator from (1), and \(\Omega\) is the Gaussian vacuum. To obtain (14), expand the exponential and bound every path from degree zero to degree \(k\) by the block norms used in the proof of (1). Their sum is the corresponding scalar oscillator coefficient, since

\[
e^{z(b^*+b)}\Omega=e^{z^2/2}
\sum_{k\ge0}\frac{z^k}{\sqrt{k!}}|k\rangle,
\qquad z=|\tau|\sigma/2,
\]

where \(b\) is the one-mode annihilation operator.

Consequently, for every \(s>0\), summing over the orthonormal basis of \(\mathcal F_s\) gives

\[
\langle f_\tau,e^{s\mathcal N}f_\tau\rangle_{L^2(\mu_\omega;\mathrm{HS})}
\le M_N\exp\!\left[
\frac{\tau^2\sigma^2}{4}(1+e^s)\right].
\]

After division by \(Z_\tau\ge M_N\), scalar Jensen inequality for the spectral measure of \(\mathcal N\) yields

\[
\langle\mathcal N\rangle_{f_\tau}
\le\frac{\tau^2\sigma^2(1+e^s)}{4s}.
\tag{15}
\]

In particular \(s=1\) and (12)–(15) prove

\[
\boxed{\quad
\langle T\rangle_{\rho_\tau}
\le\frac{9d\omega}{4}
-\frac{\tau\omega}{4}L_N'(\tau)
+30(1+e)\tau^2d.
\quad}
\tag{16}
\]

The same bound with the nonpositive derivative term discarded is valid for either sign of \(\tau\), because \(\tau L_N'(\tau)\ge0\). This is a bound for the normalized mixed-state energy and does not impose a separate bound on each tilted vector.

The exponential weighted sum following (14) is finite for every \(s>0\), so these estimates also justify the Gaussian Dirichlet-form domain and the use of the number-operator identity (13). They do not require a prior bound on the derivative energy.

## Single-matrix corollary

Retain only \(F_1(x_1)=\sum_a x_1^aB_{1a}\) in the tilt, while keeping the full BFSS Hamiltonian in its energy expectation. Denote the resulting Gram matrix, state, and logarithmic normalization by \(G_{1,\tau}\), \(\rho_{1,\tau}\), and \(L_{1,N}(\tau)\). All nine bosonic matrices are still present. Because the state depends on the other eight matrices only through their original Gaussian factor, their Yukawa expectations vanish by parity.

The single-index form of (3) gives \(\sigma_1^2\le40d/(3\omega)\). Consequently,

\[
\begin{aligned}
I&\preceq G_{1,\tau}
\preceq e^{20\tau^2d/(3\omega)}I,\\
S(\rho_{1,\tau})&\ge\log M_N-\frac{20\tau^2d}{3\omega},\\
0\le L_{1,N}'(\tau)&\le\frac{80\tau d}{3\omega}
\qquad(\tau\ge0),\\
\langle\operatorname{Tr}X_1^2\rangle_{\rho_{1,\tau}}
&=\frac{d+\tau L_{1,N}'(\tau)}{2N\omega},\\
\omega\langle\mathcal N\rangle_{f_{1,\tau}}
&\le\frac{10}{3}(1+e)\tau^2d.
\end{aligned}
\tag{17}
\]

The remaining quartic expectation is exactly reducible to this radius. The 28 unordered pairs among the eight untilted matrices contribute \(7d/\omega^2\). For an untilted matrix \(Y\), the adjoint Casimir identity gives

\[
\mathbb E_Y\|[X_1,Y]\|_{\mathrm{HS}}^2
=\frac1\omega\operatorname{Tr}X_1^2.
\]

The eight mixed pairs therefore give

\[
\langle V_B\rangle_{\rho_{1,\tau}}
=\frac{7d}{\omega^2}
+\frac{4N}{\omega}\langle\operatorname{Tr}X_1^2\rangle
=\frac{9d}{\omega^2}
+\frac{2\tau}{\omega^2}L_{1,N}'(\tau).
\tag{18}
\]

Combining the kinetic identity, regulator radius, full Yukawa expectation, and (18) yields the exact energy decomposition

\[
\begin{aligned}
\langle H_{N,m}\rangle_{\rho_{1,\tau}}
={}&d\,c_m(\omega)
+\omega\langle\mathcal N\rangle_{f_{1,\tau}}\\
&+\left[-1+\tau\left(
-\frac\omega4+\frac{m^2}{4\omega}
+\frac2{\omega^2}\right)\right]L_{1,N}'(\tau),\\
c_m(\omega)={}&\frac94\left(\omega+\frac{m^2}{\omega}\right)
+\frac9{\omega^2}.
\end{aligned}
\tag{19}
\]

Equations (17) and (19) are a complete rank-uniform energy and entropy estimate for this singlet mixed state at every fixed \(m,\omega,\tau\). For example, at \(\omega=2\) and \(\tau\ge0\),

\[
\boxed{\quad
\langle H_{N,m}\rangle_{\rho_{1,\tau}}
\le d\left(\frac{27}{4}+\frac{9m^2}{8}
+\frac{10}{3}(1+e)\tau^2\right)
-\left(1-\frac{\tau m^2}{8}\right)L_{1,N}'(\tau).
\quad}
\tag{20}
\]

The entropy density in this example is at least \(s_F-(10/3)\tau^2\), using the subsequent exact reference entropy limit. In (20), the coefficient of \(L_{1,N}'\) is nonpositive whenever \(\tau m^2\le8\), including at zero mass. The subsequent [mixed Yukawa theorem](mixed-yukawa-gain.md) now proves \(L_{1,N}'(\tau)\ge d\tau/\omega\) for \(0<\tau\le\sqrt\omega/2\). At \(\omega=2\), \(\tau=1/64\), and \(0\le m\le1\), this gives \(\langle H\rangle\le d(27/4+9m^2/8-1/256)\) while \(S\ge\log M_N-5d/6144\). Its [independent review](mixed-yukawa-review.md) verifies the orbital character formula, normalization, and finite-parameter constants. The threshold remains positive. This completes a strict improvement for the single-matrix mixture, without inferring the corresponding full nine-matrix exponential-tilt gain.

## Direct insertion limitation

For the full nine-matrix tilt, the quartic potential requires more than the radius estimate (10): its direct pointwise bound by a constant times \(Nr^4\) has the wrong large-\(N\) scaling. Using an exponential numerator bound from (4), then dividing only by \(Z_\tau\ge M_N\), leaves an unwanted factor \(\exp(c\tau^2N^2)\). These direct estimates therefore do not complete the full-tilt energy bound. The single-matrix specialization avoids this issue through (18), while the normalized transport and Ward argument below resolves the full case.

The subsequent [quartic insertion theorem](quartic-tilt-bound.md#bilinear-insertion), confirmed by an [independent review](quartic-tilt-review.md), resolves a color-scaling issue before normalization. For every bounded fermion operator \(M\), define \(C_c(M)=\sum_{a,b}f^{abc}B_{Ia}MB_{Jb}\). Then

\[
\left\|\sum_c C_c(M)^*C_c(M)\right\|
\le4N[10(N-1)]^4\|M\|^2.
\]

Its \(O(N^5)\) scaling matches the \(O(\tau^4/N^3)\) prefactor obtained by Gaussian integration by parts on the Wick-ordered quartic remainder. The insertion theorem alone does not supply the relative normalization of those fourfold Duhamel terms. The subsequent argument uses its fundamental representation estimate in a different way, through a double gauge commutator and a first-order Gaussian Poisson identity.

## Complete mixed energy

[Quartic transport](quartic-transport-bound.md) controls the normalized matrix operator-norm tails. The [singlet Ward estimate](normalized-quartic-control.md#singlet-score) then proves

\[
\left|\langle V_B\rangle_{\rho_\tau}-\frac{9d}{\omega^2}\right|
\le\frac{2\cdot10^{11}}{\omega^3}d\tau^2,
\qquad |\tau|\le\frac{\sqrt\omega}{144}.
\]

This is valid for every initial fermion-singlet density, including \(P_s/M_N\). The proof and [independent review](quartic-transport-review.md) keep the actual normalized projected trace. Combining it with (11) and (16), for \(0\le\tau\le\sqrt\omega/144\), gives

\[
\begin{aligned}
\langle H_{N,m}\rangle_{\rho_\tau}
\le{}&d\,c_m(\omega)
-\left(1+\frac{\tau\omega}{4}\right)L_N'(\tau)\\
&+d\tau^2\left[30(1+e)
+\frac{60m^2}{\omega^2}+\frac{2\cdot10^{11}}{\omega^3}\right].
\end{aligned}
\]

Together with (6), this is a complete rank-uniform energy and entropy estimate for the full nine-matrix mixed tilt. The displayed constants are loose. A strictly negative total energy change for this mixed state would need a quantitative lower bound on \(L_N'(\tau)\) at fixed positive tilt; the pure Gaussian vacuum has a separate proved gain. Neither conclusion gives the target low-energy entropy asymptotic or a full thermal limit.
