# SU(4) deep child return source

Date: 2026-10-20. Batch: 062. Status: an exact deep-$31$ row identity for the actual active reference, retaining every dressed Gram entry; the complete-child extension of the exterior fast source; and its correctly placed energy-filtered compact form. The raw conic cutoff source and its mixed return terms remain part of the interface matching problem. No inner asymptotic map is differentiated. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

The inputs are the [binary exterior fast construction](su4-positive-threshold-resolvent.md), the [coisometric active return](su4-coisometric-return-reduction.md), the [conic compactness module](su4-conic-return-compactness.md), and the now closed [selected nested product inverse](su4-nested-inner-energy-return.md). Their roles below are distinct: the fast construction supplies the physical source, the exact coordinate algebra preserves the penalty, and the product inverse selects the complete-child boundary.

## Actual active reference

Let

$$
K_A=H_4+AA^*,\qquad
R_A(z)=(K_A-z)^{-1},\qquad
M_A(z)=1-A^*R_A(z)A.
\tag{1}
$$

Here $A$ is the actual active source after any already justified mismatch or genuine fast-coordinate elimination. It contains all surviving coarse defect columns, complete child sources, persistent child probes, and the finite parent border. No Gram entry is omitted.

Choose the actual deep-$31$ coordinate inclusion $q$ and write

$$
Aq=IC,\qquad
C=\mathcal J_3\otimes1_y,\qquad
L_0=H_3+T_y,\qquad
B=L_0+CC^*=h_3+T_y.
\tag{2}
$$

The child map $\mathcal J_3$ contains its complete proper source and its finite $W_3$ column. The spectator identity is retained. The same formulas apply to an actual coherently transported column satisfying the exact equality $Aq=IC$.

The source identity below is an identity for the original $H_4$. Changing the reference from an earlier $K$ to the exact $K_A$ in (1) therefore does not subtract a new penalty term from that source.

## Exterior dressing with the complete child

Let $J_0$ be the actual exterior fast-vacuum embedding before its relative-cone cutoff, and let

$$
I=J_0\chi,
\tag{3}
$$

with the original physical cutoff, density, fast normalization, and frame factors retained. The support of $\chi$ lies in a padded $31$ cone
$\beta\le c\langle y\rangle$.
Write $r=\langle y\rangle$ and
$\mathcal V=D((L_0+1)^{1/2})$.

The fast-only dressed column $D(z)$ obeys the asymmetric identity

$$
\boxed{
(H_4-z)D(z)=I(L_0-z)+F(z),\qquad
F(z)=F_{\rm fast}(z)+G_\chi,\qquad
G_\chi=J_0[L_0,\chi].
}
\tag{4}
$$

Its exact fast orthogonality gives

$$
\gamma:=I^*D(z)=D(\bar z)^*I=I^*I.
\tag{5}
$$

In a single normalized scalar chart $\gamma=\chi^2$; in the assembled family it is the actual cut Gram. It is not replaced by one.

The mixed Schur calculation in the binary construction extends to every interior slow vector $\chi f$, with $f\in\mathcal V$. The estimates used there are

$$
\begin{aligned}
\|(A_f-S)u\|&\le CR^{-3}m(u)+CR^{-5/2}\|u\|,\\
\|B_fu\|&\le CR^{-3/2}m(u)+CR^{-1}\|u\|,\\
\|U_fw\|&\le C(R^{-3/2}\|Q_4w\|+R^{-1}\|w\|),
\end{aligned}
\tag{6}
$$

where $m(u)=\|(L_0+1)^{1/2}u\|$. All child variables are present in these bounds. The only additional property used for the dressed input in the boundary-defect estimate is interior support relative to the larger fast tube. A padded $\chi f$ has that property and satisfies $m(\chi f)\le Cm(f)$. No finite child spectral projection is needed at this step.

The same mixed pairing therefore gives an annular $R^{-5/2}$ bound on the complete slow graph. Using the one exterior fast inverse, its separated radial estimates, and the retained transverse and fixed inner sources yields

$$
\boxed{
F_{\rm fast}(z):\mathcal V_b^{\rm out}
\longrightarrow\mathcal Y_{b+5/2},
\qquad
D(z):\mathcal V_b^{\rm out}\longrightarrow\mathcal D_b,
}
\tag{7}
$$

for every fixed admitted finite weight interval. Here
$\mathcal V_b^{\rm out}=\{f:r^bf\in\mathcal V\}$,
$\mathcal D_b=\{u:\rho^bu\in D(Q_4)\}$, and
$\mathcal Y_b=(\mathcal D_{-b})^*$.
The physical radius is comparable with $r$ on the retained cut tube.

The whole child Hamiltonian remains in $L_0$. If an inner child scale is $L\ll R$, no inner $L^{-5/2}$ remainder occurs in (7), because no inner dressing or child asymptotic expansion was performed.

The separate geometric source has only

$$
G_\chi:\mathcal V\longrightarrow\mathcal Y
\quad\text{with annular size }O(R^{-1}).
\tag{8}
$$

It is not included in the gain asserted in (7). Replacing (4) by an ordinary intertwiner would add
$(I-D(z))(L_0-z)$;
the fast response gives no $5/2$ estimate for that added operator. The asymmetric placement in (4) is essential.

## Exact row identity

Put

$$
R_0(z)=(L_0-z)^{-1},\qquad
R_B(z)=(B-z)^{-1},\qquad
M_3(z)=1-C^*R_B(z)C,
\tag{9}
$$

and define the full dressed Gram discrepancy

$$
\mathcal G_D(z)=A^*D(z)-qC^*.
\tag{10}
$$

Using $Aq=IC$ and (4) gives the exact physical identity

$$
(K_A-z)D(z)
=I(B-z)+F(z)+A\mathcal G_D(z).
\tag{11}
$$

In particular the entire penalty comparison is retained through $A\mathcal G_D$. It is not assigned a fictitious $5/2$ decay rate.

Multiply (11) by the two resolvents in their natural nonreal domains. One obtains

$$
\boxed{
M_A(z)\bigl[q+\mathcal G_D(z)R_B(z)C\bigr]
=qM_3(z)+A^*R_A(z)F(z)R_B(z)C.
}
\tag{12}
$$

The complete child identity

$$
M_3(z)^{-1}=1+C^*R_0(z)C,\qquad
R_B(z)C\,M_3(z)^{-1}=R_0(z)C
\tag{13}
$$

includes the whole child continuum and the non-eigenvector $W_3$ column. Its selected boundary realization is the one already established in the nested energy-return note. Combining (12) and (13) gives

$$
\boxed{
M_A(z)\,T_{31}(z)
=q+A^*R_A(z)F(z)R_0(z)C,
\qquad
T_{31}(z)=q+A^*D(z)R_0(z)C.
}
\tag{14}
$$

The corresponding physical reconstruction is

$$
\boxed{
R_A(z)A\,T_{31}(z)
=D(z)R_0(z)C-R_A(z)F(z)R_0(z)C.
}
\tag{15}
$$

These are exact nonreal identities. The factor $R_0C$ first maps an arbitrary source vector into the complete slow operator domain, so that the dressing acts on its required graph. Neither $[H_3,C]$ nor an inner-section derivative appears.

At a selected boundary, the product inverse maps a positively weighted source to a negatively weighted response. Thus (14) does not by itself define $T_{31}^\pm$ as a bounded operator on $X_{-s}^{\rm out}$: an arbitrary input in that space cannot be fed into $R_0^\pm C$. Boundary uses of (14) must retain an admitted positively weighted forcing or an explicitly selected product range. This domain restriction is separate from the filtered compact forms proved below.

The same-row entry in (10) is

$$
q^*\mathcal G_D=C^*(\gamma-1),
\tag{16}
$$

while every other active row contributes its actual entry $A_{\rm other}^*D$. Thus (14) is a row identity for the full active return, not a diagonal approximation to that return. On an ideal isometric isolated product, $T_{31}$ reduces to the complete child return inverse; its extra actual Gram entries are the geometric data needed for global assembly.

Equations (11)--(15) also explain why one must not introduce an artificial source
$F-\Delta\Delta^*D$
after a genuine fast column $\Delta$ has been eliminated from the reference. The reference in (1) is inserted only after the original-$H_4$ identity (4); its actual full Gram contribution cancels through $M_A$ exactly.

There is also an exact version when a coherent construction has a base-column mismatch. Suppose

$$
(H_4-z)D=I_0(L_0-z)+F,\qquad
Aq=I_0C+\Delta.
\tag{15a}
$$

Keeping $T=q+A^*DR_0C$ gives

$$
\boxed{
\begin{aligned}
M_AT&=q-A^*R_A\Delta+A^*R_AF R_0C,\\
R_AAT&=DR_0C+R_A\Delta-R_AF R_0C.
\end{aligned}
}
\tag{15b}
$$

Indeed $(K_A-z)DR_0C=AT-\Delta+FR_0C$. This cancellation is made on the nonreal operator domain before passing to a boundary. It leaves the actual undifferentiated mismatch column $\Delta$; no boundary estimate for $\Delta(L_0-z)$ is needed. Applying an existing mismatch elimination still requires the actual weighted estimate for $\Delta$. The identity does not supply that estimate or assign it the fast $5/2$ gain.

## Reflected Gram identity

For an operator family write $X^\sharp(z)=X(\bar z)^*$. Reflection of (4), together with (5), gives

$$
\boxed{
D^\sharp(z)F(z)-F^\sharp(z)D(z)
=[L_0,\gamma].
}
\tag{17}
$$

This identity retains the differentiated cut Gram. Deleting the scalar cutoff source or setting $\gamma=1$ generally breaks it.

The reflected counterpart of (14) is

$$
T_{31}^\sharp(z)M_A(z)
=q^*+C^*R_0(z)F^\sharp(z)R_A(z)A.
\tag{18}
$$

An exact two-sided form consequence is

$$
\boxed{
\begin{aligned}
T_{31}^\sharp M_A T_{31}
=1+C^*R_0\bigl[
&\gamma(L_0-z)+D^\sharp F\\
&-F^\sharp R_A F
\bigr]R_0C.
\end{aligned}
}
\tag{19}
$$

The local form in the first line equals $D^\sharp(H_4-z)D$. Its reflected symmetry follows precisely from (17). All expressions are first taken on the nonreal graph core; (19) is not an assertion that arbitrary products of boundary resolvents act on a negatively weighted space.

The cross-row version has the actual $D_i^\sharp I_j$ and $D_i^\sharp F_j$ in place of the displayed diagonal Gram and source. It is these entries, rather than an independently normalized family of cut coordinates, that must be transported by the common fine frame.

## Correct filtered fast placement

Let $b=h_3=H_3+CC^*$. Choose the smooth physical child factor $\eta(b)$ of the nested energy split and a smooth compact exterior kinetic factor $\kappa(T_y)$ for the admitted exterior energy. Put

$$
\Phi=\eta(b)\kappa(T_y).
\tag{20}
$$

The factors commute with one another. No commutation of $\eta(b)$ with $H_3$ or $C$ is used. At every fixed outer weight,

$$
\boxed{
r^{-a}\Phi r^a:
\mathscr H_3\otimes L^2_y
\longrightarrow D(H_3+T_y)
\quad\text{bounded}.
}
\tag{21}
$$

Indeed $H_3\eta(b)=b\eta(b)-CC^*\eta(b)$ is bounded, and the weighted outer kernel of $\kappa(T_y)$, with its first two derivatives, is rapidly decreasing. This is the complete-child smoothing needed for compactness.

Take a padded cone multiplier $\chi_p$ equal to one near the complete support of $\chi$ and its derivatives. The actual column construction gives
$D=D\chi_p$ and $F_{\rm fast}=F_{\rm fast}\chi_p$.
Consequently the slow form

$$
Q_{\rm fast}(z)=D^\sharp(z)F_{\rm fast}(z)
\tag{22}
$$

is supported in that cone in both form slots. Equations (7) and the single-fast-inverse separated estimates give its $5/2$ form gain and the corresponding summable radial block estimates. It therefore has the conic realization

$$
Q_{\rm fast}=M^*\mathcal B_{\rm fast}M,\qquad
M=r^{-5/4}\chi_p,\qquad
\mathcal B_{\rm fast}:\mathcal V\to\mathcal V^*
\ \text{bounded},
\tag{23}
$$

or the equivalent bounded-overlap dyadic realization. This uses the complete slow form graph, with bounded equivalence to that of $b+T_y$.

The resulting filtered coordinate form has the exact placement

$$
\mathcal E_{\rm fast}
=C^*\Phi\,Q_{\rm fast}\,\Phi C.
\tag{24}
$$

For $1<s<5/4$,

$$
\boxed{
r^s\mathcal E_{\rm fast}r^s
=K_s^*\mathcal B_{\rm fast}K_s,\qquad
K_s=r^{-5/4}\chi_p\Phi Cr^s:
\mathscr C_3\otimes L^2_y\to\mathcal V
\ \text{compact}.
}
\tag{25}
$$

To see the compact factor, write it as
$r^{-(5/4-s)}\chi_p(r^{-s}\Phi r^s)C$.
Equation (21) gives local $H^2$ control. The output cone gives bounded child radius after an outer-radius truncation, and local Rellich compactness gives a compact map into the complete form graph. The exterior tail is $O(R^{-(5/4-s)})$.

The order in (24)--(25) matters. The cone acts after $\Phi C$. No cone support is assigned to the nonlocal spectral factor, no child moment is required of a general vector in the range of $C$, and $W_3$ remains in that full source column.

This is the actual compactness of the indicated filtered fast form. It is not permission to commute the filters through the raw interface or through the original product inverse without an exact identity.

## Fast quadratic source

Choose additionally a regular-reference weight $1/2<t<1$. The same cone and smoothing argument, now using the one-sided source estimate (7), gives

$$
F_{\rm fast}(z)\Phi C:
X_{-s}^{\rm out}\longrightarrow\mathcal Y_t
\quad\text{compact},
\qquad s+t<\frac52.
\tag{26}
$$

On the far near-diagonal part its norm is $O(R^{s+t-5/2})$. Separated radial blocks have the already retained faster decay. On a fixed input region the cone and (21) give compactness into the slow form graph before the bounded source map is applied. These arguments use a single physical fast inverse and apply continuously to its real parameter limit.

The regular reference bound
$R_A^\pm:\mathcal Y_t\to\mathcal D_{-t}$
therefore makes

$$
C^*\Phi F_{\rm fast}^\sharp
R_A^\pm F_{\rm fast}\Phi C:
X_{-s}^{\rm out}\longrightarrow X_s^{\rm out}
\tag{27}
$$

compact and norm continuous. This is the genuine fast quadratic part of the last line in (19).

## Surviving interface

The exact source in (14), (15), and (19) remains
$F=F_{\rm fast}+G_\chi$.
The raw term $G_\chi=J_0[L_0,\chi]$ has one exterior inverse power, and its reflected local form contains the commutator in (17). Neither the complete child inverse nor the physical child energy split improves that power.

In particular (26) does not apply to $G_\chi$. Before a common-frame cancellation or an explicit matched-principal realization, the mixed terms

$$
F_{\rm fast}^\sharp R_A G_\chi,\qquad
G_\chi^\sharp R_A F_{\rm fast},
\qquad
G_\chi^\sharp R_A G_\chi
\tag{28}
$$

cannot be assigned the boundary spaces used in (27) merely by power counting one good fast source. The conic zero-speed model in the compactness note already shows why an unmatched cutoff commutator is not a compact boundary remainder.

On a comparable-scale refinement, a coherent common Hamiltonian column can cancel the common commutator and replace the remaining source by
$(I_j-I_*)[L,w_j]$,
whose arbitrary-form extraction gain $R^{-3/2}$ combines with the derivative $R^{-1}$ to give $R^{-5/2}$. That is the fine-interface construction's required input. On a deep region with inner scale $L\ll R$, equations (2)--(15) instead retain the exact child dynamics and never create an inner remainder requiring conversion to an outer weight.

The remaining global task is therefore specific: realize the coherent fine/coarse-defect principal with its actual full dressed Gram, so that the raw $G_\chi$ in (4) is cancelled or retained inside that principal, including the mixed terms (28). Once that step supplies its admitted boundary identity, the actual deep fast contribution already has the filtered conic compact form (25) and the quadratic source bound (27). No additional child eigenvalue expansion, inner asymptotic derivative, or finite-dimensional replacement of the child continuum is needed.
