# Binary force Clifford completion

Date: 2026-10-25. Batch: 099. The research [entry](../ENTRY.md) was read fully. An exact Clifford identity writes the actual matched fifth-order force residual as a sum of sixteen odd squares minus nine times the physical color-orbital Casimir, with the still unknown constant scalar retained. The negative Casimir term is essential. The identity supplies a concrete completion of the actual cubic multiplier, not a claim that the residual is positive or removable.

The scalar input is the [actual scalar sextic](binary-scalar-sextic.md). The independent [actual cubic calculation](binary-child-cubic-clifford.md) now gives the force–Yukawa coefficient used below; it is not inferred from this completion. The common factor $m^{-5}$ is suppressed throughout the coefficient identities. The physical supercharge convention is the one stated in [the frozen charge source](frozen-charge-square.md#source-and-convention). No earlier physical coefficient calculation is rerun. These deductions await independent review.

## Force and color spinor

Use the full child Clifford module, tensored with the complete neutral center module. Its child generators obey

$$
\{\eta_\alpha^a,\eta_\beta^b\}
=\delta_{ab}\delta_{\alpha\beta},
\qquad a=1,2,3,\quad \alpha=1,\ldots,16.
\tag{1}
$$

The center module is a spectator for every operator below. Let $E(x)y=x\times y$, $\mathfrak f(M)=i\eta^{\mathsf T}M\eta/2$, and define the Hermitian child color generators

$$
J_a=\mathfrak f(E(e_a)\otimes I)
=-\frac i2\varepsilon_{abc}\sum_\beta\eta_\beta^b\eta_\beta^c,
\qquad J^2=\sum_aJ_a^2.
\tag{2}
$$

They satisfy $[J_a,J_b]=i\varepsilon_{abc}J_c$ and $[J_a,\eta_\alpha^b]=i\varepsilon_{abc}\eta_\alpha^c$. In particular $J_a$ commutes with $\eta_\alpha^a$ with no sum needed.

Write the actual child Yukawa convention as

$$
V=s\sqrt2\,\mathfrak f\!\left(\sum_iE(B_i)\otimes\Gamma_i\right),
\qquad W_i^a=\partial_{B_i^a}V
=s\sqrt2\,\mathfrak f(E(e_a)\otimes\Gamma_i),
\quad s=\pm1.
\tag{3}
$$

This is the [documented global sign convention](binary-yukawa-sign-convention.md), not a sign change in only one source. Set $F_i^a=\partial_{B_i^a}U$ and introduce two odd Hermitian multipliers transforming as Spin(9) spinors:

$$
A_\alpha=\sum_{i,a,\beta}F_i^a(\Gamma_i)_{\alpha\beta}\eta_\beta^a,
\qquad
K_\alpha=\sum_aJ_a\eta_\alpha^a.
\tag{4}
$$

The first is the exact supercharge commutator $A_\alpha=i[Q_\alpha,U]$: the quadratic superpotential commutes with scalar $U$, and the kinetic charge is $\Gamma_i\eta^a p_i^a$. No equation of motion is substituted. The second is a cubic fermion multiplier. Both are gauge invariant after the displayed color contractions, so they preserve physical fields. No individual neutral state or fermion parity is selected.

## Exact Clifford contraction

Real symmetric gamma matrices and the symmetry of $\sum_aF_i^aF_j^a$ give

$$
\{A_\alpha,A_\beta\}=\delta_{\alpha\beta}|F|^2,
\qquad
\sum_{\alpha=1}^{16}A_\alpha^2=8|F|^2.
\tag{5}
$$

For the cubic spinor it is useful to perform the contraction for $n$ spinor labels first. Clifford anticommutation gives

$$
\sum_{\alpha=1}^{n}\eta_\alpha^a\eta_\alpha^b
=\frac n2\delta_{ab}+i\varepsilon_{cab}J_c.
\tag{6}
$$

Move $J_b$ past the first fermion in $K_\alpha^2$. The resulting two sums are

$$
\begin{aligned}
\sum_{a,b,\alpha}J_aJ_b\eta_\alpha^a\eta_\alpha^b
&=\left(\frac n2-1\right)J^2,\\
i\sum_{a,b,c,\alpha}\varepsilon_{abc}
J_a\eta_\alpha^c\eta_\alpha^b
&=2J^2.
\end{aligned}
$$

For example, the first nontrivial contraction uses $\varepsilon_{cab}J_aJ_b=iJ_c$. Thus the exact identity at the physical spinor count is

$$
\boxed{\sum_{\alpha=1}^{16}K_\alpha^2=9J^2.}
\tag{7}
$$

For the mixed term, use

$$
\{\eta_\beta^d,K_\alpha\}
=\delta_{\alpha\beta}J_d
-i\sum_{a,c}\varepsilon_{adc}\eta_\beta^c\eta_\alpha^a.
$$

The first term vanishes after contraction with $\Gamma_i$ because $\operatorname{Tr}\Gamma_i=0$. Reordering the second term, retaining its color sign, proves

$$
\boxed{
\sum_\alpha\{A_\alpha,K_\alpha\}
=2\,\mathfrak f\!\left(\sum_iE(F_i)\otimes\Gamma_i\right)
=s\sqrt2\sum_{i,a}F_i^aW_i^a.
}
\tag{8}
$$

Equations (5), (7), and (8) are full Clifford-operator identities. In particular the scalar contraction inside $J^2$ has not been suppressed.

The [new small exact calculation](binary-force-clifford-completion.py) calibrates all three contractions in an eight-dimensional realization with two spinor labels, where (7) reads $\sum K_\alpha^2=2J^2$. The argument (6)–(8), rather than that smaller example, proves the physical sixteen-label result. The same new script supplies the six-dimensional characteristic polynomial used in the companion force bound; its [structured record](binary-force-clifford-completion.json) states both scopes.

## Square family and actual coefficient

For any real $k$, the three contractions give

$$
\boxed{
\frac14|F|^2+k\,F\cdot W+144k^2J^2
=\frac1{32}\sum_{\alpha=1}^{16}
\left(A_\alpha+16\sqrt2\,s k K_\alpha\right)^2.
}
\tag{9}
$$

The right side is nonnegative as a multiplication form. This formula does not assert that the sixteen odd factors satisfy the full BFSS supercharge algebra with a common square. Only their displayed sum of squares is used.

The independent physical cubic result is now

$$
V_3-s\sqrt2\mathfrak f(\mathcal P_3)=\frac14F\cdot W.
\tag{10}
$$

In the complete thirty-six-dimensional cubic basis of [the partner comparison](binary-cubic-partner-comparison.md), $D(F)$ has exactly the following six nonzero coefficients: $+2$ for $E(th)\Gamma_e$, $-2$ for $E(Qh)\Gamma_e$, $+2$ each for $E(av_i)\Gamma_i$ and $E(tv_i)\Gamma_i$, and $-2$ each for $E(h(h\cdot v_i))\Gamma_i$ and $E(Qv_i)\Gamma_i$. Equation (10) uses one quarter of that vector and has no cross or center entry. These coefficients are a comparison identification after the actual source computation.

Consequently the known physical child residual, with its unevaluated constant retained, is

$$
\begin{aligned}
\mathcal R_5
&=c_0-\frac{105}{4}+\frac14\bigl(|F|^2+F\cdot W\bigr)\\
&=\frac1{32}\sum_{\alpha=1}^{16}
\left(A_\alpha+4\sqrt2\,s K_\alpha\right)^2
-9J^2+c_0-\frac{105}{4}.
\end{aligned}
\tag{11}
$$

This is the specified child component after the known coordinate, stress, and quadratic-frame terms. Other center and differential obligations retain their stated scope.

## Physical Gauss term

Let $L_a$ be the complete child orbital color generator. On physical fields $(L_a+J_a)f=0$. The orbital and Clifford actions commute, so $J^2f=L^2f$, with no replacement of the full child differential operator by an independently chosen spin value. Thus (11) becomes

$$
\boxed{
\mathcal R_5 f
=\left[
\frac1{32}\sum_\alpha(A_\alpha+4\sqrt2\,sK_\alpha)^2
-9L^2+c_0-\frac{105}{4}
\right]f.
}
\tag{12}
$$

The negative term is compulsory. At a commuting child tuple $F=0$, equation (7) gives $\sum(4\sqrt2K_\alpha)^2/32=9J^2$, which cancels it exactly. Keeping only the squares would create a spurious constant/quartic contribution even there.

For comparison, $J_a=\sum_{\beta=1}^{16}j_a^{(\beta)}$ is a sum of sixteen commuting spin-one-half triples: each has Casimir $3/4$. Therefore $0\le J^2\le8\cdot9=72$. This gives a valid but nonsharp lower bound $\mathcal R_5\ge c_0-105/4-648$ on physical fields. The companion [force–Yukawa bound](binary-force-yukawa-bound.md) obtains a much stronger estimate by retaining the actual matrix spectrum instead of bounding the Casimir term separately.

All identities hold first on the physical Schwartz core. On any finite Schwartz child eigenspace $P_\lambda$, they can be compressed without deleting output:

$$
P_\lambda\mathcal R_5P_\lambda
=\frac1{32}\sum_\alpha
\bigl[(A_\alpha+4\sqrt2\,sK_\alpha)P_\lambda\bigr]^*
\bigl[(A_\alpha+4\sqrt2\,sK_\alpha)P_\lambda\bigr]
-9P_\lambda L^2P_\lambda
+\left(c_0-\frac{105}{4}\right)P_\lambda.
\tag{13}
$$

The odd multipliers need not preserve this eigenspace; the full output in (13) is essential. Supersymmetry does not remove the negative Casimir or determine $c_0$. This completion therefore supplies an exact structured compression of the actual residual, while leaving its complete spectral sign and the original higher-rank question unresolved.
