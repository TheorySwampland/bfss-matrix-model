# Complete-block cross fermion estimate

## Result

For a complete partition into spectrally ordered blocks, the cross fermion Dirac operator has gap at least the ordered separation, with no restriction on the transverse amplitude and no commutativity assumption inside a block. Under a transverse row cap, its vacuum mismatch from the longitudinal axial oscillator satisfies

\[
0\le\Delta_F(B)\le\frac{L^2}{r}\min\{8d_F,4N^2\},
\qquad d_F=N^2-\sum_a n_a^2.
\tag{1}
\]

The coefficient eight in the bound using \(d_F\) is sharp. Every cross fermion mode is retained, and the resulting frozen axial boson–fermion heat trace has exponent \(8d_F\). These are finite-matrix and frozen-fiber statements; no live coordinate or child comparison is inferred.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) fix the physical normalization. The weighted trace inequality already appears in [the sparse graph fermion estimate](live-graph-heat-fermion18.md#fast-perturbation), and the two-block ordered gap is proved in [the ordered-gap inertia note](../work/ordered-gap-inertia-inverse.md). This note specializes those mechanisms to a complete block partition and proves the cap, normalization, and full heat bound directly.

## Block convention

Let \(N=\sum_{a=1}^k n_a\), with positive block sizes. Let \(B_I=\bigoplus_a B_I^{(a)}\) be Hermitian. Suppose the spectral intervals of \(B_1^{(a)}\) are mutually ordered and separated by at least \(r>0\): for each \(a\ne b\), either every eigenvalue of \(B_1^{(a)}\) exceeds every eigenvalue of \(B_1^{(b)}\) by at least \(r\), or the reverse inequality holds. Assume

\[
\sum_{\mu=2}^9 B_\mu^2\le L^2I_N.
\tag{2}
\]

Let \(F\) be the real Hilbert space of Hermitian matrices with zero diagonal block, with inner product \(\operatorname{Tr}(YZ)\). Its complexification is

\[
F_{\mathbb C}=\bigoplus_{a\ne b}\operatorname{Mat}_{n_a\times n_b}(\mathbb C),
\qquad \dim_{\mathbb R}F=\dim_{\mathbb C}F_{\mathbb C}=d_F.
\tag{3}
\]

Every \(D_I=\operatorname{ad}B_I\) preserves each oriented rectangular summand and is self-adjoint in the complex Hilbert–Schmidt inner product. Set

\[
e=|D_1|\ge rI,
\quad S=\operatorname{sign}(D_1),
\quad M_0=\Gamma^1\otimes D_1,
\quad V=\sum_{\mu=2}^9\Gamma^\mu\otimes D_\mu,
\quad M=M_0+V.
\tag{4}
\]

Here the gamma matrices are the physical real symmetric \(16\times16\) matrices. A trace over \(F_{\mathbb C}\) counts both oriented rectangles. In a real trace-orthonormal Hermitian basis, \(M\) is purely imaginary and skew under transpose, hence its eigenvalues occur in opposite pairs. Its possible overall sign relative to the Yukawa convention has no effect on any formula below.

## Exact gap

On an oriented rectangle, the ordering assumption makes \(D_1\) either at least \(rI\) or at most \(-rI\). Thus \(S\) is a scalar sign on each rectangle and commutes with every \(D_I\), although \(D_1\) and \(D_\mu\) need not commute. Consequently

\[
J=\Gamma^1\otimes S=\operatorname{sign}(M_0),
\qquad J^*=J,
\qquad J^2=I,
\qquad \{J,M\}=2I_{16}\otimes e\ge2rI.
\tag{5}
\]

For a normalized eigenvector \(Mu=\lambda u\), equation (5) gives

\[
\lambda\langle u,Ju\rangle=\langle u,(I_{16}\otimes e)u\rangle\ge r.
\]

Since \(|\langle u,Ju\rangle|\le1\), every eigenvalue obeys \(|\lambda|\ge r\). In particular,

\[
\boxed{|M|\ge rI.}
\tag{6}
\]

This conclusion uses the complete rectangular block decomposition. It does not follow for an arbitrary graph compression, where the sign of the distinguished adjoint need not commute with transverse adjoints.

## Cap estimate

The cap (2), applied to the left and right rectangular actions, gives

\[
\sum_{\mu=2}^9\|D_\mu Z\|_{\rm HS}^2
\le2\sum_\mu\bigl(\|B_\mu Z\|_{\rm HS}^2+\|ZB_\mu\|_{\rm HS}^2\bigr)
\le4L^2\|Z\|_{\rm HS}^2.
\tag{7}
\]

This holds on the complete cross space and after tensoring with spinors. The eight-term Cauchy–Schwarz inequality therefore gives

\[
\boxed{\|V\|\le4\sqrt2L,\qquad
\operatorname{Tr}_{\rm spin,F}V^2
=16\sum_\mu\operatorname{Tr}_F D_\mu^2
\le64d_FL^2.}
\tag{8}
\]

The gamma trace removes all mixed spatial terms. Independently, the full matrix-space identity

\[
\operatorname{Tr}_{\operatorname{Mat}_N}(\operatorname{ad}A)^2
=2N\operatorname{Tr}A^2-2(\operatorname{Tr}A)^2
\]

and orthogonal invariance of the cross space give

\[
\operatorname{Tr}_{\rm spin,F}V^2
\le16\sum_\mu\operatorname{Tr}_{\operatorname{Mat}_N}(\operatorname{ad}B_\mu)^2
\le32N^2L^2.
\tag{9}
\]

This estimate does not require global tracelessness; scalar parts merely vanish from the adjoint.

## Global trace remainder

For any invertible Hermitian \(A\) and Hermitian \(W\), the exact first-order remainder satisfies

\[
0\le\operatorname{Tr}|A+W|-\operatorname{Tr}|A|
-\operatorname{Tr}(\operatorname{sign}(A)W)
\le\frac12\operatorname{Tr}(W|A|^{-1}W).
\tag{10}
\]

The lower bound tests the trace-norm dual formula with \(\operatorname{sign}(A)\). For the upper bound, let \(T>0\), let \(X=X^*\), and extend \(\operatorname{sign}(X)\) to a Hermitian unitary \(U\) on its kernel. Then

\[
0\le\|T^{-1/2}X-T^{1/2}U\|_{\rm HS}^2
=\operatorname{Tr}(XT^{-1}X)+\operatorname{Tr}T-2\operatorname{Tr}|X|.
\tag{11}
\]

Use \(T=|A|\) and \(X=A+W\), then expand. This proves (10) without a smallness assumption or a commutator bound. Its universal coefficient \(1/2\) is sharp, already for \(A=1,W=-2\).

Here \(|M_0|=I_{16}\otimes e\). The spin trace, or equivalently \(\{J,V\}=0\), gives the zero first variation

\[
\operatorname{Tr}_{\rm spin,F}(JV)=0.
\tag{12}
\]

Define the actual cross fermion vacuum and its axial mismatch by

\[
\epsilon_F(B)=-\frac14\operatorname{Tr}_{\rm spin,F}|M|,
\qquad E_0=4\operatorname{Tr}_F e,
\qquad \Delta_F(B)=-\epsilon_F(B)-E_0.
\tag{13}
\]

Equations (10)–(12) imply the weighted estimate

\[
\boxed{
0\le\Delta_F(B)
\le\frac18\operatorname{Tr}_{\rm spin,F}\bigl(V(I_{16}\otimes e^{-1})V\bigr)
=2\sum_{\mu=2}^9\operatorname{Tr}_F(D_\mu e^{-1}D_\mu).
}
\tag{14}
\]

The inverse is only on the gapped cross space. No inverse of the full adjoint is asserted. Using \(e^{-1}\le r^{-1}I\), then (8) or (9), proves (1).

For sharpness of the \(d_F\) coefficient, take two equal blocks with \(B_1^{(1)}=(r/2)I\), \(B_1^{(2)}=-(r/2)I\), \(B_2^{(1)}=LI\), \(B_2^{(2)}=-LI\), and all other transverse components zero. The matrices are globally traceless and satisfy (2). Direct Clifford squaring gives

\[
\Delta_F(B)=4d_F\bigl(\sqrt{r^2+4L^2}-r\bigr)
=\frac{8d_FL^2}{r}+O\!\left(\frac{d_FL^4}{r^3}\right)
\quad(L/r\longrightarrow0).
\tag{15}
\]

Thus no smaller universal coefficient can replace eight in the \(d_F\) bound.

## Complete fermion count

There are \(16d_F\) real Majoranas and \(8d_F\) complex fermion modes. On the complete cross Clifford module,

\[
\dim\mathcal F_F=2^{8d_F},
\qquad
F_F(B)=\epsilon_F(B)I+\sum_{j=1}^{8d_F}\lambda_j(B)a_j^\dagger a_j,
\qquad \lambda_j(B)\ge r.
\tag{16}
\]

The \(\lambda_j\) are the positive eigenvalues of \(M\), including multiplicity. Hence

\[
F_F(B)\ge-(E_0+\Delta_F(B))I+r\mathcal N_F(B),
\qquad
\operatorname{Tr}_{\mathcal F_F}e^{-\beta(F_F(B)+E_0)}
\le e^{\beta\Delta_F(B)}(1+e^{-\beta r})^{8d_F}.
\tag{17}
\]

The polarization in (16) depends on the fixed background. No bound on its derivatives is contained in (17).

## Frozen heat bound

Let \(Y_\mu\in F\), \(2\le\mu\le9\), retain their physical Euclidean metric, and define on \(L^2(F^8)\otimes\mathcal F_F\)

\[
H_{\rm ax}(B)
=\sum_{\mu=2}^9\left[-\frac1{2N}\Delta_{Y_\mu}
+\frac N2\|D_1Y_\mu\|_{\rm HS}^2\right]+F_F(B).
\tag{18}
\]

The norm of \(D_1Y_\mu\), which is anti-Hermitian when \(Y_\mu\) is Hermitian, means the usual positive Hilbert–Schmidt norm. Its squared quadratic form is \(D_1^2\) on the real coordinate space. Each eigenvalue \(e_\ell\) of \(e\), counted over the \(d_F\) real colors, occurs in eight real bosonic oscillators. Their total zero point is exactly \(E_0\). Thus the bosonic and fermionic mode counts agree:

\[
8d_F=16\sum_{a<b}n_an_b.
\tag{19}
\]

There are sixteen real bosonic oscillator coordinates and sixteen complex fermionic modes per unordered cross matrix pair. The exact full trace is

\[
\operatorname{Tr}e^{-\beta H_{\rm ax}(B)}
=e^{\beta\Delta_F(B)}
\frac{\prod_{j=1}^{8d_F}(1+e^{-\beta\lambda_j(B)})}
{\prod_{\ell=1}^{d_F}(1-e^{-\beta e_\ell})^8}
\le
\boxed{e^{\beta\Delta_F(B)}\coth(\beta r/2)^{8d_F}}.
\tag{20}
\]

This uses all fermion states. No ground-state projection or vacuum-energy modification of the physical Hamiltonian is made: \(E_0\) in (13) is only the actual oscillator zero point used for comparison.

The oscillator form plus a bounded finite fermion matrix is closed and has compact resolvent. Restricting to any open Dirichlet cap preserves the upper heat bound by extension by zero and min–max. Adding a nonnegative frozen quadratic form, including an orbital-charge square or additional linear-curl potential, also preserves it whenever the sum is realized on a form domain contained in the axial form domain. A spectator coefficient space contributes its dimension. These extensions use form ordering and do not assume that the additional charge commutes with the fermion matrix.

## Scope and check

The gain over the arbitrary sparse-graph estimate is the exact gap \(r\), which follows from the invariant complete-block orientation, and the optional sharp cross-rank coefficient in (1). The trace remainder itself is an existing general inequality. The two-block gap argument also predates this note; equation (5) packages its direct sum over all block pairs.

A live block-dependent fermion polarization may produce derivative connections. The actual physical slice may introduce additional density, orbital, and slow-derivative terms. Equations (17) and (20) do not estimate those terms, factor a live heat trace, or compare canonical child Hamiltonians.

For three or more blocks, the bracket of two cross colors can have a cross component. Therefore the full Yukawa term at \(B+Y\) may contain a cross–cross fermion contribution linear in \(Y\). The present \(F_F(B)\) estimate concerns the block-diagonal background only; it does not remove or bound that additional term.

All twenty numbered equations passed the [independent full review](live-block-cross-fermion-review18.md), including the global trace remainder, exact ordered gap, cap constants, sharpness example, physical vacuum normalization, complete mode count, and frozen heat bound. A second independent checker verified the physical normalization, mode count, heat product, and form-domain extension. No correction was needed.
