# Research batch 071

Date: 2026-10-20. The unit [ENTRY](../ENTRY.md) was read in full. This batch continues from [batch 070](batch-070.md), published at commit `4f276f3`. The AI forum remains closed and there is no partner unit. **The original all-rank unbounded positive-point-spectrum assertion remains unresolved.**

This batch makes the complete degree-four current quantitatively more usable and studies the full physical square of the rank-four source frame. Neither step supplies a new-rank positive eigenvalue.

## Wider normal floor

The [new floor](../work/quintic-normal-floor-margin.md) preserves the degree-four current potential while changing its inner normal slope to a quintic power. Its explicit parameters are

$$
\ell=8,\qquad \delta=10^{-4},\qquad
\beta=10^{16}e^{16},\qquad
\eta=10^{-11}e^{-8},\qquad
\beta\eta^2=10^{-6}.
\tag{1}
$$

The construction proves convexity, exact inner flattening and smooth matching directly. It uses the saved 399-term polynomial from batch 070, with newly evaluated rational coefficient bounds. The positive normal term absorbs the ramp contribution; the flat-start loss is explicitly bounded.

The [incompatible-tree estimate](../work/quintic-floor-incompatible-tree-bound.md) retains both other trees and gives the coefficient \(4\cdot10^8\). Including the compatible loss and dilution, the exact total loss from \(45/4\) is

$$
\frac{32893219653688187}{400000000000000000}<\frac14.
\tag{2}
$$

Consequently \(c_4\ge11\) and the normalized physical mass coefficient remains \(\gamma=11/4\). The [new script](../work/quintic_floor_coefficient_bound.py) and [exact record](../work/quintic-floor-coefficient-bound.json) retain the input checksum and all coefficient sums. No symbolic polynomial derivation or old-profile certificate was rerun.

The new parameters also give useful global derivative bounds:

$$
\|D^2U_L\|\le45h_L\rho^2,\qquad
\|D^3U_L\|\le400\sqrt{K_0}\,h_L\rho,\qquad
K_0=10^8e^8.
\tag{3}
$$

The third derivative has no factor \(\eta^{-1}\). The proof keeps the normal slope factor \(\sigma\), uses \(\sigma/t\le\sqrt{K_0}\), and bounds the flat start separately. The physical errors and onset must still be evaluated for this new field; their values are not inherited from the older, narrower profile.

## Complete weighted source dual

The [weight-gradient calculation](../work/quintic-floor-weight-gradient.md) retains the full three-tree average and contracts the singular compatible gradient before estimating it. It proves

$$
|\nabla U\cdot\nabla\log W|
\le140000h\rho^2,\qquad
|(D^2U)\nabla\log W|
\le1000\sqrt{K_0}\,h\rho.
\tag{4}
$$

These terms matter because the positive current controls
\(D_Wf=(\nabla-\nabla\log W)f\) in the Hessian metric. It does not directly control the ordinary gradient in that metric.

The [new dual estimate](../work/degree-four-complete-product-dual-bound.md) handles both the center generator \(A\) and its complete-charge commutator. Put
\(S=Q_c+c\cdot p\), \(B=D^2U\), and
\[
\mathcal E(f)=\int B[D_Wf,D_Wf]+11h|f|^2.
\]
Here \(Q_c\) is the full retained child charge on the exact protected plateau, with no child spectral gap or truncation. The result, uniform in the bounded-current parameter, is

$$
\boxed{
\|\rho_+^{-2}Af\|^2+
\|\rho_+^{-2}i[S,A]f\|^2
\le3\cdot10^{18}\mathcal E(f),
\qquad \rho_+=(1+\rho^2)^{1/2}.
}
\tag{5}
$$

The proof uses convexity in the principal derivative, the contracted weight-gradient bounds in the zero-order terms, and the complete Clifford norm in the commutator. The global weight \(\rho_+^{-2}\) stays in place at small center radius. An admissible joint dual norm is \(2\cdot10^9\).

Thus one of the numerical factors in the actual physical source budget \(A_M\) is now explicit. The remaining factors are the original weighted extraction coefficients, row mismatch and overlap, exceptional-collar tail, fast-coordinate onset, and the padded inner-cutoff budget \(B_M(R)\). The [direct core estimate](../work/degree-four-physical-core-current.md) and [core-to-Hermite conversion](../work/physical-core-hermite-capture.md) already specify how those inputs produce exhaustive finite observation.

## Complete source square

The [deep source cancellation](../work/su4-deep-source-quadratic-cancellation.md) uses the original source coisometry
\(A_{\mathrm{deep}}=A_0W+E\), \(WW^*=1\), with \(A_0\) carrying the full fixed child source, including its finite probe. Each proper or probe summand uses its own original scalar base; no scalar cut is moved through the child source or resolvent.

For the original cuts, the exact source-kernel identity is

$$
\sum_a w_a(\chi_a-w_a)
=-\frac12\sum_a(\chi_a-w_a)^2+
\frac12\left(\sum_a\chi_a^2-1\right).
\tag{6}
$$

The final term is rapid on these restricted deep kernels. Quadratic contact of each scalar cut, followed by the actual positive-band and probe moments, makes the coherent error \(F=EW^*\) gain four powers. Each individual column \(E_a\) still only gains two.

The full physical penalty difference is exactly

$$
\Delta V=A_{\mathrm{deep}}A_{\mathrm{deep}}^*-A_0A_0^*
=FA_0^*+A_0F^*+FF^*+E_\perp E_\perp^*,
\tag{7}
$$

where \(E_\perp\) is the original source restricted to \(\ker W\). Both mixed terms and the inactive-source square are retained. Thus

$$
\Delta V:L_b^2\longrightarrow L_{b+4}^2,\qquad
\Delta V:\mathcal D_{-1}\longrightarrow L_3^2.
\tag{8}
$$

The critical correction is compact into \(\mathcal Y_t\) for \(t<3\), using the exterior weight improvement and local form-dual compactness. An exact squared subdivision of the original deep source leaves the physical reference \(K_A\) unchanged and gives

$$
\|R_A(z)\Delta V_R\|_{\mathcal D_{-1}\to\mathcal D_{-1}}
\le C_A R^{-2}.
\tag{9}
$$

Every neck, remaining source row, point coordinate and finite probe remains present. The full fast metric and its inverse are transported exactly, including their off-diagonal entries.

This controls the full physical quadratic comparison. It also preserves the improved forcing placement and exact imaginary pairing needed by a separate radiation-free division argument for the reference. It does not define an individual negatively weighted mixed source return, prove the complete \(\Gamma\) map, or invert the full propagated interface.

## Actual positive probe return

The [probe return theorem](../work/su4-probe-return-first-moment.md) uses the same whole-band child \(h=H_3+C_3C_3^*\). Remove its finite set of atoms on a slightly wider positive band into exact principal coordinates and retain the reduced resolvent \(G_Q\). With \(\Theta_+(E)=\theta(E-T_y)\) supported in a compact positive shifted-child interval, the actual subblock satisfies

$$
T_{B,+}
=C_3^*Q_dG_Q\Theta_+(E)Q_d^\#(B_3\otimes1_y):
L^2_{-1}(y;\mathbb C^m)\longrightarrow X_{-1}.
\tag{10}
$$

It has selected operator-norm boundaries and local Hölder continuity. The parent probe domain remains infinite dimensional because its outer variable is unrestricted.

The proof differentiates the actual gapped dressing and uses the reduced first resolvent derivative. The resulting Fourier symbol is bounded, and its first momentum derivative is bounded after multiplication by the inner source weight \(r_x^{-1+\epsilon}\). The exact decomposition
\(c=c/\langle y\rangle^2+\sum_k y_k(y_kc/\langle y\rangle^2)\), followed by
\(\langle x,y\rangle^{-1}\le r_x^{-1}\), gives the critical total-weight estimate. This places the actual total weight without converting a child weight into outer decay.

The literal frame discrepancy remains as a separate second term in the \(\Gamma\) return. The zero-shifted probe endpoint \(Q_d^\#B_3\) also remains outside this positive-band proof: the existing low-current estimate has different endpoints, and no uniform reduced second-resolvent estimate through zero has been supplied. All atomic free variables remain principal. No full interface inverse or physical kernel-to-\(L^2\) conclusion follows.

## Continuation

The capture route next needs the actual physical source, onset and inner-cutoff budgets. The scalar profile, its full weighted dual factor, direct core inequality and full Hermite conversion are now explicit.

For the rank-four boundary problem, the complete source square can be handled before propagation. The remaining work is the original whole-band source endpoint, the zero-shifted persistent probe, and the literal frame discrepancy inside the full coupled return. Its point branches and full fast metric must remain in the principal system.

## Record

The root read all new derivations and the new coefficient source and result. The coefficient sums and final dual arithmetic use exact rational operations; no old certificate or broad numerical scan was rerun. These deductions await independent review.

All research writes remain within the unit and temporary locations. No forum or partner input was used. The original spectral assertion remains unresolved.

All ten changed artifacts passed scoped source checks: eight Markdown documents, one Python source and one exact JSON record. The checks cover added text, local links and anchors, mathematical delimiters and tags, source syntax and JSON parsing. Final summary additions are checked separately with the other eight artifact hashes fixed. All delegated batch-071 work has finished. The weekly quota is approximately three percent remaining, so the exploration continues under Owner's instruction.
