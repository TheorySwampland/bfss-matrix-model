# Expander free approximation review

This is an independent full-source review of [Expander free approximation](expander-free-approximation.md), including all 22 numbered equations and its compatibility with the explicit witness in [Tree normal frame obstruction](tree-normal-frame-obstruction.md). The complete [entry](../ENTRY.md) was read. The verdict is **pass**. The only requested source correction was to write the radius in (3) explicitly as a trace of a matrix square, avoiding an ambiguous squared-trace notation; that correction is present.

The primary external input was checked directly in [Hastings, *Random Unitaries Give Quantum Expanders*](https://arxiv.org/pdf/0706.0556): the paired Hermitian ensemble is defined on page 1, its result and \(D\ge4\) range appear on page 2, and equation (44) with the following probability estimate appears on page 10. Thus \(D=6\) is within the stated theorem, and the chosen threshold \(4/5\) is strictly above \(\sqrt5/3\). No new asymptotic-freeness theorem is imported.

## Equation coverage

| Source equation | Independent check | Verdict |
| --- | --- | --- |
| (1)–(3) | Infinite coefficient convention, finite theorem quantifiers, normalization, and all proposed bounds | Pass |
| (4)–(7) | Reduced-word count, conditional Haar query law, stopped recurrence, and normalized trace estimate | Pass |
| (8)–(11) | Simultaneous expander/local event, traceless centering, exact polar normalization, and local action convergence | Pass |
| (12)–(16) | Trace-balanced padding, arbitrary prescribed radial constant, absolute-value estimate, and full rectangular gap | Pass |
| (17)–(19) | Schatten embeddings, uniform polynomial transfer, and the actual Kato frame including its phase | Pass |
| (20)–(22) | Non-scalar finite boundary, compressed quarter-power functional calculus, and endpoint norm transfer | Pass |

## Haar query argument

The word ball has \(1+6(5^\ell-1)/4=(3\cdot5^\ell-1)/2\) vertices. Explore its edges from the root outward, treating a negative generator as an inverse query. For each generator, the recorded domain and range vectors are matched by a known partial isometry. Haar invariance leaves an independent uniform residual isometry between their orthogonal complements. Conditioning on an adaptively selected query is legitimate because that query vector is measurable from the previous transcript. Revealing its image constrains only one more residual direction.

A new forward query does not repeat a recorded domain label: such a repetition would be the same previously exposed edge. For an inverse query the corresponding statement applies to the range labels. On the stopped event where every pair of distinct old orbit vectors has overlap at most \(e\le1/(2d_\ell)\), their sub-Gram matrices have lower bound \(1/2\). The projected norm of the new input on the exposed domain is therefore at most \(\sqrt{2d_\ell}\,e\). Its remaining image is uniform on a sphere of dimension at least \(q-d_\ell\), proving the conditional tail in (5).

The recurrence includes both the old overlaps and each new overlap: since \(C=\sqrt{2d_\ell}\ge1\), its maximum is bounded by \(Ce+\eta\). Taking \(\eta=\varepsilon/(1+C)^{d_\ell}\) keeps the recurrence below \(\varepsilon\) through the exploration. There are fewer than \(d_\ell^2\) conditional tests, so the stopped union bound in (6) follows. This proves a probability tending to one for each fixed word radius. The diagonal selection in the source is essential: increase the radius only after choosing a sufficiently large dimension and sufficiently small overlap tolerance.

The identity \(\mathbb E|\operatorname{Tr}U|^2=1\) follows by summing Haar entry orthogonality, so the scalar-centering event (7) also has probability tending to one. Its intersection with both the fixed-radius local event and Hastings's expander event is nonempty for sufficiently large dimension. No independence among these three events is required.

## Spectator and corner

For three paired unitary generators, the Hermitian commutator form is \(6(1-\Phi)\), so nontrivial channel radius at most \(4/5\) gives adjoint gap \(6/5\). Scalar subtraction preserves this form and decreases \(\sum\operatorname{Tr}B_I^2\) from \(3q\). It leaves \(\|B_I\|\le2\), and the selected scalar centers tend to zero.

Polar normalization of the near-orthonormal word orbit gives exact isometries \(E_\ell\), with \(\|E_\ell-J_\ell\|\to0\). On a fixed smaller word ball, multiplication by a generator and its adjoint is exactly prefix multiplication before normalization. The difference after normalization is bounded by the Gram error and the vanishing centers, which proves (11) in norm on every fixed finite-dimensional word subspace.

The low corner block has dimension \(k=d_\ell=o(q_\ell)\). The six scalar padding terms precisely cancel its traces. The seventh-coordinate padding has trace zero, squared radius exactly \(r^2m\), least squared eigenvalue at least \(r^2/2\), and operator norm at most \(\sqrt2r\). Since \(r^2=K_0/2\) and the other radius terms are \(o(n_\ell)\), the complete corner obeys the prescribed \(K_0n_\ell\) bound after deleting finitely many initial indices. This deletion changes neither the limiting rank ratio nor the witness transfer. Exact rational rank ratios can be imposed by choosing the available dimensions along multiples of their numerator and denominator.

## Rectangular gap

Here is a direct proof of the absolute-value inequality used in (15), valid for either ordering of the rectangular dimensions. For one Hermitian pair \(C,B\) and a rectangular matrix \(X\), form
\[
D=\begin{pmatrix}C&0\\0&B\end{pmatrix},
\qquad
Z=\begin{pmatrix}0&X\\X^*&0\end{pmatrix}.
\]
In a spectral basis of \(Z\), the scalar inequality
\(\bigl||s|-|t|\bigr|\le|s-t|\) gives
\[
\|[D,|Z|]\|_2^2\le\|[D,Z]\|_2^2
=2\|CX-XB\|_2^2.
\]
Since \(|Z|=\operatorname{diag}((XX^*)^{1/2},(X^*X)^{1/2})\), retaining the lower diagonal block gives the required commutator bound for \(|X|\). Summing the spectator gap then gives
\[
2e(X)\ge g\left(\|X\|_2^2-\frac{\|X\|_1^2}{q}\right)
\ge g(1-k/q)\|X\|_2^2.
\]
The last step uses rank at most \(k\), not an operator-norm estimate on \(X\).

All corner matrices preserve the low-row and padding decomposition, so the full rectangular form is an orthogonal direct sum. The low part has gap \(g/4=3/10\) once \(k/q\le1/2\), and the padding part receives at least \(r^2/2=K_0/4\) from coordinate seven alone. Other terms are sums of squared norms and cannot reduce this bound. This establishes a full rectangular gap, not merely a gap on the embedded witness.

## Functional calculus

For a supported matrix, the map \(\iota_\ell X=F_\ell X E_\ell^*\) is multiplication by two isometries and preserves every Schatten norm. Componentwise it also preserves both vertical column and horizontal row operator norms. For general Hilbert–Schmidt matrices, the source's word-ball compressions converge in Hilbert–Schmidt norm.

The local action convergence in (11) controls both the left corner action and the right spectator action; on the right one uses its adjoint. Uniform operator bounds on all coefficients then give convergence for fixed noncommutative polynomials, initially on finitely supported matrices and subsequently on every Hilbert–Schmidt input. Passing the finite quadratic-form lower bound to that dense core first establishes a positive gap for the infinite operator. Inverse square roots are invoked only after that step.

All finite and infinite \(G\)'s have spectra in one fixed positive compact interval. Uniform polynomial approximation therefore transfers \(G^{-1/2}\), the Riesz map, its adjoint and the exact Kato frame in (19). The source's sign agrees with the original imaginary-coordinate transport: on the range and ninth-coordinate pair, the propagator has off-diagonal entries \(i\sin\theta_t\), and its adjoint contributes \(-i\) at the endpoint.

The adaptive argument requires an additional step that the source supplies. At finite rank \(\sum A_I^2\) is not scalar. Its left multiplication nonetheless has a uniform bound and converges locally, by the same polynomial argument, to \(3I\). Combining its transfer with those of \(V_\ell\) and \(V_\ell^*\) transfers the entire compression \(F_\ell^{\rm ad}=V_\ell^*\mathcal P_\ell V_\ell\). These compressions have one common positive lower bound \(\omega^2\) and a uniform finite upper bound. Polynomial approximation to \(s^{-1/4}\) on that interval yields (21). Thus neither finite boundary terms nor compression before the fractional power have been discarded.

Finally the Hilbert–Schmidt error bounds the matrix operator-norm error. Compression of a fixed Hilbert–Schmidt output by the growing word balls converges in the same norm. This proves (22), including convergence of the full column norm, rather than only a chosen matrix entry.

## Combined endpoint consequence

The independently reviewed [tree witness](tree-normal-frame-obstruction.md#finite-rank-input) is supported on the radius-\(R\) word ball in both matrix indices. Its row and column operator norms are at most \(\sqrt3\). Its frame output has a ninth-coordinate entry at least
\[
\frac{2}{\sqrt{3\pi}}\sqrt R-\frac9{4\sqrt\pi}.
\]
It therefore satisfies every input hypothesis of (22), after division by \(\sqrt3\). Fixing \(R\) first and then taking the finite approximation sufficiently far transfers this lower bound with arbitrarily small error. Letting \(R\) increase gives finite counterexamples of arbitrarily large endpoint norm under all constraints in source (3), for any prescribed \(K_0>0\) and fixed positive limiting rank ratio. For rational ratios the ratio itself may be held exactly fixed.

The identical conclusion holds for the adaptive map, with the fixed factor \((\omega^2+3\kappa)^{-1/4}\). It also holds for the horizontal row norm: the input row norm is preserved by the same two isometries, and the single diverging ninth component is dominated by both output norms. Hence no constant depending only on these fixed radial, ratio, spectator-gap and rectangular-gap data can bound the endpoint norm of this chosen frame or adaptive coordinate map over the full class.

This is a pointwise counterexample under the displayed deterministic assumptions. The construction does not establish positive Gibbs weight of its bad inputs. Its corner has an invariant small word block and reducible padding, so additional restrictions on the actual Gibbs corner must be examined separately. The result leaves open another choice of normal frame, a native normal carrier, a flavor-averaged support estimate and all stated BFSS thermal limits.

