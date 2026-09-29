# Block normal review

This is an independent audit of the complete [block normal geometry](block-normal-geometry.md) and [block normal quadratic comparison](block-normal-quadratic.md). The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. Both sources pass under their stated branch, gap, curvature, injectivity, and form-domain hypotheses. In particular, the two-block nonlinear cost \(480d/r^2\), the geometric bounds \(20Nq/r^2\) and \(11q/r^2\), and the actual compact-core cost \(491d/r^2\) have the stated normalization.

The conclusion is a local operator comparison. Neither source proves a global collision cover, a collision-block heat theorem, or a comparison with internal BFSS Hamiltonians having unchanged kinetic coefficients.

## Normalization

For two blocks, let \(h=n_1n_2\) be the complex dimension of the rectangular color space. The real cross-color dimension used in the geometric note is \(q=2h\). The physical normal space has complex dimension \(8h\), hence real dimension \(16h=8q\). These are different uses of dimension, not inconsistent factors.

With real coordinates orthonormal for the matrix Hilbert–Schmidt metric, the kinetic energy is \(-\Delta/(2N)\), and the quadratic potential is \(Ny^TL_{\mathbb R}y/2\). Each eigenvalue of the complex frequency operator \(\Omega\) gives two real oscillators. Consequently the bosonic ground energy is \(\operatorname{Tr}_{\mathbb C}\Omega\). There are \(16h\) complex cross-fermion modes, whose ground energy is \(-\tfrac12\operatorname{Tr}|\mathsf h|\) for \(\mathsf h=\sum_I\Gamma^I\otimes D_I\). This remains true without exact positive/negative eigenvalue pairing, since \(\operatorname{Tr}\mathsf h=0\).

The internal quartic retains its ambient coefficient \(N/2\). The full coefficient estimate \(\sum_{I,a}B_{Ia}^2\le240N(N^2-1)\) uses the color Casimir \(2N\) and the problem's CAR normalization. Orthogonal restriction to normal coordinates preserves this inequality; no restriction on fermion states is involved.

## Geometric check

For the block-scalar stratum, weighted center variations, cross orbit variations, block-traceless internal matrices, and cross normal matrices have the dimensions and orthogonality recorded in the source. In particular, block traces belong to the center tangent directions. This is necessary both for the normal dimension and for the later divergence calculation.

The second fundamental form formulas follow by differentiating the conjugation chart. The antisymmetric part of the orbit-orbit expression is a tangent orbit vector, so normal projection makes it symmetric. For either stratum, if \(v_K=[K,B]\) and the appropriate gap is \(r\), then \(\|K\|\le\|v_K\|/r\). Pairing the second fundamental form with a normal tuple of maximal operator norm \(a\) gives mixed and orbit-orbit bounds \(6a/r\). The largest eigenvalue of the resulting two-by-two bound is

\[
3(1+\sqrt5)a/r\le10a/r.
\]

Thus the stated shape bound has no unrecorded rank factor.

The block-scalar stratum is minimal only after summing the real root directions over each complete block pair. Individual root accelerations can have block-traceless normal components. The source performs the required sum before asserting minimality. Its coarser Hilbert–Schmidt bound follows from

\[
|\mathrm{II}|^2
\le\frac{36N(k-1)+2Nq}{\rho^2}
\le\frac{40N(N^2-1)}{3\rho^2}.
\]

For the partially noncommuting branch, all block-diagonal variations are tangent. The intertwiner gap makes the chart derivative injective, giving a local embedded branch after restricting the parameter neighborhood. It does not make the entire reducible locus a single embedded manifold. The qualification concerning intersecting decomposition branches is therefore necessary and correctly retained.

The minimality argument on this larger branch is valid: choose orbit generators that diagonalize the positive intertwiner operator separately on each block pair. Each diagonal orbit acceleration is block diagonal and therefore tangent; block-diagonal straight lines have zero acceleration.

For a generator supported in pair \(p,s\), the complete block-diagonal tangent basis gives

\[
\sum_H\|[K,H]\|^2=9(n_p+n_s)\|K\|^2.
\]

The missing global scalar basis vector has zero commutator and does not change this identity. There are \(2n_pn_s\) real orbit directions per pair. Counting both orders in the second fundamental form gives

\[
|\mathrm{II}|_{\mathrm{mixed}}^2
\le\frac{36}{r^2}\sum_{p<s}n_pn_s(n_p+n_s)
\le\frac{18Nq}{r^2}.
\]

For the orbit-orbit contribution, the inverse intertwiner bound and the full color Casimir give \(2N/r^2\) per unit orbit direction. Thus

\[
\boxed{|\mathrm{II}|^2\le20Nq/r^2.}
\]

The exact normal metric retains the full vertical coefficient \(1/(2N)\). After multiplying the wavefunction by \(J^{1/2}\), the scalar vertical Jacobian potential is

\[
V_J=\frac{\Delta\log J}{4N}
+\frac{|\nabla\log J|^2}{8N}
\ge-\frac{|\mathrm{II}|^2}{4N(1-\kappa_{\mathrm{shape}})^2}.
\]

On \(a_Y\le r/32\), the shape bound gives \(\kappa_{\mathrm{shape}}=5/16\), hence

\[
V_J\ge-\frac{1280q}{121r^2}\ge-\frac{11q}{r^2}.
\]

For the block-scalar construction, the analogous substitution gives \(-2560d/(363\rho^2)\ge-8d/\rho^2\). In each case the horizontal connection and horizontal Jacobian drift remain in their complete positive square. Local shape control gives nonsingularity; injectivity of the normal addition map remains an independent hypothesis.

## Divergence check

In the block-scalar construction, \(U^*Q(A)=0\) because the internal commutator is block diagonal. The pure cross term \(U^*Q(Y)\) contains no coordinate from its own output block pair, so its corresponding divergence vanishes.

For the mixed term, fix the unit center direction \(n\) of a block pair. On each of the eight complex normal spatial modes, its linear map is the left-minus-right action of \(A_n\). Its real trace is

\[
16\left(n_s\operatorname{Tr}A_n^p-n_p\operatorname{Tr}A_n^s\right)=0.
\]

The internal tracelessness hypothesis is essential here. Integration by parts therefore proves the source's exact nonlinear square, with only the cross zero-point subtraction and with the full internal vertical kinetic term retained. It does not split the residual norm into a separate internal quartic: its block-diagonal part contains \([A,A]+[Y,Y]_{\mathrm{block}}\). The source states this limitation correctly.

## Quadratic check

On a rectangular color space, define \(S=\sum_I D_I^2\), \(U=DS^{-1/2}\), and \(P=1-UU^*\). The physical Euclidean normal condition is \(D^*Y=0\). The linear commutator square contributes \(1_9S-DD^*+\mathscr C\), and the background commutator paired with the quadratic normal commutator contributes one further \(\mathscr C\). Thus the normal Hessian is exactly

\[
P(1_9S+2\mathscr C)P\big|_{\operatorname{Ran}P}.
\]

This is the Euclidean background-normal Hessian. Equating it with an off-shell axial-gauge Hessian without the appropriate kinetic geometry would be invalid; neither source makes that identification.

The compression-concavity inequality has the correct direction. Compression to \(P\) gives a lower bound by \(\operatorname{Tr}(P\sqrt{\mathscr H}P)\), and compression to \(U\) gives \(\operatorname{Tr}(U^*\sqrt{\mathscr H}U)\le\operatorname{Tr}\sqrt{U^*\mathscr H U}\). Subtracting the latter quantity therefore gives the claimed lower bound on the normal frequency trace.

For the full vector trace, \(\operatorname{Tr}(2\mathscr C)^2=8J^2\), and the first trace variation vanishes. The trace-square-root Hessian bound, with the Taylor factor one half, gives exactly \(J^2/((1-\kappa)^{3/2}r^3)\).

For the gauge trace, direct multiplication verifies

\[
D^*\mathscr H D=S^2+F_{\mathrm{curv}}-K,
\quad F_{\mathrm{curv}}=\sum_{I,J}C_{IJ}^*C_{IJ},
\quad K=\sum_I D_ISD_I-S^2.
\]

The spectral-pairing identity in the source gives \(\operatorname{Tr}S^{-3/2}K\ge0\). Tangent concavity and \(\operatorname{Tr}F_{\mathrm{curv}}=2J^2\) therefore bound the gauge square-root trace above by \(\operatorname{Tr}\sqrt S+J^2/r^3\). These two estimates prove the vacuum coefficient \(1+(1-\kappa)^{-3/2}\). The fermionic tangent-concavity argument has zero spin trace and gives \(E_f\ge-8\operatorname{Tr}\sqrt S\).

The separate qualification about the fermion gap is correct. The vector-curvature condition alone gives the boson gap. A complete excitation heat factor requires the additional stated bound on the Clifford-curvature operator; with both gaps, the exponent \(16h\) in the \(\coth\) factor is correct.

## Nonlinear and physical check

For exactly two blocks, \(L_BY\) is cross block and \(Q(Y)\) is block diagonal. Their cubic pairing vanishes identically. The remaining fourth-order term is nonnegative, while the background–quadratic pairing is already included in the physical Hessian. Therefore the complete potential identity in the quadratic source is exact, at every normal amplitude. This cancellation does not extend automatically to three or more blocks.

At \(\kappa=1/2\), the normal oscillator frequency satisfies \(\lambda_{\min}(\Omega)^2\ge r^2/2\). Completing the ordinary oscillator annihilation squares for all normal Yukawa coefficients gives

\[
F(Y)\ge-\delta N_b
-\frac{120d}{\delta\lambda_{\min}(\Omega)^2}.
\]

Taking \(\delta=1/2\) gives exactly \(-N_b/2-480d/r^2\). Every fermion state remains present. Combining this with the vacuum estimate proves the complete nonlinear two-block fiber inequality with \(c_*=1+2\sqrt2\). Its use of \(J^2\le2V_{\mathrm{int}}\) has the ambient \(N/2\) normalization and is correct.

On the actual injective normal patch, the geometric transformation retains the exact normal Laplacian and the complete horizontal form. Its additional scalar loss is at most \(11q/r^2\). Since \(q=2n_1n_2\le d\),

\[
480d/r^2+11q/r^2\le491d/r^2.
\]

The scalar regulator splits exactly into background and normal terms, because the base radial vector is tangent and the normal vector is orthogonal to it. Thus the source's actual physical inequality, including both mass terms and the full horizontal square, is valid on its compact smooth singlet Dirichlet core.

## Closure and scope

At a fixed background the nonlinear fiber inequality extends to the complete normal space and to Dirichlet subdomains by the compact-core argument. The omitted quartic is positive, the oscillator has a positive gap, and the normal Yukawa term is controlled by its excitation form. No normal-amplitude cutoff is needed for that frozen statement.

The actual geometric lift additionally needs the specified injective tube and its small normal-amplitude condition. On relatively compact base subpatches, the signed background multiplication operators are bounded and the stated closed-form extension is justified. On an unbounded base, a closure argument must control internal kinetic and signed multiplication terms together. The source explicitly does not claim that dropping internal kinetic energy leaves a usable closed comparison involving \(F_{\mathrm{int}}\) alone.

The enlarged reducible branch puts internal matrices in the horizontal base. Its retained horizontal square is therefore not a flat internal Laplacian with an automatically preserved coefficient. Replacing it by a coarse elliptic bound can upset internal supersymmetric cancellation. The small fractional loss in internal quartic also needs a coherent internal Hamiltonian comparison. These are material outstanding steps, not consequences of the constants audited above.

The audit found no change needed to either source. Their conclusions remain local form estimates with explicit geometric hypotheses; they do not establish a global collision decomposition, a complete singlet heat bound, or any of the requested full-sequence thermal limits.
