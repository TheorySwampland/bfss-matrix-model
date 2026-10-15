# The physical compatible range and its quadratic current

## Result and scope

The complete physical compatible column has a positive range energy form whose transport error has weight $5/2$. Its canonical energy excess is, to that precision, the square of its actual normal canonical-charge residual. The complete connection is used in this identification, including the inherited original connection and its cross terms after a universal auxiliary refinement.

This gives a concrete interpretation of the critical inverse-square connection square. It is already part of the normal energy of the changing compatible range. After that energy is removed by an explicit positive contraction, the remaining form agrees with the physical charge energy in the actual Gram metric. It is not an additional positive mass term.

The construction uses the real physical analysis $F$, smooth physical energy filters, and the actual compatible cutoff $\Pi_a=Fa(H_{\rm phys})^2F^*$. This cutoff is not declared to be a projection. The positive range form uses $2\Pi_a-\Pi_a^2$, whose positivity follows directly from $0\le\Pi_a\le I$. No old-center product projection is substituted for $\Pi_a$.

The Gram metric $F^*F$ and all inherited kernels remain. The result holds before any original sharp stopped-band projection. It does not yet give a coercive comparison with the canonical free-center propagation form, or control the original projected source $PB_0\chi$.

This is a fifty-eighth-batch forward derivation. The entry was reread in full. The accepted [ordered compatible-range estimate](stopped-compatible-range-transport.md), [actual range variation](stopped-canonical-range-variation.md), [forced common charge transport](stopped-common-charge-transport.md), and [universal activity refinement](stopped-refined-transport.md) are inputs without an independent review.

## The complete physical analysis

Let $Q_\alpha$ be the physical supercharges, with $Q_\alpha^2=H_{\rm phys}$ on the physical Hilbert space. Let $T_\alpha$ be the canonical charges on the direct sum of actual retained products. The complete analysis, correction and forward error are

$$
M=F^*F,\qquad D=I-M,\qquad
E_\alpha=(T_\alpha+B_\alpha)F-FQ_\alpha .
\tag{1}
$$

The full core and every stop row are retained, so $F$ is a contraction. The map includes its original scalar columns, fast Gaussian partial integrals, phases, relative coordinates, finite fermion implementations, collars, gates and half-densities. The operators in (1) are not scalar Gram replacements for those kernels.

There is a useful explicit realization that keeps the original inherited connection visible. Let $A$ be the original complete physical analysis, with output canonical charge $T_0$, original full correction $B_0$, and error
$E_0=(T_0+B_0)A-AQ$.
Apply the accepted complete universal activity refinement $H$ to its stopped factors. With zero initial correction for that auxiliary step, write
$E_{\rm aux}=(T+B_{\rm aux})H-HT_0$.
Then

$$
\boxed{
\begin{aligned}
F&=HA,\qquad D_H=I-H^*H,\\
B&=B_{\rm aux}+HB_0H^*,\\
E&=E_{\rm aux}A+HE_0-HB_0D_HA.
\end{aligned}
}
\tag{2}
$$

The last sign is fixed by $H^*H=I-D_H$. The actual suffix capture of $D_HAb$ on a bounded physical module has weight $3/2$; multiplying it by the critical $B_0$ gives a five-halves term. The other terms in (2) have the accepted actual forward estimates. Thus the full physical module estimates apply to this composition.

The inherited entries in $HB_0H^*$ are the original mixed entries, composed with the actual auxiliary partial integrals on both sides. For different retained products this composition still integrates the relative variables against the true Gaussian and phase kernels. No evaluation at zero or identification of distinct phases is made. The total number of nontrivial splits remains bounded by the original rank budget.

The universal activity maps in (2) retain their complete stop and split columns. This construction does not replace an earlier target-gap return $P\kappa_{\rm ang}F_c^*$ or module $F_c\kappa_{\rm ang}P$. Their angular necks and operator orders remain unchanged. All local angular collars already present in $A$ and $H$ also remain.

## Weighted operator accounting

Choose real $a,b\in C_c^\infty(\mathbb R)$, with $0\le a\le1$ and $a=1$ on the nonnegative spectral support of $b$. Write $a,b$ for the corresponding physical energy functions when no ambiguity arises. Put

$$
Z=Fb,\qquad V_\alpha=FQ_\alpha b,\qquad
X_\alpha=T_\alpha Z,\qquad
C_\alpha=B_\alpha Z,\qquad
\varepsilon_\alpha=E_\alpha b.
\tag{3}
$$

All these are bounded operators from the physical input space, including $X_\alpha$, since the complete charge equation gives

$$
\boxed{X_\alpha=V_\alpha-C_\alpha+\varepsilon_\alpha.}
\tag{4}
$$

For compact notation, write $K\in\mathcal R_s$ when its relevant fixed weighted variants satisfy

$$
\|\Omega_{\rm out}^{p+s}K\Omega_{\rm in}^{-p}\|
\le C_p.
\tag{5}
$$

Only the finitely many weights used in the products below are needed. Adjoints have the same order, and composing orders $s,t$ gives order $s+t$. These facts follow by inserting the intermediate radius powers; the adjoint statement uses the variant $p\mapsto-p-s$. Since the radius has a fixed positive floor, a larger order implies each smaller order used here.

The accepted smooth-filter radial localization argument supplies the two-sided variants in (5) for the actual module errors. Before energy filtering, the actual kernels preserve total radius up to the bounded removed fast variables. Smooth physical charge filters have rapid radial off-diagonal decay by finite propagation. The dyadic argument of the fifty-sixth batch therefore applies without changing any kernel. In particular,

$$
\boxed{
F,F^*,a,b,Q_\alpha b\in\mathcal R_0,\qquad
B_\alpha\in\mathcal R_1,\qquad
Db\in\mathcal R_{3/2},\qquad
E_\alpha b\in\mathcal R_{5/2}.
}
\tag{6}
$$

The capture assertion also holds with another smooth compact physical filter in place of $b$. Moreover the complete filtered synthesized connection satisfies

$$
\boxed{
cF^*B_\alpha Fd\in\mathcal R_{5/2}
}
\tag{7}
$$

for the smooth compact physical filters $c,d$ used below. Formula (7) is the physical-root instance of the complete recurrence, initialized at zero at the physical input. In the realization (2), it includes the entire $HB_0H^*$ contribution.

The operator $Q_\alpha b(H_{\rm phys})$ in (6) is a smooth compact charge function. Its weighted boundedness follows from the same wave argument as for $b(H_{\rm phys})$. No boundedness of an unfiltered charge is assumed.

## The exact canonical square

Set $S_\alpha=F^*B_\alpha F$. Expanding (4), with every term retained, gives

$$
\begin{aligned}
X_\alpha^*X_\alpha-V_\alpha^*V_\alpha
={}&C_\alpha^*C_\alpha
-bQ_\alpha S_\alpha b-bS_\alpha Q_\alpha b\\
&+V_\alpha^*\varepsilon_\alpha
 +\varepsilon_\alpha^*V_\alpha\\
&-C_\alpha^*\varepsilon_\alpha
 -\varepsilon_\alpha^*C_\alpha
 +\varepsilon_\alpha^*\varepsilon_\alpha.
\end{aligned}
\tag{8}
$$

All terms other than $C_\alpha^*C_\alpha$ are in $\mathcal R_{5/2}$. For the two terms containing $S_\alpha$, choose a smooth compact $c=1$ on the spectral support of $b$. Then, for example,
$bQ_\alpha S_\alpha b=(Q_\alpha b)(cS_\alpha b)$.
Equations (6)--(7) control this product in its displayed order. The other terms follow directly from (6): $V_\alpha$ has order zero, $C_\alpha$ order one, and $\varepsilon_\alpha$ order $5/2$.

Thus the canonical energy excess has the positive leading square

$$
\boxed{
\frac1{16}\sum_\alpha X_\alpha^*X_\alpha
=\frac1{16}\sum_\alpha bQ_\alpha M Q_\alpha b
+\frac1{16}\sum_\alpha C_\alpha^*C_\alpha
+R_1,\qquad R_1\in\mathcal R_{5/2}.
}
\tag{9}
$$

The complete square in (9) has order two. Its positivity does not identify it as additional physical mass. The next calculation identifies the same square inside the actual normal canonical energy.

## Identification of the normal square

Use the actual compatible cutoff and its positive modification

$$
\boxed{
\Pi_a=Fa^2F^*,\qquad
W_a=2\Pi_a-\Pi_a^2=I-(I-\Pi_a)^2,\qquad
0\le W_a\le I.
}
\tag{10}
$$

The positivity follows because $0\le\Pi_a\le I$. Neither idempotence nor an orthogonal decomposition associated with $\Pi_a$ is assumed. Both $\Pi_a$ and $W_a$ belong to $\mathcal R_0$.

The tangentially cut connection is strong:

$$
J_\alpha:=\Pi_aC_\alpha
=F\bigl(a^2F^*B_\alpha Fb\bigr)
\in\mathcal R_{5/2}.
\tag{11}
$$

This is directly (7), with the actual filters kept on their indicated sides. Define the two residuals

$$
Y_\alpha=(I-\Pi_a)C_\alpha,\qquad
N_\alpha=(I-\Pi_a)X_\alpha.
\tag{12}
$$

They are called residuals rather than orthogonal projections. From $a^2Q_\alpha b=Q_\alpha b$ and $M=I-D$,

$$
(I-\Pi_a)V_\alpha
=FQ_\alpha b-Fa^2M Q_\alpha b
=Fa^2D Q_\alpha b.
\tag{13}
$$

Consequently the full charge equation yields the exact normal relation

$$
\boxed{
N_\alpha=-Y_\alpha+\rho_\alpha,\qquad
\rho_\alpha=Fa^2D Q_\alpha b
 +(I-\Pi_a)E_\alpha b,\qquad
\rho_\alpha\in\mathcal R_{3/2}.
}
\tag{14}
$$

For the first term, insert a smooth compact filter equal to one on the spectral support of $b$ between $D$ and $Q_\alpha b$, then use (6). The second term has the stronger order $5/2$. In particular, no new graph estimate for a full copied complement is needed.

Since $Y_\alpha$ has order one, direct multiplication gives

$$
N_\alpha^*N_\alpha-Y_\alpha^*Y_\alpha
=-Y_\alpha^*\rho_\alpha-\rho_\alpha^*Y_\alpha
 +\rho_\alpha^*\rho_\alpha
\in\mathcal R_{5/2}.
\tag{15}
$$

Also $C_\alpha=Y_\alpha+J_\alpha$, so

$$
C_\alpha^*C_\alpha-Y_\alpha^*Y_\alpha
=Y_\alpha^*J_\alpha+J_\alpha^*Y_\alpha+J_\alpha^*J_\alpha
\in\mathcal R_{7/2}.
\tag{16}
$$

Combining (15)--(16) identifies the inverse-square square in (9):

$$
\boxed{
\frac1{16}\sum_\alpha C_\alpha^*C_\alpha
=\frac1{16}\sum_\alpha N_\alpha^*N_\alpha
+R_2,\qquad R_2\in\mathcal R_{5/2}.
}
\tag{17}
$$

This is an identification using the real physical compatible cutoff, not a calculation in an abstract flat scalar frame. The retained relative variables, all phases and the complete connection enter every term in (11)--(17).

## A positive physical range form

For every output vector in the form domain, (10) gives the exact identity
$\|x\|^2-\|(I-\Pi_a)x\|^2=\langle x,W_ax\rangle$.
Applying it to $X_\alpha u$, then using (9) and (17), proves

$$
\boxed{
\begin{aligned}
\mathcal H_{a,b}
&:=\frac1{16}\sum_\alpha X_\alpha^*W_aX_\alpha
\ \ge0,\\
\mathcal M_b
&:=\frac1{16}\sum_\alpha bQ_\alpha M Q_\alpha b
\ \ge0,\\
\mathcal H_{a,b}&=\mathcal M_b+R,\qquad
R=R^*\in\mathcal R_{5/2},\\
|\langle u,(\mathcal H_{a,b}-\mathcal M_b)u\rangle|
&\le C\|\Omega_{\rm phys}^{-5/4}u\|^2.
\end{aligned}
}
\tag{18}
$$

Both forms in (18) define bounded positive operators on the physical input because of the energy filters. Formula (18) transports an actual canonical range energy to the physical input with its actual Gram metric. It uses the same $\Pi_a,W_a,F$ for all sixteen charges.

The metric must stay. Replacing $M$ by $I$ would produce
$\frac1{16}\sum_\alpha bQ_\alpha DQ_\alpha b$,
which has the established order $3/2$, not $5/2$. Its nonnegativity does not improve that order. It cannot be absorbed into the displayed remainder without a new argument.

For a physical point multiplet $\Psi$ with
$Q_\alpha\Psi=q\Psi\Gamma_\alpha^R$ and $b(q^2)=1$, the right charge acts on the finite multiplet factor. Taking the Hilbert--Schmidt inner product in that factor gives

$$
\boxed{
\frac1{16}\sum_\alpha\|FQ_\alpha\Psi\|_{\rm HS}^2
=q^2\|F\Psi\|_{\rm HS}^2,
\qquad
\frac1{16}\sum_\alpha
\langle T_\alpha F\Psi,W_aT_\alpha F\Psi\rangle_{\rm HS}
=q^2\|F\Psi\|_{\rm HS}^2+\langle\Psi,R\Psi\rangle_{\rm HS}.
}
\tag{19}
$$

The first equality is exact because each right Clifford matrix is unitary. It is not an operator assertion that
$\frac1{16}\sum_\alpha Q_\alpha M Q_\alpha=q^2M$
on an entire point eigenspace. That operator assertion would require commutation that has not been imposed.

There is a separate smooth-filter comparison available if desired. Self-adjointness of the corrected charges gives the exact identity

$$
[Q_\alpha,M]=F^*E_\alpha-E_\alpha^*F.
\tag{20}
$$

With smooth compact filters on both sides, (20) is in $\mathcal R_{5/2}$. Thus the symmetrized physical mass form differs from $\mathcal M_b$ by a strong operator, through
$Q_\alpha M Q_\alpha=\frac12(H_{\rm phys}M+MH_{\rm phys})-\frac12[Q_\alpha,[Q_\alpha,M]]$.
This optional reformulation also keeps $M$; positivity is most transparent in (18).

## The associated radial current

The transported form supplies a precise current comparison on the physical input. Let $m=m(\Omega_{\rm phys})$ be a real smooth scalar multiplier with $|m|\le C\Omega_{\rm phys}$. Initially define both commutators on their common radius-weighted core. Equation (18) implies

$$
\boxed{
i[\mathcal H_{a,b},m]-i[\mathcal M_b,m]
=i[R,m]\in\mathcal R_{3/2}.
}
\tag{21}
$$

Indeed $mR$ loses at most one radius power, and the weighted variant of (5) with parameter lowered by one gives the same estimate for $Rm$. Their difference therefore extends with the asserted three-halves bound. A bounded $m$ instead retains order $5/2$.

Equation (21) is a physical radial commutator current associated with the actual range form. The reference current still contains the exact Gram metric and the physical energy filters. It is not asserted to be an original terminal free-center dilation current, and no positivity of that commutator is inferred merely from positivity of the two energy forms.

## The inherited square and its cross term

For the complete composition (2), the connection acting on the actual physical module is

$$
\boxed{
B Fb
=B_{\rm aux}Fb+HB_0Ab-HB_0D_HAb.
}
\tag{22}
$$

The last term is strong by the actual suffix capture. The first two are individually critical. Their leading square contains all four ordered terms:

$$
\begin{aligned}
&(B_{\rm aux}Fb+HB_0Ab)^*(B_{\rm aux}Fb+HB_0Ab)\\
&\quad=(B_{\rm aux}Fb)^*(B_{\rm aux}Fb)
 +(HB_0Ab)^*(HB_0Ab)\\
&\qquad +(B_{\rm aux}Fb)^*HB_0Ab
 +(HB_0Ab)^*B_{\rm aux}Fb .
\end{aligned}
\tag{23}
$$

The two cross terms need not have a sign and cannot be omitted. Equations (14)--(18) identify the entire square, including (23), with the actual normal canonical energy to the required precision. They do not estimate $B_0$ by deleting its mixed terminal entries or assign a separate positive mass to either piece.

For comparison, a purely auxiliary identity with inherited input correction already shows why a separate new-mass interpretation would fail. For an arbitrary canonical input at that stage,

$$
\begin{aligned}
B_{\rm final}&=B_{\rm aux}+HB_0H^*,\qquad
E_{\rm complete}=E_{\rm aux}-HB_0D_H,\\
TH
&=H(T_0+B_0)-B_{\rm final}H+E_{\rm complete}\\
&=HT_0-B_{\rm aux}H+E_{\rm aux}.
\end{aligned}
\tag{24}
$$

The inherited terms cancel in this map identity because their coefficients are
$HB_0-HB_0(H^*H)-HB_0D_H=0$.
They do not disappear from the forced equation of the input:
$(T_0-q\Gamma^R)\chi=s-B_0\chi$.
In particular, the original source after an original sharp stopped projection is still $P(s-B_0\chi)$ with the full coefficient $\chi$.

The exact inherited polar operator of the preceding batch,
$U^*HB_0H^*U$, is unchanged by the present calculation. Neither (18) nor (24) replaces it by $PB_0P$ or gives it a strong norm in an individual endpoint's center weight.

## Remaining propagation requirement

The positive form (18) is a forward result on the complete physical compatible column. It combines the full critical connection contribution with the actual normal canonical-charge square and leaves a strong remainder. It applies to all original and newly generated retained coordinates through the actual maps; it does not depend on a shared old spectator-center coordinate.

Its limitation is also explicit. The positive factor $W_a$ is a nonlocal compatible-range operator. It has not been shown to commute with the fine-leaf Hamiltonian or with the canonical free-center derivatives, and no lower bound by the canonical stopped-band propagation form has been proved. The residual square removed in (18) is of inverse-square order. It is precisely the size that cannot be discarded in a threshold-uniform propagation argument.

Consequently the new form does not justify inserting an original sharp stopped projection into the unfiltered compatibility identities. The old maps $P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$ keep their angular necks and their original order. The original $PB_0\chi$ question is not closed by a physical-range pairing before that projection.

A useful next step would be a coercive comparison of (18), or its current (21), with the required free-center propagation form while retaining $W_a$ and the actual metric. The full common canonical numerator estimate and the finite-mass point-spectrum conclusion remain open.

## Source use

The derivation uses this unit's accepted [ordered compatible-range theorem](stopped-compatible-range-transport.md), [actual polar range variation](stopped-canonical-range-variation.md), [common canonical source](stopped-common-canonical-source.md), [forced common charge transport](stopped-common-charge-transport.md), [universal activity refinement](stopped-refined-transport.md), and [stopped-band propagation](stopped-band-propagation.md). No external literature, webpage or forum was consulted, and no numerical or symbolic research calculation was run. Only this new note was written in this batch.

## Fifty-ninth batch continuation

The fifty-ninth batch extracts [free-center coercivity from this complete physical weight](stopped-physical-range-coercivity.md), including weighted radial commutators and original polar Gram observation. The remaining critical normal error and weighted-charge upper bound are explicit; no position moment follows from the lower bound alone.
