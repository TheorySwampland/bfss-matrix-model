# Weighted normal quartic review

This independent audit read [weighted normal quartic comparison](weighted-normal-quartic.md) in full, together with the exact quartic calculation in [adaptive Gaussian entropy](adaptive-gaussian-entropy.md#exact-quartic-expectation), the [nonlinear completion](normal-fiber-completion.md), the [weighted fermion comparison](fermion-weighted-gap.md), and the complete [entry](../ENTRY.md) and [problem](../input/problem.md).

**Result: pass.** Equations (1)–(21), their all-state scope, and the frozen heat consequence are correct. No mathematical correction is requested. The result improves the scalar error on the existing minimum-gap cone; it does not establish a weighted physical metric or global singlet heat estimate.

## Gaussian scalar

Each orthonormal real root coordinate has variance \(1/(2N\omega_{ab})\), while the raw complex matrix entry has covariance \(P_{ab}/(2N\omega_{ab})\). For an off-diagonal output, Wick pairing of one path through a third color gives coefficient \(64-\operatorname{Tr}(P_{ca}P_{cb})\). Different paths have zero cross expectation because distinct centered root variables cannot all pair. A diagonal backtracking path gives \(64-8=56\); its mean vanishes since the root covariance is real symmetric, so distinct backtracking roots also have zero cross expectation.

Both orientations of output entries are already counted in the ordered sums. Multiplication by twice the potential coefficient gives

\[
2\frac N2\left(\frac1{2N}\right)^2=\frac1{4N}.
\]

Thus equation (4) has the correct normalization for \(\mathcal B=2\mathbb E V_4\). The projector trace is \(7+(n_{ca}\cdot n_{cb})^2\), so every path coefficient is at most \(57\). Adding the diagonal terms completes the square of each reciprocal-gap row, proving \(\mathcal B\le57\sum_a s_a^2/(4N)\). As a separate normalization check, a single positive root at \(N=2\) gives \(\mathcal B=14/\omega^2\), consistent with the raw complex Gaussian calculation.

The source's additional Cauchy corollary also passes: \(s_a^2\le(N-1)\sum_{b\ne a}\omega_{ab}^{-2}\), and summing the ordered rows gives \(2S_2\). Hence \(\mathcal B\le57(N-1)S_2/(2N)\le(57/2)S_2\). Adding \(32768S_2\) gives the stated combined scalar majorant \((65593/2)S_2\).

## All-state transport

The ground-state transform is \(\langle N_b\rangle=(2N)^{-1}\int\|\nabla f\|^2d\mu_D\). Its vector-valued reduction uses the scalar density \(\|f\|^2\) and introduces no fermion-dimension factor. The covariance bound and the established logarithmic Sobolev/transport constants give

\[
W_2^2\le\frac{2}{N\rho^2}\langle N_b\rangle.
\]

The clipped scalar commutator norm agrees with the original norm on the cone, is bounded above by it everywhere, and has Lipschitz constant \(8\varepsilon\rho\). Its value need not come from a tuple still lying in the normal space. Minkowski therefore gives exactly

\[
\sqrt{\langle q^2\rangle}
\le\sqrt{\mathcal B/N}
+8\sqrt2\varepsilon\sqrt{\langle N_b\rangle/N}.
\]

Squaring with the factor two and multiplying by \(N/2\) proves \(V_4\le128\varepsilon^2N_b+\mathcal B\). The actual anisotropic Gaussian moment has been retained, while only the excitation coefficient uses the minimum gap. This is a valid form bound for arbitrary states, not an inference from a Gaussian expectation alone. Fixed-background compact-core approximation gives the stated Dirichlet extension.

## Nonlinear and fermionic coefficient

The exact commuting-background completion gives \(N_b\le2K+2V_4\), where \(K=H_B-E_B\). Combining it with the reviewed transport bound yields

\[
K\ge(1/2-128\varepsilon^2)N_b-\mathcal B.
\]

All cubic normal interactions are included before this estimate. Inserting the independently reviewed weighted Yukawa inequality gives equation (12) with scalar coefficient \(4096/\delta\). At \(\varepsilon\le1/32\), \(\delta=1/8\), and \(\kappa\le2^{-18}\), the bosonic coefficient is at least \(1/4\), while

\[
\frac{4096\kappa}{\delta}\le\frac18.
\]

Thus the retained fermion coefficient is \(7/8\), and the scalar cost is \(\mathcal B+32768S_2\). Every fermion state remains present.

The complete comparison trace has sixteen bosonic modes of effective frequency \(\omega/4\) and sixteen fermion modes of effective frequency \(7\omega/8\) per positive root, plus the factor \(256^{N-1}\). This proves the exact comparison product in (15). Its upper bound by the displayed \(\coth(\beta\omega/8)^{16}\) follows from \(e^{-7\beta\omega/8}\le e^{-\beta\omega/4}\). Dirichlet min–max and domain enlargement have the correct direction. No operator monotonicity of the exponential or selection of a fast vacuum is used.

## Ordered pair estimate

For consecutive collinear blocks of size at most two, each point has at most one internal partner with inverse gap at most \(1/\rho\). The two directions along the ordered block sequence, with at most two points in each block, contribute at most \(4H_{N-1}/R\). Hence equation (17) follows directly from the Gaussian row bound.

The squared-gap row bounds in (18) agree with the weighted fermion source. A fixed sufficiently large \(R\), depending on \(\rho\) but not on rank, ensures \(\kappa\le2^{-18}\). This proves the explicit \(O(\log^2N)\) bosonic and \(O(N)\) fermionic scalar errors in (19).

Finally, summing the positive decreasing function \(\log\coth(\beta x/8)\) first over each point's exterior blocks and then dividing by two gives the factor \(2N\) in (20). The infinite block-distance series converges exponentially for fixed \(\beta,R>0\). The comparison heat logarithm is therefore at most \(O(N)+O(\log^2N)\), proving the normalized upper limit in (21). An upper bound does not imply a matching limit or lower bound for the Dirichlet trace.

## Scope

The weighted scalar and fermion estimates apply to arbitrary fixed regular commuting backgrounds. The complete positive-excitation comparison additionally requires the stated weighted-row condition. The ordered-pair asymptotic is a specific collinear example. The normal cone still depends on the minimum gap, and the geometric scalar errors are unchanged. These restrictions are explicit in the source; no physical thermal-energy upper bound or prescribed rank-first limit follows from this frozen theorem alone.
