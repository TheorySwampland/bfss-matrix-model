# SU(4) coherent regular response

Date: 2026-10-20. Batch: 068. Status: an exact completion of one global physical regular response through the full fast block, with a weighted estimate for its inhomogeneous coherence term and the actual source metric. After a positive improvement of the opening weight, the slow connection applied to this term is a compact admissible regular-reference source. The construction does not identify independently propagated child responses with that global response or establish the initial threshold comparison. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Actual reference lift

Use the original physical partition and closed covariant lift of [physical partition Feshbach assembly](su4-physical-partition-feshbach.md). In particular,

$$
U=\mathsf U_\chi,\qquad C=UU^*,\qquad
P=\mathsf P,\qquad Q=1-P,
\qquad U^*U=1.
\tag{1}
$$

Here \(C\) is the physical coherence projection, whereas \(P\) retains the complete child through the actual exterior fast vacuum. They need not commute. The full physical core is retained in \(P\), and the exterior coercive rows are retained in \(Q\).

Keep the exact active physical source \(A\), including its complete deep children, persistent child probes, complete two-pair spectator, original double-leaf count, compact mismatch columns, and finite parent border. Set

$$
K_A=H_4+AA^*,\qquad
A_\chi=UA,\qquad
a=PA_\chi,\qquad d=QA_\chi.
\tag{2}
$$

The source penalty is coherent:
\[
(1-C)A_\chi=0,\qquad A_\chi^*A_\chi=A^*A.
\]
Thus

$$
\mathbb K_\chi=\mathbb H_\chi+A_\chi A_\chi^*
\simeq K_A\oplus H_\perp,\qquad H_\perp\ge\gamma>M+1.
\tag{3}
$$

In the decomposition \(P\oplus Q\), write

$$
\mathbb K_\chi-z=
\begin{pmatrix}
A_0(z)+aa^*&B_A\\
B_A^*&D_{\rm f}+dd^*-z
\end{pmatrix},
\qquad B_A=B+ad^*.
\tag{4}
$$

The notation \(A_0(z)\) denotes the unperturbed slow block and is unrelated to the source \(A\). Put

$$
R_Q^A(z)=(D_{\rm f}+dd^*-z)^{-1},\qquad
\mathcal D_A(z)=
\binom{1}{-R_Q^A(z)B_A^*},
\tag{5}
$$

and let \(\mathcal S_A(z)\) be the corresponding Schur complement. All these entries are maps on the actual minimal row form domains or their duals. The fast inverse is one global inverse; no row cross entry is suppressed.

The scalar partition current already cancels in the full physical charge identity
\[
\mathcal Q_\chi U=UQ_4.
\]
Consequently it cancels for a physical response whether or not that response contains radiation from a complete child continuum. This assertion concerns one physical response; it does not make independently chosen child responses equal.

## Inhomogeneous coherence

Initially take nonreal \(z\) and an admitted physical source \(\Phi\). Define

$$
u=G_A(z)\Phi,\qquad G_A(z)=(K_A-z)^{-1},
\qquad v=Uu,\qquad f=Pv.
\tag{6}
$$

Its fast equation is
\[
B_A^*f+(D_{\rm f}+dd^*-z)Qv=QU\Phi.
\]
Solving only this gapped equation gives

$$
\boxed{
v=\mathcal D_A(z)f+
Q R_Q^A(z)Q U\Phi.
}
\tag{7}
$$

The response \(v\) is exactly coherent, \(Cv=v\). Hence the homogeneous dressed reconstruction has the explicit inhomogeneous constraint

$$
\boxed{
(1-C)\mathcal D_A(z)f=-\mathcal C_A(z)\Phi,
\qquad
\mathcal C_A(z)=(1-C)Q R_Q^A(z)Q U.
}
\tag{8}
$$

The correction on the right is genuinely fast-resolved before \(1-C\) is applied. Its output need not lie in \(Q\mathscr H\), since \(C\) and \(Q\) do not commute. No fast gap is assigned to that output.

Equations (7)–(8) also hold at an established selected boundary on its actual source domain, by the continuity of the physical reference and the holomorphic gapped inverse. They do not define \(G_A^\pm\Phi\) for an arbitrary negatively weighted \(\Phi\).

## Sharp fast weight

Write \(\mathscr V_b\) for the weighted physical row form graph, \(\mathscr Y_b=(\mathscr V_{-b})^*\), and \(L_b^2\) for the weighted row Hilbert space. Use the admitted diagonal slow weights from the global fast construction; they are equivalent to the physical radial weights on their original padded supports. The physical versions are denoted \(\mathcal D_b,\mathcal Y_b,L_b^2(\mathcal H)\).

For each fixed admitted weight interval, the exterior enlargement in the fast construction gives

$$
q_{\rm f}[w]+\|d^*w\|^2
-\operatorname{Re}z\,\|w\|^2
\ge c\left(
\|w\|_{\mathscr V}^2+\|\rho^{1/2}w\|^2
\right),
\qquad w\in Q\mathscr V.
\tag{9}
$$

Indeed the original full-fast gap controls \(\rho^{1/2}w\), and the covariant form controls the row form graph up to a bounded Hilbert term. The latter term is absorbed after the fixed exterior enlargement. The added form \(\|d^*w\|^2\) is nonnegative.

Use softened weights which commute with \(P\), as in the global fast construction. Their differential commutators and interrow weight discrepancies are absorbed by taking the softening parameter sufficiently large. The actual weighted source maps make the conjugated \(dd^*\), and its difference from \(dd^*\), bounded on the weighted Hilbert space. This additional zeroth-order error is absorbed by the exterior fast gap, increasing the exterior subdivision radius for the fixed weight interval if necessary and retaining its full core sibling. This uses the existing weighted column calculus, including the finite point moments and original scalar placements; unweighted boundedness of an arbitrary nonlocal perturbation would not suffice.

Weighted form inversion of (9) gives

$$
R_Q^A(z):
\mathscr Y_b\longrightarrow
\mathscr V_b\cap L^2_{b+1/2}.
\tag{10}
$$

Reflection of (10) and duality give
\[
R_Q^A(z):L_b^2\longrightarrow\mathscr V_{b+1/2}.
\]
Applying the fast embedding in (9) at that shifted weight then gives

$$
\boxed{
R_Q^A(z):L_b^2\longrightarrow
\mathscr V_{b+1/2}\cap L^2_{b+1}.
}
\tag{11}
$$

These estimates are uniform near the fixed real window. The same argument applies to the unperturbed \(R_{\rm f}\).

The original scalar partition, \(U\), and \(1-C\) preserve the weighted form and Hilbert spaces. Applying those maps after (10)–(11) proves

$$
\boxed{
\begin{aligned}
\mathcal C_A(z)&:\mathcal Y_b
\longrightarrow\mathscr V_b\cap L^2_{b+1/2},\\
\mathcal C_A(z)&:L_b^2(\mathcal H)
\longrightarrow\mathscr V_{b+1/2}\cap L^2_{b+1}.
\end{aligned}
}
\tag{12}
$$

No positive form-to-form weight gain follows from the gap alone. On an annular scalar fiber with \(D_R=R\), the form norm is \(\sqrt R\,|\cdot|\) and its dual norm is \(R^{-1/2}|\cdot|\). The inverse \(R^{-1}\) has constant norm from that form dual to the form graph. Any additional positive radial power makes the norm diverge. Thus replacing the first line of (12) by \(\mathscr V_{b+\varepsilon}\), \(\varepsilon>0\), would require additional information.

## Original source metric

Retain the unperturbed global fast metric and dressed source

$$
M_d(z)=1+d^*R_{\rm f}(z)d,\qquad
j(z)=a-BR_{\rm f}(z)d.
\tag{13}
$$

The exact resolvent identities give

$$
\begin{aligned}
R_Q^A d&=R_{\rm f}dM_d^{-1},\\
M_d^{-1}&=1-d^*R_Q^A d,\\
\mathcal D_A^\sharp A_\chi&=jM_d^{-1},\\
\mathcal S_A&=\mathcal S+jM_d^{-1}j^\sharp.
\end{aligned}
\tag{14}
$$

Here \(X^\sharp(z)=X(\bar z)^*\). These identities use the complete \(d\) and its full matrix inverse. In particular they retain the off-diagonal source Grams between distinct physical paths.

The original cut source maps obey \(A:X_b\to L_b^2(\mathcal H)\), with their weighted adjoints, on the fixed admitted weight interval. Thus \(d:X_b\to L_b^2\) and \(d^*:L_b^2\to X_b\). Equation (11) proves the useful metric estimate

$$
\boxed{
M_d^{-1}-1=-d^*R_Q^A d:
X_b\longrightarrow X_{b+1}.
}
\tag{15}
$$

No unfiltered decay of \(d\) is asserted here. The gain in (15) comes from the fast inverse between its two unchanged endpoints.

For a source \(\Phi=A\xi\), define the always gapped map

$$
T_A(z)=(1-C)Q R_Q^A(z)d
=(1-C)Q R_{\rm f}(z)dM_d(z)^{-1}.
\tag{16}
$$

Its weighted estimate is

$$
\boxed{
T_A(z):X_b\longrightarrow
\mathscr V_{b+1/2}\cap L^2_{b+1}.
}
\tag{17}
$$

This map is defined at real parameters on these weighted spaces independently of whether the corresponding physical reference response is defined on all of \(X_b\). Where that response is admitted, (8) becomes

$$
\boxed{
(1-C)\mathcal D_A
\mathcal S_A^{-1}jM_d^{-1}\xi
=-T_A\xi.
}
\tag{18}
$$

The original return is still exactly
\[
1-A^*G_AA
=M_d^{-1}
-M_d^{-1}j^\sharp\mathcal S_A^{-1}jM_d^{-1}.
\]
There is no new source normalization in (15)–(18).

## Slow connection source

Let \(K_{\Gamma,\mathrm s}\) denote the homogeneous slow part of the charge connection. On the noncoercive exterior comparison supports,
\[
\|K_{\Gamma,\mathrm s}(X)\|\le C\rho^{-1}.
\]
The bounded-gradient fast-cutoff and potential-gate pieces are not included in this assertion; they retain their separate actual coercive-support estimates.

Define the associated second-order connection form by

$$
\begin{aligned}
\mathfrak L_{\Gamma,\mathrm s}(v,w)
={}&\langle Q_{\rm row}v,K_{\Gamma,\mathrm s}w\rangle
+\langle K_{\Gamma,\mathrm s}v,Q_{\rm row}w\rangle\\
&+\langle K_{\Gamma,\mathrm s}v,K_{\Gamma,\mathrm s}w\rangle,
\end{aligned}
\tag{19}
$$

with any other fixed bounded connection terms included in \(Q_{\rm row}\). This is a form definition; it does not require differentiating a propagated child response. The inverse-radius coefficient gives

$$
\mathfrak L_{\Gamma,\mathrm s}:
\mathscr V_c\longrightarrow\mathscr Y_{c+1}.
\tag{20}
$$

Consequently

$$
\boxed{
\mathfrak L_{\Gamma,\mathrm s}T_A:
X_b\longrightarrow\mathscr Y_{b+3/2}.
}
\tag{21}
$$

In particular, if an opening coefficient has already acquired a strictly improved weight
\[
\xi\in X_{-1+\alpha},\qquad \alpha>0,
\]
then

$$
\boxed{
\mathfrak L_{\Gamma,\mathrm s}T_A\xi
\in\mathscr Y_{1/2+\alpha}.
}
\tag{22}
$$

For every \(1/2<t<1/2+\alpha\), the map in (22), viewed into \(\mathscr Y_t\), is compact. Outside radius \(R\), (17) and the coefficient in (19) give the tail norm \(O(R^{t-1/2-\alpha})\). On a fixed physical ball, the row form graph has its usual local \(H^1\) control. The first term in (19) factors through the compact map from that graph into local \(L^2\); the second factors through the compact inclusion of local \(L^2\) into the form dual. The zeroth-order term is easier. Finite rows and padded physical localization preserve this argument.

After the bounded physical projection \(U^*\), (22) is therefore an admissible compact source for the established strict reference \(G_A^\pm:\mathcal Y_t\to\mathcal D_{-t}\). Its family is continuous at the real window because \(T_A\) is gapped and holomorphic.

At the un-improved weight \(b=-1\), this argument reaches only \(\mathscr Y_{1/2}\). The strict reference in use does not admit that endpoint. Thus (22) is a completion estimate after an actual positive weight improvement, not an initial Fredholm construction at the critical opening weight.

## Child compatibility

The precise compatibility issue can be written without suppressing a source. For one actual deep child column use

$$
\begin{aligned}
(H_4-z)D_c&=I_c(L_c-z)+F_c,\\
Aq&=I_cC_3,\qquad
B_c=L_c+C_3C_3^*,\\
G_{D,c}&=A^*D_c-qC_3^*.
\end{aligned}
\tag{23}
$$

These are the complete-child identities of [deep child return source](su4-deep-child-return-source.md). In particular \(F_c\) still contains the original cutoff current until a justified collective cancellation has been made. For an admitted child source \(r\), let \(g=(B_c-z)^{-1}r\). Then

$$
\boxed{
(K_A-z)D_cg
=I_cr+\bigl(F_c+AG_{D,c}\bigr)g.
}
\tag{24}
$$

Accordingly the assertion that \(D_cg\) is a single global reference response has the exact physical source

$$
\Phi_c=I_cr+\bigl(F_c+AG_{D,c}\bigr)g.
\tag{25}
$$

Replacing it by \(I_cr\) alone would delete both the cutoff defect and the full reference Gram defect. Applying (12) to (25) before proving its global source weight would simply restate the unresolved estimate.

For the child Schur reconstruction in [complete child Schur lift](su4-complete-child-schur-lift.md), the residual is
\[
r=B_3c-\sqrt\gamma\,F_{3,y}f.
\]
The finite child column \(B_3\) localizes the child coordinate but supplies no outer \(y\) weight to \(c(y)\). Similarly an inner \(F_{3,y}\) weight becomes a total-radius weight only on its actual comparable collar. Neither fact changes under the isometry \(U\).

For several child rows, the terms in (24) must be summed with their original incidence weights and their actual shared physical source. A common lifted response cancels the partition current exactly before fast restriction. Independently propagated responses leave their difference in that signed sum, as recorded separately in [complete child signed partition current](complete-child-signed-partition-current.md).

The present result supplies the full fast completion and its sharp weighted cost once that common physical response has been identified. The outstanding step is to establish that compatibility, or to keep the remaining response difference inside an explicitly controlled principal operator. No estimate for the individual propagated \(31\) current, no replacement of the complete child by its positive leaf, and no initial selected inverse of \(\mathcal S\) follows from (22).
