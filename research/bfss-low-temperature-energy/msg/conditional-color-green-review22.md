# Conditional color Green review

The research lead read the complete [conditional Green proof](conditional-color-green22.md), all nine displays, the earlier conditional action, and the inherited exact Yukawa norm. The CP-semigroup idea and the sharp rank-one refinement were proposed by the lead and developed by the author. This is a separate full proof check of that shared calculation, not an independent discovery or a second review tree. The proof passes within its conditional scope.

## Kernel check

The sign of the double commutator in (1) agrees with the BFSS quadratic action: its Hilbert–Schmidt form is \(\|[X_i,f]\|^2\). The twisted Laplacian is self-adjoint and nonnegative with the two stated boundary conditions. Replacing \(\tau\) by \(\tau+\beta\) in (2), then shifting the winding index, gives exactly conjugation by \(g\). Each summand is CP. The Gaussian integral in (3) has variance \(2s\), so it generates \(e^{-s\operatorname{ad}_X^2}\), with the stated sign and coefficient.

Since the local maps are unital and trace preserving, the heat-kernel composition has scalar trace and identity kernels at every Trotter step. Bounded continuous coefficients give the limiting kernel, including positivity after finite matrix amplification; alternatively, scalar heat propagation interspersed with these local channels gives the same kernel construction. Thus (4) is an exact identity at fixed endpoints, not just a statement about the total trace. The resolvent integral converges: the small-time scalar bound is integrable in one dimension and the large-time part is suppressed by \(m>0\). Integrating its scalar trace kernel over one period gives \(1/m^2\), confirming every normalization in (5).

The auxiliary scalar color direction is essential for the Jordan decomposition in (6), but decouples exactly. Restricting the resulting kernel to traceless sources recovers the physical covariance without adding a mode to the ensemble.

## Source check

For any Hermitian \(A\), each \(|\lambda_i-\lambda_j|\) is bounded by \(|\lambda_i|+|\lambda_j|\); every eigenvalue occurs \(N-1\) times. This verifies the inherited current norm allowance in (7). For \(v=P-I/N\), (5) makes \(C(I/N)\) scalar, so its Yukawa contribution vanishes before taking norms. The positive matrix \(C(P)\) has trace \(c_{m,\beta}/N\). Equation (8) follows with \(8(N-1)/(Nm^2)\), and the zero-background, trivial-holonomy case attains that constant.

At coincident endpoints, dividing the kernel by \(c_{m,\beta}(0)/N\) gives a unital trace-preserving CP map. Its Hilbert–Schmidt contraction, together with positivity of the covariance quadratic form, verifies the added variance bound; \(\operatorname{Tr}(P-I/N)^2=1-1/N\). The Cameron–Martin identity has the correct positive shift, scalar factor, and unchanged conditional Gaussian normalization. Fixed-rank linear-exponential integrability justifies its use with the entire holonomy-inserted fermionic functional.

Both parts of the conditional source therefore have the desired rank scale. The induced perturbation nevertheless depends on the complete frozen paths, rather than on a bounded operator at one physical time. The Dyson–Schatten estimate in the earlier scalar-curvature theorem cannot simply be applied after that substitution. Neither CP of this bosonic Green kernel nor its norm bound makes the fermionic path weight positive. No normalized full-singlet Gibbs tail, improved actual thermal moment, rank limit, or regulator limit has been proved.
