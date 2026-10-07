# Supercharge curvature review

## Scope

The research lead read all sixteen numbered displays and the complete prose of the [curvature probe](supercharge-curvature-probe21.md). The original [entry](../ENTRY.md), [problem](../input/problem.md), [Gaussian pressure bound](../work/pressure-limit.md), and previous exact fermion normalization remain in force. The complete calculation passes. This is the sole focused review; no additional review tree was opened.

The lead independently recomputed both limiting coefficients before the source was frozen and requested the distinction between real twice differentiability and complex analyticity at zero. This review therefore records independent arithmetic and proof checks, while disclosing that contribution to the final presentation.

## Formula audit

| Display | Check |
| --- | --- |
| (1) | The family retains the same full physical space and all fermions. The scaled supercharge identity gives positivity before the positive scalar mass is added. The separate oscillator lower bound supplies compactness. Bosonic inversion proves evenness. |
| (2) | Under \(X=g^{-1/3}Y\), kinetic, quartic, and Yukawa terms all acquire \(g^{2/3}\), while the transformed squared mass is \(m^2g^{-4/3}\). The product \(\beta m\) is unchanged. |
| (3) | The usual real Gibbs derivative has the positive centered Duhamel term and the negative explicit second derivative \(H''(0)=2V\). In the Haar-twisted oscillator formula, \(e^{-g^2\int V}\le1\) for real \(g\), and two derivatives add only finite polynomial Gaussian moments. Linear-exponential fermion bounds and compact holonomy justify dominated differentiation. No relative quartic bound by the oscillator or complex analytic neighborhood is asserted. |
| (4) | Each complete creation or annihilation contraction preserves singlets and has energy transfer exactly \(m\). Pairing the two orientations in the physical spectral sum gives \(2\tanh(b/2)/b\). This does not apply a KMS identity to charged components separately. |
| (5)--(6) | Eight complex adjoint species give the full exterior character \(2^{24}\cos^{16}(\theta/2)\). The nine bosonic adjoints give one neutral factor and a conjugate pair each. The adjoint-angle Haar measure integrates to one on the stated interval. |
| (7)--(8) | The twisted real Mehler covariance has two transverse eigenvalues \(u\) and one axial eigenvalue \(v\). The cross-product expectation is \(2u^2+4uv\); thirty-six pairs and the original \(N\) coefficient produce the displayed quartic mean. |
| (9)--(11) | The two endpoint regions have the same limiting density \(r^2(1+r^2)^{-9}\). Beta-integral ratios are \(5/6\) and \(17/24\). This gives \(\beta^2m^4\langle V\rangle\to171/2\) and \(\beta m^2\langle R^2\rangle\to12\). The complete-Fock inequality \(F^2\le192R^2\) makes the positive susceptibility bounded in the displayed dimensionless units, hence subleading to \(b^{-2}\). |
| (12)--(13) | Pairing separately within the two \(\Gamma^9\) eigenspaces yields the stated complete exterior factors. Exact Clebsch--Gordan multiplication gives multiplicities \(16(14,28,20,7,1)\), total paired-singlet dimension \(366080\), and normalized first-factor Casimir \(32/5\). |
| (14)--(15) | On the full paired-singlet space, \(G_-=-G_+\), so the current square is four times that Casimir. The full singlet trace is Spin(9) invariant. Multiplication by nine and by the vacuum covariance \(1/(4m)\) gives \(288/(5m)\); the quartic mean is \(27/m^2\). Inserting the exact Duhamel factor gives \(306/5\), with exponentially small dimensionless error. |
| (16) | The physical invariant Gaussian and invariant fermion vacuum have zero Yukawa mean. The three energy terms have coefficients \(9d/4\), \(9d\), and \(9dm^2/4\). Width \(g^{2/3}\) gives a lower logarithmic-pressure bound of order \(-g^{2/3}\), which contradicts global concavity once a negative slope exists. |

The beta ratios and representation arithmetic were rerun with exact rational arithmetic. No numerical Hamiltonian cutoff or approximate thermal trace enters these sign conclusions.

## Independent coefficient check

Writing \(a_j=(14,28,20,7,1)\), direct integer arithmetic gives

\[
256\sum_{j=0}^4a_j^2=366080,
\qquad
\frac{\sum_j a_j^2\,2j(j+1)}{\sum_j a_j^2}
=\frac{32}{5}.
\tag{1}
\]

The high-temperature quartic coefficient is

\[
\frac12\left(72\frac{17}{24}+144\frac56\right)
=\frac{171}{2}.
\tag{2}
\]

At low temperature the current contraction and curvature are

\[
\sum_{I,a}\langle(J_I^a)^2\rangle
=9\cdot4\cdot\frac{32}{5}=\frac{1152}{5},
\qquad
2\frac{288}{5}-2\cdot27=\frac{306}{5}.
\tag{3}
\]

For both limits the function is \(f_2=\log Z_2\); dividing by \(N^2=4\) divides both coefficients by four. The source keeps this normalization explicit.

## Consequence

There is no temperature-independent curvature sign for this complete-square interpolation, even on the actual rank-two full-singlet space. At each sufficiently small fixed \(\beta m\), concavity on the entire positive coupling axis also fails. The latter argument does not place the failure before \(g=1\). Neither statement rules out a comparison specific to large rank or to the physical small-mass interval. No first full-sequence limit, regulator-removal theorem, or coefficient follows from this probe. The source's stated scope is correct.
