# Two-block external charge heat review

This independent review covers the complete [two-block-external-charge-heat.md](two-block-external-charge-heat.md), equations (1)–(28). The complete [entry](../ENTRY.md), [problem](../input/problem.md), [covariant kinetic comparison](two-block-covariant-kinetic.md), [canonical connection comparison](two-block-canonical-connection.md), and [two-block Gauss heat theorem](two-block-gauss-heat.md) were read. All twenty-eight equations pass. A separate geometry specialist independently checked the external representation, narrow-cone repair, sliced-domain enlargement, and ambient dilation, with the same conclusion.

The result is an actual local charged multiplicity heat bound. Its new geometric argument avoids the external Casimir loss, and its representation sum closes on dimension-normalized internal multiplicity bounds. A global cover and mass-uniform internal bounds remain separate requirements.

## External representation audit

The ambient Hamiltonian in source equation (4) is explicitly the canonical Dirichlet Friedrichs operator before gauge projection. Its complete supercharge form is nonnegative, including before imposing an internal singlet constraint. The invariant space \((V_R^*\otimes\mathcal H_\Omega)^G\) is the multiplicity space for an irreducible \(R\); it is not the full physical isotypic component. The latter has an additional factor \(\dim R\) in its trace.

One cannot obtain the new theorem merely by tensoring the earlier exact-internal-coefficient proof with \(R\). That proof used
\[
\mathcal R^{-2}\ge\operatorname{diag}(1,-1/2)
\]
and estimated the orbital derivative by the physical fermion Casimir. With external charge, that derivative contains the sum of fermionic and external generators, and the same argument would introduce the external Casimir. The new source does not use that estimate.

Instead, the two-block shape matrix has zero diagonal blocks. The block-block corner of \(\mathcal R^2\) is \(1+BB^*\). The Schur complement in \(\mathcal R^{-2}\) therefore gives
\[
\inf_v\langle(u,v),\mathcal R^{-2}(u,v)\rangle
=\langle u,(1+BB^*)^{-1}u\rangle.
\]
This identity can also be checked on each singular-value plane: for a singular value \(b\), the relevant scalar complement is \(1/(1+b^2)\). It holds for Hilbert-space-valued covectors as well, so there is no restriction on the external generator in the orbital component.

The physical cone gives \(\|B\|^2\le36/r^3=\eta\). Thus \((1+BB^*)^{-1}\ge(1+\eta)^{-1}\ge1-\eta=c\), proving source equation (7). Since \(r\ge256\), \(c\) is positive. The same radius condition gives \(r^{-1/2}\le r/4096\), so all inherited dressing-cone assumptions hold.

Choosing the gauge section to depend only on the coset coordinate is essential for the next step. Internal block derivatives at fixed coset coordinate act as the identity on the external factor. Their normal connection is the already audited Kato connection on the fast bosons. Residual equivariance remains a constraint on the complete section, but it does not add external curvature to this internal connection. The Schur inequality already handles the full coset covector without estimating its generators.

## Geometric and coherent audit

Flattening the full measure \(wJ\) puts the real logarithmic drift into the block covector before applying the Schur inequality. The constant \(c\) can then be taken outside the integration-by-parts formula. The horizontal scalar allowance is at most \(3cd/r^2\), and the vertical allowance is at most \(11d/r^2\). Thus the total geometric allowance is at most \(14d/r^2\), as in (8). The earlier \(6d/r^2\) orbital Casimir allowance is absent.

The frozen normal-fiber comparison tensors with the identity on \(V_R^*\). Combining its \(480d/r^2\) allowance with these geometric terms gives exactly \(494d/r^2\). Its internal quartic loss is
\[
\varepsilon=\frac{2(1+2\sqrt2)}{r^3}.
\]
The chosen \(\eta=36/r^3\) exceeds this number. Consequently
\[
cT_A^\nabla+(1-\varepsilon)V_{\rm int}+F_{\rm int}+M_m(A)
=cH_{{\rm int},m}^\nabla
+(\eta-\varepsilon)V_{\rm int}
+\eta F_{\rm int}+\eta M_m(A).
\]
Only the signed Yukawa remainder needs an upper norm bound; the other two remainders are positive. The exact amplitude relation \(M\le R_0/64\), \(r=R_0-6M\) implies \(M\le r/58\). Hence
\[
72\eta M d_{\rm int}
\le\frac{2592}{58}\frac d{r^2}
<\frac{45d}{r^2}.
\]
This is the step that turns the kinetic reduction into a separation-decaying scalar cost. It does not bound an order-one fraction of the full Yukawa potential by an amplitude-independent constant.

The complete internal supercharge comparison remains valid before internal gauge projection and acts trivially on the external factor. Inserting source equation (12) retains at least \(1/4\) of the canonical internal Hamiltonian and \(1/4\) of the actual fast bosonic excitation. Its scalar contribution is at most \(292d/r^2\), because \(c\le1\). This gives \(494+45+292=831\), proving (13).

The subsequent bosonic and fermionic dressings also act trivially on the external factor and preserve residual equivariance. Their existing scalar losses are \(143d/r^2\) and \(55000d/r^2\). Thus
\[
831+143+55000=55974<56000.
\]
The excitation calculation in (16) is the one from the complete Gauss heat comparison, on a smaller cone and with the stronger \(r_0\ge256\). The coefficient of the reference bosonic number remains greater than \(1/16\), and the fermionic excitation coefficient remains at least \(23r_0/32\). This proves the actual closed-form comparison (15), with the center kinetic coefficient \(c\) retained.

## Heat and branching audit

The physical transformed Dirichlet domain is first kept intact. Only after the form comparison is proved are its sections extended by zero to the enlarged product comparison domain. Frobenius reciprocity describes the actual sliced equivariance, while equation (18) is the exact representation sum for the enlarged comparison operator. The source correctly distinguishes these spaces.

The additional external factor is finite dimensional and all retained operators are \(H\)-equivariant. The projected positive-diagonal-kernel argument therefore applies with the enlarged residual projector. It requires positivity of the diagonal kernel of the projected positive operator, not positivity of a gauge-twisted interacting fermion trace.

The center scalar operator has kinetic coefficient \(c/(2N)\) and potential coefficient \(Nm^2/2\). Its frequency is exactly \(m\sqrt c\). The sixteen real relative-center fermions supply the factor \(256\), independently of the external representation. Exact finite Hermite restriction gives the compressed unitary connection plus a positive off-compression square; dropping only that square gives the same finite-bundle upper estimate. The projections commute with the residual action, including its external factor. At each fixed finite \(R\), the same compact exhaustion and graph-norm approximation pass the estimate to the complete fast fiber. The resulting constants do not depend on \(R\).

At reference degree \(j\), the correct invariant multiplicity is
\[
\dim\operatorname{Inv}_H
(V_R^*|_H\otimes V_\lambda\otimes\mathcal F_j).
\]
There is no factor \(d_\lambda\) or \(\dim R\) in this exact dimension. At degree zero the reference fast vacuum is \(H\)-trivial, giving
\[
\dim\operatorname{Inv}_H(V_R^*|_H\otimes V_\lambda)
=\dim\operatorname{Hom}_H(V_R|_H,V_\lambda).
\]
Thus charged internal types can occur with no fast excitation when \(R\) is nontrivial. External relative central charge can also permit odd degrees. The earlier excitation lower bound for an internal charge alone cannot be used unchanged here; the source correctly makes no such assertion.

For completeness, decompose an arbitrary finite \(H\)-representation as \(W=\bigoplus_\mu V_\mu\otimes\mathbb C^{a_\mu}\). Then
\[
\sum_{\lambda\in\widehat H_0}
d_\lambda\dim\operatorname{Inv}_H(V_\lambda\otimes W)
=\sum_{\lambda\in\widehat H_0}d_\lambda a_{\lambda^*}
\le\sum_\mu d_\mu a_\mu=\dim W.
\]
The restriction to internal central-trivial types is precisely why the general statement is an inequality rather than an equality.

Under the internal envelope hypothesis, \(Z_\lambda\le d_\lambda B_1B_2\). Apply this dimension identity to \(W=V_R^*|_H\otimes\mathcal F_j\) and sum the nonnegative degrees. The fast full trace is \(\coth(s/2)^{16n_1n_2}\), and \(\dim W=(\dim R)\dim\mathcal F_j\). This proves (24) and the normalized local bound (25). It does not compare \(B_i\) to the actual singlet trace.

For reducible \(R\), both its invariant heat trace and its dimension are additive over irreducible summands with their multiplicities, so the same estimate holds. If its central character prevents any physical invariant, the left side vanishes and the upper bound remains valid.

## Ambient dilation audit

For rank \(n\) with ambient coefficient \(K\ge n\), put \(\gamma=(n/K)^{1/3}\) and \(X=\gamma Z\). The four coefficients transform as
\[
\frac1{K\gamma^2}=\frac{\gamma}{n},\qquad
K\gamma^4=\gamma n,\qquad
F(\gamma Z)=\gamma F(Z),\qquad
K m^2\gamma^2=\gamma n(m/\gamma)^2.
\]
The coordinate-Jacobian normalization makes this a unitary dilation. It commutes with gauge projection and gives precisely (26).

The physical gap and cap become \(r_Z=r/\gamma\), \(M_Z=M/\gamma\), and \(a_{Y,Z}=a_Y/\gamma\). The cone in (27) is therefore equivalent to the unit-ambient hypotheses:
\[
r_Z\ge256,\qquad a_{Y,Z}<r_Z^{-1/2}.
\]
The factor \(\gamma^{3/2}\) in the physical radius is necessary. Dilating only the gap while retaining the original unscaled cone would not justify the theorem when \(\gamma<1\).

Applying the base bound at \(\beta\gamma\) and \(m/\gamma\) gives scalar exponent \(56000\beta\gamma^3(n^2-1)/r^2\), fast argument \(\beta r/32\), and center argument \(\beta m\sqrt{c_\gamma}/2\). The same coordinate dilation on each internal block turns its inherited ambient coefficient \(n\) into \(K\), so its physical inverse temperature remains \(\beta/8\). This proves every factor of (28).

## Equation audit

| Source equation | Result | Independent check |
| --- | --- | --- |
| (1) | Pass | The block rank, cross multiplicity, and residual group are consistent. |
| (2) | Pass | The amplitude and gap assumptions imply \(M\le r/58\). |
| (3) | Pass | The stated narrow physical cone is contained in the previous dressing cone. |
| (4) | Pass | This is the ambient external multiplicity trace without its isotypic dimension. |
| (5) | Pass | The constant \(c\) is positive and equals the retained kinetic lower coefficient. |
| (6) | Pass | The two-block shape matrix has the stated off-diagonal form and norm bound. |
| (7) | Pass | The exact orbital Schur complement is \((1+BB^*)^{-1}\). |
| (8) | Pass | The complete drift gives \(3cd/r^2\), and the vertical term gives \(11d/r^2\). |
| (9) | Pass | Frozen and geometric scalar costs total \(494d/r^2\). |
| (10) | Pass | The coherent decomposition retains the complete internal Hamiltonian. |
| (11) | Pass | The amplitude relation gives \(2592/58<45\). |
| (12) | Pass | The inherited canonical comparison acts identically on the external factor. |
| (13) | Pass | Positivity allows the stated coefficient reductions, with scalar cost \(831d/r^2\). |
| (14) | Pass | Both complete reference excitation families are retained. |
| (15) | Pass | Dressing costs total \(55974d/r^2<56000d/r^2\). |
| (16) | Pass | The inherited excitation coefficient is stronger than \(1/16\) at \(r_0\ge256\). |
| (17) | Pass | Internal labels are residual central-trivial and traces are multiplicity traces. |
| (18) | Pass | This is the exact residual invariant heat sum for the enlarged comparison space. |
| (19) | Pass | The trivial fast vacuum gives the displayed branching multiplicity. |
| (20) | Pass | The projected kernel proof and center frequency \(m\sqrt c\) give this actual local upper bound. |
| (21) | Pass | This is an explicit common internal-envelope hypothesis, not a singlet replacement. |
| (22) | Pass | Irreducible dimension decomposition proves the inequality. |
| (23) | Pass | The complete ordinary fast trace has exponent \(16n_1n_2\). |
| (24) | Pass | The external dimension occurs once after summing exact branching multiplicities. |
| (25) | Pass | Combining (20) and (24) gives every displayed factor. |
| (26) | Pass | Scaling all four Hamiltonian terms gives the unitary equivalence. |
| (27) | Pass | These are exactly the dilated gap, cone, and kinetic coefficient. |
| (28) | Pass | The scalar, fast, center, and internal-temperature factors transform as stated. |

## Scope and validation

The theorem retains the full external representation and every internal and fast fermion state. Its constants are independent of external highest weight because no external generator norm is estimated. The new local recurrence uses common bounds for normalized multiplicity traces; it does not prove those bounds globally. The selected branch, actual normal-map injectivity, physical cone, and positive mass remain hypotheses.

The audit independently rederived the orbital Schur complement, coherent scalar allowance, exact representation sum, dimension closure, and complete ambient scaling. Initial drafting defects in inline delimiters and missing addition signs in equation (9) were corrected before the final source was reviewed. The explicit ambient-operator definition and distinction between the actual sliced domain and its product comparison space are present in the final source.

No collision cover, complementary-region estimate, accumulated localization budget, mass-uniform full trace bound, or prescribed BFSS limit follows from the local theorem alone. The complete twenty-eight-equation local claim passes with exactly that scope.
