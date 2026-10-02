# Correlated color amplification review

All twenty-four numbered equations and the unnumbered relative-entropy extension in [Correlated color amplification](correlated-color-amplification.md) pass this independent audit. The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, and preceding [tensor product calculation](tensor-color-amplification.md) and [review](tensor-color-amplification-review.md) were read. The imported scalar heat estimate, regulated vacuum bound, and finite-occupation pressure estimate were checked in their original notes. Separate independent checks also verified the local-support argument, the untruncated leakage estimate, and the extensive Gibbs Yukawa bound.

The new thermal conclusion is a negative Yukawa expectation bounded away from zero at order \(n^2\), uniformly in a fixed low-temperature, small-positive-mass region. The amplification conclusion is restricted to the specified tensor dilation with physical source marginals. Its correlated construction strictly lowers the quartic energy with bounded entropy loss, but the size of that improvement and the target singlet recovery remain unresolved.

## Thermal bound

The scalar trace in [bosonic-heat-bound.md](bosonic-heat-bound.md), equation (2), has exactly the Hamiltonian \(T_n+V_n\) used in source (1). Its constant is independent of rank and of every positive heat parameter. Since

\[
\kappa_n=\frac{27}{4}(n^2+n-2)\ge\frac{27}{4}n^2,
\qquad n\ge2,
\]

enlarging its constant to \(C\ge0\) and taking \(s_0=\exp[4(C+1)/27]\) gives a scalar heat trace at most \(e^{-n^2}\). The ground-state contribution to that trace is at least \(e^{-s_0E_b}\), so \(E_b\ge n^2/s_0\). For \(\beta\ge s_0\), the spectral expansion gives

\[
\operatorname{Tr}e^{-\beta H_b}
\le e^{-(\beta-s_0)c_bn^2}
\operatorname{Tr}e^{-s_0H_b}
\le e^{-\beta c_bn^2},
\qquad c_b=s_0^{-1}.
\]

This proves both assertions in source (3). The argument does not assume a ground-energy limit.

The positive mass perturbation raises scalar eigenvalues. Enlarging the physical singlet trace to the full scalar tensor fermion space adds at most the exact fermion factor \(2^{8(n^2-1)}\). Thus

\[
\log Z_0\le8(n^2-1)\log2-\beta c_bn^2.
\]

The actual physical trial in [smooth-frequency-bound.md](smooth-frequency-bound.md), equations (12) and (19), gives \(\log Z_1\ge-\beta\varepsilon(m)n^2\) at every rank for \(0<m\le e^{-1}\), with the displayed \(\varepsilon(m)=96m^{2/5}\log(1/m)\). This verifies source (4) without a vacuum subtraction or an interchange of limits.

The relative-entropy sign in source (5) is correct:

\[
D(\rho\Vert\gamma_0)
=-\beta\langle F_n\rangle_\rho+\log Z_0-\log Z_1.
\]

The identity is finite. At fixed positive mass, the pointwise fermion estimate gives \(|F_n|\le\mathsf M_{n,m}/2+32(n^2-1)/m^2\), hence \(H_{n,m}\ge B_{n,m}/2-32(n^2-1)/m^2\) as forms. Finite Gibbs energy therefore controls the positive bosonic terms and \(|F_n|\); finite heat traces at smaller inverse temperature give finite entropy. No subtraction of two infinite relative entropies occurs.

Keeping the exact fermion dimension would improve the final entropy term to \(8(1-n^{-2})\log2/\beta\). The source uses the valid weaker \(8\log2/\beta\). At \(\beta\ge32s_0\log2\), this term is at most \(c_b/4\); the chosen small-mass interval also has \(\varepsilon(m)\le c_b/4\). This proves source (6) uniformly in all stated parameters.

For any physical \(\sigma\) satisfying the source's finite-moment and entropy hypotheses, direct substitution of the two logarithms gives

\[
D(\sigma\Vert\gamma_0)-D(\sigma\Vert\rho)
=-\beta\langle F_n\rangle_\sigma+\log Z_0-\log Z_1.
\]

Nonnegativity of the first relative entropy proves the stated bound with the penalty \(D(\sigma\Vert\rho)/(\beta n^2)\). For the finite physical Gibbs compression, its entropy identity and equality of original and compressed Hamiltonian expectations give exactly

\[
D(\rho_K\Vert\rho)=\log Z_1-\log Z_{1,K}.
\]

Equation (2) of [planar-variational-route.md](planar-variational-route.md) bounds this difference by \(\delta_Kn^2\), with \(\delta_K\to0\) uniformly in rank at each fixed positive mass and inverse temperature. This verifies source (7). The source correctly uses the Gibbs state of the compressed Hamiltonian and allows the required cutoff to depend on \((m,\beta)\).

## Exact support

The basis in source (8) contains \(k^2(n^2-1)+(k^2-1)=M^2-1\) colors. The unitary bosonic dilation and unchanged canonical fermion coefficients retain every target mode. Independent source gauge transformations are even canonical actions on this ambient Hilbert space; they need not be a subgroup of target \(SU(M)\). They commute with the parity strings in an ordinary tensor realization of the graded fermion product.

If a source marginal is supported on its physical singlet projection, positivity gives

\[
\|(I-P_n^\mu)\sqrt\Omega\|_2^2
=\operatorname{Tr}\Omega(I-P_n^\mu)=0.
\]

The commuting local projections therefore give the joint support (9). This inference requires physical singlet support, which the actual Gibbs marginal has; gauge invariance of a density matrix alone would not suffice.

Local color averaging annihilates a singleton adjoint coordinate or fermion, proving source (10). In any mixed-source Yukawa monomial, at least one source copy is a singleton. A term with two entries in the same copy and one auxiliary entry instead has color coefficient

\[
F_{a\mu,b\mu,0r}
=\frac{\delta_{ab}}{\sqrt n}f^k_{\mu\mu r}=0.
\]

A term with one source entry and two auxiliary entries has zero source color trace. The surviving same-copy color trace contributes \(\operatorname{Tr}s_\mu^3\), and its boson is dilated by \(k^{-1/2}\). Three auxiliary entries have color trace factor \(n^{-1/2}\). This proves source (11), both as a compressed expression and as the local Haar average on the common core. It does not use independence of the source copies or an assumption about their fermion parity beyond the canonical graded realization.

The fixed centered Gaussian auxiliary state has zero Yukawa expectation. Since \(|\operatorname{Tr}s_\mu^3|\le1\), source (6) then proves (12), including the sign of the difference. For Pauli doubling, the coefficient is \(4-1/2=7/2\), which gives \(7c_bn^2/4\).

For an arbitrary auxiliary state, its radius satisfies

\[
R_B^2\le\frac{2}{kn}\left(Q_{\rm aux}+\frac92(k^2-1)\right).
\]

Combining this with \(\|F_k(B)\|\le\sqrt{32k(k^2-1)}R_B\) and Cauchy–Schwarz gives precisely source (13). Its \(O(1)\) conclusion uses fixed \(k\) and the stated occupation budget.

## Leakage estimate

For each local gauge transformation, write its transformed Yukawa expression as the finite fermion matrix \(F_g(X)\). Every such matrix obeys

\[
F_g(X)^2\le32M(M^2-1)R_M(X)^2I,
\]

because the local action preserves the total radius. The pointwise matrix inequality
\((\int F_g\,dg)^2\le\int F_g^2\,dg\), followed by \((A-B)^2\le2A^2+2B^2\), proves source (14) with constant \(128\). This also justifies the unbounded averaging convention in the source.

Put \(Q=I-P\) and \(a=128M(M^2-1)\). Finite \(\langle R_M^2\rangle_\Omega\) implies that \(D_F\sqrt\Omega\), \(D_FP\sqrt\Omega\), and \(D_FQ\sqrt\Omega\) are Hilbert–Schmidt, because \(D_F^2\le aR_M^2\) and \([P,R_M^2]=0\). For example,

\[
|\operatorname{Tr}\Omega PD_FQ|
\le\sqrt{\operatorname{Tr}\Omega PD_F^2P}
\sqrt{\operatorname{Tr}\Omega Q}
\le\sqrt{a\langle R_M^2\rangle_\Omega\,\delta}.
\]

The adjoint cross block has the same bound, and the \(QD_FQ\) block obeys it as well. Their sum proves source (15), including its conservative factor \(3\). Radius truncation gives an equivalent rigorous limiting argument. The union bound for commuting projections gives the displayed bound on \(\delta\). For a normalized marginal and a physical reference state, the nonsinglet probability is at most half their trace distance.

Thus the leakage bound genuinely applies without a hard occupation cutoff. The source also correctly separates it from the additional moment control needed to compare expectations of the unbounded inherited source Yukawa operators.

## Quartic compression

The local adjoint representation has a unique invariant bilinear form. Since its dimension is \(d\), averaging a pair of coordinates gives \(\delta_{ab}\operatorname{Tr}(A_IA_J)/d\), proving source (16). Four source coordinates either lie in one copy, split into two pairs, or leave a singleton. The last possibility vanishes after compression. A pair inside one commutator also vanishes when the color contraction sets its two indices equal.

For two different copies, direct expansion of the commutator gives

\[
\sum_{a,b}\|[t_a\otimes s_\mu,t_b\otimes s_\nu]\|_{\rm HS}^2
=\frac{2d}{n}\left[d\operatorname{Tr}(s_\mu^2s_\nu^2)
+\operatorname{Tr}(s_\mu s_\nu s_\mu s_\nu)\right].
\]

One way to check the two source color coefficients is

\[
\sum_{a,b}\operatorname{Tr}(t_a^2t_b^2)=\frac{d^2}{n},
\qquad
\sum_{a,b}\operatorname{Tr}(t_at_bt_at_b)=-\frac d n.
\]

The target factor \(M/2\), the bosonic dilation \(k^{-2}\), and the spatial sum then give exactly the \(L_{\mu\nu}W\) term in source (17). The same-copy term has the established factor \(\operatorname{Tr}s_\mu^4/k\).

Hilbert–Schmidt Cauchy–Schwarz gives \(|q_{\mu\nu}|\le p_{\mu\nu}\), hence \(L_{\mu\nu}\ge0\). The sum is strictly positive: \(s_0=I_k/\sqrt k\) gives \(p_{0\nu}=q_{0\nu}=1/k\) for every \(\nu>0\). The two completeness sums are

\[
\sum_{\mu,\nu}p_{\mu\nu}=k^3,
\qquad
\sum_{\mu,\nu}q_{\mu\nu}=k,
\qquad
p_{\mu\mu}=q_{\mu\mu}=\operatorname{Tr}s_\mu^4.
\]

Subtracting the diagonal and dividing by two proves source (18). At \(k=2\), \(\mathcal Q_2=2\) gives \(\sum_{\mu<\nu}L_{\mu\nu}=3d^2/2\).

With the same fixed independent centered Gaussian auxiliary state, source–auxiliary quartics depend only on the source second moments, while odd auxiliary moments vanish. The exact physical support kills cross terms with a singleton source copy. Thus the correlated-versus-product energy change indeed reduces to the cross-copy quartic in (17).

## Balanced coupling

The actual Gibbs fourth-radius moment is finite by the [Gibbs moment argument](interacting-rank-control.md#gibbs-moment). Consequently \(\sqrt\rho C_{\rm rad}\sqrt\rho\) is positive trace class, and the centered \(D\) in source (19) is self-adjoint trace class with zero trace. The operator \(B\) is a contraction with \(\operatorname{Tr}\rho B=0\). Therefore \(\tau_\pm\) are normalized positive densities, \(\tau_\pm\le2\rho\), and their average is exactly \(\rho\).

All gauge, spatial, and parity symmetries used by the source commute with \(\rho\), \(C_{\rm rad}\), and the functional calculus defining \(B\). Thus the two conditional densities retain the stated symmetries. Positive moment expectations are at most twice those of \(\rho\); their finite energy also bounds their entropy.

The radial shift is

\[
\operatorname{Tr}DB
=\frac12\operatorname{Tr}(D\operatorname{sign}D)
=\frac12\|D\|_1.
\]

Spatial invariance makes each conditional spatial covariance a multiple of \(I_9\), giving source (20). To justify strictness, \(C_{\rm rad}\sqrt\rho\) is Hilbert–Schmidt by the fourth-radius moment. If \(D=0\), faithfulness makes \((C_{\rm rad}-c)\sqrt\rho=0\). The dense range of \(\sqrt\rho\) would lie in the closed kernel of \(C_{\rm rad}-c\), forcing the radial multiplication operator to be scalar on the physical Hilbert space, a contradiction. Finally,

\[
\|\sqrt\rho(C_{\rm rad}-c)\sqrt\rho\|_1
\le\|(C_{\rm rad}-c)\sqrt\rho\|_2\,\|\sqrt\rho\|_2
=\sqrt{\operatorname{Var}_\rho(C_{\rm rad})},
\]

which checks the coefficient in the upper bound for \(\eta\).

For even \(l\), permutation symmetry and \(\sum_\mu z_\mu=0\) give \(\mathbb E z_\mu z_\nu=-1/(l-1)\) for distinct indices. For odd \(l\), the equally weighted nearest balanced counts have \((\sum z_\mu)^2=1\), giving \(-1/l\). Every one-site marginal is fair. Applying the classical preparation channel to the balanced label distribution and to the independent fair label distribution gives the joint source state and \(\rho^{\otimes l}\), respectively. Relative-entropy monotonicity therefore gives exactly the entropy bounds in source (21), including the odd case.

Conditional product structure and source (20) imply

\[
\langle W(R^\mu,R^\nu)\rangle
=72\bigl(c^2+\eta^2\mathbb E z_\mu z_\nu\bigr).
\]

This proves (22). The strict positivity of \(\eta\) and of the coefficient sum makes the improvement strict at each finite rank. For Pauli doubling, the quartic decrease is \(72\eta^2(3d^2/2)/3=36d^2\eta^2\), and the entropy cost is \(4\log2-\log6=\log(8/3)\). All other energy terms and the pure auxiliary entropy are unchanged, proving source (23).

The finite-occupation variant remains inside the product of source occupation windows, even after taking the correlated mixture. The previously proved oscillator intertwining then gives the exact target window. The source correctly conditions strictness on a nonscalar compressed radial observable and does not infer it for a trivial cutoff.

## Fluctuation and scope

The decomposition in source (24) follows from \(\operatorname{tr}Q=0\):

\[
W(R^\mu,R^\nu)
=72C_{\rm rad}^\mu C_{\rm rad}^\nu
-\operatorname{tr}(Q^\mu Q^\nu).
\]

For any coupling with the same marginals, the scalar covariance has magnitude at most \(\operatorname{Var}_\rho(C_{\rm rad})\). Applying Cauchy–Schwarz to the vector of spatial matrix entries bounds the second expectation by \(\langle\operatorname{tr}Q^2\rangle_\rho\). Because every \(L_{\mu\nu}\ge0\), summing proves (24). This comparison keeps the same independent auxiliary state, as stated in the final source.

The coefficient sum is \(O_k(n^4)\). Accordingly, the proposed \(o(n^{-2})\) concentration condition would imply an \(o(n^2)\) quartic correction, but no such condition is proved. Strict positivity of \(\eta\) at every finite rank also supplies no uniform lower bound on its size. The entropy estimate does not by itself turn the energy improvement into a favorable free-energy or target singlet comparison.

The source therefore correctly leaves open compensation of the full amplification error, target \(SU(kn)\) singlet recovery, all full-sequence thermal limits, and the requested low-temperature coefficient. None of the proved estimates changes the prescribed model or the order of limits.
