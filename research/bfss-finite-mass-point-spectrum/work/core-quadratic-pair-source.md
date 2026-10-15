# Actual finite-pair quadratic metric

The actual quadratic slow metric, compressed between the two finite pair trials, has a complete coefficient-row bound of order $h$. Its variable differential operator therefore satisfies the previously missing comparison in the [canonical coefficient calculation](core-quadratic-mass-coefficient.md). The proof uses the exact one-boson multiplication kernel, the full mean-metric Hilbert–Schmidt estimate and both rectangular Casimir bounds. It retains the actual phased Gaussian, Slater vacuum, grading, ordering and cutoff.

This is a fifty-sixth-batch direct derivation, pending independent review. The accepted [actual source](core-quadratic-covariant-source.md), [finite trial and ordering](core-quadratic-mass-coefficient.md), and [projected mean metric](core-quadratic-projected-connection.md) are used at their stated scope. The resulting canonical coefficient and actual scalar-frame assembly are recorded in the [pair-metric theorem](core-quadratic-pair-metric.md).

## Result

Write $h=(N^2-1)^{-1}$, $s^2=(N^2-1)/N$, and $\varepsilon=h/s$. All external gaps, buffers and the peeled-rank bound are fixed; constants may depend on them. In particular $\varepsilon N/s= hN/s^2=O(h)$.

Use the actual modified selected oscillator and the finite trial of batch 55,

\[
Y_0=E'^\dagger B_0,\qquad \|Y_0\|^2\le C/s,
\]

with its accepted fast cutoff restored at the end. Let \(\mathscr M_2\) be the actual symmetrically ordered quadratic slow metric and
\(\mathscr T_{\rm tr}=Y_0^*\mathscr M_2Y_0\).
For every ordinary physical canonical slow coefficient \(f\) supported inside the fixed buffered domain,

\[
\boxed{
\|\mathscr T_{\rm tr}f\|
\le Ch\bigl(q_s[f]+\|f\|^2\bigr)^{1/2}.
}
\tag{1}
\]

The principal coefficient has the stronger pointwise whole-row estimate

\[
\boxed{
\left\|\left(
Y_0^*\theta_s(C_sM_2(z)e_j)Y_0
\right)_j\right\|_{\rm row}
\le C\frac{\varepsilon N}{s}\le Ch,
}
\tag{2}
\]

where the index \(j\) runs over every slow coordinate, including peeled, bulk, and relative center. Formula (2) permits arbitrary unrelated slow-spinor entries in that row. It is not a frozen-symbol estimate for one common real covector.

With the actual fixed low window
\(\Omega=\chi E_a\), \(a=c_a\sqrt h\), from the published mass-coefficient note,

\[
\boxed{
\|\Omega^*\mathscr T_{\rm tr}\Omega\|
\le Ch=o(\rho),\qquad
\rho=\sqrt h/s^{3/2}\asymp N^{-7/4}.
}
\tag{3}
\]

Thus this calculation supplies the previously missing comparison (48). The full filtered theorem still has its other already-established \(O(\rho)\) terms; (3) does not independently change those terms.

## Actual finite space and Gaussian coordinate

Work first with the uncut actual vacuum. Its bosonic one-particle space \(\mathcal B_1\) is the intrinsic complexification of the real slice coordinate space, of dimension \(8m\). The actual finite trial has exactly one boson and one fast fermionic quasiparticle:

\[
Y_0:\mathcal S_s\longrightarrow
\mathcal B_1\otimes\mathcal F_1\otimes\mathcal S_s.
\tag{4}
\]

The fermionic one-particle space \(\mathcal F_1\) is the one for the actual Slater polarization; it remains a spectator throughout the bosonic metric calculation. No partial trace over its color or spin index is performed.

Write the actual position covariance as \(\varepsilon S_bS_b^*\), and choose normalized real Gaussian coordinates \(\xi\) with

\[
z=\sqrt\varepsilon S_b\xi,\qquad
\mathbb E(\xi_r\xi_t)=\delta_{rt},\qquad \|S_b\|\le C.
\tag{5}
\]

The map \(S_b\) takes \(\mathcal B_1\) into the ambient rectangular nine-tuple space. In a local orthonormal slice frame it is \(E_b(2M_R)^{-1/2}\). Intrinsically it is the bounded covariance square root with range \(P_{\ker L}\); extending it by zero into the fixed ambient space changes no norm below. No derivative of a chosen boson frame is used.

If the Gaussian is
\(\exp[-x^t(M_R+iM_I)x/2]\), its complex phase multiplies every one-boson vector by the same unitary phase. It cancels in the multiplication inner product. Thus the usual real-coordinate Wick identity applies to the actual phased Gaussian. Any normal-mode creators for the same vacuum are a unitary recombination of these Gaussian creators; the unitary can be absorbed into the actual pair matrices \(L_\mu\). No frequency eigenbasis or internal eigenvalue separation is required.

For a quadratic operator-valued coordinate polynomial
\(\varepsilon\sum_{r,t}Q_{rt}\xi_r\xi_t\), its exact one-boson compression is

\[
P_1\left(\varepsilon\sum_{r,t}Q_{rt}\xi_r\xi_t\right)P_1
=\varepsilon\sum_rQ_{rr}\,I_{\mathcal B_1}
+\varepsilon[Q_{rt}+Q_{tr}]_{r,t}.
\tag{6}
\]

Equivalently, the first term is the vacuum mean and the second is its number-preserving one-particle matrix. Pair-raising and pair-lowering terms change bosonic number by two and have no one-to-one matrix element.

The graded tensor product is retained. In the convention
\(c_s=\Gamma_f\otimes\theta_s\), the boson–fermion trial is fast odd, so its middle slow Clifford contributes a common minus sign. Both terms of (6) carry that same sign in the compression. This sign agrees with the accepted Clifford identity (43) and has no effect on the whole-row norm estimates. The fermionic factor is then simply \(I_{\mathcal F_1}\).

## Mean part

Let \(\overline M_2=\mathbb E M_2(z)\). The accepted full mean-metric estimate, at fixed peeled rank, is

\[
\|\overline M_2\|_{\rm HS}\le C_K\varepsilon N.
\tag{7}
\]

This is the Hilbert–Schmidt norm of the complete slow-coordinate map, not merely a bulk restriction. It follows from its fixed Lie/Jordan factorization
\(\varepsilon F_1^*TF_2\) and the accepted \(S_4\) color weights.

Because \(\overline M_2\) is real and \(C_s\) is an isometry, the CAR normalization gives

\[
\left\|\left(\theta_s(C_s\overline M_2e_j)\right)_j\right\|_{\rm row}^2
=\frac12\|\overline M_2\|_{\rm HS}^2.
\tag{8}
\]

For any bounded column \(Y\), operator row multiplication therefore gives

\[
\begin{aligned}
\left\|\left(Y^*\theta_s(C_s\overline M_2e_j)Y\right)_j\right\|_{\rm row}
&\le\|Y\|^2
\left\|\left(\theta_s(C_s\overline M_2e_j)\right)_j\right\|_{\rm row}\\
&\le C\|Y\|^2\varepsilon N.
\end{aligned}
\tag{9}
\]

Apply this to \(Y_0\), using \(\|Y_0\|^2\le C/s\). The mean contribution to (2) is at most \(C\varepsilon N/s\). No cubic-Clifford simplification or variable-coefficient Dirac cancellation is needed. The more elaborate accepted identity (43) would also separate this mean term, but is unnecessary for the claimed bound.

## Connected number-preserving part

The actual quadratic map is

\[
M_2(z)=\tfrac12ZH^*HZ^*
-R_z^*\mathcal A_0^{-*}Z^*.
\tag{10}
\]

Every summand is of the form \(X_1(z)^*T X_2(z)\), with bounded \(T\). For the first term, \(X_1(z)=X_2(z)=Z_z^*\) and \(T=H^*H/2\). For the second, \(X_1(z)=R_z\), \(X_2(z)=Z_z^*\), and \(T=-\mathcal A_0^{-*}\).

Choose a real orthonormal slow-coordinate basis \((e_j)\). The fixed Lie or Jordan maps \(F_{i,j}\) are defined by

\[
X_i(z)e_j=F_{i,j}z.
\tag{11}
\]

They map the ambient boson coordinate space to the rectangular color space \(\mathfrak n\). After whitening, put

\[
U_b=F_{1,b}S_b,\qquad V_j=F_{2,j}S_b,\qquad
\mathscr R=\sum_b\theta_s(C_se_b)\otimes U_b.
\tag{12}
\]

The accepted rectangular Clifford-color bound and the two Casimir bounds give

\[
\boxed{
\|\mathscr R\|\le C\sqrt N,\qquad
\left\|\sum_jV_jV_j^*\right\|\le CN,\qquad
\left\|\sum_jV_j^*V_j\right\|\le CN.
}
\tag{13}
\]

These estimates include every slow coordinate. Finitely many spatial/spin copies change only the constant. The covariance factor is harmless:
\(S_bS_b^*\le C I\), so it does not turn either Casimir operator norm into a Hilbert–Schmidt trace.

The unsymmetrized one-boson matrix for this metric summand is
\(\mathscr R^*TV_j\). Formula (6) therefore gives its connected matrix

\[
\boxed{
\mathcal K_j
=\varepsilon\left(\mathscr R^*TV_j+V_j^*T^*\mathscr R\right).
}
\tag{14}
\]

The bosonic transpose in (6) is the second term in (14), including the adjoint of \(T\). Each summand contains only one slow Clifford factor. Consequently this identification does not reverse an untracked product of slow Clifford matrices.

The two Casimir estimates in (13) are both needed. They give

\[
\begin{aligned}
\|(\mathscr R^*TV_j)_j\|_{\rm row}
&\le\|\mathscr R\|\|T\|\|(V_j)_j\|_{\rm row}\le CN,\\
\|(V_j^*T^*\mathscr R)_j\|_{\rm row}
&\le\|(V_j^*)_j\|_{\rm row}\|T\|\|\mathscr R\|\le CN.
\end{aligned}
\]

Thus, after summing the fixed number of metric summands,

\[
\boxed{\|(\mathcal K_j)_j\|_{\rm row}\le C\varepsilon N.}
\tag{15}
\]

This is a row on
\(\mathcal S_s\otimes\mathcal B_1\), not a scalar symbol or a trace bound. Tensoring with \(I_{\mathcal F_1}\) preserves its norm. Therefore the actual pair compression has

\[
\begin{aligned}
\left\|\left(Y_0^*(\mathcal K_j\otimes I_{\mathcal F_1})Y_0\right)_j\right\|_{\rm row}
&\le\|Y_0\|^2\|(\mathcal K_j)_j\|_{\rm row}\\
&\le C\varepsilon N/s.
\end{aligned}
\tag{16}
\]

Equations (9) and (16) prove (2). In particular, there is no attempt to cycle a color insertion through an operator-valued partial trace, and no square root of the number of bulk derivatives is inserted.

The one-insertion structure of the pair matrices \(L_\mu\) is needed for the accepted norm of \(Y_0\), but need not be expanded again inside (16). Its exact one-boson range and that norm are sufficient.

## Fixed occupation extension

The same connected estimate has a useful fixed-number version. If
\((\mathcal K_j)_j\) is a row on
\(\mathcal S_s\otimes\mathcal B_1\), then on exact boson number \(n\),

\[
d\Gamma(\mathcal K_j)=\sum_{r=1}^{n}\mathcal K_j^{(r)}.
\]

Each tensor lift has the same row norm as \((\mathcal K_j)_j\). The triangle inequality and restriction to the symmetric tensor space imply

\[
\boxed{
\|(d\Gamma(\mathcal K_j))_j\|_{\rm row}
\le n\|(\mathcal K_j)_j\|_{\rm row}
\le Cn\varepsilon N.
}
\tag{17}
\]

The slow spinor factor is shared by the tensor lifts; no extra copy of it or of the symmetric-space dimension is counted. Fast fermions remain a spectator factor.

For any bounded column \(Y\) into this exact-\(n\) sector, compression costs only \(\|Y\|^2\). Together with (9),

\[
\|(Y^*\theta_s(C_sM_2e_j)Y)_j\|_{\rm row}
\le C(1+n)\|Y\|^2\varepsilon N.
\tag{18}
\]

The number-changing pieces vanish under exact-\(n\) compression. Formula (18) is not asserted for an arbitrary superposition of bounded occupation numbers: such a superposition can retain anomalous \(n\leftrightarrow n+2\) matrix elements. The actual uncut \(Y_0\) is exactly in the \(n=1\) case.

## Variable coefficient and actual ordering

Set

\[
A_j(b)=Y_0(b)^*\theta_s(C_sM_2(z)e_j)Y_0(b).
\]

The new whole-row estimate acts pointwise on arbitrary spinor-valued partial derivatives, so it directly gives

\[
\left\|\sum_jA_j(b)p_jf\right\|^2
\le Ch^2 K_{\rm all}(f).
\tag{19}
\]

This remains valid for variable \(b\); it does not require freezing the coefficients, differentiating \(A_j\), or deriving a matrix Gårding estimate. The covariant frame and shear terms arising when derivatives act on \(Y_0\), together with the actual symmetric ordering, are exactly the already-controlled lower terms immediately preceding (48) in the published mass-coefficient note. Their norm is at most \(Ch\|f\|\). Full Gauss, density, and graph-Spin contributions remain in the actual trial and this ordering budget.

The ordinary physical canonical kinetic bound is

\[
K_{\rm all}(f)\le C(q_s[f]+\|f\|^2).
\]

It is applied to the ordinary physical \(f\), rather than to an arbitrary fast-valued trial. Combining it with (19) and the accepted lower-column estimate proves (1).

For \(f=\Omega g=\chi E_ag\), the physical invariant cutoff and canonical Leibniz rule give
\(q_s[f]\le C(a^2+h^2)\|g\|^2\), and \(\|f\|\le C\|g\|\). Hence
\(\|\mathscr T_{\rm tr}\Omega\|\le Ch\).
The bounded left factor \(\Omega^*\) proves (3).

## Actual fast cutoff

The Wick identities (6) and (14) are exact for the uncut finite pair. The actual \(Y_0\) uses the accepted sufficiently large fixed enlarged collar. On the fixed occupation sector, Gaussian tails of the required coordinate moments and finite derivatives are bounded by a polynomial in \(N\) times the accepted exponential tail. Since \(r_0^2/\varepsilon\asymp N\), the fixed collar constants make that exponential decay dominate every such polynomial factor.

The cutoff multiplier commutes with \(M_2(z)\). Thus the actual pair-compressed principal coefficient differs from its uncut value only by these exponentially small moment tails. Taking a complete coefficient row may add polynomial color factors, which remain exponentially small. The actual slow derivative and symmetric-ordering tails are already included in the accepted \(O(h)\) lower-column estimate.

Consequently the actual cut \(Y_0\) obeys (2)–(3), even though the cut function is no longer an exact boson-number eigenvector. Exact Wick and fixed-occupation statements were used before restoring this controlled cutoff. The actual complex Gaussian phase, Slater polarization, fixed ambient covariance range, slow Clifford grading, and original minimal-domain trial are all retained.

## Scope and source

The full [ENTRY](../ENTRY.md) was reread. The main task and the existing spinor-budget route derived the complete mean and connected row estimate. That route reused one existing helper for the one-boson kernel and its actual phase, grading and cutoff interface. A quadratic-slice helper obtained the same connected factorization during its complementary calculation; the routes coordinated after this overlap appeared. The main task supplied the direct mean-row simplification and fixed-occupation extension and read the complete temporary proof before integrating it here. Accepted unchanged proofs were not independently re-audited.

No external literature or numerical research calculation was used. No other research unit, partner-local or partner-linked derivation, or excluded batch material was read. This note proves the finite-pair metric comparison; it does not prove nonzero original observation, a finite spectral count, or an exact positive spectral atom.

## Fifty-seventh-batch continuation

The [actual overlap theorem](core-quadratic-vacuum-overlap.md) uses the finite pair column above to compare the corrected physical projection with its complete Gaussian–Slater family. Fixed-occupation graph control and parity give dispersion error $C(Q/\lambda+s^{-2}M)$; the [cubic-spinor calculation](core-quadratic-spinor-curvature.md) detects actual transverse curvature. These statements retain all slow spinors and leave the pair-metric proof unchanged.
