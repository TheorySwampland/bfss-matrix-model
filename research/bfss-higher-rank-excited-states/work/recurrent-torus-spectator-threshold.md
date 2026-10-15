# Recurrent torus spectator threshold

Date: 2026-10-16. Batch: 052. Status: a weighted spectator alternative and an anisotropic tube reaching subpolynomial transverse radii by a slow diagonal of finite normal forms; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the accepted [quartic operator](weighted-quartic-core-operator.md), [recurrent torus](zero-charge-recurrent-torus.md), and the new [finite-order normal form](recurrent-torus-finite-order-normal-form.md) and [mixed commutator](recurrent-torus-mixed-commutator.md). No previous coefficient calculation, Floquet integration, or unchanged test is rerun.

## Result

Write $z=(a,b)$ for the 33 configuration variables in the invariant factor and $W=(s,c)$ for the other twelve configuration variables. Their momenta are all retained. For every fixed integer $N\ge4$, there are positive constants $\varepsilon_N,d_N$ such that the full rescaled operator has the residual gap

$$
\boxed{\qquad
\|P_{h,R}v_h\|\ge\frac{ch}{\log(1/h)}\|v_h\|,
\qquad P_{h,R}=R^{-4}U_R(K-\lambda)U_R^{-1},\quad h=R^{-3},
\qquad}
\tag{1}
$$

on profiles localized in an adapted $ab$ phase-space tube of radius

$$
\rho_N(h)=\varepsilon_Nh^{1/(2N)},
\tag{2}
$$

provided their spectator configuration moment satisfies

$$
\bigl\||W|^2v_h\bigr\|
\le d_N^2h^{1/2-1/(2N)}\|v_h\|.
\tag{3}
$$

For example, support in $|W|\le d_Nh^{1/4-1/(4N)}$ implies (3). There is no spectator momentum restriction. The $ab$ localization includes every $ab$ direction transverse to the torus saturation, including its longitudinal action variables; it is not only localization in the expanding coordinates.

For the uncut statement, localization means that an inner $ab$ cutoff retains the profile up to negligible $L^2$ tails and its enlarged transition collar has negligible mass in (14). Tails of order $O(h^M)$ for every fixed $M$ suffice, including for the diagonal family below. Equation (14) states the result without this localization hypothesis.

The constant $c>0$ in (1) can be chosen independently of $N$ by making the allowed radius and the small-$h$ threshold depend on $N$. No uniform bounds for the higher canonical maps are asserted.

Conversely, an $ab$-localized normalized profile with target residual $o(h^{4/3})$ must satisfy

$$
\boxed{\qquad
\bigl\||W|^2v_h\bigr\|
\ge c_N\frac{\sqrt h}{\rho_N(h)},
\qquad
\int |W|^4|v_h|^2\ge c_N^2\frac h{\rho_N(h)^2}.
\qquad}
\tag{4}
$$

Thus broader concentration in the invariant factor requires a quantified excitation of the unclassified spectator configuration. This conclusion keeps the full operator; it does not restrict the quantum state to $W=0$.

A slow diagonal of the finite statements yields a further consequence. There exist widths

$$
\boxed{\qquad
\rho_*(h)\longrightarrow0,\qquad
\frac{\log\rho_*(h)}{\log h}\longrightarrow0,
\qquad
\frac{\log\tau_*(h)}{\log h}\longrightarrow\frac14,
\qquad}
\tag{5}
$$

for which (1) holds on $ab$ profiles of radius $\rho_*(h)$ satisfying $\||W|^2v_h\|\le\tau_*(h)^2\|v_h\|$. In this precise sense the $ab$ radius can shrink more slowly than every fixed power of $h$. The spectator width remains $h^{1/4+o(1)}$. Equation (5) is an existence statement obtained from finitely many steps at each $h$, not a convergent infinite normal form or a fixed-radius result.

## Exact separation of the spectator variable

The accepted time-reflection identity is

$$
\mathcal V_4(W,z)=\mathcal V_4(W,-z).
$$

Quartic homogeneity therefore leaves only degree patterns $z^4$, $W^2z^2$, and $W^4$. The kinetic form is block diagonal and the Clifford potential is linear. Consequently the exact full operator has the form

$$
P_{h,R}=P_{ab,h}+P_{W,h}
+\sum_{r,s=1}^{12}W_rW_sV_{rs}(z)-\lambda R^{-4},
\tag{6}
$$

where each $V_{rs}$ is a real quadratic function of the original $ab$ configuration. The operator $P_{W,h}$ includes the full spectator kinetic energy, its pure quartic potential, and its linear Clifford term. The operator $P_{ab,h}$ includes the corresponding complete $ab$ and Clifford terms.

Both factors act on the same finite Clifford module. Equation (6) is an operator identity on the ambient space before imposing inherited covariance; it is not a decomposition into quantum reducing scalar subsystems.

Every scalar $ab$ operator $A_{ab}\otimes I_W\otimes I_F$ commutes exactly with $P_{W,h}$. This includes its unbounded momenta and all its matrix coefficients. The analysis below therefore never needs a bound for the spectator kinetic energy, a sign for its quartic potential, or a classification of its classical variational flow.

## Finite order and retained mixed term

The new finite-order construction acts only in the $ab$ symplectic factor and leaves the Cartesian variables $W,p_W$ unchanged. For every fixed $N$ it gives

$$
p_{ab,N}=p_1+Q_2
+\sum_{j=3}^N(P_{j,0}+P_{j,\mathrm{mix}})+R_{N+1},
\qquad R_{N+1}=O_N(|w_{ab}|^{N+1}).
\tag{7}
$$

Here $P_{j,0}$ has no hyperbolic variable. Every monomial of $P_{j,\mathrm{mix}}$ has at least one unstable and at least one stable factor. Every such mixed monomial is retained, including all resonances. The terms with unstable factors but no stable factor, and the reverse terms, have exponentially convergent homological inverses because all remaining $ab$ center evolution is polynomially bounded. This works at each finite degree, with constants depending on that degree.

Let $(X,\Xi)$ be the complete expanding and contracting pair in an adapted dual Lyapunov frame. With $L_h=\log(1/h)$, use the bounded scalar logarithm

$$
A_h=\frac1{L_h}\left[
\log\frac{|X|^2+h}{|X|^2+1}
-\log\frac{|\Xi|^2+h}{|\Xi|^2+1}\right].
\tag{8}
$$

Its quadratic positive commutator is bounded below by $ch/L_h$ on an inner $ab$ tube. The [finite-word mixed estimate](recurrent-torus-mixed-commutator.md) gives, for the entire retained sum in (7), a relative error

$$
\frac{C_N\rho h}{L_h}
\left\langle D_h(X)+D_h(\Xi)\right\rangle
+\frac{C_Nh^{3/2}}{L_h}\|v\|^2,
\tag{9}
$$

where $D_h(Y)=|Y|^2/(|Y|^2+h)-|Y|^2/(|Y|^2+1)$. The proof is a finite polynomial commutator calculation: it factors the leading term through the positive radial weight and bounds each additional quantum commutation separately. It does not invoke an asymptotic critical-symbol expansion for the logarithm.

The remaining scalar error has the exact heat-functional-calculus bound

$$
\|i[\operatorname{Op}_h(R_{N+1,\rho}),A_h]\|
\le\frac{C_N\sqrt h\,\rho^N}{L_h}.
\tag{10}
$$

The full $ab$ matrix term, including its localization boundary, costs $O_N(h^{3/2}/L_h+h^2/\rho)$, and the fixed compact transfer error costs $O_N(h^2)$. At (2), the right side of (10) is $C_N\varepsilon_N^Nh/L_h$. Choosing $\varepsilon_N$ small and then $h$ small absorbs these errors with a fixed fraction of the same quadratic uncertainty constant. This is the source of the $N$-independent positive constant in (1).

## Weighted spectator commutator

The exact coupling degree in (6) is preserved by every $ab$-only canonical map. Its transformed coefficients are smooth functions $V_{rs,N}(\vartheta,w_{ab})$. Since $W$ is scalar under the unused $\operatorname{Spin}(5)$, each coefficient is invariant under that stabilizer. There is no invariant linear unused vector. Therefore

$$
\partial_{X,\Xi}V_{rs,N}(\vartheta,0)=0,
\qquad
|\partial_{X,\Xi}V_{rs,N}(\vartheta,w_{ab})|
\le C_N|w_{ab}|.
\tag{11}
$$

Pure center dependence commutes with (8). Applying the exact heat-log estimate to the remaining coefficient on a tube of radius $\rho$ gives an interior bound $C_N\sqrt h\rho/L_h$.

For the actual observable, insert proper $ab$ cutoffs and push it back as an operator acting only on $ab$. A coupling coefficient does not necessarily generate a vector field tangent to $\Lambda$, so its cutoff commutator also contributes $C_Nh/\rho$. This contribution is kept explicitly:

$$
\left|\left\langle v,
i\left[\sum_{r,s}W_rW_sV_{rs},A_{ab,h}\right]v
\right\rangle\right|
\le C_N\left(\frac{\sqrt h\rho}{L_h}+\frac h\rho+h^2\right)
\bigl\||W|^2v\bigr\|\,\|v\|.
\tag{12}
$$

This is an actual operator estimate with the full spectator multiplication retained. No spectator momentum or derivative norm appears. It is proved for the pushed $ab$ observable directly. In particular, no spurious remainder of the form $h^2E_{ab}P_{W,h}$ is introduced by conjugating an unbounded spectator operator; $[P_{W,h},A_{ab,h}]=0$ exactly.

For $N\ge4$ and (2),

$$
\frac{h/\rho_N}{\sqrt h\rho_N/L_h}
=\frac{\sqrt hL_h}{\rho_N^2}\longrightarrow0.
\tag{13}
$$

Thus the cutoff term is smaller than the interior weighted term in precisely the broader tubes considered here.

## Actual-domain alternative

Let $\chi_{ab}$ be an inner tube cutoff and $\Gamma_{ab}$ its enlarged transition collar. The symmetrically localized observable has bounded norm, preserves the inherited symmetry, and acts as the identity on $W$ and the Clifford coefficient fiber. The quadratic positive commutator yields

$$
\begin{aligned}
\frac{ch}{L_h}\|\chi_{ab}v\|^2
\le{}&C\|P_{h,R}v\|\,\|v\|
+C_Nh\|\Gamma_{ab}v\|^2\\
&+C_N\left(\frac{\sqrt h\rho}{L_h}+\frac h\rho+h^2\right)
\bigl\||W|^2v\bigr\|\,\|v\|
+o_N(h/L_h)\|v\|^2.
\end{aligned}
\tag{14}
$$

This is the arbitrary-candidate statement. Positive inner $ab$ mass can be supported by a collar, by spectator configuration excitation, or by a residual. No negligible-tail condition has been imposed in (14). When the $ab$ collar is negligible and $\|v\|=1$, (13)–(14) prove (4). The gap (1) follows by choosing $d_N$ small enough in (3).

The inherited minimal domain is sufficient. For fixed $h$, the distributional commutator of the bounded $ab$ observable with $P$ is an $L^2$-bounded term plus finitely many $W_rW_s$ times bounded $ab$ operators. If

$$
v\in\mathcal D(P_{\min}),\qquad |W|^2v\in L^2,
$$

then

$$
P(A_{ab,h}v)=A_{ab,h}(Pv)+[P,A_{ab,h}]v\in L^2.
$$

Hence $A_{ab,h}v\in\mathcal D(P_{\max})=\mathcal D(P_{\min}^*)$. The minimal–maximal adjoint pairing gives the residual commutator identity directly. It does not require a weighted core approximation or the assertion that the observable preserves the minimal domain. The argument chooses no self-adjoint extension. If the fourth moment is infinite, the weighted alternative is vacuous rather than an assertion of additional regularity.

Compact-group averaging preserves the scalar observable and the inequality on the invariant tube. Thus (14) applies to the actual fixed-covariance sector, including its full Clifford fiber. No state is projected onto a scalar normal channel.

## Slow diagonal of finite statements

Here is the precise meaning of (5). For each $N\ge4$, fix the finite canonical map and constants in (1)–(3). Its derivative on $\Lambda$ is the identity after the common fixed initial tube. On a sufficiently small neighborhood its tube metric and that fixed metric are therefore comparable by factors between $1/2$ and $2$.

Choose a decreasing sequence $h_N\to0$ such that for every $h\le h_N$:

* All estimates for this fixed $N$ hold, with the same positive constant $c$ in (1).
* The tube comparison just stated holds at radius $\rho_N(h)$, and $\rho_N(h)\le1/N$.
* The logarithms of the finite constants $\varepsilon_N,d_N$ and of the needed error constants are at most $|\log h|/N$ in absolute value.
* The fixed finite-order pseudolocal remainders are smaller than any finite list of powers required through index $N$.

Every requirement is possible by decreasing $h_N$, because $N$ is fixed when that choice is made. Define

$$
N(h)=\max\{N\ge4:h\le h_N\},
$$

$$
\rho_*(h)=\varepsilon_{N(h)}h^{1/(2N(h))},
\qquad
\tau_*(h)=d_{N(h)}h^{1/4-1/(4N(h))}.
\tag{15}
$$

Then $N(h)\to\infty$, $\rho_*(h)\to0$, and

$$
\frac{\log\rho_*(h)}{\log h}
=\frac1{2N(h)}+o(1)\longrightarrow0,
\qquad
\frac{\log\tau_*(h)}{\log h}
=\frac14-\frac1{4N(h)}+o(1)\longrightarrow\frac14.
\tag{16}
$$

At every $h$, only the corresponding finite canonical map and its proved finite error estimates are used. Their fixed metric comparison makes the tube condition meaningful in the original common phase-space neighborhood. There is no limiting canonical map, no assertion that the formal series converges, and no uniform analyticity assumption hidden in this diagonal.

## Original scale and limit

For a fixed $N$, the allowed original $ab$ configuration and momentum deviations have orders

$$
R^{1-3/(2N)},\qquad R^{2-3/(2N)},
$$

while the spectator configuration width in (3) is

$$
R^{1/4+3/(4N)}.
\tag{17}
$$

The residual lower bound is still $cR/\log R$. The moment obstruction (4) becomes

$$
\bigl\||W_{\mathrm{orig}}|^2u_R\bigr\|
\ge c_N R^{1/2+3/(2N)}.
\tag{18}
$$

For the diagonal family the relative $ab$ radius is subpolynomial, while the spectator configuration width is $R^{1/4+o(1)}$. This addresses much broader motion in the invariant factor than any one fixed-order normal form, while exposing the remaining coupling through an explicit spectator moment.

The argument does not exclude a candidate with sufficient $s,c$ excitation, a nonnegligible $ab$ collar, or mass distributed outside this recurrent neighborhood. It does not establish a gap in a fixed full 45-variable neighborhood or settle the real approximate spectrum. The unresolved step is now the spectator/collar alternative in (14), rather than an assumed convergence of a higher normal form.
