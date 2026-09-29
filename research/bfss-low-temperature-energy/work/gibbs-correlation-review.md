# Gibbs correlation review

The complete theorem in [Gibbs correlation bound](gibbs-correlation-bound.md), equations (1)–(24), passes independent review. The color Ward estimate, the representation dimension bound, and the entropy argument apply to arbitrary finite-energy densities supported on the actual singlet space, including densities with coherence between inequivalent representation sectors. The resulting low-temperature statement concerns the actual Gibbs state at fixed positive mass and is uniform in rank. It does not establish a mass-uniform correlation density or the ordered thermal limit in the [complete problem](../input/problem.md).

The complete [entry](../ENTRY.md), problem, and source were read. The critical input checks below include the all-time scope of the [bosonic heat theorem](bosonic-heat-bound.md), the fundamental and antifundamental [insertion estimate](quartic-tilt-bound.md#fundamental-insertion), the [reviewed color row proof](quartic-transport-review.md#general-singlet-increment), the [vacuum estimate](smooth-frequency-bound.md), and the [fixed-mass pressure comparison](pressure-limit.md#bound-at-fixed-mass). A separate representation audit independently verified the dimension estimate. A separate partial audit verified the Ward Cauchy–Schwarz step and the entropy argument with coherent sectors; the insertion constant and representation constant were also checked directly in this review.

## Bosonic floor and domain

The scalar heat estimate used by the source is valid for every \(s>0\), with one numerical constant \(C\), rather than only for bounded or small \(s\). Its form is

\[
\operatorname{Tr}e^{-sH_b}
\le e^{CN^2}s^{-\kappa_N},
\qquad
\kappa_N=\frac{27}{4}(N^2+N-2).
\]

For \(N\ge2\), \(\kappa_N\ge27N^2/4\). Taking \(C\ge0\) and \(s_*=\exp(4(C+1)/27)\) makes this trace at most \(e^{-N^2}\). The ground-state contribution is bounded by the full trace, so

\[
\inf\sigma(H_b)\ge\frac{N^2}{s_*}=bN^2.
\]

This argument uses a single fixed heat time independent of rank. The heat theorem gives compact resolvent, and there is no interchange of rank and heat-time limits. The floor is on the entire scalar bosonic space; its use after adjoining fermions and restricting to singlets is valid.

The entropy expressions are also finite under the stated hypothesis. On the physical singlet space \(H_{N,m}\ge M=Nm^2r^2/2\), so finite regulated form energy gives a finite second moment. The pointwise Yukawa estimate and scalar square completion give

\[
F\ge-\frac{Nm^2r^2}{4}-\frac{32(N^2-1)}{m^2},
\qquad
H_{N,m}\ge H_b+\frac12M-\frac{32(N^2-1)}{m^2}.
\]

Thus the bosonic marginal has finite \(H_b\) energy and, by the scalar heat trace and the Gibbs entropy inequality, finite entropy. The fermion space has finite dimension at each rank. Subadditivity then gives finite entropy of the full density. In particular, the mutual information does not subtract infinite quantities. Both \(R\) and \(u\) are strictly positive for a normalized density: vanishing second moment would require support at a measure-zero configuration, and \(H_{N,m}\ge M\).

## Exact color row

The generators in the new source are the fermion generators \(J_a\). They are not the total physical Gauss generators. Gauge covariance of the Yukawa coefficients and the adjoint Casimir \(C_A=2N\) give

\[
\sum_a[J_a,[J_a,F(X)]]=2NF(X).
\]

No claim that \(J_a\) annihilates an actual total singlet is used.

The coefficient \(60(N-1)\) in the row estimate follows from the full operator insertion bound, without a hidden color-trace factor. To check that input independently, let \(Q^a\) act on \(\Lambda^*(\mathbb C^k\otimes\mathfrak{sl}_N)\). Every highest-weight coordinate obeys \(|\lambda_i|\le k(N-1)\). On tensoring with the fundamental representation, the interaction \(\sum_a t^a\otimes Q^a\) has possible eigenvalues

\[
\lambda_i+1-i.
\]

For the antifundamental representation they are \(-\lambda_i+i-N\). Both have absolute value at most \((k+1)(N-1)\). For each spatial direction, the Yukawa coefficient is the difference of two commuting four-species gauge representations. Consequently

\[
\|D_I\|,\ \|D_I^{\mathsf T}\|\le10(N-1),
\qquad
D_I=\sum_at^a\otimes B_{Ia}.
\]

The transpose here acts only on the fundamental color factor. Its norm bound comes from the antifundamental representation; it is not an application of a false norm-invariance rule for partial transpose.

For an operator-valued color array \(A\), put

\[
\mathcal R(A)^2=
\left\|\sum_{i,j}A_{ij}^{\dagger}A_{ij}\right\|.
\]

For an ordinary color matrix \(V\), applying \(D\) to each \(Ve_j\otimes\psi\) proves \(\mathcal R(DV)\le\|D\|\|V\|_{\mathrm{HS}}\). Transposition permutes the array entries, and \((VD)^{\mathsf T}=D^{\mathsf T}V^{\mathsf T}\), so

\[
\mathcal R(VD)\le\|D^{\mathsf T}\|\|V\|_{\mathrm{HS}}.
\]

With \(V_I=\sum_av_I^at^a\) and \(K_a(v)=[J_a,\sum_{I,b}v_I^bB_{Ib}]\), gauge covariance identifies the color array with \(\sum_I[V_I,D_I]\), up to an irrelevant common phase. Orthonormality of the \(t^a\) identifies its squared array norm with \(\|\sum_aK_a(v)^\dagger K_a(v)\|\). Hence

\[
\begin{aligned}
\left\|\sum_aK_a(v)^\dagger K_a(v)\right\|^{1/2}
&\le20(N-1)\sum_I\|V_I\|_{\mathrm{HS}}\\
&\le60(N-1)|v|.
\end{aligned}
\]

This proof is pointwise on the full fermion space. It does not inherit the initial-fermion-singlet hypothesis used elsewhere for the tilted-score argument. Setting \(v=x\) therefore gives the required operator inequality

\[
\sum_aK_a(x)^\dagger K_a(x)
\le3600(N-1)^2r^2\,\mathbf1.
\]

Since \(K_a^\dagger=-K_a\), the Ward expectation is \(2\operatorname{Re}\langle J_a\psi,K_a\psi\rangle\). Cauchy–Schwarz, first over the color index and then over a density decomposition, yields

\[
|\langle F\rangle|
\le\frac{60(N-1)}N
\sqrt{\langle C_F\rangle\langle r^2\rangle}
\le60\sqrt{\langle C_F\rangle\langle r^2\rangle}.
\]

Fermion operators are bounded at fixed rank, and finite radius makes the products integrable. Spatial cutoffs justify the identity before passing to the limit. No bosonic derivative or physical-singlet annihilation is needed in this calculation.

## Representation dimension

With roots of squared length two, the normalization is \(C_2(\lambda)=|\lambda|^2+2(\rho,\lambda)\), so the adjoint has Casimir \(2N\). A weight of one exterior-adjoint species is a subset sum of positive roots, negative roots, and zero weights. Subtracting it from \(2\rho\) leaves a nonnegative sum of positive roots. It follows that each highest weight in eight species satisfies

\[
16\rho-\lambda\in\operatorname{cone}(\Phi^+).
\]

Pairing with dominant \(\lambda\) gives \(|\lambda|^2\le16(\rho,\lambda)\), hence \(C_2(\lambda)\le18(\rho,\lambda)\). Separately, occupation counting gives \(|\lambda_i|\le8(N-1)\).

The order of the two estimates in the source's Weyl calculation is essential and correct. First replace \(j-i\) by the larger number \(N\); only then apply the chord inequality for \(\log(1+x)\) on \(0\le x\le16\):

\[
\begin{aligned}
\log\dim V_\lambda
&\ge\sum_{i<j}\log\left(1+\frac{\lambda_i-\lambda_j}{N}\right)\\
&\ge\frac{\log17}{16N}\sum_{i<j}(\lambda_i-\lambda_j)\\
&=\frac{\log17}{8N}(\rho,\lambda)
\ge\frac{\log17}{144N}C_2(\lambda).
\end{aligned}
\]

Dominance alone would not bound every original ratio \((\lambda_i-\lambda_j)/(j-i)\) by \(16\). The source makes no such inference. For example, \(8N\omega_1\) occurs in the eight-species exterior algebra and has its first simple-root ratio equal to \(8N\). This illustrates why enlarging the denominator before applying the chord bound is necessary. The separate representation audit reached the same conclusion. Replacing \(N\) by \(N-1\) would improve the finite-rank constant, but is unnecessary for the claimed theorem.

## Entropy with coherent sector

The exact total-singlet decomposition is

\[
\bigoplus_\lambda
\left(\mathbb C\Omega_\lambda\otimes
\mathcal M^B_\lambda\otimes\mathcal M^F_\lambda\right),
\]

where \(\Omega_\lambda\) is a maximally entangled singlet in the two dual irreducible color factors. There are finitely many sectors at each rank, because the fermion space is finite dimensional. Off-diagonal sector blocks in the full density disappear after tracing either the bosonic or the fermionic factor. The two marginal entropy formulas in source equation (16) therefore hold even when the full density has coherent sectors.

Pinching the full density into the sector decomposition increases its entropy. If \(p_\lambda\) are the sector probabilities and \(\sigma_\lambda\) the normalized multiplicity densities, subtraction gives the stronger inequality

\[
I(B:F)
\ge H(p)+2\sum_\lambda p_\lambda\log\dim V_\lambda
+\sum_\lambda p_\lambda I(\mathcal M^B:\mathcal M^F)_{\sigma_\lambda}.
\]

All terms are finite by the preceding entropy argument. Dropping the nonnegative Shannon and multiplicity contributions, then using the representation estimate, proves

\[
I(B:F)\ge\frac{\log17}{72N}\langle C_F\rangle.
\]

The Casimir is scalar on each irreducible sector, so its expectation uses precisely the same probabilities; sector coherences introduce no additional term. This is ordinary mutual information in the stated ambient boson–fermion tensor product. The source correctly avoids identifying it with entanglement distillable under gauge-restricted operations.

Combining this estimate with the color Ward bound gives

\[
\frac{I(B:F)}{N^2}
\ge\frac{\log17}{259200}\frac{y^2}{R}.
\]

For \(u<b\), the bosonic floor forces \(-\langle F\rangle\ge(b-u)N^2\), while physical positivity gives \(R\le2u/m^2\). Thus the denominator \(518400\) in source equation (4) is correct.

## Actual thermal regime

The last step uses only the actual singlet pressure and the reviewed rank-uniform bound \(g_N(m)\le g(m)=96m^{2/5}\log(1/m)\), for \(0<m\le e^{-1}\). The fixed-mass oscillator comparison gives \(p_{N,m}(1)\le P_m\), with exactly the \(P_m\) in source equation (21). Taking the maximum with zero is valid whether the original oscillator upper bound is positive or negative.

Because the physical Hamiltonian is nonnegative, its pressure decreases in \(\beta\). The ground-state contribution gives \(p_{N,m}(\beta)\ge-\beta g(m)\). Convexity at the backward secant yields, for \(\beta\ge2\),

\[
E_{N,m}(1/\beta)
\le\frac{2}{\beta}
\left[p_{N,m}(\beta/2)-p_{N,m}(\beta)\right]
\le2g(m)+\frac{2P_m}{\beta}.
\]

Thus a fixed mass satisfying \(g(m)\le b/8\), followed by \(\beta\ge\max\{2,8P_m/b\}\), gives \(0<u\le b/2\) at every rank. Since \((b-u)^2/u\) decreases for \(0<u<b\), its minimum on this range is \(b/2\). The final coefficient is consequently

\[
I(B:F)_{\varrho_{N,m,\beta}}
\ge\frac{\log17}{1036800}\,m^2bN^2.
\]

This conclusion requires neither an assumed planar limit nor a trial-state replacement of the Gibbs density. Its scope is exactly the fixed-positive-mass, sufficiently low-temperature regime. The correlation coefficient vanishes as \(m\downarrow0\), and the sufficient inverse-temperature threshold depends on \(m\). Therefore the theorem supplies a rigorous extensive-correlation constraint, but not the prescribed mass-first thermal limit, the entropy exponent \(9/14\), or a new low-energy entropy lower bound. No mathematical correction to the source is required.
