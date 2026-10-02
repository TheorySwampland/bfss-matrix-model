# Tensor color amplification

An exact product construction amplifies rank \(n\) to rank \(kn\), retains every target bosonic and fermionic color mode, and multiplies entropy by \(k^2\). It multiplies the inherited kinetic and regulator contributions by \(k^2\) and adds explicit auxiliary contributions. Its interacting energy is different: the original quartic correction to a Gaussian state is attenuated, and the Yukawa expectation cannot receive the required factor \(k^2\). This calculation tests a concrete possible global rank comparison. It does not exclude a correlated amplification or establish any failure of the BFSS planar limit.

The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read. All Hamiltonians below have precisely the prescribed rank-dependent coupling and scalar regulator. Expectations of the ambient differential expression are used before imposing the target singlet constraint. The input can be the actual rank-\(n\) singlet Gibbs state. This distinction matters: the product output is not asserted to be a rank-\(kn\) singlet.

All twenty-eight equations, the full CAR product state, the exact occupation window, and both physical input examples pass the [independent review](tensor-color-amplification-review.md).

## Full product state

Fix \(n,k\ge2\), let \(M=kn\), and write \(d=n^2-1\). Choose orthonormal Hermitian bases \(t_a\) of \(\mathfrak{su}(n)\) and \(s_\mu\) of \(\mathfrak u(k)\), with \(s_0=I_k/\sqrt k\). An orthonormal basis of all target traceless Hermitian matrices is

\[
T_{a\mu}=t_a\otimes s_\mu,\qquad
T_{0r}=\frac{I_n}{\sqrt n}\otimes s_r,
\quad
1\le a\le d,\quad0\le\mu<k^2,\quad1\le r<k^2.
\tag{1}
\]

Let \(\rho\) be an even, \(SU(n)\)-invariant and \(\operatorname{Spin}(9)\)-invariant density matrix of the original rank-\(n\) theory, with finite entropy, kinetic energy, and fourth bosonic moment. In particular an actual regulated singlet Gibbs state has these properties. Its bosonic moments have the form

\[
\langle x_I^a\rangle_\rho=0,\qquad
\langle x_I^a x_J^b\rangle_\rho
=c\,\delta_{IJ}\delta_{ab},\qquad c>0.
\tag{2}
\]

Gauge irreducibility gives the color covariance in (2), and spatial invariance gives its spatial covariance. No assumption of Gaussianity or independence of the nine matrices is made.

Take \(k^2\) independent copies of the complete state \(\rho\), indexed by \(\mu\), including their \(16d\) real fermions. Set

\[
X_I=\frac1{\sqrt k}\sum_{\mu=0}^{k^2-1} A_I^\mu\otimes s_\mu
+\frac{I_n}{\sqrt n}\otimes B_I.
\tag{3}
\]

The \(9(k^2-1)\) real coefficients of \(B\) are independent centered pure Gaussian coordinates with variance \(c/k\). The corresponding missing \(16(k^2-1)\) real fermions are in an even, auxiliary-color-invariant exterior vacuum; no spatial invariance of this auxiliary vacuum is needed. Thus (3) uses all \(9(M^2-1)\) real bosonic coordinates and all \(16(M^2-1)\) real fermions. Each copy's fermion coefficient \(\psi_\alpha^{a,\mu}\) is assigned to \(T_{a\mu}\) without rescaling, preserving its canonical anticommutator. Fermion factors are combined by the graded tensor product, equivalently with the usual parity operators in an ordinary tensor realization, so coefficients in different factors anticommute. The even product state has the factorization and vanishing odd expectations used below.

Denote the resulting normalized ambient density matrix by \(\Sigma_{n,k}(\rho)\). The bosonic scaling in (3) is implemented by the unitary \(L^2\) dilation, not by restriction to a lower-dimensional set. The auxiliary Gaussian has frequency \(\omega=(2nc)^{-1}\) and kinetic mass \(M\). The source tensor factors and both auxiliary vacua therefore give

\[
S\bigl(\Sigma_{n,k}(\rho)\bigr)=k^2S(\rho).
\tag{4}
\]

For later use write \(T_n,V_n,F_n,\mathsf M_{n,m}\) for the source kinetic, quartic, Yukawa, and scalar mass terms, and set

\[
\mathcal Q_k=\sum_{\mu=0}^{k^2-1}\operatorname{Tr}s_\mu^4,
\qquad
\mathcal C_k=\sum_{\mu=0}^{k^2-1}\operatorname{Tr}s_\mu^3,
\qquad
V_{\rm G}(r,z)=36r^2(r^2-1)z^2.
\tag{5}
\]

Here \(V_{\rm G}(r,z)\) is the exact quartic expectation at rank \(r\) for independent centered coordinates of covariance \(z\). In particular it includes the BFSS coefficient \(r/2\) on the sum over the \(36\) unordered spatial pairs.

## Exact energy

The complete product expectation is

\[
\boxed{
\begin{aligned}
\operatorname{Tr}\Sigma_{n,k}(\rho)H_{M,m}
={}&k^2\langle T_n+\mathsf M_{n,m}\rangle_\rho
+\frac{\mathcal Q_k}{k}\langle V_n\rangle_\rho
+\frac{\mathcal C_k}{\sqrt k}\langle F_n\rangle_\rho\\
&+V_{\rm G}(kn,c/k)
-\frac{\mathcal Q_k}{k}V_{\rm G}(n,c)\\
&+9(k^2-1)
\left(\frac1{8nc}+\frac{nm^2c}{2}\right).
\end{aligned}}
\tag{6}
\]

The Hamiltonian on the left means its ambient form expectation. It is the same differential expression as the prescribed singlet Hamiltonian, with every target interaction retained.

To check the quadratic terms, a general scaling \(X=a\sum_\mu A^\mu\otimes s_\mu+I_n\otimes B/\sqrt n\) gives kinetic coefficient \(1/(ka^2)\) and mass coefficient \(ka^2\) on each copy. Matching both source coefficients forces \(a^2=1/k\), as chosen in (3). A pure Gaussian of variance \(c/k\) has kinetic expectation \(1/(8nc)\) and mass expectation \(nm^2c/2\) per auxiliary real coordinate. This proves the quadratic contribution in (6).

For the Yukawa contribution, independence and even fermion parity show that any nonzero expectation of a boson and two fermions from the copy factors must place all three in the same copy. Indeed two different fermion factors give an odd expectation in at least one factor; two fermions in one factor and a boson in another give the vanishing bosonic mean (2). The same-copy color trace is

\[
\operatorname{Tr}_M
\!\left((t_a\otimes s_\mu)
[(t_b\otimes s_\mu),(t_c\otimes s_\mu)]\right)
=\operatorname{Tr}_n(t_a[t_b,t_c])
\operatorname{Tr}_k s_\mu^3.
\tag{7}
\]

The bosonic dilation supplies \(k^{-1/2}\), while the fermion coefficients are canonically unchanged. Every Yukawa expectation involving an auxiliary boson vanishes by its mean zero. Every expectation with auxiliary and copy fermions vanishes by parity, or by a centered bosonic factor. The auxiliary fermion covariance is color diagonal, so its own color-antisymmetric Yukawa contraction also vanishes. Thus (7) gives exactly the coefficient of \(\langle F_n\rangle_\rho\) in (6), with no discarded fermion sector.

For the quartic term, compare the product state with a fully Gaussian state having the same covariance \(c/k\) in every target color coordinate. Independence across the copy factors implies that their fourth moments differ only when all four coordinates come from one copy. Terms involving three coordinates from one copy and one from another vanish by the latter's zero mean; terms split into two pairs are determined by (2). No assumption about third moments is needed. Within one copy,

\[
[A_I^\mu\otimes s_\mu,A_J^\mu\otimes s_\mu]
=[A_I^\mu,A_J^\mu]\otimes s_\mu^2.
\tag{8}
\]

The quartic coefficient changes by \(M/n=k\), the dilation contributes \(k^{-2}\), and the tensor trace contributes \(\operatorname{Tr}s_\mu^4\). Therefore

\[
\langle V_M\rangle_{\Sigma}
-V_{\rm G}(kn,c/k)
=\frac{\mathcal Q_k}{k}
\left(\langle V_n\rangle_\rho-V_{\rm G}(n,c)\right).
\tag{9}
\]

Finally, in an orthonormal traceless Hermitian basis,
\(\sum_{a,b}\|[t_a,t_b]\|_{\rm HS}^2=2n(n^2-1)\).
For one spatial pair the Gaussian mean is \(2n(n^2-1)c^2\). Multiplying by \(36n/2\) gives \(V_{\rm G}(n,c)\) in (5). This proves (6).

### Direct cross-color check

The tensor basis identities

\[
\sum_\mu s_\mu^2=kI_k,\qquad
\sum_\mu s_\mu Zs_\mu=\operatorname{Tr}(Z)I_k
\tag{10}
\]

give a separate check of all cross quartics. With \(\mathcal A=\operatorname{span}\{T_{a\mu}\}\) and \(\mathcal B=\operatorname{span}\{T_{0r}\}\), their ordered commutator contractions are

\[
\begin{aligned}
\sum_{u,v\in\mathcal A}\|[u,v]\|_{\rm HS}^2
&=\frac{2kd}{n}(k^2d+1),\\
\sum_{u\in\mathcal A,v\in\mathcal B}\|[u,v]\|_{\rm HS}^2
&=\frac{2kd}{n}(k^2-1),\\
\sum_{u,v\in\mathcal B}\|[u,v]\|_{\rm HS}^2
&=\frac{2k}{n}(k^2-1).
\end{aligned}
\tag{11}
\]

The first equality follows from the full \(\mathfrak{su}(M)\) Casimir \(2M\) after subtracting the second contraction; the second and third follow from the \(\mathfrak{su}(k)\) Casimir \(2k\). Their sum, with the mixed term counted twice, is \(2M(M^2-1)\), as required for the complete target color space. These identities independently account for the missing-color completion in (9).

## Size of the interaction change

Every \(s_\mu\) has \(\operatorname{Tr}s_\mu^2=1\). Its eigenvalues imply

\[
\frac1k\le\operatorname{Tr}s_\mu^4\le1,\qquad
|\operatorname{Tr}s_\mu^3|\le1,
\qquad
k\le\mathcal Q_k\le k^2,\quad
|\mathcal C_k|\le k^2.
\tag{12}
\]

Thus the connected quartic difference in (9), relative to the desired factor \(k^2\), is multiplied by

\[
\frac{\mathcal Q_k}{k^3}\le\frac1k.
\tag{13}
\]

The Yukawa expectation, relative to \(k^2\langle F_n\rangle_\rho\), has coefficient

\[
\left|\frac{\mathcal C_k}{k^{5/2}}\right|
\le\frac1{\sqrt k}<1.
\tag{14}
\]

In particular no choice of the orthonormal tensor basis makes this product construction preserve the full source Hamiltonian with the extensive multiplier \(k^2\) for arbitrary source states. Equations (13)–(14) do not imply a uniform lower bound on the error for the actual Gibbs state: that would require information about its quartic connected expectation and Yukawa expectation, and potential cancellation between the two terms.

For the concrete doubling \(k=2\), take \(s_0=I_2/\sqrt2\) and the three normalized Pauli matrices. Then \(\mathcal Q_2=2\), \(\mathcal C_2=1/\sqrt2\), and the exact identities simplify to

\[
\begin{aligned}
S(\Sigma_{n,2})&=4S(\rho),\\
\langle F_{2n}\rangle_\Sigma&=\frac12\langle F_n\rangle_\rho,\\
\langle V_{2n}\rangle_\Sigma
&=\langle V_n\rangle_\rho+108n^4c^2.
\end{aligned}
\tag{15}
\]

Consequently

\[
\begin{aligned}
\langle H_{2n,m}\rangle_\Sigma
-4\langle H_{n,m}\rangle_\rho
={}&3\left(36n^4c^2-\langle V_n\rangle_\rho\right)
-\frac72\langle F_n\rangle_\rho\\
&+27\left(\frac1{8nc}+\frac{nm^2c}{2}\right).
\end{aligned}
\tag{16}
\]

If along a source sequence \(nc\to\sigma\in(0,\infty)\), \(\langle V_n\rangle/n^2\to v\), and \(\langle F_n\rangle/n^2\to f\), then the normalized error in this explicit doubling is

\[
\frac{\langle H_{2n,m}\rangle_\Sigma
-4\langle H_{n,m}\rangle_\rho}{n^2}
\longrightarrow3(36\sigma^2-v)-\frac72f.
\tag{17}
\]

The hypotheses in this conditional limit do not assert any BFSS rank limit. They display exactly which leading expectations would have to cancel for this construction to have subplanar error.

## Lower-dimensional tensor embedding

The simpler map \(X_I=sA_I\otimes I_k\) does not supply the entropy in (4): its bosonic image has only \(9d\) dimensions. Even at the level of the induced intrinsic Hamiltonian, keeping only the normalized tensor-identity fermions gives

\[
T_{\rm int}=\frac1{k^2s^2}T_n,\quad
V_{\rm int}=k^2s^4V_n,\quad
\mathsf M_{\rm int}=k^2s^2\mathsf M_{n,m},
\quad
F_{\rm int}=sF_n.
\tag{18}
\]

The choice \(s=k^{-2/3}\) equalizes the kinetic, quartic, and Yukawa coefficients, but produces the different effective mass:

\[
H_{\rm int}\cong
k^{-2/3}H_{n,mk^{2/3}}.
\tag{19}
\]

Equations (18)–(19) are intrinsic algebra and metric identities on that lower-dimensional sector. They do not define a normalized trial state in the ambient \(L^2\) space. If instead every target fermion is retained at this bosonic background, the adjoint decomposition is

\[
\mathfrak{su}(kn)
\cong\bigl(\mathfrak{su}(n)\otimes\mathfrak u(k)\bigr)
\oplus\bigl(I_n\otimes\mathfrak{su}(k)\bigr),
\qquad
F_{\rm full}(sA\otimes I_k)
=s\sum_{\mu=0}^{k^2-1}F_n(A;\psi^\mu),
\tag{20}
\]

with the \(I_n\otimes\mathfrak{su}(k)\) fermions neutral for this background. There are \(k^2\) fermion copies sharing the same bosonic coordinate, rather than \(k^2\) independent original theories.

## Exact occupation window

There is a variant that preserves the extensive bosonic occupation cutoff exactly. Replace the auxiliary variance \(c/k\) by \(\delta/k\), keeping the scaling and all copy states in (3) unchanged. The formulas for entropy, inherited kinetic and mass terms, and the Yukawa term do not change. The new auxiliary quadratic expectation is

\[
9(k^2-1)\left(\frac1{8n\delta}
+\frac{nm^2\delta}{2}\right),
\tag{21}
\]

and the exact complete quartic is

\[
\begin{aligned}
\langle V_M\rangle_{\Sigma^\delta}
={}&\frac{\mathcal Q_k}{k}
\left(\langle V_n\rangle_\rho-V_{\rm G}(n,c)\right)
+36c^2d(k^2d+1)\\
&+72d(k^2-1)c\delta
+36(k^2-1)\delta^2.
\end{aligned}
\tag{22}
\]

The last two terms follow respectively from the mixed and auxiliary contractions in (11). Taking \(\delta=c\) recovers (9).

For the frequency-one occupation \(Q_r=T_r+(r/2)R_r^2-9(r^2-1)/2\), where \(R_r^2=\sum_I\operatorname{Tr}X_I^2\), used in the [finite variational approximation](planar-variational-route.md), choose \(\delta=1/(2n)\). The auxiliary state is then the exact target oscillator vacuum. The dilation \(A^\mu\mapsto A^\mu/\sqrt k\) sends the mass-\(n\), frequency-one source oscillator unitarily onto its mass-\(kn\) target copy. On the image of the product embedding,

\[
Q_M=\sum_{\mu=0}^{k^2-1}Q_n^{(\mu)},
\qquad
\rho=\mathbf1_{\{Q_n\le Kn^2\}}\rho\mathbf1_{\{Q_n\le Kn^2\}}
\ \Longrightarrow\
\Sigma^{1/(2n)}
=\mathbf1_{\{Q_M\le KM^2\}}\Sigma^{1/(2n)}
\mathbf1_{\{Q_M\le KM^2\}}.
\tag{23}
\]

Thus exact entropy amplification, complete target modes, and the normalized hard occupation window are simultaneously available. This does not restore the missing interacting correlations: the coefficients \(\mathcal Q_k/k\) and \(\mathcal C_k/\sqrt k\) remain exactly the same.

## Physical input of both error signs

The energy difference is not restricted to one sign, even on admissible rank-\(n\) singlet inputs. Let \(\Pi_n^F\) be the projector onto the singlet subspace of the complete rank-\(n\) fermion space. This projector is nonzero, commutes with spatial rotations and parity, and has finite rank. Use \(\Pi_n^F/\operatorname{Tr}\Pi_n^F\) as a constant fermionic density matrix in the following examples.

First take a pure bosonic Gaussian whose color-coordinate variance in spatial direction \(I\) is \(\sigma_I/n\), where all nine \(\sigma_I>0\) are fixed. This wavefunction is gauge invariant. Average its density matrix over spatial rotations and tensor with the preceding fermion state. The result is a physical, even, spatially invariant singlet input. Put \(\bar\sigma=\frac19\sum_I\sigma_I\). The rotation-invariant expectations are exactly

\[
c=\frac{\bar\sigma}{n},\qquad
\langle F_n\rangle=0,\qquad
\langle V_n\rangle=(n^2-1)\sum_{I<J}\sigma_I\sigma_J.
\tag{24}
\]

The Yukawa expectation vanishes because the bosonic mean is zero and the fermion state is independent. Each spatial pair contributes \(n^2d(\sigma_I/n)(\sigma_J/n)\) to the quartic before averaging. The kinetic and occupation expectations are \(O(n^2)\), and finite oscillator energy bounds the entropy of the spatial average.

Equation (16) now gives

\[
\lim_{n\to\infty}
\frac{\langle H_{2n,m}\rangle_\Sigma
-4\langle H_{n,m}\rangle_\rho}{n^2}
=\frac32\sum_{I=1}^9(\sigma_I-\bar\sigma)^2>0
\tag{25}
\]

whenever the spatial variances are not all equal.

For the opposite sign, mix two isotropic bosonic Gaussian densities, with distinct variances \(\sigma_+/n\) and \(\sigma_-/n\) and positive fixed probabilities. Tensor again with the same constant fermion density. With expectation over this two-point distribution denoted by \(\mathbb E\), the source and doubling limits are

\[
\begin{aligned}
c&=\frac{\mathbb E\sigma}{n},\qquad
\langle V_n\rangle=36(n^2-1)\mathbb E\sigma^2,\qquad
\langle F_n\rangle=0,\\
\lim_{n\to\infty}
\frac{\langle H_{2n,m}\rangle_\Sigma
-4\langle H_{n,m}\rangle_\rho}{n^2}
&=-108\,\operatorname{Var}(\sigma)<0.
\end{aligned}
\tag{26}
\]

Both errors persist in a sufficiently large fixed occupation window. For completeness, a single real Gaussian coordinate with variance \(\sigma/n\), viewed in the mass-\(n\), frequency-one oscillator, has the squeezed-vacuum generating function

\[
\langle e^{\theta Q}\rangle
=\left(\frac{1-\tau_\sigma^2}
{1-\tau_\sigma^2e^{2\theta}}\right)^{1/2},
\qquad
\tau_\sigma=\frac{2\sigma-1}{2\sigma+1},
\qquad
\langle Q\rangle
=q(\sigma):=\frac{(2\sigma-1)^2}{8\sigma}.
\tag{27}
\]

It is finite in a neighborhood of \(\theta=0\). There are \(d\) independent color coordinates in each spatial direction. For any fixed \(K>\sum_Iq(\sigma_I)\), exponential Markov with a sufficiently small positive \(\theta\) gives an \(e^{-c_0n^2}\) upper bound on the Gaussian probability of \(Q_n>Kn^2\), for some \(c_0>0\). The same bound holds for weighted tails of any fixed polynomial in \(Q_n\), with a polynomial prefactor in \(n\). For the isotropic mixture, choose \(K>9\max\{q(\sigma_+),q(\sigma_-)\}\) and apply this estimate to each component.

Project each Gaussian vector onto \(Q_n\le Kn^2\), normalize, and then perform the same spatial average or mixture. This is an exact physical singlet input in the fixed window, because \(Q_n\) commutes with both gauge and spatial rotations. Its quadratic and quartic expectations differ from the unprojected values by exponentially small terms times a polynomial in \(n\). One way to check the quartic tail is \(V_n\le nR^4\) together with the oscillator radial estimate
\(\|R^2\psi\|^2\le Cn^{-2}\|(Q_n+9d+1)\psi\|^2\);
the cross expectation is bounded by Cauchy–Schwarz and the Gaussian eighth moment. The kinetic and radius terms have the corresponding quadratic oscillator estimates. Bosonic parity remains even, so \(\langle F_n\rangle=0\) exactly. Normalization changes the expectations by the same negligible size.

Using the auxiliary vacuum construction in (23), the output is also in the corresponding fixed rank-\(2n\) window. Changing the auxiliary variance from \(c/2\) to \(1/(4n)\) changes (16) by only \(O(1)\) in these examples: \(nc\) stays bounded above and below, and (21)–(22) give this bound directly. Therefore the strictly positive and negative limits in (25)–(26) remain unchanged with

\[
\rho_n=\mathbf1_{\{Q_n\le Kn^2\}}\rho_n
\mathbf1_{\{Q_n\le Kn^2\}},\qquad
\Sigma_{n,2}^{1/(2n)}
=\mathbf1_{\{Q_{2n}\le K(2n)^2\}}\Sigma_{n,2}^{1/(2n)}
\mathbf1_{\{Q_{2n}\le K(2n)^2\}}.
\tag{28}
\]

Thus the exact product construction has no universal subplanar energy error or favorable variational sign even on physical source singlets at fixed normalized occupation. Its target is still an ambient state, and these examples do not determine the sign for the actual Gibbs input.

## Rank comparison boundary

The state (3) is invariant under the diagonal embedded \(SU(n)\), but generally has nontrivial total \(SU(kn)\) charge. Haar averaging preserves its energy and produces a gauge-invariant density matrix; it does not project its support onto the trivial representation. Neither (6) nor entropy (4) therefore gives a variational lower bound for the prescribed target singlet partition function.

Even before that extra gauge problem, (9) and (14) show why a tensor product of complete smaller-rank states is not a same-parameter, entropy-preserving thermodynamic comparison. A viable amplification would have to restore extensive correlations between the different tensor color factors and establish target singlet support with controlled entropy and energy. The [finite variational approximation](planar-variational-route.md) and the [mesoscopic physical recovery](mesoscopic-normal-recovery.md) do not supply those correlations at a fixed multiplicative rank change. Full-sequence pressure, energy, mass removal, and the requested low-temperature coefficient remain open.
