# SU(4) deep source quadratic cancellation

Date: 2026-10-20. Batch: 071. Status: the coherent error of the actual deep source coisometry gains four outer powers. Both mixed physical penalty terms, the inactive-source square, all remaining source rows, and the complete fast metric are retained. The resulting critical comparison is compact, and its original exterior source subdivision gives a quantitative small tail at a fixed reference. This does not establish the full propagated interface inverse. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original source placement

Use the actual source construction of [whole-band frame extraction](su4-whole-band-frame-extraction.md), equations (12) and (16)–(21). Keep the one fixed physical reference
\[
K_A=H_4+AA^*,\qquad R_A(z)=(K_A-z)^{-1}.
\]
The full source contains the original neck and other channel rows, every finite probe, and the strict deep \(31\) copies:

$$
A=(A_{\rm rest},A_{\rm deep}),\qquad
A_{\rm deep}=A_0W+E,\qquad
WW^*=1.
\tag{1}
$$

Here \(A_0=J_{31}\kappa C_3\eta_{\rm deep}\) uses the complete fixed child source \(C_3\), including its \(B_3\) column. The source coisometry is diagonal in the original proper-source and probe summands. Its coefficients are the original physical scalar cuts evaluated at each summand's own collapsed scalar base.

More explicitly, index those summands by \(\nu\), and denote their slow source variable by \(s\). For a proper positive SU(2) summand,
\[
X_{0,\nu}(s)=C_{\rm out}(y)+C_{{\rm in},\nu}(x);
\]
for the finite child probe, \(X_{0,\nu}(s)=C_{\rm out}(y)\). Put
\[
w_{a,\nu}(s)=\chi_a(X_{0,\nu}(s)).
\]
Thus different summands can have different \(w_{a,\nu}\). On the strict deep source support,

$$
\sum_{a\in31}w_{a,\nu}(s)^2=1.
\tag{2}
$$

No scalar coefficient is moved through \(C_3\), a physical cutoff, or a child resolvent. The bounded extension of \(W\) off this source support is irrelevant below. In particular \(W\) is not asserted to commute with a kinetic operator.

In weighted Hilbert source spaces, the already proved maps are

$$
A_0:X_b\longrightarrow L^2_b,\qquad
E:X_b\longrightarrow L^2_{b+2}.
\tag{3}
$$

All weights here are the actual total source or physical weights. On these strict deep source kernels they are comparable to the outer radius \(r=\langle y\rangle\).

## Coherent error

After the exact intrinsic frame, density, and Clifford identifications, write the common source kernel in summand \(\nu\) as \(k_\nu(X,s)\). The actual error column has the kernel
\[
E_{a,\nu}(X,s)
=\delta_{a,\nu}(X,s)k_\nu(X,s)
+S_{a,\nu}(X,s),
\qquad
\delta_{a,\nu}=\chi_a(X)-w_{a,\nu}(s).
\]
The \(S_{a,\nu}\) retain the rapid equivalent-frame profile differences and the rapid finite-probe tail from the padded cutoff \(\kappa\). Proper deep source kernels lie on the \(\kappa=1\) plateau. This is the actual same-partition comparison used in the preceding construction.

For each fixed source summand and source variable, the elementary identity

$$
\boxed{
\sum_a w_{a,\nu}\delta_{a,\nu}
=-\frac12\sum_a\delta_{a,\nu}^2
+\frac12\left(\sum_a\chi_a(X)^2-1\right)
}
\tag{4}
$$

follows from (2). It is an identity in the source kernel before integration. It does not require commuting \(w_{a,\nu}\) through an extraction.

The last term in (4) is not set to zero on arbitrary physical configurations. The proof of equation (12) in [whole-band frame extraction](su4-whole-band-frame-extraction.md) shows that it vanishes on the restricted original deep kernels: the potential gate is flat, the relevant fixed-fast cuts equal one, and the other trimmed channel types are absent. Its remaining source-kernel contribution is rapid, by the positive-band moments, outer Gaussian tail, and finite-probe moments.

On the restricted kernel, the gauge-invariant scalar cut has quadratic contact with its scalar-base value:
\[
|\delta_{a,\nu}|
\le Cr^{-2}|\Delta X_\nu|^2.
\]
The complete finite positive SU(2) band has every required moment of \(B_2\), and the normalized fast sections have the corresponding Gaussian moments. Hence
\[
\|\delta_{a,\nu}^2k_\nu\|
\le Cr^{-4}\||\Delta X_\nu|^4k_\nu\|
\le C'r^{-4}.
\]
For the finite probe use its established fourth child-radius moment. Only prescribed source columns occur in this argument; it assumes no spatial moment for an actual \(h_3\)-atom.

Define the coherent error exactly by
\[
F=EW^*=\sum_aE_aw_a.
\]
Equation (4), with all rapid terms retained, proves

$$
\boxed{
F:X_b\longrightarrow L^2_{b+4}
\quad\text{for every fixed admitted weight interval}.
}
\tag{5}
$$

The individual \(E_a\) still only have the two-power bound (3). The improvement occurs after the actual coherent source sum. It is not a stronger estimate for each frame.

## Complete penalty difference

Let \(P_W=W^*W\), and use the exact orthogonal source decomposition into \(\operatorname{Ran}W^*\) and \(\ker W\). The corresponding source columns are
\[
B=A_{\rm deep}W^*=A_0+F,\qquad
E_\perp=A_{\rm deep}|_{\ker W}=E|_{\ker W}.
\]
The physical source penalty is therefore exactly

$$
\begin{aligned}
AA^*
&=A_{\rm rest}A_{\rm rest}^*
+(A_0+F)(A_0+F)^*+E_\perp E_\perp^*,\\
\Delta V
&:=A_{\rm deep}A_{\rm deep}^*-A_0A_0^*\\
&=FA_0^*+A_0F^*+FF^*+E_\perp E_\perp^*.
\end{aligned}
\tag{6}
$$

Both mixed terms stay in (6). The bounds (3) and (5), and their weighted adjoints, imply

$$
\boxed{
\Delta V:L^2_b\longrightarrow L^2_{b+4}.
}
\tag{7}
$$

For example, \(A_0^*\) preserves the input weight and \(F\) raises it by four; the reflected placement first uses \(F^*\), then \(A_0\). Each \(E_\perp\) factor contributes two powers. The \(FF^*\) term has the stronger eight-power bound.

At the critical physical weight, (7) gives
\[
\Delta V:\mathcal D_{-1}\longrightarrow L^2_3.
\]
It is compact into \(\mathcal Y_t\) for \(t<3\): the exterior norm is \(O(R^{t-3})\), and bounded physical output regions use the compact local inclusion \(L^2\hookrightarrow\mathcal V^*\), dual to local Rellich. No compactness of a bare multiplication operator on unweighted \(L^2\) is asserted.

The original strict reference inverse consequently gives

$$
R_A(z)\Delta V:\mathcal D_{-1}\longrightarrow\mathcal D_{-1}
\quad\text{compact and norm continuous},
\tag{8}
$$

using its actual \(\mathcal Y_1\to\mathcal D_{-1}\) boundary map. The reference and its constants remain fixed.

## Original exterior subdivision

The comparison can be made quantitatively small without changing \(K_A\). Before coherence, subdivide the original deep source by real multipliers
\[
\eta_R^2+\eta_{<R}^2=1,\qquad
\operatorname{supp}\eta_R\subset\{r>R\}.
\]
Keep the \(\eta_{<R}\) copies, all neck copies, and all other rows in \(A_{{\rm rest},R}\). Put
\[
A_{0,R}=A_0\eta_R,\qquad E_R=E\eta_R,\qquad
F_R=E_RW^*=F\eta_R.
\]
Here \(\eta_R\) and \(W\) commute as scalar source multipliers. This statement is not a kinetic commutation assertion.

The exact squared subdivision preserves \(AA^*\), and the constants in (3) and (5) are uniform in \(R\); no derivative of \(\eta_R\) is taken in these Hilbert source estimates.

There is no propagated-tail leakage at this step. Each original \(31\) source kernel preserves its outer center coordinate, and the physical trace decomposition gives \(\rho_4\ge c r\). Thus both \(A_{0,R}\) and \(E_R\), including the finite-probe and equivalent-profile terms, have physical output in \(\rho_4\ge cR\). Their adjoints give the reflected input support. This argument concerns the source columns before any resolvent, not a truncated propagated response.

Let \(\Delta V_R\) be (6) for these tail columns. Then

$$
\boxed{
\|\Delta V_R\|_{\mathcal D_{-1}\to\mathcal Y_1}
\le CR^{-2},\qquad
\|R_A(z)\Delta V_R\|_{\mathcal D_{-1}\to\mathcal D_{-1}}
\le C_A R^{-2}.
}
\tag{9}
$$

All constants are for the same original reference. In the exact comparison equation
\[
(K_A-z)u=f+\Delta V_Ru,
\]
the correction \(R_A\Delta V_R\) can therefore be absorbed for sufficiently large \(R\). This concerns the displayed deep source comparison; it is not an inverse for the unpenalized Hamiltonian or the full propagated interface.

More generally, the same literal output support gives
\[
\|\Delta V_R\|_{\mathcal D_{-t}\to\mathcal Y_t}
\le CR^{-(4-2t)},\qquad \tfrac12<t<2,
\]
and
\[
\|\Delta V_R\|_{\mathcal D_{-1}\to\mathcal Y_t}
\le CR^{-(3-t)},\qquad t<3.
\]
These estimates require no physical-core leakage bound for a propagated operator: no propagation has yet occurred.

## Full source metric

The absence of physical cross terms between different input summands in \(AA^*\) never removes coordinate Gram terms. In the source coordinates
\[
(A_{{\rm rest},R},\,B_R,\,E_{\perp,R}),
\qquad B_R=A_{0,R}+F_R,
\]
the exact Gram remains

$$
\begin{pmatrix}
A_{\rm rest}^*A_{\rm rest}&A_{\rm rest}^*B&A_{\rm rest}^*E_\perp\\
B^*A_{\rm rest}&B^*B&B^*E_\perp\\
E_\perp^*A_{\rm rest}&E_\perp^*B&E_\perp^*E_\perp
\end{pmatrix}.
\tag{10}
$$

The \(R\) subscripts are suppressed in (10) only for readability. Every neck row and every finite probe is still included in \(A_{\rm rest}\) or in the original \(C_3\).

If a genuine full-fast elimination is performed, keep its original metric
\[
M_d=1+d^*R_{\rm f}d
\]
as the full operator, with \(d\) the complete source row. Under the exact source subdivision and coherent coordinate change this is its exact pulled-back metric, together with the identity on any added redundant source directions. In the displayed coordinates it contains, in particular,
\[
d_{\rm rest}^*R_{\rm f}d_E,\qquad
d_B^*R_{\rm f}d_E,\qquad
d_E^*R_{\rm f}d_E
\]
and their reflected entries. Neither \(M_d\) nor its inverse is replaced by a diagonal matrix. Equations (8)–(9) use the full original physical \(R_A\), so these terms remain included automatically.

Explicitly, if \(V\) is the isometry from the original source into the enlarged coordinates, followed by the exact coherent coordinate identification, then
\[
\widetilde M_d=(1-VV^*)+VM_dV^*,\qquad
\widetilde M_d^{-1}=(1-VV^*)+VM_d^{-1}V^*.
\tag{10a}
\]
This is the exact transported full metric, including its inverse.

The same restriction applies to the modified-child point channels from [point branch source border](su4-point-branch-source-border.md). Their \(t_j\) coordinates and the complete \(C_P\), including the persistent \(B_3\) coupling, stay principal. The source cancellation (4) does not eliminate one of those channels.

## Radiation-free placement and remaining scope

For \(1/2<t<2\), the exact gain gives

$$
\Delta V:\mathcal D_{-t}\longrightarrow L^2_{4-t}
\subset\mathcal Y_{4-t}.
\tag{11}
$$

For an actual forcing \(\Phi\in\mathcal Y_a\), set
\[
\Phi'=\Phi+\Delta Vu.
\]
Then \(\Phi'\in\mathcal Y_{\min\{a,4-t\}}\). In particular \(a\ge2\) and \(1/2<t<3/2\) give \(\Phi'\in\mathcal Y_2\).

For a selected comparison solution \(u=R_A^+(E)\Phi'\), the exact optical pairing satisfies
\[
\operatorname{Im}\langle\Phi',R_A^+(E)\Phi'\rangle
=\operatorname{Im}\langle\Phi,u\rangle,
\tag{12}
\]
because \(\Delta V\) is the self-adjoint difference in (6). The pairing is legitimate by \(4-2t>0\). Formula (11) supplies the actual improved source placement for a separate radiation-free division theorem; no such theorem is inferred from norm continuity alone.

The two mixed physical placements in (6) are controlled together by (7). This does not separately define \(F^*R_AA_0\) on an arbitrary negatively weighted active source, and it does not turn an inner \(F_3\) estimate into outer decay. The literal \(\Gamma\) frame term, its propagated negative-input domain, the neck currents, and the full selected interface inverse remain separate. No probe or fixed reference is changed to bypass those issues.
