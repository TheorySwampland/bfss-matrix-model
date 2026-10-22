# Center-aware fast energy

The fast-coordinate Yukawa estimate proposed in this continuation is valid and needs no mass-dependent separation. It does not, by itself, remove the old condition \(R\gtrsim s^{-1}\): that condition paid for a different term, the transverse block-diagonal centers acting on cross fermions.

A new actual Hamiltonian comparison removes the mass condition if those transverse centers are controlled explicitly. On a fixed-direction cluster region with internal amplitude \(A\), transverse center radius \(B\), and cross gaps \(R>0\), the fast excitation energy obeys

\[
k_f\le C_\varepsilon\left[
u_N+A+B+R^{-1/2}+R^{-2}+\text{IMS cost}/N^2
\right].
\tag{1}
\]

Consequently the actual localized fast-current estimate now applies to any \(R=s^{-\alpha}\), \(\alpha>0\), provided \(A+B\) grows by a smaller power. Relative centers parallel to the chosen direction remain unrestricted. This is a broader separation regime with an additional geometric hypothesis; it is not a comparison on the entire old region with arbitrary transverse centers.

The [entry](../ENTRY.md) was reread in full. The exact slice decomposition and its scope are taken from the old [cluster comparison](../../bfss-low-temperature-energy/work/cluster-trace-upper.md#actual-localized-hamiltonian-comparison), read only. The [fast-current energy estimate](fast-current-energy.md) supplies the arbitrary-state current inequality. No independent audit of unchanged material is undertaken.

## The two connecting terms

Fix a spatial direction, called direction \(1\), and an ordered spectral-block chart for \(D=X_1\). Write

\[
X_I=A_I+Z_I\quad(2\le I\le9),
\qquad
A_I=\operatorname{diag}(A_{i,I}+c_{i,I}1_{n_i}),
\tag{2}
\]

where \(A_{i,I}\) is traceless within its block and \(Z_I\) is off block. The center constraint is \(\sum_i n_ic_{i,I}=0\). Suppose the cross eigenvalue gaps of \(D\) are at least \(R>0\).

The actual Yukawa terms outside the fast background split into:

* \(F_Z\), whose bosonic coordinate is an off-block \(Z_I\);
* \(F_{A,c}\), whose bosonic coordinate is block diagonal and transverse, but whose two fermions are cross fermions;
* the internal Yukawa term.

Only the first term is controlled by the fast position radius \(W_f=N\sum_{I=2}^9\operatorname{Tr}Z_I^2/2\). The old mass condition was used to absorb the center-dependent remainder from \(F_{A,c}\), not \(F_Z\).

For example, at \(N=2\), take

\[
D=\operatorname{diag}(-R/2,R/2),\qquad
A_2=\operatorname{diag}(-L/2,L/2),\qquad Z=0,
\tag{3}
\]

with all other transverse matrices zero. The internal traceless block amplitudes vanish, while the cross-fermion operator \(F_{A,c}\) has norm \(8|L|\). Its bosonic coefficient is independent of \(Z\). Therefore a norm bound on every connecting Yukawa term by a multiple of \(\sqrt{W_f}\) is false. This example diagnoses the missing term; it is not a counterexample to the thermal claim.

## Fast-coordinate feedback

The full finite-dimensional fermion norm bound, applied only to the bosonic tuple \(Z\), gives

\[
\|F_Z(X)\|
\le\sqrt{32N(N^2-1)}\,|Z|
=8\sqrt{N^2-1}\,\sqrt{W_f}
\le8N\sqrt{W_f}.
\tag{4}
\]

Let \(K_f=H_{f,s}-E_0\ge0\) be the excitation operator from the fast-current note and let \(M_f\le8N^2\) be the number of real fast modes. The oscillator form inequality is

\[
W_f\le \frac{K_f}{R^2}+\frac{M_f}{2R}.
\tag{5}
\]

For any normalized state, put \(k_f=\langle K_f\rangle/N^2\). Cauchy–Schwarz and (5) yield

\[
\begin{aligned}
\frac{|\langle F_Z\rangle|}{N^2}
&\le8\sqrt{\frac{k_f}{R^2}+\frac4R}\\
&\le\varepsilon k_f+\frac{16}{\varepsilon R^2}
+\frac{16}{\sqrt R},
\qquad\varepsilon>0.
\end{aligned}
\tag{6}
\]

The same is a form bound, not just an expectation estimate: (4) is a multiplication-operator inequality, square root is operator monotone in (5), and the last scalar Young inequality can be applied by functional calculus to \(K_f\). No sign of a fermionic expectation is assumed.

The previously established annihilation-square estimate is stronger for this particular term:

\[
F_Z\ge-\varepsilon N_b
-\frac{320(N^2-1)}{3\varepsilon R^2}.
\tag{7}
\]

Either (6) or (7) works for every \(R>0\). The new argument below can use the elementary feedback estimate (6); using (7) removes its \(R^{-1/2}\) remainder. Neither estimate controls the transverse-center operator in (3).

## Explicit center condition

Impose

\[
\|A_{i,I}\|_{\rm op}<A
\quad(1\le I\le9),
\qquad
\frac1N\sum_i n_i\sum_{I=2}^9c_{i,I}^2<B^2.
\tag{8}
\]

The longitudinal centers \(c_{i,1}\) are unrestricted. The second condition bounds only the relative centers perpendicular to the chosen spatial direction. It is therefore an alignment condition, with a permitted transverse size \(B\), not a bound on the total cluster separation.

Let \(D_{\rm int}\) denote the traceless internal part of \(D\). The Yukawa remainder other than \(F_Z\) and the fast \(D\)-cross term is

\[
F_{\rm rem}=F_{D,\mathrm{int}}+F(A_2,\ldots,A_9).
\tag{9}
\]

The second term includes both internal and cross fermions and includes the transverse scalar centers. Orthogonality of internal traceless matrices and centers gives

\[
\operatorname{Tr}D_{\rm int}^2
+\sum_{I=2}^9\operatorname{Tr}A_I^2
\le N(9A^2+B^2).
\tag{10}
\]

The same fermionic matrix-norm proof as in (4) applies to (9). Its direction-\(1\) adjoint matrix is restricted to internal color directions, which only decreases its Hilbert–Schmidt norm; the nine gamma matrices remain orthogonal in the Hilbert–Schmidt inner product. More explicitly, for a real skew single-particle matrix \(\mathsf A\),
\(\|(i/2)\psi^{\mathsf T}\mathsf A\psi\|\le\frac14\sqrt{16(N^2-1)}\,\|\mathsf A\|_{\rm HS}\), and here
\(\|\mathsf A\|_{\rm HS}^2\le32N[\operatorname{Tr}D_{\rm int}^2+\sum_{I=2}^9\operatorname{Tr}A_I^2]\).
Consequently

\[
\boxed{
\|F_{\rm rem}\|
\le4\sqrt2\,N^2\sqrt{9A^2+B^2}
\le N^2(12\sqrt2\,A+4\sqrt2\,B).
}
\tag{11}
\]

Unlike a norm bound on the full original Yukawa term, this leaves the large longitudinal background term inside \(H_f\), with its exact oscillator cancellation retained.

## New actual form comparison

Let \(\Omega_{\boldsymbol n,A,B,R}\) impose the cross-gap condition and (8). The exact partial-Vandermonde slice decomposition of the original physical Hamiltonian is

\[
H^{D,\Omega}
=H_f+F_Z+F_{\rm rem}
+T_{\rm slow}
+V_{D,A}+V_\perp(A,Z)+M_D+M_A
+T_{\rm orbit}.
\tag{12}
\]

Every term on the second line is nonnegative. In particular, the complete transverse quartic \(V_\perp(A,Z)\) is kept as one nonnegative expression; it is not replaced by the sum of internal block quartics. The slice and orbit terms here are the exact ones from the cited old decomposition.

Since \(H_f=K_f+E_0\), \(E_0\ge0\), equations (6), (11), and (12) prove, for every \(R>0\), \(s>0\), and \(0<\varepsilon<1\),

\[
\boxed{
H^{D,\Omega}
\ge(1-\varepsilon)K_f
-N^2\left[
4\sqrt2\sqrt{9A^2+B^2}
+\frac{16}{\sqrt R}
+\frac{16}{\varepsilon R^2}
\right].
}
\tag{13}
\]

There is no hypothesis relating \(R\) to \(s^{-1}\). The stronger previous estimate (7) gives the optional variant

\[
H^{D,\Omega}
\ge(1-\varepsilon)H_f
-N^2\left[
4\sqrt2\sqrt{9A^2+B^2}
+\frac{320}{3\varepsilon R^2}
\right].
\tag{14}
\]

Both estimates are actual full-singlet form comparisons on the specified region. They make the transverse-center hypothesis explicit instead of paying for unrestricted centers with the scalar regulator.

## Actual Gibbs current consequence

Use the gauge-invariant distance cutoff from the fast-current note,
\(f_\Omega=h(\operatorname{dist}(X,\Omega^c)/\ell)\), with fixed \(\ell>0\), and put \(\eta=f_\Omega\rho_{N,\beta,s}f_\Omega\). Its derivative bound is \(|\nabla f_\Omega|\le\|h'\|_\infty/\ell\), and the exact localized energy estimate is

\[
\operatorname{Tr}(H\eta)
\le N^2u_N+\frac{\|h'\|_\infty^2}{2N\ell^2}.
\tag{15}
\]

Applying (13) gives

\[
\boxed{
k_f^\eta:=\frac{\operatorname{Tr}(\eta K_f)}{N^2}
\le\frac1{1-\varepsilon}
\left[
u_N+4\sqrt2\sqrt{9A^2+B^2}
+\frac{16}{\sqrt R}
+\frac{16}{\varepsilon R^2}
+\frac{\|h'\|_\infty^2}{2N^3\ell^2}
\right].
}
\tag{16}
\]

This is an unnormalized localized expectation. No division by the probability of the region is needed. Arbitrary fast/slow correlations and residual gauge constraints are allowed.

For \(A,B,\ell,\varepsilon\) fixed and \(R=s^{-\alpha}\), any \(\alpha>0\), the established \(u_N\le C_I\log(e/s)\) makes \(k_f^\eta\) logarithmic. The combined-current estimate therefore proves

\[
\frac{|\operatorname{Tr}(\eta\overline J_f)|}{sN^2}
\le C_{\alpha,I,A,B,\ell,\varepsilon}
s^{-1+\alpha/2}\sqrt{\log(e/s)},
\tag{17}
\]

for sufficiently small \(s\). This is uniformly integrable in mass after the stated normalization. The conclusion also holds when \(A+B\lesssim s^{-\gamma}\log(e/s)^b\) with \(0\le\gamma<\alpha\), by the more general rate calculation in the fast-current note.

The new region is invariant under a fixed global \(SO(9)\) rotation, so direction \(1\) can be replaced by any fixed chosen direction. Adapting that direction to each configuration, or summing enough regions to cover an exterior, requires an additional localization and overlap argument. That is not supplied by (17).

## Frozen full-vector extension

For a commuting background with center vectors \(c_i\in\mathbb R^9\), a cross root has separation vector \(r_{ij}=c_i-c_j\). On its true orthogonal normal fiber, the bosonic quadratic form is

\[
|r_{ij}|^2\,1_9-r_{ij}r_{ij}^{\mathsf T},
\]

so the eight complex physical normal modes have frequency \((|r_{ij}|^2+s)^{1/2}\). The background fermion matrix is \(\Gamma\cdot r_{ij}\). Different roots may have different spatial directions; a single balanced \(\Gamma^1\) basis need not eliminate every individual Gauss term.

For the frozen linearized supercharges, only the spinor average is required:

\[
\frac1{16}\sum_\alpha Q_{f,\alpha}^2=H_{f,0},
\qquad C_{f,\alpha}^2=W_f.
\tag{18}
\]

The scalar-center square formula is explicitly supplied by the accepted threshold-state manuscript, [fast analysis, equation labelled fast:one-plane-square](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), in the version identified by [input authority](../input/README.md). Before imposing neutrality, its extra orbital and scalar-spin terms are proportional to \(v^{\mathsf T}\Gamma^iv\). Averaging over an orthonormal spinor basis replaces these coefficients by \(\operatorname{Tr}\Gamma^i/16=0\), proving (18) even on a charged fast space. This uses the paper's frozen scalar-center formula only; its nearby-block projection estimates are not assumed uniform in rank here.

For any state, Cauchy–Schwarz followed by concavity of square root gives

\[
\begin{aligned}
\left|\frac1{16}\sum_\alpha
\langle i[Q_{f,\alpha},C_{f,\alpha}]\rangle\right|
&\le\frac2{16}\sum_\alpha
\sqrt{\langle Q_{f,\alpha}^2\rangle\langle W_f\rangle}\\
&\le2\sqrt{\langle H_{f,0}\rangle\langle W_f\rangle}.
\end{aligned}
\tag{19}
\]

Thus the arbitrary-state fast-current estimate extends to arbitrary frozen center directions, including charged marginals, whenever \(|r_{ij}|\ge R\). No individual square identity on a charged space is assumed.

This frozen algebra does not yet upgrade (13) to unrestricted transverse centers. A moving orthogonal normal slice changes the metric, the kinetic connections, and the nonlinear interaction remainder. In a slice fixing \(X_1\) diagonal, retaining only the flat fast kinetic term would leave one center-quadratic frequency at \(|r_{ij,1}|\), while the fermion sees \(|r_{ij}|\); the omitted orbit/metric terms cannot be discarded in such a proposed replacement. A genuine center-normal comparison must handle those terms and the full transverse interaction. The exact fixed-direction comparison (13) avoids that unsupported step at the cost of condition (8).

## Remaining bridge

The previous separation exponent obstruction is removed on center-controlled regions: the actual fast excitation budget is now logarithmic for every growing power \(R=s^{-\alpha}\). What remains is to show that suitable such regions, or genuinely full-vector normal regions, control the required exterior current and that the full-current defect from internal blocks, slow motion, and cubic terms has an integrable upper expectation.

Large exterior radius alone implies neither the center condition (8), a lower bound on every assigned gap, nor a bound on internal block amplitude. Those are genuine remaining geometric and interacting estimates, not consequences of the current bound.
