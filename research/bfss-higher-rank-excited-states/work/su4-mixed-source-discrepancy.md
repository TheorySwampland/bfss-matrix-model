# SU(4) mixed source discrepancy

Date: 2026-10-20. Batch: 065. Status: the exact transformed geometric discrepancy and unmatched order-two amplitude are compact perturbations of the coupled principal on its natural mixed form space. The proof retains the massive source, its complete cross Gram, the full fast source metric, and every finite kernel border. It also gives a positive weighted source gain and the exact deficit in the original physical path partition. Compactness alone is not used to identify a kernel with an unweighted physical eigenvector. The unit [entry](../ENTRY.md) was reread in full. The deduction awaits independent review.

## Mixed principal space

Keep the actual whole-child principal and the comparison transformation from [whole fine leaf extension](su4-whole-fine-leaf-extension.md). On a selected complete finite positive leaf write

$$
L_c=H_3+T_y,\qquad h_e=e+T_{x,y},\qquad
K_0=\binom0{C_e},\qquad C_e=\sqrt\gamma\,1_{\mathscr E_e}.
\tag{1}
$$

Use the actual coefficient on a double-leaf row. All unused source coordinates and fine child components remain present. Let \(\mathscr S\) be the ordinary Hilbert space of the finite-leaf source, including both center variables and its complete Clifford factor.

The useful critical space gives the massive slot its unweighted form norm:

$$
\mathscr X
=\mathcal V_{c,-1}\oplus\mathcal V_f,
\qquad
\mathscr Y=\mathscr X^*
=\mathcal V_{c,1}^*\oplus\mathcal V_f^*.
\tag{2}
$$

The coarse weight is the complete product radius \(\langle X_3,y\rangle\). Source weights \(\mathscr S_\beta\) use \(\langle x,y\rangle^\beta\). On every active discrepancy support the child separation is comparable with these radii, by the original support condition of the extension note. Genuine inverse tails are retained.

Let \(\mathcal R_0^\pm(z):\mathscr Y\to\mathscr X\) denote the selected inverse, or the physical upper-left block of a selected finite bordered inverse, for the coupled principal after its stated differential source comparison. The required bound is the mixed one

$$
\mathcal R_0:\mathscr Y\to\mathscr X,\qquad
\mathcal R_0K_0:\mathscr S\to\mathscr X,\qquad
G_0=K_0^*\mathcal R_0K_0:\mathscr S\to\mathscr S,
\tag{3}
$$

uniform on the chosen bordered window, with selected strong continuity and its reflected adjoint continuity. The second and third maps follow from the first because
\(K_0:\mathscr S\to\mathscr Y\) and \(K_0^*:\mathscr X\to\mathscr S\) are bounded.

These are the massive Schur reconstruction bounds: a massive source produces an effective coarse source in the critical data space, while the reconstructed massive component remains in \(\mathcal V_f\). They do not require an unweighted inverse of \(H_3+T_y\). The ideal angular case is realized in [covariant interface resolvent](su4-covariant-interface-resolvent.md); the actual whole-child Fredholm comparison uses [conic Born comparison](su4-conic-born-comparison.md) and retains its finite obstruction.

## Exact transformed column

Keep the original weights \(c,s\) and \(b=c-1\), and the actual discrepancy

$$
\delta=C_3s-U_esC_e.
\tag{4}
$$

The actual source column is \(K_0\) plus a transformed discrepancy, not an independently normalized replacement:

$$
\varepsilon_z
=\mathcal W_e(\bar z)^*\binom{-\delta}{0}
=
\binom{-\delta-U_ebU_{d,e}(\bar z)^*\delta}
{sU_{d,e}(\bar z)^*\delta}.
\tag{5}
$$

Consequently the exact added penalty in the reflected congruence is

$$
\boxed{
\Delta_{\mathrm{src}}(z)
=\varepsilon_zK_0^*
+K_0\varepsilon_{\bar z}^*
+\varepsilon_z\varepsilon_{\bar z}^*.
}
\tag{6}
$$

No term of (6) is deleted. In particular its last term contains the full fast source square and all retained/fast cross entries. Formula (5) never differentiates \(\delta\).

## Weighted extraction and compactness

The arbitrary-physical-form estimate in [inherited penalty comparison](su4-inherited-penalty-comparison.md), equation (11), specializes to the child section with its complete spectator. After all actual scalar placements and the finite-leaf tails are retained, the normalized geometric part satisfies

$$
\|\delta_{\mathrm g}^*v\|_{r\asymp R}
\le C\left(
R^{-3/2}\|v\|_{r\asymp R}^{+}
+R^{-2}\|v\|_{\mathcal V_c(r\asymp R)}^{+}
\right).
\tag{7}
$$

The superscript indicates a fixed padded annulus, with the existing off-diagonal tails added in the annular sum. The complete physical form appears on the right. This is not an estimate obtained by differentiating a small coordinate pullback.

An unmatched original coarse-radius amplitude has the weaker assigned order two,

$$
\|\delta_{\mathrm{amp}}^*v\|_{r\asymp R}
\le CR^{-2}\|v\|_{\mathcal V_c(r\asymp R)}^{+}.
\tag{8}
$$

Finite leaf moments control its \(B^2\) coefficients. Equations (7)–(8) give the weighted maps

$$
\delta_{\mathrm g}^*:\mathcal V_{c,a}\to\mathscr S_{a+3/2},
\qquad
\delta_{\mathrm{amp}}^*:\mathcal V_{c,a}\to\mathscr S_{a+2}.
\tag{9}
$$

The genuine finite physical source core is bounded separately. The whole fine plateau construction is needed here: a nominally small child error cannot be given the total radius weight on an unrelated deep coarse region.

Taking \(a=-1\) proves a positive source weight. Moreover, for every

$$
0\le\beta<\frac12,
\tag{10}
$$

the map \(\delta^*:\mathcal V_{c,-1}\to\mathscr S_\beta\) is compact. Its exterior norm is bounded by
\[
CR^{-(1/2-\beta)}
+CR^{-(1-\beta)}
\]
for the geometric and amplitude parts respectively. For the amplitude alone one may take any \(\beta<1\).

On a bounded total-radius region, the actual section and its cut counterpart are bounded Hilbert extractions. Their physical input has bounded \(x,y,B\) and fast coordinates, or has the explicitly controlled finite-leaf tails. Local physical Rellich compactness therefore makes their restriction from the form graph compact into the source Hilbert space. This supplies the local compactness missing from an exterior decay estimate alone. It does not use an outer cutoff to compactify an unrestricted child variable.

The exact adjoint of (5) is especially useful:

$$
\boxed{
\varepsilon_{\bar z}^*
=-\delta^*\,\pi_c\mathcal W_e(z).
}
\tag{11}
$$

The extension note proves the weighted physical form bounds for \(\mathcal W_e(z)\). Its coarse component maps \(\mathscr X\) boundedly into \(\mathcal V_{c,-1}\): the contribution of the unweighted massive slot is stronger than this requirement. Combining (9)–(11) gives

$$
\boxed{
\varepsilon_{\bar z}^*:\mathscr X\to\mathscr S_\beta
\ \text{compact},\qquad
\varepsilon_z:\mathscr S_{-\beta}\to\mathscr Y
\ \text{compact},
\quad 0\le\beta<\tfrac12.
}
\tag{12}
$$

The second statement is the actual reflected form adjoint of the first. The families are norm continuous on each selected side because the dressing uses one gapped fast inverse and the remaining column is fixed. The bound at \(\beta=1/2\) follows from (9); compactness at that saturated endpoint is not claimed.

No fine energy factor is needed for this weighted Hilbert-source statement. It does not assert that \(\varepsilon_{\bar z}^*u\) lies in the fine first form graph. That stronger assertion would require an additional derivative estimate.

## Compact coupled penalty

Since \(K_0:\mathscr S\to\mathscr Y\) and \(K_0^*:\mathscr X\to\mathscr S\) are bounded, (12) at \(\beta=0\) gives

$$
\boxed{
\Delta_{\mathrm{src}}(z):
\mathscr X\longrightarrow\mathscr Y
\quad\text{compact and norm continuous}.
}
\tag{13}
$$

Thus \(\mathcal R_0(z)\Delta_{\mathrm{src}}(z)\) is a compact perturbation in the selected coefficient equation. Strong continuity of the uniformly bounded selected inverse, together with the compact image and reflected continuity, gives the corresponding norm-continuous compact family.

The reason an order-two amplitude suffices is explicit in (2) and (6). Each linear term has one massive endpoint, which has an unweighted form norm. The discrepancy therefore pays one critical coarse weight, not two. The quadratic term contains two actual discrepancy factors. An assertion \(2>2\) is neither made nor needed.

The stronger statement (12) is available to a subsequent kernel bootstrap: a critical field produces a source coordinate with any fixed positive weight below \(1/2\). This is a genuine improvement, but compactness and that Hilbert-source gain alone do not prove an unweighted physical eigenvector or the full radiation-free division statement.

## Exact source metric

There is also an explicit source realization retaining every cross Gram. Put

$$
\mathcal B_z=[K_0,\varepsilon_z],\qquad
\mathcal J=
\begin{pmatrix}0&1\\1&1\end{pmatrix},
\qquad
\mathcal J^{-1}=
\begin{pmatrix}-1&1\\1&0\end{pmatrix}.
\tag{14}
$$

Then \(\Delta_{\mathrm{src}}=\mathcal B_z\mathcal J\mathcal B_{\bar z}^*\) exactly. Its reflected source equation has coefficient

$$
\mathcal S_\delta(z)
=\mathcal J^{-1}
+\mathcal B_{\bar z}^*\mathcal R_0(z)\mathcal B_z
=
\begin{pmatrix}
G_0-1&1+B\\
1+C&D
\end{pmatrix},
\tag{15}
$$

where

$$
B=K_0^*\mathcal R_0\varepsilon_z,\quad
C=\varepsilon_{\bar z}^*\mathcal R_0K_0,\quad
D=\varepsilon_{\bar z}^*\mathcal R_0\varepsilon_z.
\tag{16}
$$

All three entries in (16) are compact and norm continuous. The noncompact part has the exact bounded inverse

$$
\boxed{
\begin{pmatrix}G_0-1&1\\1&0\end{pmatrix}^{-1}
=
\begin{pmatrix}0&1\\1&1-G_0\end{pmatrix}.
}
\tag{17}
$$

No inverse of \(G_0\), no gap in a full Gram, and no smallness of the original angle is used. Equations (15)–(17) give an identity-plus-compact Fredholm family of index zero. If \(G_0\) is only strongly continuous at a critical opening, its explicit inverse in (17) is still uniformly strongly continuous; multiplication by the compact remainder gives the required norm-continuous normalized Fredholm family.

On a local window with a finite principal kernel, apply this algebra to the whole bordered inverse
\[
\begin{pmatrix}
\mathcal P_0-z&E_+\\
E_-&0
\end{pmatrix}^{-1}.
\]
Extend \(\mathcal B_z\) by zero in the finite border output. The source perturbation then changes only the physical upper-left operator block; the same Woodbury and Fredholm identities apply to the complete bordered matrix. Every border coordinate and its reconstruction remain present. The resulting finite Schur matrix must still be read when deciding whether the unbordered operator has a kernel. Formula (17) does not discard that finite obstruction.

## Genuine fast source metric

The same conclusion can be read after the actual full-fast elimination of [interface fast factorization](su4-interface-fast-factorization.md). In its notation,

$$
d=Q_{\mathrm f}\delta,\qquad
a_z=U_{\mathrm f}^*\delta+V(\bar z)^*d,
\qquad
h_z=\binom{-sC_e-a_z}{cC_e}.
\tag{18}
$$

Here \(Q_{\mathrm f}\) is the genuine full fast complement before point restriction. On its admitted exterior realization,

$$
\boxed{
M_d(z)=1+d^*R_{\mathrm f}(z)d,\qquad
\mathscr S_{\mathrm{pen}}(z)=h_zM_d(z)^{-1}h_{\bar z}^*.
}
\tag{19}
$$

Equation (19), including all source cross entries, is kept exactly. The resolvent identity is

$$
M_d^{-1}-1
=-d^*(H_{Q_{\mathrm f}}-z+dd^*)^{-1}d.
\tag{20}
$$

The full-fast gap controls the inverse in (20). The actual extraction estimate, local Rellich argument and its tails make the resulting source correction compact on the admitted source space; its reflected norm continuity follows from the gapped inverse. It is not replaced by zero. At a real parameter below the fast gap, \(M_d\ge1\); the reflected nonreal identity uses the exact inverse of the positive fast block. No gap on the complement of a finite child eigenspace is invoked.

Keeping (6) before elimination and keeping (19) after elimination are algebraically equivalent ways to retain the same full fast penalty and cross Gram. The first is convenient for the mixed compactness proof; the second displays the finite row-index source metric. The center source spaces themselves remain infinite dimensional.

## Differential source under the congruence

The \(F_e\) terms from the asymmetric dressed identity are separate from (6). Their actual \(5/2\) estimate after fixed fine energy factors is preserved by the weighted form-bounded factors in \(\mathcal W_e\). For example, with
\[
\Lambda=(bU_e^*,-s),\qquad
\mathcal F_z=\binom{F_e(z)}0,
\]
the exact differential remainder can be written

$$
\mathcal E_F(z)
=\mathcal F_z\Lambda
+\Lambda^*\mathcal F_{\bar z}^*
+\Lambda^*U_{d,e}(\bar z)^*F_e(z)\Lambda.
\tag{21}
$$

The equality \(U_{d,e}(\bar z)^*F_e(z)=F_e(\bar z)^*U_{d,e}(z)\), obtained by reflecting the asymmetric form identity, accounts for the reflected lower-left entry. Every factor in (21) retains its displayed order.

In the energy-localized comparison, \(\Lambda\) sends a critical field into the fine graph with weight \(-1\). The \(5/2\) source therefore reaches weight \(3/2\), leaving a strict \(1/2\) margin over the coarse critical data weight. Fixed fine energy factors supply local compactness, while the exterior margin and radial tails supply compactness at infinity. Multiplying by the other form-bounded factors in (21) does not consume that margin.

This statement concerns the actual accepted energy-factor placements. It does not commute a factor through \(\Lambda\) or claim an unfiltered \(5/2\) estimate. The global off-energy source identity and its separate unfiltered output weight one are those of [whole fine leaf extension](su4-whole-fine-leaf-extension.md), equations (19e)–(19k). When used in the selected source comparison, its off-energy free leg is the compact graph map of [conic Born comparison](su4-conic-born-comparison.md), equations (17)–(19). Those blocks remain in their regular realization. The present discrepancy argument adds no derivative of \(\delta\) and needs no additional high-frequency assertion about it.

## Original physical partition

There is a useful sharper aggregate cancellation, but it is not needed for (13). Let \(\chi_a\) be the original complete physical squared partition, including regular, coercive and core terminals. In a \(31\) chart pull the original child partition back by its actual child-base map:
\[
\widehat\eta_{ab}(X)=\eta_{ab}(\pi_a(X)).
\]
For a fixed surviving compact pair \(\ell\), put

$$
m_{a\ell}=
\begin{cases}
\sum_{b\to\ell}\widehat\eta_{ab}^{\,2},&a\text{ is }31,\\
1,&a\text{ is }22\text{ or }211\text{ containing }\ell,\\
0,&a\text{ does not carry }\ell.
\end{cases}
\tag{22}
$$

The actual path multipliers are \(\Theta_{ab}=\chi_a\widehat\eta_{ab}\) for nested paths and \(\Theta_a=\chi_a\) for direct paths. The original partition in [inherited penalty comparison](su4-inherited-penalty-comparison.md), equation (4), gives exactly

$$
\boxed{
\sum_{p\to\ell}\Theta_p^2=1-D_\ell,\qquad
D_\ell=\sum_a\chi_a^2(1-m_{a\ell})\ge0.
}
\tag{23}
$$

The deficit is an actual omitted-terminal sum. Finite reference columns \(W_3,W_4\) remain separate source columns and do not fill it as scalar weights. Frame refinement and squared source subdivision preserve (23) when all siblings are retained.

For the unchanged common-center weights \(w_p\), their physical lifts \(w_p^0\), and \(\delta_p=\Theta_p-w_p^0\), the exact amplitude identity is

$$
\boxed{
R_{\mathrm{amp}}
=\sum_p\delta_pI_0w_p
=-\frac12\left(D_\ell+\sum_p\delta_p^2\right)I_0.
}
\tag{24}
$$

Its retained matrix is \(I_0^*R_{\mathrm{amp}}\), with every eigenspace cross entry retained. Writing \(W_p=I_p-I_0\), the complete coherent-column identity is

$$
\begin{aligned}
A_{\mathrm{act}}-I_{\mathrm{coh}}
={}&\sum_p\delta_pW_pw_p\\
&+\sum_p(w_p^0I_p-I_pw_p)w_p\\
&-\frac12\left(D_\ell+\sum_p\delta_p^2\right)I_0.
\end{aligned}
\tag{25}
$$

On an original physical fine collar with fixed normalized center separation, \(D_\ell I_0\) has every prescribed inverse-power bound. An incompatible or breaking-pair terminal forces a large retained child; a coercive terminal forces a child scale at least of order \(R^{1/2}\) or a remote fast coordinate; an inner core terminal is absent at the separated child scale. The positive leaf is Schwartz and the actual fast profile has its Gaussian tails. The original radius amplitude in \(\delta_p\) has order two with finite child moments. Hence the terms in (25) have gains \(7/2\), \(3\), and \(4\) plus rapid tails, respectively, after the fixed energy factors. This recovers the aggregate gain-three source comparison without changing an original weight.

The scalar deficit is not identically zero globally. For example, take a fine block-diagonal point with \(|C_R|\asymp R\), \(Z=0\), and \(B_R=R^{1/2}B_0\) for a noncommuting SU(2) tuple. It remains inside the relative fine cone, while \(V(B_R)/|C_R+B_R|^2\) approaches a positive constant. Choosing \(B_0\) inside the original coercive gate gives a nonzero omitted coercive weight, and hence \(D_\ell>0\). Its rapid action on a fixed positive leaf does not make the scalar identity exact.

Finally, (25) improves the complete coherent sum, not an individual interface \(\delta\) before that sum. Nor does the physical fine-collar tail argument follow from the continued abstract condition \(|x|\ge\delta|y|\) alone: a different fine-center collision may require another principal row. Such a missing-path term remains explicit. Throughout, the source Gram is the exact matrix
\[
\Gamma_{pq}=\gamma I_p^*\Theta_p\Theta_q I_q,
\qquad
\Gamma_{\mathrm{rotated}}=O(w)^*\Gamma O(w),
\]
including every coherent/mismatch and inter-path entry.

The new conclusion needed by the actual coupled Fredholm construction is (13), or equivalently (15)–(17): an unmatched order-two amplitude is already compact in the correct mixed realization. The optional aggregate cancellation (25) strengthens it where the original physical path family is complete. Kernel regularity and the final exact reflected optical return remain separate obligations.
