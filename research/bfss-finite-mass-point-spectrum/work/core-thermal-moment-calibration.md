# Thermal calibration by actual fermion moments

Batch 85 continuation: the [adaptive covariance calibration](core-adaptive-moment-calibration.md) centers the quadratic test on the actual covariance and retains full scalar Fisher energy with a positive susceptibility-rescaled gain. The [pressure-gradient test](core-pressure-gradient-calibration.md) uses actual force means and variances, while the [gauge-density theorem](core-gauge-orbit-fisher.md) converts genuine gauge covariance into an unconditional spatial metric and ambient matrix comparison. These give distinct actual-moment interfaces; none establishes the needed fourth-moment control, scalar-well avoidance or original mass-window conclusion.

## Result

The exact thermal kinetic calibration depends only on actual fermion moments through degree four. Full trace-distance proximity to a thermal density is unnecessary. Its comparison error can instead be written as a normalized one-particle covariance difference and a signed contraction of the connected fourth moment. The same calculation retains the scalar Fisher energy, with an explicit covariance debit.

This distinction is substantive for the actual source problem. At each fixed configuration, a mixture of only polynomially many occupation vectors can match every thermal quadratic and fourth-order Majorana expectation exactly, while its full trace distance from the thermal density tends to two. This is a pointwise construction, not an actual spatial source or a proof that the accepted source has those moments. The missing estimates are now specific actual covariance and fourth-moment quantities.

This batch-84 derivation uses the [thermal Bures calibration](core-thermal-bures-calibration.md), its positive conjugation formula, and the exact quadratic-observable variance in [the conditional Gaussian defect](core-balance-gaussian-defect.md). New conclusions await independent review. The original increasing-rank existence question remains unresolved.

## Actual density and thermal field

Let $\Psi$ be a physical full-Fock-valued form column, with arbitrary unchanged auxiliary columns, on an ordinary zero-trace domain $D$. Set

$$
\Gamma=\Psi\Psi^*,\qquad p=\operatorname{Tr}\Gamma,
\qquad \rho=\Gamma/p\quad(p>0),\qquad
d=N^2-1,\quad h=d^{-1},\quad m=16d.
\tag{1}
$$

All integrals below use the actual density $p$. For any state define its Majorana covariance by $K_{ab}=\operatorname{Tr}\rho c_ac_b-\delta_{ab}$, so $K^*=K$, $K^T=-K$, $\|K\|\le1$. The complete quadratic convention is $\mathcal Q(A)=\frac14\sum c_aA_{ab}c_b$, for Hermitian imaginary antisymmetric $A$.

Fix finite native thermal time $\tau>0$ and write

$$
\begin{gathered}
\beta=\tau d,\quad \delta=(Nd)^{-1/2},\qquad
G=2\beta\delta\sum_{i=1}^9\gamma_i\otimes\operatorname{ad}_{y_i},\\
\sigma=\frac{e^{-\mathcal Q(G)}}{\operatorname{Tr}e^{-\mathcal Q(G)}},
\qquad J=\tanh(G/2),\qquad D_K=K-J,\\
T_\mu=\partial_\mu G,
\qquad f(x)=\frac{\tanh(x/2)}{x/2}.
\end{gathered}
\tag{2}
$$

The symbol $D_K$ denotes a covariance difference, not the spatial domain or a derivative. The thermal symmetric logarithmic derivative divided by two is a centered quadratic observable:

$$
\begin{gathered}
A_\mu=\mathcal Q(a_\mu)+a_{0,\mu}I,
\qquad a_\mu=-\tfrac12 f(\operatorname{ad}_G)T_\mu,
\qquad a_{0,\mu}=-\tfrac18\operatorname{Tr}(T_\mu J),\\
\partial_\mu\sigma=\{\sigma,A_\mu\},
\qquad \operatorname{Tr}\sigma A_\mu=0,
\qquad
\Lambda=-h^2\sum_\mu(\partial_\mu A_\mu+A_\mu^2).
\end{gathered}
\tag{3}
$$

The quadratic expression follows because the spin lift intertwines commutators. Also $f(\operatorname{ad}_G)J=J$, so the displayed scalar indeed centers $A_\mu$. All coefficients are smooth at degeneracies. A one-particle or many-body gap is unnecessary.

## Exact moment identity

For an arbitrary actual state let

$$
\begin{aligned}
V_{\rm qf}(K,a)&=\tfrac18\operatorname{Tr}(a^2-aKaK),\\
w_\rho(a)&=\operatorname{Var}_\rho\mathcal Q(a)-V_{\rm qf}(K,a),\\
b_\mu&=\operatorname{Tr}\rho A_\mu
=-\tfrac14\operatorname{Tr}(a_\mu D_K),\\
\mathfrak W_\sigma(\rho)&=h^2\sum_\mu w_\rho(a_\mu).
\end{aligned}
\tag{4}
$$

The Wick defect $w_\rho$ is the actual connected four-Majorana tensor contracted against two copies of $a/4$. It can have either sign. It vanishes for a quasifree state, although vanishing of these particular contractions need not imply quasifreeness.

The complete calibration expectation has the exact algebraic identity

$$
\boxed{
\begin{aligned}
\operatorname{Tr}\rho\Lambda
={}&\operatorname{Tr}\sigma\Lambda
-\mathfrak W_\sigma(\rho)\\
&+h^2\sum_\mu\left[
\tfrac14\operatorname{Tr}((\partial_\mu a_\mu)D_K)
+\tfrac14\operatorname{Tr}(a_\mu J a_\mu D_K)
+\tfrac18\operatorname{Tr}(a_\mu D_K a_\mu D_K)
-\tfrac1{16}\bigl(\operatorname{Tr}(a_\mu D_K)\bigr)^2
\right].
\end{aligned}
}
\tag{5}
$$

Here the derivative acts only on the specified thermal coefficient. No derivative of $K$, $\rho$, or its comparison error appears. To verify (5), the quadratic expectation convention gives

$$
\operatorname{Tr}(\rho-\sigma)\partial_\mu A_\mu
=-\tfrac14\operatorname{Tr}((\partial_\mu a_\mu)D_K).
\tag{6}
$$

Subtract the two Wick variances and use cyclicity:

$$
\begin{aligned}
V_{\rm qf}(K,a)-V_{\rm qf}(J,a)
&=-\tfrac14\operatorname{Tr}(aJaD_K)
-\tfrac18\operatorname{Tr}(aD_KaD_K),\\
\operatorname{Tr}\rho A_\mu^2-\operatorname{Tr}\sigma A_\mu^2
&=V_{\rm qf}(K,a_\mu)-V_{\rm qf}(J,a_\mu)
+w_\rho(a_\mu)+b_\mu^2.
\end{aligned}
\tag{7}
$$

Equations (6)--(7) prove (5). In particular, matching every Majorana moment through order four makes the calibration expectation identical, even when the full densities are far apart.

## Rank-independent coefficient bound

Use trace-orthonormal color generators. The complete one-particle force frame obeys

$$
\sum_\mu T_\mu^2=\frac{72\beta^2}{d}I,
\qquad
\operatorname{Tr}(T_\mu T_\nu)
=\frac{128\beta^2}{d}\delta_{\mu\nu}.
\tag{8}
$$

Indeed $\sum_a\operatorname{ad}_{t_a}^2=2NI$, $\sum_i\gamma_i^2=9I$, and $\operatorname{Tr}(\gamma_i\gamma_j)\operatorname{Tr}(\operatorname{ad}_{t_a}\operatorname{ad}_{t_b})=32N\delta_{ij}\delta_{ab}$. These are identities on the full one-particle space.

The positive conjugation representation of $f$ in the preceding calibration has unit total mass and first absolute time moment at most $1/\pi$. Kadison's inequality, the row/column estimate for its differentiated conjugations, and the orthogonal frame in (8) therefore give

$$
\begin{aligned}
\sum_\mu a_\mu^2&\le\frac{18\beta^2}{d}I,\\
\left\|\sum_\mu\partial_\mu a_\mu\right\|
&\le\frac{72\beta^2}{\pi d},\\
\sum_\mu\bigl(\operatorname{Tr}(a_\mu X)\bigr)^2
&\le\frac{32\beta^2}{d}\|X\|_{\rm HS}^2
\quad(X=X^*).
\end{aligned}
\tag{9}
$$

For the last inequality, move each conjugation onto $X$, apply scalar Jensen, and then apply Bessel's inequality to the orthogonal family $T_\mu$. For the derivative bound, the Duhamel formula differentiates the same conjugation at both endpoints. At each auxiliary time the summed product norm is at most twice the first bound in (8) times that time's absolute value; the factor $1/2$ in $a_\mu$ cancels the two endpoints. No full-Fock condition number enters.

Define normalized one-particle errors

$$
\epsilon_1=\frac{\|D_K\|_1}{d},
\qquad \epsilon_2^2=\frac{\|D_K\|_{\rm HS}^2}{d},
\qquad c_1=\frac92+\frac{18}{\pi}.
\tag{10}
$$

Since $\|J\|\le1$, (9) bounds the two linear terms of (5) by $c_1\tau^2\epsilon_1$. Also

$$
\begin{aligned}
\sum_\mu|\operatorname{Tr}(a_\mu D_K a_\mu D_K)|
&\le\operatorname{Tr}\left(D_K^2\sum_\mu a_\mu^2\right)
\le\frac{18\beta^2}{d}\|D_K\|_{\rm HS}^2,\\
h^2\sum_\mu b_\mu^2&\le2\tau^2\epsilon_2^2.
\end{aligned}
\tag{11}
$$

For the first line apply Hilbert--Schmidt Cauchy--Schwarz to each trace, before summing. Consequently

$$
\boxed{
\operatorname{Tr}\rho\Lambda
\ge\operatorname{Tr}\sigma\Lambda
-c_1\tau^2\epsilon_1
-\tfrac{17}{4}\tau^2\epsilon_2^2
-\mathfrak W_\sigma(\rho).
}
\tag{12}
$$

The last term is signed; replacing it by its positive part gives a less sharp bound with a nonnegative debit. These constants are independent of rank. They have not been shown sufficient to remove the actual scalar well.

## Actual kinetic energy with scalar Fisher retained

The ordinary matrix-square completion already proves

$$
h^2\int_D\|\nabla\Psi\|_{\rm HS}^2
\ge\int_Dp\operatorname{Tr}\rho\Lambda.
\tag{13}
$$

A centered conditional completion retains more information. Write $\Psi=\sqrt p\,V$, $\|V\|_{\rm HS}=1$, on $p>0$. The cross term between $\nabla\sqrt p$ and $\nabla V$ has zero real part. Completing the square with $A_\mu-b_\mu I$ in the derivative of $V$, and integrating only the prescribed coefficient derivative, yields

$$
\boxed{
h^2\int_D\|\nabla\Psi\|_{\rm HS}^2
\ge h^2\int_D|\nabla\sqrt p|^2
+\int_Dp\operatorname{Tr}\rho\Lambda
+h^2\int_Dp|b|^2
-h^2\int_D\nabla p\cdot b.
}
\tag{14}
$$

For clarity, the conditional inequality used here is $\|\partial_\mu V\|_{\rm HS}^2\ge\operatorname{Tr}(A_\mu\partial_\mu\rho)-\operatorname{Var}_\rho A_\mu$. It follows directly from the nonnegative centered square. It does not assume that $V$ minimizes a purification metric. The identity $p\partial\rho=\partial\Gamma-\rho\partial p$ then proves (14). A regularization of $p$ and the form closure extend the estimate through zeros. The bounded coefficient fields and (11) control the weak pairings.

For any $0<\eta\le1$, scalar Young's inequality in the last term of (14) gives

$$
\begin{aligned}
h^2\int_D\|\nabla\Psi\|_{\rm HS}^2
\ge{}&(1-\eta)h^2\int_D|\nabla\sqrt p|^2\\
&+\int_Dp\left[
\operatorname{Tr}\sigma\Lambda
-c_1\tau^2\epsilon_1
-\left(\frac94+\frac2\eta\right)\tau^2\epsilon_2^2
-\mathfrak W_\sigma(\rho)
\right].
\end{aligned}
\tag{15}
$$

At $D_K=0$, one has $b=0$ and (14) instead retains the entire scalar Fisher energy with no Young loss. The sole calibration difference is then the signed contracted fourth moment.

The thermal expectation is the exact metric, with the accepted sharp lower bound

$$
\operatorname{Tr}\sigma\Lambda
=h^2\sum_\mu\mathfrak g_\sigma(\partial_\mu\sigma)
\ge\frac{16\nu_\tau^2}{25r^2},
\qquad \nu_\tau=\frac{\operatorname{Tr}J^2}{16d}.
\tag{16}
$$

Equations (15)--(16) are actual-source inequalities with only second- and fourth-moment debits. The source need not have high conditional rank and need not be close in full trace norm to $\sigma$.

For the full native form $L=-h^2\Delta+2U+2\Phi$, use $2\Phi=\mathcal Q(G)/\beta$. The potential difference is exactly $-\operatorname{Tr}(GD_K)/(4\beta)$. On the usual aggregate cap $\|G\|\le12\tau M_0$, it has absolute value at most $3M_0\epsilon_1$. Therefore the right side of (15), with the thermal metric in (16) kept exactly, can be augmented by

$$
\int_Dp\left[2U+\operatorname{Tr}(\sigma\,2\Phi)
-3M_0\epsilon_1\right]
\tag{17}
$$

to give a full physical form lower bound. This does not assert positivity of the resulting scalar expression or smallness of the actual moment debits.

## Low rank can match all required moments

There is an exact pointwise construction distinguishing the new criterion from full-density tracking. Diagonalize the quadratic thermal field into $n=m/2=8d$ fermion modes, including every zero mode. The thermal state is diagonal in their occupation basis $|x\rangle$, $x\in\{0,1\}^n$, with a product distribution $\pi(x)$.

Consider the real moment vector

$$
v(x)=(x_i,\ x_ix_j:1\le i\le n,\ i<j\le n)
\in\mathbb R^s,
\qquad s=\frac{n(n+1)}2.
\tag{18}
$$

Its thermal average is in the convex hull of these finitely many vectors. Elementary finite-dimensional convex reduction gives a distribution supported on at most $s+1$ occupation strings with the same moment vector. To see this without an existence theorem as a new premise, start with the finite distribution $\pi$. Whenever more than $s+1$ positive weights remain, the augmented vectors $(1,v(x))$ are linearly dependent. Adjust the weights along that dependence until one first becomes zero; this preserves nonnegativity, normalization and the moment vector. Iterate finitely.

Let $\rho_{\rm mom}$ be the resulting diagonal Fock density. A diagonal expectation of a Majorana word of degree at most four either vanishes because it changes an occupation or is a polynomial of degree at most two in the occupations. Repeated Majoranas reduce by the CAR to lower degree. Therefore, in the physical Majorana basis as well,

$$
\boxed{
\begin{gathered}
\operatorname{rank}\rho_{\rm mom}\le1+\frac{n(n+1)}2,\\
\operatorname{Tr}\rho_{\rm mom}c_{a_1}\cdots c_{a_k}
=\operatorname{Tr}\sigma c_{a_1}\cdots c_{a_k},
\qquad 0\le k\le4,\\
D_K=0,\qquad w_{\rho_{\rm mom}}(a)=0
\quad\text{for every quadratic }a,\qquad
\operatorname{Tr}\rho_{\rm mom}\Lambda
=\operatorname{Tr}\sigma\Lambda.
\end{gathered}
}
\tag{19}
$$

Both parities remain available and the density commutes with fermion parity; no physical parity sector is deleted. This construction does not promise a smooth gauge-covariant selection as $y$ varies, nor a global low-energy physical column. It establishes the pointwise distinction only.

If the same one-particle cap is $\|G\|\le L$, each full thermal occupation weight is at most $(1+e^{-L})^{-n}$. Measuring the support projection of $\rho_{\rm mom}$ and its complement gives

$$
\|\rho_{\rm mom}-\sigma\|_1
\ge2\left[1-
\left(1+\frac{n(n+1)}2\right)(1+e^{-L})^{-n}
\right]_+.
\tag{20}
$$

At fixed $L$ the right side tends to two, even though every calibration moment matches exactly. The trace-distance obstruction in the previous note remains valid; it does not obstruct the new moment criterion. Conversely the [nonthermal covariance metric](core-nonthermal-covariance-metric.md) shows why covariance alone cannot be substituted into a quasifree metric. The signed fourth-moment term in (5) is essential.

## Remaining actual estimate

The usable quantities are the actual normalized covariance error, its weighted spatial average, and $h^2\sum_\mu w_\rho(a_\mu)$. The balance defect along the one field $\Phi$ does not control all these distinct thermal-logarithmic-derivative directions. Nor does a low column-rank bound control them. The [actual weighted Gibbs formulation](core-thermal-gibbs-midpoint.md) provides another source of conditional densities to which the algebraic calibration can apply, but no thermal moment identification is assumed for those densities.

The work retains the original physical kinetic normalization, all fermions and the actual scalar mass. It supplies an exact replacement for a too-strong full-density comparison premise and a finite-moment counterexample to that premise's necessity. It does not establish source capture, well avoidance, a complete heat rate or the original finite-mass point-spectrum conclusion. Only the missing addition sign in the preceding full-Hamiltonian calibration formula was repaired while using that input; no unchanged derivation was re-audited.
