# Ninth research batch

Date: 2026-10-12. **Physics Atlas #70 remains unresolved.** This batch transfers the sufficiently far exterior part of an actual low-energy physical eigenvector onto physical block coefficients, closing the previously missing first-root fast projection, connection, and Gauss steps. A separate core result forces complete normalized superpartner leakage from every finite spectral subspace whose dimension is not divisible by 256. The new deductions have not received a separate independent review.

## Target

The unchanged question is whether exact positive point eigenvalues occur at strictly increasing ranks with

$$
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

No such eigenvalue sequence has been constructed. Nor has a uniform exclusion for the full canonical BFSS operator been proved. The positive eigenvector, when used below, is a hypothetical exact vector in the original domain. All rotation types and both fermion parities remain in scope.

## Complete ordered partition

The earlier frozen theorem permits arbitrary internal block diameter, provided the blocks are ordered in one spatial axis. This removes the need to refine through nine spatial axes before applying it. The [new root partition](../work/root-partition.md) covers every configuration with $r>0$ by proper ordered binary blocks, with

$$
g\ge\frac{r}{16N^{3/2}},
\qquad
\sum_\alpha|\nabla\chi_\alpha|^2\le\frac{CN^4}{r^2},
\qquad
t_\alpha^2\le CN^3\frac{\delta^2}{r^2}.
$$

Here $t_\alpha$ is the off-block radius and $\delta^2$ is the sum of squared commutator norms. A smooth nine-way partition chooses an axis with $\|X_e\|\ge r/4$. A scalar dyadic gap partition in that matrix must contain a proper cut: if all adjacent gaps were at most $2s$, its traceless variance would imply $\|X_e\|\le r/16$. Select one of the branch's noncollision boundaries and merge the intervals on each side. This creates a binary split without changing the scalar multiplier or adding an IMS cost.

For an actual eigenvector $h_N\Psi=\varepsilon\Psi$, radial exterior localization gives

$$
M_0\ge\Pr_\Psi\{r\ge2R\},
\qquad
Q_0\le\varepsilon M_0+CN^4/R^2.
$$

There is no near-commutation gate or associated norm loss. No claim is made that the centers carry most of the radius. Weighted physical kinetic and quartic estimates then control the actual $t^2$ moment. Cutting off $t\le2$ has a measured IMS cost and retains $M\ge\Pr(r\ge2R)-o(1)$ at the later sufficient scales.

The full block-diagonal slow algebra includes the relative center. The moving-form proof, with exact half-density conjugation, yields its canonical slow energy

$$
\mathcal S\le\varepsilon M+o(N^{-1})
\qquad(R\gg N^{23/2}).
$$

These are still kinematic slow vectors before the next contraction. Counting the full slow algebra is necessary to control its selected charge, rather than just its internal Hamiltonian.

## Actual fast projection

For the binary color decomposition $\mathfrak{su}(N)=\mathfrak k_0\oplus\mathfrak n$, one has $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$. The [exact remainder calculation](../work/block-line-projection.md) uses this to eliminate the $tp_t$ term in the gauge-fixed charge. At physical coupling one,

$$
UQ_vU^{-1}=E_v(b)+D_v^s+\mathcal R_v.
$$

The remaining terms are the quadratic fast curvature, the $(t/g)p_b$ term, and the cubic Clifford gauge term. There is an exact density cancellation for every ordered background:

$$
\nabla_{b_e}\log j=-\sum_A[w_A,n_A],
\qquad
\mathcal C_v=\frac12\sum_A\{\theta_f^A(\gamma^ev),G(w_A)\}.
$$

The linear Clifford contribution cancels before any fast projection. A one-spin Casimir identity and a Clifford row bound give $\|\mathcal C_v\|\le CN^{5/2}/g$. The derivative term uses only $b_r$, $r\ne e$, while $j$ depends only on $b_e$; it has no additional density-gradient term. The actual weighted physical gradient estimate therefore controls it without a global radius or kinetic moment.

Let $\mathcal R_2$ be the summed squared remainder norm. The note proves an explicit bound and, at $R\gg N^{23/2}$, obtains $\mathcal R_2=o(N^{-1})$. Since all sixteen slow charges are controlled by $\mathcal S$, the selected charge obeys

$$
\left(\sum_\alpha\|E_{v_\alpha}u_\alpha\|^2\right)^{1/2}
\le\sqrt Q+4\sqrt{\mathcal S}+\sqrt{\mathcal R_2}.
$$

The frozen gap is at least $cR/N^{9/2}$. It follows that the actual discarded fast norm satisfies

$$
\boxed{
\mathcal L:=\sum_\alpha\|(1-P_{v_\alpha})u_\alpha\|^2
=O(N^{7/2}/R).
}
$$

This uses the full fast Hilbert space. It is concentration on one selected charge line per branch, not on a common sixteen-charge vacuum for noncommuting blocks.

## Physical coefficient

The [connection calculation](../work/block-line-connection.md) proves first and second parameter-derivative bounds and every fixed fast moment with polynomial rank losses. With $n=8\dim\mathfrak n\le8N^2$, gap $s$, and $\rho=1+\|b\|/s$,

$$
\|\partial_hP\|\le\frac{C\sqrt n\rho^3}{s}|h|,
\qquad
\|\partial_h\partial_kP\|\le\frac{Cn\rho^6}{s^2}|h||k|.
$$

A homotopy to the scalar block centers keeps the ordering gap open and defines a normalized even equivariant section on the whole ordered cone, without an external reference scale. Its Berry covector obeys

$$
|A|\le Cn\rho^7/s.
$$

For $\eta=\langle\chi,u\rangle_f$, equivariance proves the ordinary internal block Gauss constraints exactly. The derivative identity retains both the Berry term and the normal derivative of the line:

$$
D_{s,\beta}\eta
=J^*D_{s,\beta}u-c_\beta(A)\eta
-i\sum_\mu c_{\beta\mu}
\langle(1-P)\partial_\mu\chi,(1-P)u\rangle_f.
$$

The normal term acts only on the discarded component. A Clifford row estimate controls its contraction without a full slow-dimension loss. This gives the [physical energy transfer](../work/physical-block-transfer.md)

$$
\sqrt{\widehat{\mathcal S}}
\le\sqrt{\mathcal S}
+\frac{CN^8}{R}\sqrt{\mathcal L}
+\frac{CN^{14}}R\sqrt{\widehat M},
\qquad \widehat M=M-\mathcal L.
$$

Here $\widehat{\mathcal S}$ is the sum of the two *physical* internal forms and free relative-center kinetic energy. Thus

$$
\boxed{
R\gg N^{29/2}
\quad\Longrightarrow\quad
\widehat{\mathcal S}\le\varepsilon\widehat M+o(N^{-1}),
\qquad
\widehat M\ge\Pr_\Psi\{r\ge2R\}-o(1).
}
$$

The power is sufficient and unoptimized. This result supplies the additional fast information that the earlier low-energy adjoint-gauge example showed to be necessary. It still gives physical form vectors, not internal eigenvectors; their low-energy continuum remains present.

## Core transfer

For the physical Dirichlet ball, take a finite spectral projection $P$, let $G=H_D|_P>0$, and write $T_v=PQ_vP$, $L_v=(1-P)Q_vP$. The exact form algebra gives

$$
T_v^2=G-L_v^*L_v\qquad(|v|=1).
$$

The [new compression theorem](../work/core-clifford-compression.md) applies the Adams–Lax–Phillips bound on nonsingular Hermitian matrix pencils. A sixteen-parameter nonsingular Hermitian pencil requires its matrix size to be divisible by 256. Therefore

$$
\boxed{
256\nmid\operatorname{rank}P
\quad\Longrightarrow\quad
\max_{|v|=1}\|(1-P)Q_vH_D^{-1/2}P\|=1.
}
$$

No narrow spectral-band premise is needed. The vector with complete leakage can combine different Dirichlet energies, and its real charge direction may depend on $P$.

The [boundary continuation](../work/core-boundary-transfer.md) combines this exact lower bound with shared-radius pressure. For a finite lower cluster separated by $g$ from a packet whose lower energy is $E_-$, its normalized leakage is at most $S_{\rm low}S_{\rm packet}/(8E_-g^2)$, where $S$ is the summed boundary pressure. Under the stated endpoint-level hypotheses at two natural-scale radii, this is $O(N^{-2/3})$. The existing ultraviolet estimate is uniform in every real charge direction. Consequently a packet of dimension not divisible by 256 must transfer at least

$$
1-C\bigl(N^{-2/3}+N^{-\delta}+N^{-2\delta}\bigr)
$$

of one normalized partner into the remaining intermediate spectrum below $N^{1/3+\delta}$. The hypotheses include the required finite low-level bounds; they are not established by this conclusion. Intermediate transfer is now an obligatory term, not an error that small pressure alone removes.

There is also a concrete obstruction to a common regular elliptic boundary realization of the full real sixteen-charge family. Choose a regular physical boundary tuple proportional to $(A,B,A,-B)$ and the horizontal tangent $(-B,A,B,A)$. Appropriate real spinors give $c_v(\eta)=c_w(\nu)$. Any common self-adjoint boundary symbol is preserved by even normal Clifford products, so its intersection with either sign of the relevant tangential symbol has dimension $\dim F_N/4$. The elliptic complementing condition fails. This treats smooth local and classical order-zero pseudodifferential boundary projectors preserving the whole real family; it does not exclude unrelated single-charge domains.

## Remaining direction

The first-root Gauss and projection gap is closed at a sufficiently large polynomial radius. The next channel task is to transfer the actual eigenstate equation, including its physical source and fast-complement feedback, or to iterate the physical decomposition with a controlled total budget. The present form estimate does not justify either step. A simultaneous common fast kernel is unavailable on noncommuting blocks.

The independent global problem is still capture of a positive fraction of norm beyond the natural noncommuting core. The local 256th-level criterion remains unproved. The boundary result identifies a full intermediate-level transfer that a successful core count must control, and rules out a straightforward regular boundary replacement preserving all charges.

The affirmative route still requires a spectral atom at each selected finite rank. Neither the embedding scale, physical low-energy block vectors, nor response moment bounds establish that atom.

## Record

All research changes are confined to this unit. The entry was read in full on continuation. The authorized AI forum was checked once; no newer partner report than the already recorded seventh was present. Partner-local files and linked derivations were not read. Twelve changed Markdown files and 165 local link targets were checked; all targets resolve, and the added table rows are valid. No independent proof audit or numerical spectral test was added. Staged whitespace checking passed after removing one trailing blank line.
