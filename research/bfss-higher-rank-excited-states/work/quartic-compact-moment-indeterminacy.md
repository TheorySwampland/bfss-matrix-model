# Quartic compact moment indeterminacy

Date: 2026-10-16. Batch: 046. Status: an actual compact source in the full inherited high-angular normal sector has an indeterminate scalar Hamburger moment sequence. Two conjugation-preserving self-adjoint extensions of the same minimum give all the same source moments and quantitatively different resolvent values. This is a consequence of the accepted escape and compact-source constructions, not a claim of multiple physical BFSS limits; pending independent review. The unit [ENTRY](../ENTRY.md) was reread in full. No old coefficient calculation is repeated.

## Result

Use the full inherited minimum $S$ in ordinary type $(10,10,10,0)$, canonical-conjugation sign minus and either fixed half-return character. Keep all 45 normal coordinates and the complete Clifford fiber. The [maximal-domain construction](quartic-escape-maximal-domain.md) gives $n_+(S)=n_-(S)=\infty$. The [compact source construction](quartic-compact-source-defect.md#two-sided-defect) supplies two explicitly defined compact smooth conjugation-real profiles. At least one nonzero member, normalized as $\phi$, obeys

$$
\Theta\phi=\phi,\qquad
\|P_{\mathcal N_+}\phi\|^2
=\|P_{\mathcal N_-}\phi\|^2
\ge d_0:=\frac{q_R^2}{2\|f_R\|^2}>0,
\qquad
\mathcal N_\pm=\ker(S^*\mp i\eta),\quad \eta>0.
\tag{1}
$$

Here $R$ is a sufficiently large fixed cutoff radius, $f_R$ is the specified compact truncation of the outgoing differential source, and $q_R=\sqrt{2\eta\mathfrak f}-\|(S^*-i\eta)u-f_R\|>0$. These are the concrete quantities of that construction. The statement does not identify which member of the pair has the larger ratio.

For this source there are two self-adjoint operators $A_+$ and $A_-$ on the same inherited Hilbert space such that

$$
S\subset A_\pm\subset S^*,\qquad
\Theta A_\pm=A_\pm\Theta,
\tag{2}
$$

and their probability spectral measures $\mu_\pm(\cdot)=\langle\phi,\mathbf1_{\cdot}(A_\pm)\phi\rangle$ satisfy

$$
\int_{\mathbb R}t^n\,d\mu_+(t)
=\int_{\mathbb R}t^n\,d\mu_-(t)
=\langle\phi,K^n\phi\rangle
\qquad(n=0,1,2,\ldots),
\tag{3}
$$

with every absolute moment finite, but

$$
\boxed{
\left|\langle\phi,(A_+-i\eta)^{-1}\phi\rangle
-\langle\phi,(A_--i\eta)^{-1}\phi\rangle\right|
=\frac{\|P_{\mathcal N_+}\phi\|^2}{\eta}
\ge\frac{q_R^2}{2\eta\|f_R\|^2}>0.
}
\tag{4}
$$

Thus the complete compact-profile moment sequence is indeterminate for at least one of these two actual sources. Equal local moments, even at every order, do not uniquely determine its normal resolvent. This strengthens the previously unevaluated moment-determinacy alternative in [the compact spectral limit](compact-core-spectral-limit.md).

## Cayley extension

Inner products are conjugate-linear in their first argument. The closed ranges

$$
\mathscr R_+=\operatorname{Ran}(S+i\eta),\qquad
\mathscr R_-=\operatorname{Ran}(S-i\eta)
\tag{5}
$$

have orthogonal complements $\mathcal N_+$ and $\mathcal N_-$ respectively. The Cayley isometry

$$
V:\mathscr R_+\longrightarrow\mathscr R_-,\qquad
V(S+i\eta)v=(S-i\eta)v
\tag{6}
$$

is onto its stated range. For every unitary map $W:\mathcal N_+\to\mathcal N_-$, the direct sum $U=V\oplus W$ is unitary on the full inherited Hilbert space.

It has no fixed vector. Indeed, if $Ux=x$, then $U^*x=x$, and for every $v\in D(S)$,

$$
\langle x,(S-i\eta)v\rangle
=\langle x,U(S+i\eta)v\rangle
=\langle x,(S+i\eta)v\rangle.
\tag{7}
$$

Density of $D(S)$ implies $x=0$. Consequently $\operatorname{Ran}(I-U)$ is dense, and the inverse Cayley transform

$$
A_W=i\eta(I+U)(I-U)^{-1},\qquad
D(A_W)=\operatorname{Ran}(I-U)
\tag{8}
$$

is a self-adjoint extension of $S$. To check inclusion directly, apply $I-U$ to $(S+i\eta)v$: the result is $2i\eta v$, and (8) sends $v$ to $Sv$.

Set $a=P_{\mathcal N_+}\phi$, $b=P_{\mathcal N_-}\phi$. Since $\Theta$ exchanges the two deficiency spaces and fixes $\phi$, one has $b=\Theta a$ and $a\ne0$. Choose an orthonormal basis of $\mathcal N_+$ whose first member is $a/\|a\|$. Let $J_+$ be coordinate conjugation in this basis, and let $J_-$ be the conjugation which additionally changes the sign of the first basis vector. Both are antiunitary involutions. Define

$$
W_\pm=\Theta J_\pm:\mathcal N_+\longrightarrow\mathcal N_-.
\tag{9}
$$

These are linear unitaries with $W_+a=b$ and $W_-a=-b$. Moreover $W_\pm\Theta W_\pm=\Theta$. On the range part, (6) gives $\Theta V\Theta=V^*$. Hence $\Theta U_\pm\Theta=U_\pm^*$, which is exactly the Cayley relation for $\Theta A_\pm\Theta=A_\pm$. Both extensions preserve the stated real symmetry, as claimed in (2). Their boundary unitaries differ in only one deficiency direction.

## Resolvent separation

The inverse Cayley identity is

$$
(A_W+i\eta)^{-1}=\frac{I-U}{2i\eta}.
\tag{10}
$$

Write $\phi=r_++a$, with $r_+\in\mathscr R_+$. The range component $Vr_+$ is the same for both extensions. Since $W_\pm a=\pm b$,

$$
\langle\phi,(U_+-U_-)\phi\rangle
=2\langle\phi,b\rangle=2\|b\|^2.
\tag{11}
$$

Equations (10)–(11) give separation $\|b\|^2/\eta$ at $-i\eta$. Taking adjoints gives the same absolute separation at $i\eta$, proving (4). It is twice the limiting compact-trial Cayley radius of this source, so the nonzero disk is realized by actual same-space self-adjoint extensions at these two points; it is not merely a loose finite-trial inequality.

## Moment identity

The actual differential expression $K$ preserves its compact smooth inherited domain $\mathcal D$: polynomial coefficients, finite-order derivatives and the full linear Clifford term preserve compact support and covariance. Therefore $K^n\phi\in\mathcal D$ for every $n$. Every extension of $S$ agrees with $K$ on $\mathcal D$, and induction gives

$$
\phi\in D(A_\pm^n),\qquad A_\pm^n\phi=K^n\phi
\quad(n\ge0).
\tag{12}
$$

The spectral theorem now gives (3). In particular $\int t^{2n}\,d\mu_\pm=\|K^n\phi\|^2<\infty$; Cauchy–Schwarz supplies every odd absolute moment. The measures are distinct by (4). This proves Hamburger indeterminacy of the specified sequence without appealing to a general moment-problem criterion.

## Selected quotient

The new [selected escape-flux theorem](selected-quartic-escape-flux.md) permits a further conclusion in every actual leading quotient $S_A$ with $\|A\phi_0\|>0$ for the fixed high-angular seed $\phi_0$. It proves both deficiency indices infinite and supplies compact sources $f_-$ and $f_+$ in $A\mathcal D$ with

$$
P_{\ker(S_A^*+i\eta)}f_-\ne0,
\qquad
P_{\ker(S_A^*-i\eta)}f_+\ne0.
\tag{13}
$$

These sources come from the outgoing and incoming maximal-domain packets at the same fixed height, with sufficiently large fixed truncations. Consider the three compact source candidates

$$
f_-+t f_+,\qquad t\in\{0,1,2\}.
\tag{14}
$$

The projection of (14) on the negative deficiency space is an affine vector function of $t$ with nonzero constant term, so it vanishes for at most one value of $t$. Its projection on the positive deficiency space has nonzero linear coefficient and likewise vanishes for at most one value. At least one of the three candidates therefore has both projections nonzero. Normalize such a candidate as $\psi_A$.

Apply (5)–(8) in this quotient. With $a_A=P_{\ker(S_A^*-i\eta)}\psi_A$ and $b_A=P_{\ker(S_A^*+i\eta)}\psi_A$, choose unitaries $W_\pm$ mapping $a_A$ to $\pm\|a_A\|b_A/\|b_A\|$. Equal deficiency dimensions permit their completion on the orthogonal complements. The calculation (10)–(11) now gives

$$
\left|\langle\psi_A,(A_+-i\eta)^{-1}\psi_A\rangle
-\langle\psi_A,(A_--i\eta)^{-1}\psi_A\rangle\right|
=\frac{\|a_A\|\,\|b_A\|}{\eta}>0.
\tag{15}
$$

The quotient compact core $A\mathcal D$ is invariant under $K_A$, so (12) again proves equality of every source moment. Thus every stated actual selected quotient has a newly constructed compact source with an indeterminate scalar moment sequence. No antiunitary on the individual quotient is required, and conjugation preservation of these two selected extensions is not asserted. Neither (13) nor the three-source argument identifies the deficiency projections or moment determinacy of the original column $A\phi_0$.

## Physical boundary

The [actual compact-profile transfer](quartic-compact-source-defect.md#physical-transfer-and-limit) applies to each fixed source in the pair. Its subsequential probability limits are generalized resolvents of this same minimum and have the moments in (3). The two measures constructed here show that those local constraints do not force uniqueness, even after imposing the real conjugation symmetry and restricting to extensions on the original normal Hilbert space.

No claim is made that either $A_+$ or $A_-$ is selected by the physical BFSS family, or that both occur along physical subsequences. Their construction is an obstruction to deducing unique selection from the complete local moment data alone. Actual matching at normal infinity could still select one unique generalized resolvent, including a dilation on a larger space.

The full-sector construction preserves conjugation; the selected construction supplies new sources within every quotient covered by the actual leading-selection theorem. Neither establishes moment indeterminacy for the old fixed frame column or evaluates any specified real conservative center. These statements supply no BFSS eigenvalue, resonance, or on-shell radiation width. Those source and matching questions remain separate.
