# A bounded spin representation of the physical Ward source

Batch-94 update: the [spin-source variance theorem](point-spin-source-variance.md) derives the explicit Yukawa torque, exact zero-energy block, complete variance decomposition and a positive actual kinetic-polarization defect. It also realizes an exact kernel of the spin multiplier on compact physical columns, excluding a purely finite-spin lower-gap argument. The bounded representation below remains the input; near-energy resonant capture and exterior occupation are still unproved.

## Result and scope

The full physical resonant Ward response is determined by a bounded, position-independent spin operator. Its norm has an explicit $O(N^2)$ bound that is uniform in the positive point energy and uses no upper position or potential moment. The cubic input from [the preceding multiplication formula](point-resonant-multiplication-source.md) remains present: its resonant off-atom component is exactly proportional to the bounded spin response.

Let the normalized primitive point multiplet satisfy $H\Psi=q^2\Psi$ and $Q_\alpha\Psi=q\Psi\Gamma_\alpha$, with $q>0$. Keep the whole physical atom $P_E=\mathbf1_{\{q^2\}}(H)$, the original complete sixteen-charge projection $\mathscr P$, and $s=\sqrt H$. Put $d=N^2-1$ and use the physical and right spin matrices

$$
S_I=\frac i4\sum_A(\theta^A)^t\gamma^I\theta^A,
\qquad
R_I=\frac i8\sum_{\alpha,\beta}
(\gamma^I)_{\alpha\beta}\Gamma_\alpha\Gamma_\beta,
\qquad |I|=2,3.
\tag{1}
$$

These have exactly the CAR and rotation conventions of the preceding note. Define bounded self-adjoint operators on column space by

$$
\mathcal B_2U=\sum_{i<j}S_{ij}UR_{ij},
\qquad
\mathcal B_3U=\sum_{i<j<k}S_{ijk}UR_{ijk},
\qquad
\mathcal C=2I-\frac14\mathcal B_2.
\tag{2}
$$

Write $f=r^2/2$ and $\mathcal Y=(s-q)^2\mathscr P f\Psi$. The new exact identities are

$$
\boxed{
\begin{aligned}
\mathscr P\mathcal B_2\Psi&=8\Psi-4\mathcal Y,\\
\mathscr P\mathcal B_3\Psi&=\frac{28}{3}(\mathcal Y-\Psi),\\
\mathcal Y&=\mathscr P\mathcal C\Psi,
\qquad P_E\mathcal Y=0.
\end{aligned}
}
\tag{3}
$$

The entire atom vanishes in the last line, including every physical multiplicity. No singlet condition, quasifree description or additional moment premise is used.

The spin Casimir gives $\|\mathcal B_2\|\le18d$. As a result,

$$
\boxed{
\|\mathcal Y\|^2
\le\frac{81}{4}d^2-4,
\qquad
\|X_{q,\delta}\|
\le\frac32\bigl(1+\sqrt{1+2\delta}\bigr)d,
\qquad0<\delta\le\tfrac14,
}
\tag{4}
$$

where the actual charge-normalized source is

$$
X_{q,\delta}=q^{-1}\chi_\delta(H/q^2)W
=\frac{s+q}{3q}\chi_\delta(H/q^2)\mathcal Y.
\tag{5}
$$

Thus the weighted cubic-potential moment in the previous upper bound is no longer needed. At fixed relative width in the original mass window, (4) gives $\|X_{q,\delta}\|=O(N^2)$ and $\|\chi_\delta W\|=O(N^{3/2})$. It does not prove that the source tends to zero or has positive capture. These new conclusions await independent review; the original increasing-rank problem remains unresolved.

## Projected fermion commutator

Write the physical charge as $Q_\alpha=D_\alpha+M_\alpha$, where $D_\alpha$ is its kinetic part and $M_\alpha$ its quadratic multiplier. More explicitly,

$$
Q_\alpha=\sum_A(\theta^A)^t B_A e_\alpha,
\qquad
B_A=\sum_i\gamma^i p_i^A
-\sum_{i<j}\gamma^{ij}[X_i,X_j]^A.
\tag{6}
$$

Here $S_I$ is constant in position. The physical CAR give

$$
[Q_\alpha,S_I]
=-\frac i2\sum_A(\theta^A)^t\gamma^I B_Ae_\alpha.
\tag{7}
$$

On the positive physical space, $\mathscr P Q_\alpha=s\mathscr P\mathsf R_\alpha$. Since $Q_\alpha\Psi=q\Psi\Gamma_\alpha$, for distinct $\alpha,\beta$ it follows that

$$
\mathscr P[Q_\alpha,S_I]\Psi\Gamma_\beta
=-(s+q)\mathscr P S_I\Psi\Gamma_\alpha\Gamma_\beta.
\tag{8}
$$

The diagonal entries of $\gamma^I$ vanish for $|I|=2,3$. Contracting (8) with those entries and using (7) therefore yields

$$
\boxed{
(s+q)\mathscr P(S_I\Psi R_I)
=-\frac1{16}\mathscr P
\sum_{\beta,A}(\theta^A)^t
\gamma^I B_A\gamma^I e_\beta\Psi\Gamma_\beta.
}
\tag{9}
$$

Every product before projection acts on an actual Schwartz point column. The constant, gauge-invariant $S_I$ preserves that domain. The identity involving $\mathscr P Q_\alpha$ is used on its charge graph, so no derivative of $H^{-1/2}$ is introduced. Finally $(s+q)^{-1}$ is bounded on all positive energy because $q>0$; no gap above zero is required.

The spatial Clifford sums in (9) are finite and explicit:

$$
\begin{array}{c|cc}
&\displaystyle\sum_{|I|=2}\gamma^I(\cdot)\gamma^I
&\displaystyle\sum_{|I|=3}\gamma^I(\cdot)\gamma^I\\ \hline
\gamma^i&-20\gamma^i&28\gamma^i\\
\gamma^{ij}&-8\gamma^{ij}&0
\end{array}
\tag{10}
$$

For example, on $\gamma^i$ the rank-two sum has eight subsets containing $i$ and 28 not containing it, giving $8-28=-20$. The rank-three sum gives $-28+56=28$. For a fixed pair $\{i,j\}$, intersections of sizes zero, one and two give $-21+14-1=-8$ at rank two and $-35+42-7=0$ at rank three. Thus (10) includes every two-form and three-form coefficient.

Let $D_{\rm av}=\operatorname{av}_\alpha D_\alpha\Psi\Gamma_\alpha$ and $M_{\rm av}=\operatorname{av}_\alpha M_\alpha\Psi\Gamma_\alpha$. Summing (9), with the normalized sixteen-charge average retained, gives

$$
\begin{aligned}
(s+q)\mathscr P\mathcal B_2\Psi
&=\mathscr P(20D_{\rm av}+8M_{\rm av}),\\
(s+q)\mathscr P\mathcal B_3\Psi
&=-28\mathscr P D_{\rm av}.
\end{aligned}
\tag{11}
$$

The defining Ward source and the actual point equation give

$$
\mathscr P M_{\rm av}=W+\frac q3\Psi,
\qquad
\mathscr P D_{\rm av}=\frac{2q}{3}\Psi-W,
\qquad
\mathcal Y=\frac{3W}{s+q}.
\tag{12}
$$

Equations (11)--(12) prove (3). This calculation retains the full projection at every step. It is not an inference from a charge-pair projection or an unpolarized spin expectation.

## Casimir norm and exact variance

For sixteen real Clifford generators, the physical Spin(9) fermion module is $44\oplus84\oplus128$. Its Casimir is 18 on every summand, with the normalization in (1), as recorded in [the accepted Casimir calculation](binary-quadrupole-kernel.md#casimir-value). Therefore

$$
\sum_{i<j}(S_{ij}^{A})^2=18I
\quad\text{for each color }A,
\qquad
\sum_{i<j}R_{ij}^2=18I.
\tag{13}
$$

The first identity holds on the ambient fermion module, with all other color factors included as multiplicity. It may therefore be used before restricting to gauge-invariant columns. Since $S_{ij}=\sum_A S_{ij}^{A}$, the triangle inequality for the 36-component operator row gives

$$
\left\|\sum_{i<j}S_{ij}^2\right\|^{1/2}
\le\sqrt{18}\,d.
\tag{14}
$$

Combine this row with the column $U\mapsto(UR_{ij})_{i<j}$, whose norm is $\sqrt{18}$ by (13). Their composition is exactly $\mathcal B_2$, so

$$
\boxed{
\|\mathcal B_2\|\le18d,
\qquad
\|\mathcal C\|\le2+\frac92d.
}
\tag{15}
$$

No product-state or color-factorization assumption is made about $\Psi$ in this operator estimate.

The vector $\mathcal Y$ is orthogonal to the whole $E$ atom. Equation (3) consequently gives the exact identities

$$
\boxed{
\begin{aligned}
P_E\mathscr P\mathcal B_2\Psi&=8\Psi,\\
\langle\Psi,\mathcal B_2\Psi\rangle_{\rm col}&=8,\\
\|\mathscr P\mathcal B_2\Psi\|^2
&=64+16\|\mathcal Y\|^2.
\end{aligned}
}
\tag{16}
$$

The first line specifies the whole atom, including any component outside the chosen point columns. The second line follows because $\Psi$ itself is in the resonant atom. Equations (15)--(16) prove the first bound in (4). On the support of $\chi_\delta$, $(s+q)/(3q)\le(1+\sqrt{1+2\delta})/3$; this proves the second bound.

A useful exact variance formulation is

$$
16\|\mathcal Y\|^2
=\|\mathcal B_2\Psi\|^2-64
-\|(I-\mathscr P)\mathcal B_2\Psi\|^2.
\tag{17}
$$

The complement in the last term includes the zero-energy component and every other positive-energy polarization. Its omission would turn a bounded-spin variance into an unjustified positive resonant capture statement.

## Complete cubic correlation and the universal atom

Retain the two multiplication terms of the preceding note:

$$
\mathcal V_F=-\frac3{40}\mathcal B_2+\frac1{40}\mathcal B_3,
\qquad
\mathcal V_\tau U=\frac1{10}\sum_{i<j<k}\tau_{ijk}UR_{ijk},
\qquad
\mathcal V=\mathcal V_F+\mathcal V_\tau.
\tag{18}
$$

The bounded part is already evaluated by (3):

$$
\boxed{
\mathscr P\mathcal V_F\Psi
=\frac8{15}\mathcal Y-\frac56\Psi.
}
\tag{19}
$$

To retain the cubic contribution and its exact atomic cancellation, evaluate the total-rotation term rather than merely noting its energy support. With the rotation convention of the preceding note,

$$
[J_{ij},Q_\alpha]
=-\frac i2\sum_\beta(\gamma^{ij})_{\alpha\beta}Q_\beta,
\qquad
[R_{ij},\Gamma_\alpha]
=-\frac i2\sum_\beta(\gamma^{ij})_{\alpha\beta}\Gamma_\beta.
\tag{20}
$$

Consequently $\eta_{ij}=J_{ij}\Psi-\Psi R_{ij}$ is itself an actual $E$-energy Clifford intertwiner: $Q_\alpha\eta_{ij}=q\eta_{ij}\Gamma_\alpha$. Primitive regularity justifies the rotation and charge products; $\eta_{ij}$ need not lie in the span of $\Psi$.

For any such intertwiner $\eta$ and any matrix $A$ in the algebra generated by the right $\Gamma_\alpha$, the finite Clifford average gives

$$
\mathscr P(\eta A)=\eta\,\operatorname{tr}_{\rm Cl}(A),
\qquad
\operatorname{tr}_{\rm Cl}(R_{ij})=0,
\qquad
\operatorname{tr}_{\rm Cl}(R_{ij}^2)=\frac12.
\tag{21}
$$

Here $\operatorname{tr}_{\rm Cl}$ is the normalized trace on the 256-dimensional Clifford factor; the identity also holds with arbitrary multiplicity. It follows directly by averaging $A\mapsto\Gamma_\alpha A\Gamma_\alpha$. The last trace can also be read from the eight commuting two-generator terms in $R_{ij}$: each has coefficient $1/4$, so the normalized square trace is $8/16=1/2$.

Using $J_{ij}\Psi=\eta_{ij}+\Psi R_{ij}$ in (21), then summing the 36 spatial pairs, gives

$$
\boxed{
\mathscr P\sum_{i<j}J_{ij}\Psi R_{ij}=18\Psi.
}
\tag{22}
$$

Thus the exact pair-source identity from the preceding note yields

$$
\boxed{
\begin{aligned}
\mathscr P\mathcal V\Psi
&=\mathcal Y-\frac35\Psi,\\
\mathscr P\mathcal V_\tau\Psi
&=\frac7{15}\mathcal Y+\frac7{30}\Psi,\\
\mathscr P(I-P_E)\mathcal V_\tau\Psi
&=\frac78\mathscr P(I-P_E)\mathcal V_F\Psi.
\end{aligned}
}
\tag{23}
$$

The whole-atom values of the fermion, cubic and total inputs are respectively $-5\Psi/6$, $7\Psi/30$ and $-3\Psi/5$. They have been evaluated, not discarded. In particular the three source representations

$$
\mathcal Y
=\mathscr P\mathcal C\Psi
=\frac{15}{8}\mathscr P(\mathcal V_F+\tfrac56)\Psi
=\frac{15}{7}\mathscr P(\mathcal V_\tau-\tfrac7{30})\Psi
\tag{24}
$$

are equal on the actual point multiplet. Only the first two have bounded multiplication inputs. The last equality identifies the exact cubic correlation they retain. In particular,

$$
\|\mathscr P(I-P_E)\mathcal V_F\Psi\|
\le\frac{12}{5}d,
\qquad
\|\mathscr P(I-P_E)\mathcal V_\tau\Psi\|
\le\frac{21}{10}d.
\tag{25}
$$

These projected bounds do not bound the unfiltered weighted moment $\|r\sqrt{V_B}\Psi\|$ or remove any other charge polarization of the cubic vector.

## A bounded source operator with explicit locality

The constant correction in $\mathcal C$ has already removed the whole energy atom on the actual point column. Define the bounded column operator

$$
\mathcal A_{q,\delta}
=\frac{s+q}{3q}\chi_\delta(H/q^2)\mathscr P\mathcal C.
\tag{26}
$$

Then $\mathcal A_{q,\delta}\Psi=X_{q,\delta}$, and on arbitrary column inputs

$$
\|\mathcal A_{q,\delta}\|
\le\frac{1+\sqrt{1+2\delta}}3
\left(2+\frac92d\right).
\tag{27}
$$

If $a$ is a bounded real scalar Lipschitz multiplier with $\|\nabla a\|_\infty\le L_a$, then $[a,\mathcal C]=0$. The [complete smooth-charge filter calculus](point-angular-ward-source.md#weighted-smooth-charge-calculus) therefore gives the explicit rank and width cost

$$
\boxed{
\|[a,\mathcal A_{q,\delta}]\|
\le C_\chi\left(2+\frac92d\right)
\frac{L_a}{\delta q}.
}
\tag{28}
$$

For completeness, represent the left filter in (26) by its full sixteen smooth charge factors with fixed intermediate energy cutoffs. Its outer scalar symbol has height $O(1)$ and width $O(\delta)$ near each of $+1$ and $-1$, so its first absolute Fourier moment is $O(\delta^{-1})$. The remaining factors have fixed first moments. The charge symbol bound $\|[Q_\alpha,a]\|\le L_a/\sqrt2$ and the product rule give (28). Only one commutator is taken. No sharp physical atom or unbounded cubic multiplier is commuted through a position cutoff.

## Consequence and remaining capture

Equation (4) controls the entire positive-energy resonant angular response, not just a chosen shell. For the actual quadratic-response measure it reads

$$
\int_{(0,\infty)}(\sqrt\lambda-q)^4\,
d\mu_{\rm res}(\lambda)
\le\frac{81}{4}(N^2-1)^2-4.
\tag{29}
$$

Its atom at $q^2$ is killed exactly. The filtered source norm is still the specified part of this measure in the relative window; the upper bound does not force that part to vanish or stay positive.

The new estimate also supplies the rank bound left explicit in [the source Gram decomposition](point-source-gram-capture.md#exact-gram-decomposition). In that notation, $x=\|X_{q,\delta}\|\le C d$, so the physical band and Gram error $\sqrt\epsilon\,x+t$ is now an absolute bound. At fixed width in the mass window and $R\ge N^{18}$, its observation contribution is at most $CN^{19/4}R^{-1/2}$; the global transport contribution remains the previously stated $t$. Thus $R/N^{42}\to\infty$ makes those defects $o(1)$. It does not make the surviving source norm or its outside-core mass small.

The remaining question has become a bounded-spin response problem: estimate the actual norm or exterior occupation of $\chi_\delta(H/q^2)\mathscr P\mathcal C\Psi$. The exact variance (17) retains the competing polarization loss, and (23) retains the complete cubic correlation. Neither has a proved positive capture lower bound or an $o(1)$ upper bound in the mass window.

## Provenance

The unit entry and the published preceding note were reread in full. The Markdown style skill remains applied. The physical charge convention, primitive Schwartz domain, Ward source, mixed anticommutator and single-color Spin(9) Casimir are accepted own-unit inputs at their stated scopes. One focused helper derived the projected fermion commutator and its gamma sums; the route lead obtained the Casimir norm improvement, bounded source operator and absolute Gram consequence. Both derived the universal rotation atom. Only this new own-unit note is written. No unchanged proof is broadly re-audited, and no external source, other research unit, forum, AGENTS2.md, shared metadata or commit is used.
