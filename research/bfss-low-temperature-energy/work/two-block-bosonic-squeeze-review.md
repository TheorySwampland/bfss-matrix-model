# Two-block bosonic squeeze review

The complete [bosonic squeeze source](two-block-bosonic-squeeze.md), [actual Hessian derivative proof](two-block-squeeze-derivative.md), [canonical connection comparison](two-block-canonical-connection.md), and its [review](two-block-canonical-connection-review.md) were read and checked against the prescribed normalization in the [problem](../input/problem.md).

**Verdict: passed.** All thirteen equations in the source are correct. The result is a local equivariant comparison with a reference bosonic occupation grading and scalar allowance \(874d/r^2\). The still-variable center connection and the undressed cross-fermion sector remain explicit. No change to the source was requested.

## Unitary and oscillator

With \(S=\sqrt{r_0}\,\Omega^{-1/2}\), the positive real determinant factor in (1) is the correct half-density for the change \(y=Sz\). The identities

\[
S\Omega S=r_0I,
\qquad S^{-2}=\Omega/r_0
\]

give exactly the transformed Gaussian in (2), including its normalization. Both the old and new fast measures are flat real-coordinate measures; there is no additional complex-coordinate determinant.

The old annihilator transforms to \(S^{-1}b_0\), so the excitation operator is exactly

\[
\frac1{2Nr_0}b_0^*\Omega b_0=d\Gamma(\Omega).
\]

This proves (3), including commutation with reference occupation number. It preserves the actual excitation frequencies rather than replacing them all by \(r_0\). Since \(\Omega\) is strictly positive, the zero space is exactly the reference Gaussian line.

## Derivative and half-density

Directly differentiating the inverse coordinate change at fixed old coordinate gives

\[
\mathcal U_B\partial_i\mathcal U_B^{-1}
=\partial_i-(J_i z)\cdot\nabla_z-\tfrac12\operatorname{Tr}J_i,
\qquad J_i=S^{-1}\partial_iS.
\]

Thus the sign \(T_i=-J_i\) in (6) is correct. The trace term is exactly half the divergence, so \(M_i^*=-M_i\) even when \(T_i\) is neither skew nor normal.

The derivative input applies to the actual compressed Hessian and the physical endpoint vector \(Y=QS z\). In particular, the scalar used in the form comparison is the uniform cone constant \(v_*=720\varepsilon\), not the pointwise function of \(Y\).

The real multiplication operator

\[
q_i=Nr_0z^TT_i z-\tfrac12\operatorname{Tr}T_i
\]

satisfies \(B_i=M_i+q_i\). Its Gaussian mean is zero because the reference covariance is \(I/(2Nr_0)\). The operator identity

\[
B_i^*B_i=M_i^*M_i-[M_i,q_i]+q_i^2
\]

is exact on the compact core, including the half-density term. There is no omitted trace-square contribution.

Both derivative sums are needed to estimate the commutator. The second term in

\[
[M_i,q_i]=Nr_0\bigl(|T_i z|^2+(T_i z)\cdot T_i^Tz\bigr)
\]

is controlled by
\(\|\sum_iT_i^2\|\le\|\sum_iT_iT_i^*\|^{1/2}\|\sum_iT_i^*T_i\|^{1/2}\le k\).
Thus the summed commutator is bounded above by \(2Nr_0k|z|^2\). Combining the full row estimate with the oscillator radius estimate gives exactly \(18/r_0^3\) and \(9n_{\rm f}/r_0^2\) in (8).

## Clifford square

For each fixed \(\alpha\), the CAR imply

\[
\sum_{i,j}c_{\alpha i}c_{\alpha j}[T_i,T_j]
=2\left(\sum_i c_{\alpha i}T_i\right)^2-\sum_iT_i^2.
\]

Summing sixteen supercharge indices gives the stated expression for \(Z\). Unlike the earlier skew connection, the general dilation matrices do not make this a difference of positive operators. The source correctly uses the triangle inequality, giving

\[
32\cdot7^2+16\cdot9=1712.
\]

Commutators of the half-density vector fields have the matrix-commutator vector field, up to the consistent representation sign. Its scalar half-trace vanishes. Therefore matrix-valued Cauchy–Schwarz applies to \(d\rho(Z)\) with no additional zeroth-order term.

The resulting angular allowance is \(1712/(32r_0^3)=107/(2r_0^3)\) times \(N_0\), and \(1712n_{\rm f}/(64r_0^2)=107n_{\rm f}/(4r_0^2)\) as scalar. Adding (8) gives exactly

\[
18+107/2=143/2,
\qquad 9+107/4=143/4.
\]

Since \(n_{\rm f}=8q\le8d\), the scalar allowance in (10) is at most \(286d/r_0^2\). These are complete-state form estimates, with no occupation cutoff.

## Coherent internal comparison

The new internal derivative is the exact unitary conjugate of a flat derivative. Its curvature consequently vanishes on the compact core. The squeeze acts only on fast bosons and commutes with fixed internal Clifford coefficients, internal multiplication potentials, and the internal mass. It therefore conjugates the complete canonical internal supercharges, not only their kinetic terms.

Comparing the complete squares gives (11) with coherent internal coefficient \(1/2\) and error \(\mathcal E_{\rm sq}\). No separate covariant-curvature allowance is needed in this step. The source correctly distinguishes this pure-gauge connection from the physical normal connection treated earlier.

The optional estimate for combining a further independent fast-fermion dressing is only a norm inequality. It retains the required separate fermion estimate and does not presume that the fermion vacuum has trivial residual charge.

## Physical constant and equivariance

On the narrower physical cone in (12), \(v_*\le720/4096<1/4\). The actual oscillator lower frequency obeys

\[
\frac{\lambda_{\min}(\Omega)}{r_0}
\ge\frac{29}{32\sqrt2}.
\]

Applying (11) to the existing internal coefficient \(1/4\) retains \(H_{{\rm int},m}^{\rm can}/8\) and pays only \(\mathcal E_{\rm sq}/4\). The displayed numerical margin for \(N_0/8\) is positive at \(r\ge16\). The scalar allowance is

\[
802+286/4=873.5<874.
\]

The transformed normal mass is nonnegative and may be discarded. The cross-fermion multiplication operator commutes with this bosonic squeeze and is unchanged. The center kinetic term is conjugated as a whole and remains nonnegative.

Residual equivariance is preserved because Kato transport and the positive functional calculus of the actual Hessian are equivariant, while the real determinant is invariant. The reference Gaussian is invariant under the orthogonal residual action. This proves the bosonic zero-sector statement without making a claim about the fermionic factor.

## Domain and boundary

The coordinate squeeze maps compact smooth sections to compact smooth sections locally and carries the actual Dirichlet domain to its transformed domain. The derivative estimates are used on that domain before any enlargement. On relatively compact internal and center patches, the oscillator form bounds give the stated local closure.

Neither the transformed domain nor the transformed center connection is assumed to preserve a reference Hermite cutoff. The source does not infer a projected heat product from the occupation-preserving bosonic excitation alone. Center differentiation, the fast-fermion dressing, finite-dimensional approximation, and a global collision cover remain separate tasks. The restrictions in the final scope are therefore consistent with the proved form comparison.
