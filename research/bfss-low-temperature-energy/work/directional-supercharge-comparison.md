# Directional supercharge comparison

The BFSS supercharge sum admits independent real weights for every kinetic direction and every commutator pair. This gives an all-state positivity family on the original operator core, including a partial-kinetic inequality that retains the complete quartic potential. It also proves an exact coefficient rigidity: positive mixtures of these weighted squares, including mixtures in different spatial frames, cannot preserve the complete original Yukawa coefficient while releasing a positive kinetic or quartic coefficient reserve.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The normalization and unweighted traced supercharge identity are fixed by the [operator audit](operator-audit.md#positivity). The new family refines the two-scalar [weighted positivity](thermal-scaling.md#weighted-positivity). No trace factorization, thermal limit, or mass-uniform upper bound is inferred from positivity alone. All twenty-two equations, the form-domain scope, and both rigidity statements passed the [independent review](directional-supercharge-review.md).

## Independent coefficient

Let \(i,j\in\{1,\ldots,9\}\), let \(a,b,c\) denote orthonormal color indices, and define

\[
T_i=\frac1{2N}\sum_a(p_i^a)^2,
\qquad
B_{ij}^a=f^{abc}x_i^b x_j^c,
\qquad
V_{ij}=\frac N2\sum_a(B_{ij}^a)^2\quad(i<j).
\tag{1}
\]

Thus \(T=\sum_iT_i\), \(V=\sum_{i<j}V_{ij}\), and

\[
F=\sum_jF_j,
\qquad
F_j=\frac i2 f^{abc}x_j^c\Gamma^j_{\beta\gamma}
\psi_\beta^a\psi_\gamma^b.
\tag{2}
\]

Set \(\Gamma^{ij}=\tfrac12[\Gamma^i,\Gamma^j]\), and split the Hermitian supercharge components as

\[
K_{i,\alpha}=\frac1{\sqrt N}p_i^a\Gamma^i_{\alpha\beta}\psi_\beta^a,
\qquad
W_{ij,\alpha}=\sqrt N B_{ij}^a\Gamma^{ij}_{\alpha\beta}\psi_\beta^a
\quad(i<j).
\tag{3}
\]

The unweighted supercharge is \(Q_\alpha=\sum_iK_{i,\alpha}+\sum_{i<j}W_{ij,\alpha}\). For arbitrary real \(w_i\) and real pair weights \(v_{ij}=v_{ji}\), define

\[
Q_\alpha(w,v)=\sum_iw_iK_{i,\alpha}
+\sum_{i<j}v_{ij}W_{ij,\alpha}.
\tag{4}
\]

On the original compactly supported smooth core, before any singlet restriction,

\[
\boxed{
\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha(w,v)^2
=\sum_iw_i^2T_i+\sum_{i<j}v_{ij}^2V_{ij}
+\sum_j b_j(w,v)F_j,
\qquad
b_j(w,v)=\frac18\sum_{i\ne j}w_i v_{ij}.
}
\tag{5}
\]

In particular, its right-hand side is a nonnegative quadratic form. Neither a gauge condition nor a sign restriction on the weights is needed.

## Mixed-term calculation

The proof keeps the momentum commutator explicitly. The kinetic coefficients commute with one another, and the potential coefficients are scalar multiplication operators. Fermion CAR symmetrization and the spin traces give

\[
\sum_\alpha\left(\sum_iw_iK_{i,\alpha}\right)^2
=16\sum_iw_i^2T_i,
\qquad
\sum_\alpha\left(\sum_{i<j}v_{ij}W_{ij,\alpha}\right)^2
=16\sum_{i<j}v_{ij}^2V_{ij}.
\tag{6}
\]

For one kinetic term and one pair potential, commute the momentum through the scalar coefficient only after separating the commutator. In combined fermion indices, the algebraic identity used is

\[
p_i^a B_{jk}^b\psi_\beta^a\psi_\gamma^b
+B_{jk}^b p_i^a\psi_\gamma^b\psi_\beta^a
=
B_{jk}^b p_i^a\{\psi_\beta^a,\psi_\gamma^b\}
+[p_i^a,B_{jk}^b]\psi_\beta^a\psi_\gamma^b.
\tag{7}
\]

The first term in (7) has the spin contraction \(\operatorname{tr}_{16}(\Gamma^i\Gamma^{jk})=0\), so every term containing an undifferentiated momentum cancels separately, for every choice of weights. The second term is determined by

\[
[p_i^a,B_{jk}^b]
=-if^{bac}(\delta_{ij}x_k^c-\delta_{ik}x_j^c),
\qquad
\Gamma^j\Gamma^{jk}=\Gamma^k,
\qquad
\Gamma^k\Gamma^{jk}=-\Gamma^j.
\tag{8}
\]

Only the two endpoints of the commutator pair contribute. Their sum is

\[
\sum_\alpha
\left\{\sum_iw_iK_{i,\alpha},\,
\sum_{j<k}v_{jk}W_{jk,\alpha}\right\}
=2\sum_{j<k}v_{jk}(w_jF_k+w_kF_j).
\tag{9}
\]

Dividing (6) and (9) by sixteen proves (5). In particular, the factor \(1/8\) in each directed endpoint contribution is fixed by the original CAR normalization.

Every weighted supercharge is symmetric on the compact core and preserves gauge invariance, so (5) restricts to the prescribed singlet core. The sum of its squared norms defines a closable nonnegative form. The identity also extends to the common regulated form domain: at positive mass that domain controls \(T\), \(V\), and the quadratic scalar regulator, and each finite weighted supercharge is bounded in the corresponding form norm. No assertion about a separate self-adjoint realization for a degenerate weighted differential expression is needed.

## Partial kinetic positivity

Take all \(v_{ij}=1\), set \(w_1=0\), and set \(w_2=\cdots=w_9=1\). With \(T_\perp=\sum_{i=2}^9T_i\) and \(F_\perp=\sum_{i=2}^9F_i\), equation (5) gives

\[
\boxed{
T_\perp+V+F_1+\frac78F_\perp\ge0.
}
\tag{10}
\]

The inequality keeps the original coefficient of the full quartic and the full distinguished-direction Yukawa term. It is not a frozen-background approximation. It applies after any spatial orthogonal change of frame.

For example, the exact decomposition

\[
H_N=T_1+\left(T_\perp+V+F_1+\frac78F_\perp\right)
+\frac18F_\perp
\tag{11}
\]

leaves a signed residual transverse Yukawa term. Equation (10) alone therefore does not provide an oscillator heat bound or a mass-independent lower bound for that residual comparison. The coefficient result below identifies why a simple positive mixture cannot remove this residual while leaving an unused positive kinetic coefficient.

## Positive mixture in one frame

Consider a finite positive combination of weighted square identities. Absorb the square root of each nonnegative combination weight into its coefficients. If \(r\) labels the terms, introduce auxiliary real vectors

\[
\boldsymbol w_i=(w_{r,i})_r,
\qquad
\boldsymbol v_{ij}=(v_{r,ij})_r.
\tag{12}
\]

The resulting kinetic, quartic, and Yukawa coefficients are

\[
a_i=\|\boldsymbol w_i\|^2,
\qquad
c_{ij}=\|\boldsymbol v_{ij}\|^2,
\qquad
b_j=\frac18\sum_{i\ne j}
\langle\boldsymbol w_i,\boldsymbol v_{ij}\rangle.
\tag{13}
\]

Suppose these obey the coefficient budgets

\[
a_i\le1,\qquad c_{ij}\le1,\qquad b_j=1
\quad\text{for every direction and pair}.
\tag{14}
\]

Each inner product in (13) is at most one by Cauchy–Schwarz. Since each column contains exactly eight such terms, equality \(b_j=1\) forces every term in that column to equal one. Equality in Cauchy–Schwarz then gives

\[
\boldsymbol w_i=\boldsymbol v_{ij}=\boldsymbol w_j,
\qquad
\|\boldsymbol w_i\|=\|\boldsymbol v_{ij}\|=1.
\tag{15}
\]

The complete graph of directions is connected. Thus every coefficient vector equals the same unit vector \(\boldsymbol s\). In each summand, \(w_{r,i}=v_{r,ij}=s_r\), independently of the direction and pair. The weighted supercharges are simply \(s_rQ_\alpha\), and their positive mixture reproduces \(H_N\) exactly. All kinetic and quartic budgets are saturated.

There is also an exact defect identity under the first two budgets in (14):

\[
\begin{aligned}
\sum_j(1-b_j)={}&
\frac12\sum_i(1-a_i)
+\frac18\sum_{i<j}(1-c_{ij})\\
&+\frac1{16}\sum_{i<j}
\left(\|\boldsymbol w_i-\boldsymbol v_{ij}\|^2
+\|\boldsymbol w_j-\boldsymbol v_{ij}\|^2\right).
\end{aligned}
\tag{16}
\]

It follows by expanding each squared difference. Every displayed term is nonnegative under the budgets. It quantifies the loss of total Yukawa coefficient caused by any kinetic or quartic coefficient reserve.

## Spatially rotated mixture

The same rigidity holds when different weighted squares use different spatial frames. Let \(e_1^{(r)},\ldots,e_9^{(r)}\) be an orthonormal frame for each summand. Rotate momenta, coordinates, and gamma matrices together into that frame. This is a passive change of direction labels, so a completely unweighted supercharge is still the original \(Q_\alpha\).

Define the coefficient operators on \(\mathbb R^9\) and its exterior square by

\[
\begin{aligned}
A&=\sum_{r,i}w_{r,i}^2
\,e_i^{(r)}\otimes e_i^{(r)},\\
C&=\sum_{r,i<j}v_{r,ij}^2
\,(e_i^{(r)}\wedge e_j^{(r)})\otimes
(e_i^{(r)}\wedge e_j^{(r)}),\\
B&=\sum_{r,j}b_{r,j}\,e_j^{(r)}\otimes e_j^{(r)},
\qquad b_{r,j}=\frac18\sum_{i\ne j}w_{r,i}v_{r,ij}.
\end{aligned}
\tag{17}
\]

Here \(u\otimes u\) denotes the rank-one Euclidean operator \(z\mapsto\langle u,z\rangle u\), and the wedge vectors form an orthonormal basis of \(\Lambda^2\mathbb R^9\). The positive mixture has kinetic coefficient \(A\), quartic coefficient \(C\), and Yukawa coefficient \(B\). Explicitly, its Yukawa term in the original frame is

\[
F_B=\frac i2 f^{abc}x_j^c B_{jk}\Gamma^k_{\beta\gamma}
\psi_\beta^a\psi_\gamma^b.
\tag{18}
\]

Thus \(B=1_9\) retains exactly the original Yukawa operator. The matrix budgets \(A\le1_9\) and \(C\le1_{\Lambda^2\mathbb R^9}\) retain no more than the original kinetic and quartic coefficients, respectively. These are explicit sufficient coefficient budgets, not a characterization of every possible operator inequality between matrix commutator expressions.

The invariant trace of the Yukawa coefficient is

\[
\operatorname{Tr}B
=\frac18\sum_r\sum_{i<j}v_{r,ij}(w_{r,i}+w_{r,j}).
\tag{19}
\]

For nine real numbers \(w_i\), direct expansion gives

\[
\sum_{i<j}(w_i+w_j)^2
=7\sum_iw_i^2+\left(\sum_iw_i\right)^2
\le16\sum_iw_i^2.
\tag{20}
\]

Equality in the last inequality requires all nine \(w_i\) to be equal. Apply (20) in every summand, then Cauchy–Schwarz in the combined index \((r,i,j)\), to obtain

\[
\boxed{
|\operatorname{Tr}B|
\le\frac12\sqrt{\operatorname{Tr}A\,\operatorname{Tr}C}.
}
\tag{21}
\]

If \(A\le1_9\), \(C\le1_{\Lambda^2\mathbb R^9}\), and \(B=1_9\), then

\[
9=\operatorname{Tr}B
\le\frac12\sqrt{\operatorname{Tr}A\,\operatorname{Tr}C}
\le\frac12\sqrt{9\cdot36}=9.
\tag{22}
\]

Every inequality must be an equality. First, \(\operatorname{Tr}A=9\), \(\operatorname{Tr}C=36\), so the positive matrix budgets are saturated. Equality in (20) gives \(w_{r,i}=s_r\) in every summand. Equality in the combined Cauchy–Schwarz step gives \(v_{r,ij}=\kappa(w_{r,i}+w_{r,j})=2\kappa s_r\) with one common positive constant \(\kappa\). The two trace equalities now give \(\sum_rs_r^2=1\) and \(\sum_r(2\kappa s_r)^2=1\), hence \(2\kappa=1\). Therefore every \(v_{r,ij}=s_r\), and each summand is again the original supercharge multiplied by \(s_r\), regardless of its frame.

All arguments also apply to countable or integral positive mixtures when the displayed coefficient sums are finite: the auxiliary coefficient vectors lie in a real Hilbert space, and the same Cauchy–Schwarz and nonnegative-square arguments apply.

## Scope

Equations (5) and (10) are exact original-model quantum identities or inequalities; no commuting background, gap condition, selected vacuum, or mass regulator is used. Equations (14)–(22) concern a precisely specified family of positive weighted-supercharge mixtures. Within that family, preserving the full Yukawa coefficient under the original positive-term budgets leaves no independent elliptic or quartic reserve for a separate heat-trace estimate.

This does not exclude coordinate-dependent weights and their derivative terms, a nonlinear completion, a direct trace inequality, a geometric chart argument, or other supercharge constructions outside the stated family. In particular, it proves neither impossibility nor existence of a BFSS mass-uniform thermal bound, and it does not settle either full-sequence limit or the prescribed low-temperature law.
