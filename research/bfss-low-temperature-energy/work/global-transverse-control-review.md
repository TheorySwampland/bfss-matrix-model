# Spatial exterior pressure review

The complete [pressure outside every spatial cylinder](global-transverse-control.md) source, including all nineteen equations, passed this independent audit. The calculation proves an actual singlet Dirichlet heat lower bound on the stated spatial exterior. It makes no comparison with the full Gibbs probability and does not prove a global heat upper bound or any thermal limit. The [entry](../ENTRY.md) and prescribed [problem](../input/problem.md) fix the normalization and limit order.

The audit also read the complete [fixed-orbit tube](fixed-orbit-tube.md), [normal cloud energy](normal-cloud-energy.md), and [normal cloud geometry](normal-cloud-geometry.md) inputs. Their existing conclusions are used with their stated hypotheses. The additional step requiring a fresh proof is the extension from a Gaussian internal fermion vacuum to the entire internal singlet space.

For a unit real cross color generator, the Majorana normalization gives

\[
Q_F(t)=\frac{i}{4}c^{\mathsf T}Rc,
\qquad \{c_a,c_b\}=2\delta_{ab},
\qquad \|R\|_{\mathrm{HS}}^2=32N.
\]

The block-diagonal/cross split has \(R_{II}=0\). Writing \(A=R_{IC}\), the sign from moving a cross Majorana through an internal one cancels the square of \(i\), so partial expectation in the fixed cross sea gives

\[
\langle Q_{IC}^2\rangle_C
=\frac14\sum_{a,b}(AKA^{\mathsf T})_{ab}c_{I,a}c_{I,b},
\qquad 0\le K\le2\,1.
\]

If \(AKA^{\mathsf T}=\sum_\ell v_\ell v_\ell^*\), each associated Majorana linear combination satisfies \(d_\ell d_\ell^*\le2\|v_\ell\|^2\). The displayed operator is therefore at most \(\|A\|_{\mathrm{HS}}^2\,1\), so the source's conservative \(32N\) bound is valid on every internal vector and density matrix. This is an operator compression estimate, not an average over a chosen label basis.

The cross sea is even, and its odd moments kill the mixed \(IC\)-\(CC\) terms. Its stabilizer invariance makes the \(CC\) mean a stabilizer-invariant linear functional of a cross color; the cross representation has no invariant vector. The mean is therefore zero. The pure-Gaussian variance estimate applies only to this fixed cross factor and is at most \(\|R_{CC}\|_{\mathrm{HS}}^2/4\le8N\). The resulting uniform bound \(\langle Q_F(t)^2\rangle_C\le40N\) passes without a Gaussian hypothesis on any internal label.

The physical trial space retains the exact tensor product of the internal \(SU(n_i)\) singlet spaces. Block central phases act trivially on internal adjoint colors; the cross ground line has trivial stabilizer character for each pair, even when the spin projector depends on the full center direction. The fixed-orbit normal-bundle isometry consequently preserves the full multiplicity \(\prod_iM_{n_i}\). The common real even cutoff has support strictly inside the globally injective tube. It introduces no label-dependent normalization or multiplicity loss, and smooth invariant approximation stays inside the asserted physical Dirichlet domain.

The flat energy remains the one computed in the cloud source. The center Yukawa energy is unchanged on all labels; the remaining Yukawa compression vanishes because it is linear in the centered bosonic normal variable. Global evenness of the cutoff preserves this cancellation. The quartic calculation retains the mixed terms and all three-block paths. The fermion angular contribution changes from \(4N^2\mathsf B_N\) to \(20N^2\mathsf B_N\); the full horizontal metric costs a factor below three, and the remaining Jacobian and drift contribution is below \(N^2\mathsf B_N\). Thus the coefficient \(61\mathsf B_N\) in the complete form bound is valid. The real bosonic angular derivative has zero mean, including after the compact cutoff by integration by parts, so its interference with the constant fermion factor vanishes.

The cutoff estimate is uniform over the complete label space: the new angular estimate is an operator bound, while all other fermion coefficients admit polynomial operator-norm bounds. Gaussian polynomial moments and the exponentially small tail control the error independently of the exponentially large label dimension. With \(K=M^9\) and \(w=2M^{-3}\), the non-mass terms reduce to

\[
\frac{27}{4K^{4/3}}
+\frac{11K^{-2/3}}{R}
+\frac{569}{8R^2},
\]

because \(8+3=11\) and \(57/8+3+61=569/8\). The regulator coefficients and \(Q_2=\tfrac34R^2(M^2-1)\) also agree with the exact flat expectation.

For support, the smallest singular value of \(u\mapsto N^{-1/2}\sum_Iu_IX_I\) is \(b_8(X)\). Its perturbation is bounded by the joint normalized Hilbert–Schmidt displacement. On the cutoff support that displacement is at most \(3R/64\), while the weighted grid covariance converges to \(R^2(M^2-1)1_9/12\). Choosing \(R(\sqrt{(M^2-1)/12}-3/64)>L\) with strict slack places the entire compact physical trial support inside \(\{b_8>L\}\) at every sufficiently large rank. This verifies the fluctuations as well as the center locations. The inclusion \(b_k\ge\sqrt{9-k}\,b_8\) then gives the claimed larger exteriors for every \(1\le k\le8\).

The parameter order is correct. For each fixed \(M,\beta,L,\varepsilon\), choose a finite \(R\) for the support, cutoff, and interaction error, then choose a positive mass threshold for the regulator error. All those parameters stay fixed while rank tends to infinity along the full sequence of rounded block ranks. Dirichlet min–max applies to the entire uniformly bounded trial space. Its exact entropy tends to \(s_F/M^9\). Only afterwards are the mass lower limit, \(\varepsilon\downarrow0\), and optimization over fixed integers \(M\) taken. A sufficiently large fixed \(M\) makes the resulting pressure bound strictly positive for every fixed \(\beta\).

No substantive mathematical correction was needed. A LaTeX command typo in equation (12) was reported and corrected by the source author before final validation. Local links, mathematical delimiters, and whitespace were checked after this review was written.
