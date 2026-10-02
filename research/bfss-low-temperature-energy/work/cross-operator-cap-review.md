# Cross operator cap review

All seventeen numbered equations in [Cross operator cap](cross-operator-cap.md) pass this independent review. The simultaneous row and column Gram cap gives the stated sharp extensive quartic bound, scalar fermion allowance, and angular coefficient bound. The final example correctly shows that this cap is not uniformly typical for the charge-free raw axial frozen vacuum, even on commuting backgrounds with a strictly maximal distinguished coordinate. None of these statements supplies an interacting Gibbs probability, a live heat comparison, or a global covering.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), cap source, [ordered scalar block source](ordered-scalar-block-energy.md), its [review](ordered-scalar-block-energy-review.md), [ordered oblique kinetic source](ordered-oblique-block-kinetic.md), and [central-gap source](central-gap-curl-heat.md) were read. The scalar and kinetic coefficients below use the full real Hilbert--Schmidt normalization prescribed by the problem.

## Quartic normalization

For the cross matrices in source equation (1), squaring gives

\[
Q=\sum_iY_i^2=\operatorname{diag}(R_+,R_-),
\qquad
\operatorname{Tr}R_+=\operatorname{Tr}R_-.
\]

Under the simultaneous cap, \(R_\pm^2\le\kappa R_\pm\) and \(\operatorname{Tr}R_-\le q\kappa\). Hence \(y^2\le2q\kappa\) and \(\operatorname{Tr}Q^2\le2q\kappa^2\), exactly as in equation (3). Both operator bounds enter this argument; one cannot infer the same estimate from a row-only cap.

Write \(A=\sum_{i,j}\operatorname{Tr}(Y_iY_jY_iY_j)\). Direct expansion gives

\[
\sum_{i,j}\|\{Y_i,Y_j\}\|_{\rm HS}^2
=2\operatorname{Tr}Q^2+2A,
\qquad
\sum_{i<j}\|[Y_i,Y_j]\|_{\rm HS}^2
=\operatorname{Tr}Q^2-A.
\]

Retaining the diagonal anticommutator terms and applying Hilbert--Schmidt Cauchy--Schwarz to \(\sum_iY_i^2\) gives

\[
2\operatorname{Tr}Q^2+2A
\ge4\sum_i\operatorname{Tr}Y_i^4
\ge\frac4s\operatorname{Tr}Q^2.
\]

This proves equations (4)--(5), including the vanishing bound at \(s=1\). The prescribed Hamiltonian has unordered-pair coefficient \(N/2\), so equations (6)--(7) follow with no missing factor of two:

\[
V_Y\le2Nq\left(1-\frac1s\right)\kappa^2
\le4pq\left(1-\frac1s\right)\frac{L^4}{r^2}.
\]

The last replacement uses \(N=p+q\le2p\); the source correctly retains the ambient coefficient when discussing nested splits.

The real chiral matrices in the central-gap source obey both \(c_ic_j^{\mathsf T}+c_jc_i^{\mathsf T}=2\delta_{ij}I_8\) and their transposed counterpart. Thus the choice in equation (8) gives \(Y_i^2=(\kappa/s)I_{16}\), pairwise anticommutation, and \(R_+=R_-=\kappa I_8\). Every inequality used for the middle cap bound is then an equality. Direct sums and padding on the larger block preserve equality. The source appropriately states sharpness for an admissible family of dimensions, rather than every fixed pair of block sizes.

## Symmetry and cap comparison

Residual block conjugation conjugates the two Gram matrices separately, while a real orthogonal rotation of the transverse index leaves them unchanged. The stated invariance is therefore exact. Full gauge covariance transports the block split, and spatial rotations moving the distinguished direction transport the ordered chart. The source does not assert fixed-chart invariance under either larger action.

The aggregate condition \(\sum_i\|Z_i\|_{\rm op}^2\le\kappa\) implies both Gram bounds. It is more restrictive and is not generally invariant under real spatial rotation. The displayed diagonal example has aggregate value two before the rotation and one afterward, with both Gram matrices unchanged.

Equation (9) follows from \(N\le2p\). For the rank-one example in equation (10), the two nonzero cross matrices give

\[
y^2=4a^2=\frac{Ck}{2r},
\qquad
\|R_\pm\|_{\rm op}=2a^2=\frac{Ck}{4r},
\qquad
V_Y=4Na^4=\frac{C^2k^3}{8r^2}.
\]

These are precisely the old Hilbert--Schmidt cap and its sharp quartic value for \(p=q=k\). The example disproves the converse cap implication with fixed \(L\); it makes no heat-trace claim.

## Scalar and angular bound

The ordered scalar block source proves \(0\le\epsilon_{\rm f}+\epsilon_{\rm s}-\epsilon_F\le8Ny^2/r\) for an ordered gap at least \(r\). Substituting \(y^2\le2qL^2/r\) yields equation (11), including the coefficients \(16Nq\) and \(32pq\). This is an inequality between scalar fermion minima expressed through one-particle traces. It does not compare the full Fock Hamiltonian with a sum of child Fock Hamiltonians. The source explicitly preserves this distinction.

Equation (12) is Cauchy--Schwarz for the exact internal and cross commutator tuples, with the unordered-pair normalization already checked. A Young estimate produces a scalar allowance at the stated rank scale but spends part of the internal quartic coefficient. The source does not identify that weakened term with a complete canonical child Hamiltonian.

For arbitrary \(K\), trace cyclicity gives

\[
\sum_i\|KY_i\|_{\rm HS}^2=\operatorname{Tr}(K^*KQ),
\qquad
\sum_i\|Y_iK\|_{\rm HS}^2=\operatorname{Tr}(KK^*Q).
\]

Together with \(\|U-V\|^2\le2\|U\|^2+2\|V\|^2\), this proves equation (13). Restriction to the physical real cross anti-Hermitian space and \(A\ge r^2I\) give equation (14). The adjoint norm equality has the correct order of factors. This is a coefficient estimate for the actual angular map; it does not remove its live block derivative or estimate the cost of doing so by the complete supersymmetric child energy.

## Frozen vacuum diagnostic

The background in equation (15) is traceless and commuting. Since \(\operatorname{Tr}(P_1-I_N/N)^2=1-1/N\), its squared norms are exactly \(Nr^2/4\) and \(a^2Nr^2/4\). Thus the distinguished coordinate is strictly maximal for \(0<a<1\). The first upper row has root differences \((r,R)\) against every lower color.

For each physical real coordinate of its longitudinal transverse mode, the frozen oscillator is

\[
\frac{g}{2N}P^2+\frac{Nr^2}{2}x^2,
\qquad
g=1+\frac{R^2}{r^2},
\qquad
\omega=r\sqrt g.
\]

Its variance is \(g/(2N\omega)=\omega/(2Nr^2)\). With \(Z=(x+iy)/\sqrt2\), the complex variance \(\mathbb E|Z|^2\) is the same number, proving the physical normalization in equation (16). The charge-free frozen operator separates across these roots, so the \(k\) complex entries are independent. Their squared-modulus sum divided by \(v\) is gamma distributed with shape \(k\) and unit scale.

The row Gram cap bounds this sum by \(L^2/r\). Integrating the gamma density with \(e^{-x}\le1\), then using \(k!\ge(k/e)^k\) and \(kv=\omega/(4r^2)\), gives exactly

\[
\Pr_{\rm vac}\{\text{cap}\}
\le\frac{(L^2/(rv))^k}{k!}
\le\left(\frac{4eL^2r}{\omega}\right)^k\longrightarrow0.
\]

Here \(\omega\sim ar\sqrt N/2\), with \(L,r,a\) fixed. The exact gap equals \(r\); if an open ordered chart is needed, a fixed smaller chart threshold contains the same background and leaves the vanishing-probability conclusion unchanged. Thus the diagnostic is not a boundary artifact. Its scope remains the raw axial coefficient-frozen vacuum, rather than the interacting Gibbs state or a physical normal-coordinate vacuum.

## Scope

The source's deterministic multiplication bounds and angular coefficient estimate are valid on the specified cap. They do not establish that the cap covers typical interacting configurations, control its complement, or supply the physical localization cost for a cutoff depending on a moving block projection. The scalar fermion statement has not been promoted to a coupled Fock operator comparison. The frozen-vacuum diagnostic does not negate a different chart covering or a normal-coordinate construction. The prescribed thermal limits and low-temperature coefficient remain outside this result.
