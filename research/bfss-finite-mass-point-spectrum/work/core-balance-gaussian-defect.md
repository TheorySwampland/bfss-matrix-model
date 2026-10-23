# A conditional Gaussian balance defect at the scalar well

Batch 84 continuation: for a low-energy well source with the actual $O(h)$ balance bound, the [local mean-current identity](core-balance-local-mean-current.md) shows that a small connected defect requires conditional mean-square at weighted frequency of order $h^{-1}$, with a quantified gradient cost. The [fourth-moment identity](core-balance-fourth-moment-current.md) retains that defect through the actual covariance, angular fermion current and force term. The unsmoothed mean-square, connected defect and actual well capture remain uncontrolled. The weighted spectral statement uses the actual density's specified gradient realization and assumes no unproved Poincaré bound.

A physical source at the actual mass scale cannot follow a locally balanced quasifree fermion state throughout the scalar-reference well. The obstruction does not require thermal calibration: it holds for arbitrary conditional quasifree covariances, including pure states and covariances that do not commute with the instantaneous Yukawa field.

Near $r^2=3$ and $U=4$, the actual charge equations require balance variance at least $8\sqrt6\,h$ at energy $o(h)$. An arbitrary quasifree conditional state whose local balance mean is $o(\sqrt h)$ has variance at most $8h+o(h)$. In fact such a Gaussian balance ansatz has physical form energy at least $(7-2\sqrt6+o(1))h$. A general actual source must instead retain a conditional mean-square or a connected fourth-moment contribution of order $h$.

This is a conditional source obstruction, not exclusion from the well under the existing $O(h)$ balance premise alone. All actual bosonic weights, conditional covariance and environment correlations remain. The estimate uses the new exact [balance uncertainty](core-balance-graph-uncertainty.md), without assuming a uniform graph bound for $B\psi$. These batch-83 derivations await independent review.

## Actual conditional state

Use the actual native physical form and complete Majorana module

$$
d=N^2-1,\qquad h=d^{-1},\qquad m=16d,
\qquad
L=-h^2\Delta+2\Phi+2U\ge0,
\qquad B=\Phi+2U.
\tag{1}
$$

Let $\Psi$ be a normalized physical form vector, possibly taking values in the full Fock space tensored with an unchanged environment $\mathcal R$. The charges and coefficients act on the native physical factor. A general mixed source can be purified in an additional environment; the argument then applies to the complete original covariance. Factorwise physical charge identities must actually hold: a charged factor coupled to an environment is not silently assigned them.

At almost every bosonic position define

$$
p(y)=\|\Psi(y)\|^2,\qquad
\sigma_y=\frac{\operatorname{Tr}_{\mathcal R}|\Psi(y)\rangle\langle\Psi(y)|}{p(y)},
\qquad
\mu(y)=\operatorname{Tr}\sigma_y\Phi(y),\qquad
\mathfrak m(y)=\operatorname{Tr}\sigma_y B(y)=\mu(y)+2U(y).
\tag{2}
$$

On $p=0$, the conditional state can be defined arbitrarily. Every integral below carries the actual probability density $p(y)\,dy$. No independent occupation law, bosonic Gaussian weight or thermal conditional state is substituted for it.

Write the quadratic field as

$$
\Phi(y)=\mathcal Q(J_y),\qquad
\mathcal Q(J)=\frac14\sum_{a,b}c_aJ_{ab}c_b,
\qquad J^*=J,\quad J^T=-J,
\qquad \{c_a,c_b\}=2\delta_{ab}.
\tag{3}
$$

The eigenvalues of $J_y$ are $\pm h\lambda_j(y)$, with all zero slots retained. The complete native moment normalization gives

$$
\frac1d\sum_{j=1}^{8d}\lambda_j^2=16r^2,
\qquad
\boxed{\operatorname{Tr}J_y^2=32h r^2.}
\tag{4}
$$

## Quasifree variance with its actual mean

For an arbitrary fermion state $\sigma$, define its one-particle covariance by

$$
C_{ab}=\frac12\operatorname{Tr}\sigma\,c_bc_a,
\qquad
0\le C\le I,\quad C^*=C,\quad C^T=I-C,
\qquad K=I-2C.
\tag{5}
$$

The unique even quasifree state with covariance $C$ exists also when $C$ has eigenvalues zero or one. It has the same quadratic expectation as $\sigma$. Fermion-parity coherence does not affect the quadratic and fourth-order observables used here. The exact mean and Wick variance of $\mathcal Q(J)$ are

$$
\begin{aligned}
\mu&=\frac12\operatorname{Tr}JC
=-\frac14\operatorname{Tr}JK,\\
V_{\rm qf}(C,J)
&=\frac12\operatorname{Tr}JCJ(I-C)
=\frac18\left(\operatorname{Tr}J^2-\operatorname{Tr}JKJK\right)\ge0.
\end{aligned}
\tag{6}
$$

For a quasifree state this is its actual variance. For a general state it is the variance of the Gaussian state with the same covariance, rather than a claim that the actual state is Gaussian. The first expression for $V_{\rm qf}$ follows by contracting the two cross pairings in the four-Majorana Wick rule. The second follows by substituting $C=(I-K)/2$; the two linear trace terms cancel by cyclicity.

There is a useful mean-sensitive estimate valid for every allowed covariance:

$$
\boxed{\qquad
V_{\rm qf}(C,J)
\le\frac14\operatorname{Tr}J^2-\frac4m\mu^2.
\qquad}
\tag{7}
$$

To prove it, diagonalize the Hermitian matrix $J$ with eigenvalues $\eta_i$. Since $K$ is a Hermitian contraction,

$$
\begin{aligned}
\operatorname{Tr}JKJK
&=\sum_{i,j}\eta_i\eta_j|K_{ij}|^2\\
&\ge\sum_i\eta_i^2K_{ii}^2
-\frac12\sum_{i\ne j}(\eta_i^2+\eta_j^2)|K_{ij}|^2\\
&\ge-\operatorname{Tr}J^2+2\sum_i\eta_i^2K_{ii}^2,\\
\sum_i\eta_i^2K_{ii}^2
&\ge\frac1m\left(\sum_i\eta_iK_{ii}\right)^2
=\frac{16}{m}\mu^2.
\end{aligned}
\tag{8}
$$

The penultimate inequality uses $\sum_j|K_{ij}|^2\le1$, and the last is scalar Cauchy–Schwarz. Inserting (8) into (6) proves (7). Neither commutation of $C$ with $J$ nor an individual frequency gap is required.

With the actual BFSS normalization (4), the result becomes

$$
\boxed{\qquad
V_{\rm qf}(C_y,J_y)
\le h\left(8r^2-\frac{\mu(y)^2}{4}\right).
\qquad}
\tag{9}
$$

The mean term is essential. The less precise bound $V_{\rm qf}\le8hr^2$ alone would allow $24h$ at the scalar well and would not conflict with its $8\sqrt6h$ charge threshold. A commuting thermal covariance has a separate variance bound, but the present estimate covers arbitrary quasifree orientation and purity.

## Actual fourth-moment defect

Define the scalar Wick defect of the actual conditional state by

$$
\begin{aligned}
\mathfrak w(y)
&=\operatorname{Tr}\sigma_y(\Phi(y)-\mu(y))^2
-V_{\rm qf}(C_y,J_y),\\
\mathcal M&=\int p(y)\,\mathfrak m(y)^2\,dy,
\qquad
\mathcal W=\int p(y)\,\mathfrak w(y)\,dy,
\qquad
b^2=\|B\Psi\|^2.
\end{aligned}
\tag{10}
$$

The defect is the contraction of the actual connected four-Majorana correlation with two copies of $J_y/4$. It can have either sign. It vanishes for a quasifree conditional state, but its vanishing for this one quadratic observable does not imply that the whole state is quasifree.

Conditional variance decomposition is exact:

$$
\boxed{\qquad
b^2=\mathcal M+\mathcal W
+\int p(y)V_{\rm qf}(C_y,J_y)\,dy.
\qquad}
\tag{11}
$$

In particular $\mathcal M\le b^2$ by ordinary conditional Jensen, independently of quasifreeness. If $\langle f\rangle=\int p(y)f(y)\,dy$, equations (9) and (11) give

$$
\boxed{\quad
\frac{\mathcal M+\mathcal W}{h}
\ge\frac{b^2}{h}-8\langle r^2\rangle
+\frac14\langle(\mathfrak m-2U)^2\rangle.
\quad}
\tag{12}
$$

This inequality uses the actual conditional density. It has no closeness premise to a frozen Gibbs state, no rank estimate and no discarded environment covariance.

## Complete charge constraint

Let $r\le\rho$ on the support and put

$$
E=\frac{q_L[\Psi]}h,\qquad u=\langle U\rangle,\qquad
a=\langle r\sqrt{2U}\rangle,\qquad
D_E=\sqrt{\rho^2E+6a}+\rho\sqrt E+\sqrt h.
\tag{13}
$$

The [finite physical balance uncertainty](core-balance-graph-uncertainty.md#finite-uncertainty) applies to the entire vector, including its environment, and yields $b^2/h\ge36u^2/D_E^2$. Combining it with (12) proves the new finite-energy conditional-moment inequality

$$
\boxed{\quad
\frac{\mathcal M+\mathcal W}{h}
\ge\frac{36u^2}{D_E^2}
-8\langle r^2\rangle
+\frac14\langle(\mathfrak m-2U)^2\rangle.
\quad}
\tag{14}
$$

The charge estimate uses the position multiplier, the exact $\{Q_\alpha,R_\alpha\}$ identity and the weak dilation-balance commutator. It does not estimate $q_L[B\Psi]$ by $\|B\Psi\|^2$. The only new fermion input to (14) is the fully proved covariance inequality (7).

For an explicit scalar-well bound suppose

$$
|r^2-3|<\epsilon,\qquad |U-4|<\epsilon,
\quad
\rho_\epsilon=\sqrt{3+\epsilon},\quad U_\pm=4\pm\epsilon,
\quad
A_\epsilon=6\rho_\epsilon\sqrt{2U_+},
\quad b^2\le C_Bh.
\tag{15}
$$

Since $\mathcal M\le C_Bh$, $\frac14\langle(\mathfrak m-2U)^2\rangle \ge U_-^2-U_+\sqrt{C_Bh}$. The finite consequence of (14) is therefore

$$
\boxed{\quad
\frac{\mathcal M+\mathcal W}{h}
\ge
\frac{36U_-^2}
{\left(\sqrt{\rho_\epsilon^2E+A_\epsilon}
+\rho_\epsilon\sqrt E+\sqrt h\right)^2}
-8\rho_\epsilon^2+U_-^2-U_+\sqrt{C_Bh}.
\quad}
\tag{16}
$$

For fixed sufficiently small $\epsilon$, $E\to0$ and bounded $C_B$, its limiting right side is $6U_-^2/[\rho_\epsilon\sqrt{2U_+}]-8\rho_\epsilon^2+U_-^2$. It tends to a strictly positive constant as $\epsilon\downarrow0$. Equivalently, for actual normalized sequences in shrinking well supports, with the cutoff energy paid and with $q_L=o(h)$ and $b^2=O(h)$,

$$
\boxed{\qquad
\liminf\frac{\mathcal M+\mathcal W}{h}
\ge8\sqrt6-8>0.
\qquad}
\tag{17}
$$

If the conditional state is quasifree, (17) forces its actual local mean-square $\mathcal M$ to have this positive coefficient. If $\mathcal M=o(h)$ instead, the averaged connected fourth-moment defect must be positive at that scale. The statement permits both contributions; it does not assume either vanishes. A bare $b^2=O(h)$ bound does not control them separately.

The condition $\mathcal M=o(h)$ concerns the square of the conditional mean at each position, integrated against the actual density. It is stronger than $\langle\Psi,B\Psi\rangle=o(\sqrt h)$: even an exactly zero global mean allows local means of opposite signs with nonzero $\mathcal M$. A weak local charge pairing or its divergence identity does not supply the required $L^2$ estimate by itself.

## Energy cost of a balanced Gaussian section

There is a quantitative actual energy consequence even without assuming $E\to0$. Suppose the conditional states are quasifree and the actual support obeys (15), without imposing its last balance bound. Equations (9) and (11) give

$$
\frac{b^2}{h}\le S,
\qquad
S:=\frac{\mathcal M}{h}+8\rho_\epsilon^2-U_-^2
+U_+\sqrt{\mathcal M}.
\tag{18}
$$

Indeed expand $-(\mathfrak m-2U)^2/4$ and bound its cross term $\langle U\mathfrak m\rangle$ by $U_+\sqrt{\mathcal M}$; its remaining $-\mathcal M/4$ is nonpositive. When $S>0$, the finite charge inequality and (18) imply

$$
\sqrt{\rho_\epsilon^2E+A_\epsilon}+\rho_\epsilon\sqrt E
\ge T,
\qquad T:=\frac{6U_-}{\sqrt S}-\sqrt h.
\tag{19}
$$

For $T>0$ this can be inverted explicitly:

$$
\boxed{\qquad
E\ge\frac1{4\rho_\epsilon^2}
\left(T-\frac{A_\epsilon}{T}\right)_+^2.
\qquad}
\tag{20}
$$

To check the inversion, put $x=\rho_\epsilon\sqrt E$. The increasing function $\sqrt{x^2+A_\epsilon}+x$ has inverse $(T^2-A_\epsilon)/(2T)$ above $T=\sqrt{A_\epsilon}$; below that value (20) is the trivial zero bound. If $S\le0$, (18) itself must first be reconciled with nonnegative $b^2$ and the positive-$U$ charge inequality; no division by $\sqrt S$ is used.

For a sequence with $\epsilon\to0$, $h\to0$ and $\mathcal M=o(h)$, one has $S\to8$, $A_\epsilon\to12\sqrt6$ and $T\to6\sqrt2$. Consequently

$$
\boxed{\quad
\liminf\frac{q_L[\Psi]}h
\ge\frac{(6\sqrt2-2\sqrt3)^2}{12}
=7-2\sqrt6>0.
\quad}
\tag{21}
$$

This is a physical matrix form-energy bound for the stated class of actual sections. It includes arbitrary spatial variation of their quasifree covariance. No Gibbs form, differentiable eigenframe or Born–Oppenheimer approximation is assumed. It excludes such a balanced Gaussian section from the actual mass regime $q_L=O(h^{5/3})=o(h)$.

The same conclusion holds if the state is not quasifree but its actual defect satisfies $\mathcal W\le o(h)$: add $\mathcal W/h$ to the right side of (18). Thus (21) is also a fourth-moment obstruction. A large positive defect is one precise mechanism by which an actual source may escape it.

## Pointwise compatibility and remaining scope

The residual-fibre construction in [the balance uncertainty note](core-balance-graph-uncertainty.md#pointwise-normal-spin-and-residual-balance) can choose a pure quasifree vector with maximal averaged normal spin and $\|Bv\|=O(h)$ at each fixed capped negative-offset center. It chooses only a pointwise fermion vector. If such a choice were made into an actual physical form section with negligible local mean-square and supported in the well, (21) would force an energy cost of order $h$. The two results are consistent: the pointwise construction supplies none of the spatial charge equations used here.

The inequalities preserve the full conditional covariance and the exact scalar balance offset. They provide no estimate of the actual source's $\mathcal M$ or $\mathcal W$ beyond (16)–(17), and no well capture or avoidance follows from the existing unspecified $O(h)$ coefficient alone. They are independent of a finite-temperature Gaussian calibration or a local rank-closeness argument. The remaining question is whether the original source equations control its conditional balance mean or its connected fourth moment strongly enough to use this obstruction. The finite-mass point-spectrum question remains unresolved.

The own-unit entry was reread in full. Accepted inputs are the actual Clifford normalization, the complete frequency second moment, scalar-well geometry and the new physical balance uncertainty. The covariance variance estimate, conditional Wick-defect bound and balanced-Gaussian energy floor are derived here. No other unit, forum, `AGENTS2.md`, shared metadata, old-note edit or commit is part of this work.
