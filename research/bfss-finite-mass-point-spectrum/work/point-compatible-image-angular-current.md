# Angular current on the actual compatible image

**Batch 87 continuation.** The [coordinate-error anticommutator](point-coordinate-error-anticommutator.md) eliminates the charge on the bounded coordinate defect after filtered return, but retains the complete coordinate-weighted error, symmetric-connection combination and Gram action. Its $O(N^{15})$ upper estimate at $R=N^{16}$ is inadequate, not a lower obstruction. The combined source keeps its separate whole-atom identity.

## Result and scope

Returning the covariant angular current through the actual analysis cancels every explicit complete-connection term before norms are taken. The remaining identity contains the physical angular current, the actual Gram defect, the coordinate defect and the corrected extraction error. Physical charge intertwining kills the whole-atom part of one of these error commutators exactly.

There are two additional quantitative consequences at the mass scale. The normalized column trace of the corrected Clifford curvature has exact cancellation of its \(q^2\) part, without a Gram-observation assumption. At the already admissible floor \(R=N^{16}\), its value divided by \(q^2\) is \(O(N^{-1/2})\). A bounded radial response also transfers through the complete analysis and into the canonical polarization with error \(O_\delta(N^{-1/2})\), using a global smooth-filter estimate.

These are statements about the actual image. They do not control the coordinate commutator in the original quadratic response, remove its symmetric connection term, or prove a positive exterior source capture.

Let

$$
\begin{gathered}
D_\alpha=T_\alpha+B_\alpha,\qquad
E_\alpha=D_\alpha F-FQ_\alpha,\qquad
G=F^*F,\\
Z_\alpha=C_{{\rm can},\alpha}F-FC_{{\rm ph},\alpha},
\qquad
\eta=F\Psi,\qquad e_\alpha=E_\alpha\Psi,\\
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\|\Psi\|_{\rm col}=1,\qquad
\mathsf R_\alpha U=U\Gamma_\alpha.
\end{gathered}
\tag{1}
$$

Here \(F=F_R\) is the unchanged complete forest and \(B_\alpha\) is its full correction. It includes the common diagonal, scalar geometry, inherited mixed rows and source-side Gram feedback. The physical and canonical coordinate multipliers are distinguished throughout. Define

$$
\mathsf B_{\rm ph}
=i\operatorname{av}_\alpha[C_{{\rm ph},\alpha},Q_\alpha],
\qquad
\mathsf B_D
=i\operatorname{av}_\alpha[C_{{\rm can},\alpha},D_\alpha].
\tag{2}
$$

## Exact image cancellation

The main identity is

$$
\boxed{
\begin{aligned}
F^*\mathsf B_DF
={}&G\mathsf B_{\rm ph}\\
&+i\operatorname{av}_\alpha\left(
[F^*Z_\alpha,Q_\alpha]
+[C_{{\rm ph},\alpha},F^*E_\alpha]
+Z_\alpha^*E_\alpha-E_\alpha^*Z_\alpha
\right).
\end{aligned}
}
\tag{3}
$$

This is an identity of actual angular forms, with the strong filtered interpretation below. It is not a bounded global angular-operator assertion. In particular it forms neither \(Q_\alpha F^*Z_\alpha\) nor \(E_\alpha^*Z_\alpha\) as an unfiltered bounded operator.

Self-adjointness of the physical and corrected charges first gives the exact form relation

$$
[G,Q_\alpha]=E_\alpha^*F-F^*E_\alpha.
\tag{4}
$$

Indeed compute \(F^*D_\alpha F\) using \(D_\alpha F=FQ_\alpha+E_\alpha\) and its adjoint. Next use \(C_{{\rm can},\alpha}F=FC_{{\rm ph},\alpha}+Z_\alpha\). For a physical compact smooth core vector on the right, the expansion before using (4) is

$$
\begin{aligned}
F^*[C_{{\rm can},\alpha},D_\alpha]F
={}&G[C_{{\rm ph},\alpha},Q_\alpha]
+[G,Q_\alpha]C_{{\rm ph},\alpha}
+[F^*Z_\alpha,Q_\alpha]\\
&+C_{{\rm ph},\alpha}F^*E_\alpha
-E_\alpha^*F C_{{\rm ph},\alpha}
+Z_\alpha^*E_\alpha-E_\alpha^*Z_\alpha.
\end{aligned}
\tag{5}
$$

Equation (4) cancels the two displayed terms containing \(E_\alpha^*F C_{{\rm ph},\alpha}\) and leaves exactly (3). Every occurrence of the original complete \(B_\alpha\) has combined into \(E_\alpha\) and the covariant current on the left; no diagonal-only replacement was made.

For the domain statement, start with physical compact smooth vectors and use the angular form \(i(\langle C u,Dv\rangle-\langle Du,Cv\rangle)\). The corrected all-form intertwiner and the bounded coordinate defect give the required charge and coordinate domains after applying \(F\). Terms with \(E^*\) or \(QF^*Z\) in (3)--(5) have their weak meaning. For example, \(E_\alpha^*Z_\alpha\) is paired as \(\langle E_\alpha u,Z_\alpha v\rangle\). Primitive regularity and the accepted weighted point source then extend the identities to the actual point column by radial truncation. This uses no charge derivative of the omitted fast-coordinate row.

An equivalent form isolates the actual coordinate commutator of the extraction error:

$$
\begin{gathered}
K_\alpha=C_{{\rm can},\alpha}E_\alpha
-E_\alpha C_{{\rm ph},\alpha},\\
\boxed{
F^*\mathsf B_DF
=G\mathsf B_{\rm ph}
+i\operatorname{av}_\alpha
\left([F^*Z_\alpha,Q_\alpha]+F^*K_\alpha-E_\alpha^*Z_\alpha\right).
}
\end{gathered}
\tag{6}
$$

To see the equivalence, adjoint coordinate transport gives \([C_{{\rm ph},\alpha},F^*E_\alpha]=F^*K_\alpha-Z_\alpha^*E_\alpha\). The finite radial displacement of the actual kernels controls scalar radius commutators, but does not by itself control \(K_\alpha\): its Clifford multipliers need not commute with the matrix coefficients of \(E_\alpha\). No such commutation or graded cancellation is assumed.

## A bounded-probe version

The same image identity holds when the coordinate multipliers are replaced by bounded self-adjoint probes \(A_{{\rm ph},\alpha}\) and \(A_{{\rm can},\alpha}\). Define their actual mismatch \(Z_\alpha^A=A_{{\rm can},\alpha}F-FA_{{\rm ph},\alpha}\), and their currents by replacing \(C\) in (2). This is a direct substitution in (3), not a new analysis map.

Here is a quantitative case which does not require a coordinate moment. Suppose

$$
\begin{gathered}
\|A_{{\rm ph},\alpha}\|\le M,\qquad
\|[Q_\alpha,A_{{\rm ph},\alpha}]\|\le L,\qquad
\|Z_\alpha^A\|\le z_A,\\
\|E_\alpha u\|
\le a_E\|H^{1/2}u\|+b_E\|u\|,
\qquad
\Pi_q=\mathbf1_{[0,cq^2]}(H),\qquad
\bar\varepsilon_E=a_E\sqrt c\,q+b_E.
\end{gathered}
\tag{7}
$$

The bounded commutator means that \(A_{{\rm ph},\alpha}\) preserves the physical charge domain. In particular this applies to bounded gauge-invariant Lipschitz scalar multipliers with their actual matched canonical probes.

Sandwiching (3) between \(\Pi_q\) gives the bounded current comparison

$$
\boxed{
\left\|
\Pi_q\left(F^*\mathsf B_D^A F-G\mathsf B_{\rm ph}^A\right)\Pi_q
\right\|
\le
2\sqrt c\,qz_A
+2(M+z_A)\bar\varepsilon_E+a_E L.
}
\tag{8}
$$

For example, \(\|E_\alpha A_{{\rm ph},\alpha}\Pi_q\| \le M\bar\varepsilon_E+a_E L\). The other coordinate-error term costs \(M\bar\varepsilon_E\), the two cross terms cost \(2z_A\bar\varepsilon_E\), and the charge commutator costs \(2\sqrt c\,qz_A\). This proves (8) while retaining \(G\). If an observation estimate is used to replace \(G\) by the identity, its Gram error must be paid separately.

The [complete mass-window budget](point-mass-window-transport-budget.md#retained-diagonal-cancellation-in-the-source) gives, at \(R=N^{16}\) and \(q\asymp N^{-1/2}\),

$$
a_E=O(N^{-3}),\qquad
b_E=O(N^{-1}),\qquad
\bar\varepsilon_E=O(N^{-1}),\qquad
z:=\max_\alpha\|Z_\alpha\|=O(N^{-9/2}).
\tag{9}
$$

Thus uniformly bounded probes satisfying (7) have a concrete small image-current error. The unbounded coordinate family in (1) does not satisfy the norm hypothesis \(M<\infty\); equation (8) is not applied to it.

## Compatible curvature trace

There is a stronger cancellation for the normalized column trace of the corrected curvature on the actual point image. Define its form value by

$$
\begin{aligned}
\mathfrak c_{\alpha\beta}(\eta)
={}&\langle D_\alpha\eta,D_\beta\eta\rangle_{\rm col}
+\langle D_\beta\eta,D_\alpha\eta\rangle_{\rm col}\\
&-2\delta_{\alpha\beta}
\langle D_1\eta,D_1\eta\rangle_{\rm col}.
\end{aligned}
\tag{10}
$$

Insert \(D_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha\). Normalized trace cyclicity and the right Clifford relations give

$$
\langle\eta\Gamma_\alpha,\eta\Gamma_\beta\rangle_{\rm col}
+\langle\eta\Gamma_\beta,\eta\Gamma_\alpha\rangle_{\rm col}
=2\delta_{\alpha\beta}\|\eta\|_{\rm col}^2.
\tag{11}
$$

Therefore the entire \(q^2\) part cancels, even when \(F^*F\ne I\). The remaining exact expression is

$$
\begin{aligned}
\mathfrak c_{\alpha\beta}(\eta)
={}&2q\,\operatorname{Re}\left(
\langle\eta\Gamma_\alpha,e_\beta\rangle
+\langle\eta\Gamma_\beta,e_\alpha\rangle
-2\delta_{\alpha\beta}\langle\eta\Gamma_1,e_1\rangle
\right)\\
&+2\operatorname{Re}\langle e_\alpha,e_\beta\rangle
-2\delta_{\alpha\beta}\|e_1\|^2.
\end{aligned}
\tag{12}
$$

In particular,

$$
\boxed{
|\mathfrak c_{\alpha\beta}(\eta)|
\le C\left(q\|\eta\|\|e\|_{\rm rms}
+\|e\|_{\rm rms}^2\right).
}
\tag{13}
$$

The constant only accounts for the fixed sixteen charge rows. The same trace cancellation holds between two actual point multiplets with the same \(q\) and a common right Clifford convention; its error is bilinear in their respective residuals.

On the normalized actual point column, (9) gives \(\|e\|_{\rm rms}=O(N^{-1})\). Hence

$$
\boxed{
q^{-2}|\mathfrak c_{\alpha\beta}(\eta)|
=O(N^{-1/2})\qquad(R=N^{16}).
}
\tag{14}
$$

No Gram-observation or coordinate-weight assumption enters (11)--(14). This is a compatible trace estimate, not a norm estimate for corrected curvature on arbitrary columns or on the intermediate vectors of the ordered DOI in [the curvature response](point-connection-response-curvature.md#the-ordered-algebra-defect).

## Physical polarization and the whole atom

Let \(P=P^{\rm ph}\), \(s=\sqrt H\), and

$$
\mathcal L^{\rm ph}
=\frac{s+q}{3q}\chi_\delta(H/q^2)P,
\qquad
S^{\rm ph}=(s-q)\mathcal L^{\rm ph},
\qquad
P_E=\mathbf1_{\{q^2\}}(H).
\tag{15}
$$

For the bounded actual operator \(A_\alpha=F^*Z_\alpha\), the primitive point equation and full physical polarization give the weak, and then filtered-vector, identity

$$
\boxed{
P[A_\alpha,Q_\alpha]\Psi
=-(s-q)P(A_\alpha\Psi\Gamma_\alpha).
}
\tag{16}
$$

It follows that

$$
\begin{aligned}
P_EP[A_\alpha,Q_\alpha]\Psi&=0,\\
\left\|
\mathcal L^{\rm ph}\operatorname{av}_\alpha[A_\alpha,Q_\alpha]\Psi
\right\|&\le C\delta qz.
\end{aligned}
\tag{17}
$$

No right Clifford matrix is moved through \(P\). Both terms in the commutator become the same ordered vector \(P(A_\alpha\Psi\Gamma_\alpha)\), with left energy coefficients \(q\) and \(s\).

The cross terms in (3) also have a strong filtered meaning. Since \((\mathcal L^{\rm ph})^*\) has physical \(O(q^2)\) energy support,

$$
\left\|
\mathcal L^{\rm ph}
\operatorname{av}_\alpha(Z_\alpha^*e_\alpha-E_\alpha^*Z_\alpha\Psi)
\right\|
\le Cz\left(\|e\|_{\rm rms}+\bar\varepsilon_E\right).
\tag{18}
$$

The second term uses \(\|E_\alpha(\mathcal L^{\rm ph})^*\|\le C\bar\varepsilon_E\); it does not require \(Z_\alpha\Psi\) to lie in a physical energy band. Equations (9), (17), and (18) give errors \(O(\delta N^{-5})\) and \(O(N^{-11/2})\), respectively, at \(R=N^{16}\).

What remains in this returned angular observable is explicit:

$$
\boxed{
\mathcal L^{\rm ph}F^*\mathsf B_D\eta
=\mathcal L^{\rm ph}G\mathsf B_{\rm ph}\Psi
+i\mathcal L^{\rm ph}\operatorname{av}_\alpha
[C_{{\rm ph},\alpha},F^*E_\alpha]\Psi
+\mathcal E_Z,
}
\tag{19}
$$

where \(\|\mathcal E_Z\|\le C\delta qz+Cz(\|e\|+\bar\varepsilon_E)\). Equivalently, (6) keeps \(F^*K_\alpha\) and the filtered \(E_\alpha^*Z_\alpha\) term.

The original source \(\mathcal L^{\rm ph}\mathsf B_{\rm ph}\Psi\) has zero whole \(q^2\) atom. The factor \(G\) in (19) lies before the unfiltered angular input, so its contribution is not replaced by that source without estimating the resulting Gram term. Nor is the coordinate commutator in (19) bounded by the unweighted quantity \(\bar\varepsilon_E\). These are actual remaining terms after the complete connection cancellation.

In particular (19) is an identity for an angular observable returned through \(F\). It is not, by itself, the filtered source-transport formula. The full growing-rank response remains

$$
\widetilde Y
=\mathcal L_0\mathsf B_{\rm can}\eta
+i\mathcal L_0\operatorname{av}_\alpha C_{{\rm can},\alpha}B_\alpha\eta
-iD\mathscr S(T)[B]V^{\rm can}.
\tag{20}
$$

Its symmetric \(\{C,B\}\) contribution, ordered first variation, and the algebra defect acting on the coordinate input remain as in the exact identities of [the complete curvature response](point-connection-response-curvature.md#exact-covariant-response). No cancellation of those terms separately is inferred from (19).

## A bounded radial response at the same floor

There is a concrete response for which the coordinate obstruction is absent. Take the actual physical radial primitive \(\rho=\sqrt{1+r^2}\), and define

$$
\begin{gathered}
C_{\rho,\alpha}=i[Q_\alpha,\rho]
=C_{{\rm ph},\alpha}/\rho,\qquad
\|C_{\rho,\alpha}\|\le1/\sqrt2,\\
V_\rho=\operatorname{av}_\alpha C_{\rho,\alpha}\Psi\Gamma_\alpha,
\qquad
\mathsf B_\rho=\operatorname{av}_\alpha[Q_\alpha,[Q_\alpha,\rho]],
\qquad
W_\rho=\frac{s+q}{3}P\mathsf B_\rho\Psi.
\end{gathered}
\tag{21}
$$

Primitive regularity gives the point-domain meaning. The same physical Ward calculation, now for this primitive, yields

$$
\boxed{
Z_\rho:=\frac{\chi_\delta(H/q^2)W_\rho}{q^2}
=-i\frac{S^{\rm ph}}qV_\rho,
\qquad
\|Z_\rho\|\le C\delta,
\qquad P_EZ_\rho=0.
}
\tag{22}
$$

The norm follows from \(\|S^{\rm ph}\|\le C\delta q\) and the bounded coordinate input, not from an upper moment of the point state.

The all-form bound in (7) gives a global smooth-filter comparison. For self-adjoint \(D_\alpha,Q_\alpha\), the resolvent identity and the relative charge bound give

$$
\begin{aligned}
&\left\|
(D_\alpha/q-z)^{-1}F-F(Q_\alpha/q-z)^{-1}
\right\|\\
&\qquad\le
\frac{a_E}{|\operatorname{Im}z|}
+\frac{a_E|z|+b_E/q}{|\operatorname{Im}z|^2}.
\end{aligned}
\tag{23}
$$

Smooth almost-analytic calculus and a finite telescope through the unchanged ordered charge factors therefore imply

$$
\left\|
q^{-1}(S_DF-FS^{\rm ph})
\right\|
\le C_\delta(a_E+b_E/q)
=O_\delta(N^{-1/2})
\quad(R=N^{16}).
\tag{24}
$$

This is a global operator estimate. It does not assume that \(V_\rho\) lies in a physical spectral band, and does not require a charge graph estimate for \(C_{\rho,\alpha}\Psi\).

Every \(B_\alpha\) is retained in \(S_D\). On a bounded input the ordinary perturbation estimate for the same ordered word gives \(\|S_D-S_0\|\le Cb\), where \(b=\max_\alpha\|B_\alpha\|=O(N^{-1})\) at this floor. Hence the actual canonical response

$$
Z_\rho^{\rm can}:=-i\frac{S_0}{q}FV_\rho
$$

satisfies

$$
\boxed{
\|FZ_\rho+i(S_D/q)FV_\rho\|
=O_\delta(N^{-1/2}),
\qquad
\|FZ_\rho-Z_\rho^{\rm can}\|
=O_\delta(N^{-1/2}).
}
\tag{25}
$$

The correction is small here after the complete ordered comparison because the input is bounded. This estimate is not applied to the unbounded coordinate input \(V^{\rm can}\) in (20).

The actual all-form observation on the \(O(q^2)\) physical shell has loss \(\varepsilon_{\rm obs}=O(N^{-13/2})\) at \(R=N^{16}\). Since \(Z_\rho\) is in that shell, contractivity gives

$$
\begin{aligned}
\|FZ_\rho\|&=\|Z_\rho\|+O(\varepsilon_{\rm obs}\|Z_\rho\|),\\
\|Z_\rho^{\rm can}\|
&=\|Z_\rho\|+O_\delta(N^{-1/2}),\\
\|P_EF^*Z_\rho^{\rm can}\|
&\le\sqrt{\varepsilon_{\rm obs}}\|Z_\rho\|
+O_\delta(N^{-1/2}).
\end{aligned}
\tag{26}
$$

For the last line use \(P_EZ_\rho=0\), \((I-G)^2\le I-G\), and (25). The canonical output in (25) already carries the full sixteen-charge canonical polarization and the original smooth source shell through \(S_0\). All physical-core sectors of \(F\) remain. Neither (25) nor (26) supplies a positive norm lower bound or an exterior capture assertion.

The bound in (22) also forces this bounded-probe response to vanish when the spectral width tends to zero. It supplies no lower bound for the original quadratic response. For compact saturated probes, the [root-core comparison](point-bounded-probe-core-capture.md#actual-core-capture-and-the-whole-atom) identifies the retained high-rank core as their actual approximating channel, with an explicit propagation error.

## Remaining coordinate term

The bounded response shows that the full ordered correction can be controlled on an actual compatible bounded observable at \(R=N^{16}\). The trace cancellation (14) also holds on the actual point image at that floor. These normalized errors are distinct from the earlier radius-curvature estimate: its absolute \(O(N^{-1/2})=O(q)\) bound at this floor is not strict decay relative to the Ward charge scale.

The surviving issue for the original quadratic Ward source is more specific: its returned angular formula contains \([C_{{\rm ph},\alpha},F^*E_\alpha]\), or equivalently \(K_\alpha=C_{{\rm can},\alpha}E_\alpha-E_\alpha C_{{\rm ph},\alpha}\), together with the displayed Gram action on the unfiltered angular input.

These terms have not been estimated by replacing the coordinate input with a low-energy vector, by assigning a corrected Clifford algebra, or by deleting the symmetric connection. They remain the actual terms to examine if the original full response is to be shown small on its compatible image. The increasing-rank finite-mass question remains open.

## Provenance

The own-unit entry was reread in full for batch 86. The complete all-form source and rank budget, original coordinate defect, primitive domain, physical polarization identity and actual observation estimate are used at their established scopes. The new derivations are the returned-image cancellation (3), its equivalent coordinate-error form, the compatible trace cancellation, the filtered physical whole-atom identities, and the bounded radial-response comparison at \(R=N^{16}\). A focused helper derived the exact image identity and the compatible ordered-response observation. The Markdown style skill remains applied. Only this new note is written; no other research unit, forum action, old-proof audit, shared metadata edit or commit is involved. The conclusions await independent review.
