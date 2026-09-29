# Internal fermion path audit

The complete [internal fermion path obstruction](internal-fermion-path-obstruction.md) was read and independently checked. **Verdict: pass.** The proof supplies bounded smooth periodic paths of the actual SU(2) BFSS internal matrices with strictly negative real part of the ordered ordinary fermion trace. It excludes a pathwise positivity argument; it does not disprove a heat comparison involving the actual normal connection.

## Clifford and color calculation

With \(c=\sqrt2\psi\), the spin differential is \(\sigma(B)=\tfrac14\sum B_{pq}c_pc_q\). Substituting \(B=i\sum_{I,c}x_I^c\Gamma_I\otimes L_c\) gives the prescribed Yukawa coefficient \(i/2\) in the original Majorana normalization. Each individual heat factor is positive definite; the obstruction concerns their ordered product.

The Clifford monomials of degrees zero through four are trace orthogonal and total \(256\), so they span all real \(16\times16\) matrices. Degrees zero, one, and four are symmetric; degrees two and three are skew. The degree-nine volume element is a scalar with square one, which justifies degree-five/four duality without a representation assumption beyond the prescribed real symmetric gamma matrices.

Every bracket in the source was recalculated. In particular:

* The anticommutators of real \(\mathfrak{so}(3)\) matrices span all symmetric \(3\times3\) matrices.
* The disjoint grade-two/grade-one bracket produces the imaginary grade-three sector with traceless symmetric color coefficients.
* The next disjoint bracket produces real grade four; its overlapping grade-one bracket enlarges the grade-three color factor to all symmetric matrices.
* Degree-five/four duality produces imaginary grade four. Bracketing the real and imaginary copies of the same degree-four monomial yields \(iI\otimes\mathfrak{so}(3)\), and hence real grade one.
* Repeating the earlier brackets gives both real and imaginary copies of the full decomposition of \(\mathfrak{so}(48,\mathbb R)\).

Thus the generated real Lie algebra is \(\mathfrak{so}(48,\mathbb C)\), as claimed.

## Finite product and approximation

The finite-product conclusion is stronger than density and is justified. Conjugates of the controls by the generated subgroup span its full Lie algebra. Choosing finitely many such conjugates as a basis gives a finite product map with invertible derivative at the identity. The subgroup is therefore open; connectedness of the complex spin group implies that it is the whole group.

The central spin element \(-1\) acts as \(-I\) on the complete \(2^{24}\)-dimensional fermion module. Signed real control parameters are realizable by the two allowed amplitudes \(A\) and \(-A\), while all time intervals remain positive. Rescaling those amplitudes allows any fixed total period \(\beta>0\).

Periodic convolution preserves a uniform amplitude bound and gives \(L^1\) convergence to the piecewise constant control. The finite-dimensional Duhamel estimate then gives operator-norm convergence of the ordered evolution. A sufficiently close smooth approximation has negative real trace. The source correctly avoids claiming that smoothing preserves an exactly real trace.

## Physical scope

The \(2+1\) SU(3) embedding has a genuine intertwiner lower bound \(G\ge(L-M)^2\), since its first summand is \((LI+A_1)^2\) and all other summands are nonnegative. Taking \(L\) large places the fixed bounded path in any prescribed small internal-amplitude cone, and \(Y=0\) is a true normal point.

This does not fix the normal holonomy, construct a negative complete SU(3) path weight, or contradict an inequality obtained from positive diagonal heat kernels. The source explicitly retains all three distinctions. The newer [canonical heat comparison](two-block-canonical-heat.md) uses precisely such diagonal kernels instead of pathwise fermion positivity.

The author and `/root/relative_heat_control` independently derived the Clifford-grade and finite-product arguments. The latter reviewer subsequently read the entire source and checked the normalization, approximation, and geometric scope recorded here.
