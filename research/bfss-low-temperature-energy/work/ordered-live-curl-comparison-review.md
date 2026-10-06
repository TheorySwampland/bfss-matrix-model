# Ordered live curl comparison review

## Verdict

Lacia independently reviewed every numbered claim in [ordered live curl comparison](ordered-live-curl-comparison.md), after reading the complete [entry](../ENTRY.md) and [problem](../input/problem.md). The actual live compact-core comparison and its Dirichlet form extension pass. The new operator-column derivative estimate has the claimed rank scaling, and the physical moving-divergence bound has exactly the stated factor `1/2`, without an additional complex-to-real factor.

The review treats the completed [coherent-curvature](coherent-curvature-form.md), [oblique-kinetic](ordered-oblique-block-kinetic.md), [Gaussian-precision](ordered-gaussian-fisher.md), and [curl-curvature](ordered-curl-curvature-defect.md) results as starting evidence. Their new uses and all new derivative claims were checked directly. A delegated independent check of the cap coefficient, curvature restriction, child positivity, and closure agreed with the conclusions below. The provisional axial-supercharge note is not used.

All requested clarifications are resolved and checked. The proof now declares `L>0` and `ρ≥0`, and its link to the separate bounded-shear theorem explicitly retains the cap radii specified there. The live form comparison allows arbitrary `L>0`; the high-probability cutoff theorem selects a sufficiently large radius depending on the shear bound. No outstanding defect remains in the reviewed comparison.

## Physical derivative

Equations (6) and (7) are correct in the complete trace-removed block color basis. Start from independent orthonormal bases of all Hermitian matrices in the two blocks. Their difference-operator squares sum to `(p+q)I`. Removing the one normalized common identity direction removes a zero difference operator. Thus the relative-center contribution is included automatically, including when either child has rank one. The first operator sum in (7) puts `NI` in each transverse slot, whereas the second sums eight copies of `NI` on the one-copy rectangular space.

Equation (8) has no hidden off-diagonal output term. For a fixed varied spatial index `j`, the derivative curl has one nonzero input block in each output pair containing `j`. Distinct such pairs use distinct input slots. Therefore its product with its adjoint is diagonal in those output pairs. Summing the two possible varied indices for each transverse pair gives exactly `2NI` on the 28 transverse-pair output slots and zero on the eight axial output slots. In the reverse product each input occurs in seven pairs, giving exactly `7NI`.

The upper curl bound in (9) follows from

\[
\sum_{i<j}\|D_i z_j-D_jz_i\|^2
\le2\sum_j\sum_{i\ne j}\|D_i z_j\|^2
\le2b^2r^2\sum_j\|z_j\|^2.
\]

Together with the axial part this gives `r²I≤K≤(a²+2b²)r²I`. The positive Riccati identity gives `A²≤K≤gA²`, so the claimed lower and upper bounds on `A` follow without incorrectly commuting `A` and `G`. The lower bound on `Ω` follows directly from `G^{1/2}KG^{1/2}≥r²G≥r²I`.

For (10), the two derivative columns satisfy

\[
\sum_\delta\| (\delta C)^*Cv\|^2
\le2N\|Cv\|^2,
\qquad
\sum_\delta\|C^*\delta C v\|^2
\le7N\|C\|^2\|v\|^2.
\]

Their triangle bound is the coefficient `(√2+√7)kr√N`. This uses the correct row sum for the first term and column sum for the second.

Equation (11) also preserves the two distinct sums. Namely,

\[
\sum_\delta(\delta M)^*\delta M
=8N e^{-2}\le8Nr^{-2}I,
\qquad
\sum_\delta\delta M(\delta M)^*
=\sum_\delta E_\delta e^{-2}E_\delta^*
\le Nr^{-2}I.
\]

Using `||M||≤b` in the two products forming `δG` gives exactly `b(√8+1)√N/r`. No scalar sum of individual operator norms is introduced.

## Precision column

Differentiating `AGA=K` and multiplying by `A^{-1/2}` on both sides gives the Sylvester equation (13) in the stated order. The positive matrices `A^{1/2}GA^{1/2}` and `G^{1/2}AG^{1/2}=Ω` are the two Gram matrices of an invertible matrix, so their spectra agree and both are bounded below by `r`.

The integral inverse in (13) acts on a whole operator column with bound `1/(2r)`: both left multiplication on the output direct sum and right multiplication on its input have norm at most `e^{-tr}`. This proves the column estimate, rather than only separate entrywise estimates.

The constants in (14) are also correct:

\[
\|(A^{-1/2}\delta K A^{-1/2})_\delta\|_{\rm col}
\le k(\sqrt2+\sqrt7)\sqrt g\sqrt N,
\]
\[
\|(A^{1/2}\delta G A^{1/2})_\delta\|_{\rm col}
\le kb(\sqrt8+1)\sqrt N.
\]

Thus `||Z_col||≤ku√N`; conjugating its Sylvester solution by `A^{1/2}` gives `||δA_col||≤(k²u/2)√N`. This is precisely `c_A` in (5).

For (15), the first column has norm at most

\[
\|e^{-2}\|\,\|(E_\delta^*)_\delta\|_{\rm col}\,\|A\|
\le\frac{k\sqrt N}{r},
\]

and the second is bounded by `||e^{-2}D^*|| c_A√N≤bc_A√N/r`. Hence the claimed `c_W=k+bc_A` is valid.

## Real normalization

The physical coordinate identifications can be written explicitly as

\[
Y(Z)=\begin{pmatrix}0&Z\\Z^*&0\end{pmatrix},
\qquad
K(U)=\begin{pmatrix}0&U\\-U^*&0\end{pmatrix}.
\]

Both have squared physical Hilbert–Schmidt norm `2||Z||²` or `2||U||²`. In these identifications the physical map `K↦[K,B]` is the negative of the rectangular difference operator. For a block Hermitian basis vector `t`, direct multiplication gives

\[
\langle t,[K(U),Y(Z)]\rangle_{\rm HS}
=2\operatorname{Re}\operatorname{Tr}(U^*T_t Z).
\]

Consequently `C_Y^*t=K(T_tZ)`, whereas the adjoint of the derivative of the physical map sends `Y(Z)` to `K(−T_tZ)`. This proves exactly the sign in (19). The operator-column estimates are unchanged by these fixed identifications.

In particular,

\[
\sum_{j,a}|C_Y^*t^{ja}|_{\rm phys}^2
=2\sum_{j,a}\|T_aZ_j\|_{\mathbb C}^2
=2N\sum_j\|Z_j\|_{\mathbb C}^2
=N|Y|_{\rm phys}^2.
\]

Complex-linear realification has the same operator norm; only a Hilbert–Schmidt trace is doubled. Therefore the other Cauchy–Schwarz factor is at most `c_W√N|Y|/r`, and the product with the divergence coefficient `1/2` gives exactly (20). Separately, `E_B=(1/2)Tr_R Ω=Tr_C Ω`, agreeing with the completed curl-curvature source.

An exact rank-one check confirms the divergence normalization independently. Take `p=q=1`, write the scalar differences as `e>0` and `v∈R⁸`, and set `ω=(e²+|v|²)^{1/2}`. Then `A=ωG^{-1}` and the physical coefficient is `W_phys=−v^T/ω`. With the normalized relative-color generator `diag(1,−1)/√2`, equation (18) becomes

\[
\mathcal V_{\rm move}
=-\frac{|Y|^2}{\omega}
+\frac{|\sum_jv_jY_j|^2}{\omega^3}.
\]

At `v=0` it is `−|Y|²/e`. This checks the sign as well as the factor of one half; a further realification factor would give the wrong answer.

## Live form

Equations (16)–(18) correctly specialize the completed adjoint-sensitive divergence identity. The two algebraic reductions are

\[
S^{-1}D^*G=E^{-1}D^*,
\qquad
G^{1/2}\Omega G^{-1/2}=GA.
\]

The block derivative acts on the full coefficient `W(B)`. Since `C_Y` is independent of `B`, its derivative contributes nothing; since its first spatial component is zero, no axial derivative of `e` is omitted. The finite orbital matrices commute with the scalar coordinate multiplier in the annihilation calculation, even though they can mix coefficient factors and need not commute with one another. Thus no external-charge bound is hidden in (17).

The source comparison spends precisely `εH_ch` and `ηF_ex`. Its cross-quartic loss is `(1−ε)V_Y/ε`; its mixed-Yukawa loss is `8N|Y|²/(ηr)`. For eight cross coordinates the two Gram caps give

\[
|Y|^2\le\frac{2qL^2}{r},
\qquad
\operatorname{Tr}\left(\sum_jY_j^2\right)^2\le\frac{2qL^4}{r^2},
\]
\[
\sum_{i<j}\|[Y_i,Y_j]\|^2
\le\frac74\operatorname{Tr}\left(\sum_jY_j^2\right)^2,
\qquad
V_Y\le\frac74\frac{NqL^4}{r^2}.
\]

This gives exactly the `7/4` and `16/η` terms in (21). Adding (20) supplies its `c_W` term. The coefficient-one fast scalar zero point combines with the coefficient-one fast fermion minimum through the pointwise spectral inequality `E_B+ε_f≥−Δ_curl`, with no differentiation of a frozen spectral basis. All retained coefficients in (23) follow.

In particular, the retained child form is nonnegative on its complete fermion space before any child-singlet projection: the coherent source's traced supercharge identity at zero deformation proves this. The two mass terms retain coefficient one. The replacement `Nq≤2pq` is valid under `p≥q`.

## Curvature and closure

Write `Q=Σ_{I<J}[D_I,D_J]^*[D_I,D_J]`. For nonnegative `ρ`, the restriction (24) gives

\[
e^{-1}Qe^{-1}\le\frac{\rho^2}{r^4}I,
\qquad
\Delta_{\rm curl}\le\frac{\rho pq}{r^2},
\]

which proves (25). Without that restriction, summing

\[
\|[D_I,D_J]v\|^2
\le2\|D_ID_Jv\|^2+2\|D_JD_Iv\|^2
\]

over unordered pairs gives `Q≤2||S_9||S_9`. Hence `||e^{-1}Qe^{-1}||≤2||S_9||²/r²` and `Δ_curl≤√2(a²+b²)pqr`, precisely (26). This is bounded at each fixed parameter set and rank; it is not the extensive inverse-gap allowance claimed only under (24).

The closure argument is valid for the actual compact-core Dirichlet closure. Both live first-order columns have smooth coefficients and dense formal-adjoint domains in their equivariant coefficient bundles, so they are closable. The child term uses its nonnegative supercharge-column closure. Positive multiplication forms are closed on their maximal domains or on the indicated core closures.

After adding the bounded correction from (21) and (26), the core inequality bounds the finite sum of these nonnegative forms by the physical form norm. Applying it to differences of a physical-core approximating sequence makes that sequence Cauchy in every retained graph or form norm. Closability identifies the limits with the same `L²` vector, while the bounded curvature multiplication term converges by `L²` continuity. Taking the limit gives (23). This needs no product domain, regular boundary, or separate control of the bare child kinetic and quartic expectations.

## Scope

The checked result is an actual live form comparison on the stated spectral box and cross cap, with a retained curvature defect. Imposing (24) makes that defect an extensive scalar allowance. The theorem does not establish a global cover, cap-compatible live thermal factorization, or the limits in the original problem. Its explicit scope statements correctly preserve those open issues.
