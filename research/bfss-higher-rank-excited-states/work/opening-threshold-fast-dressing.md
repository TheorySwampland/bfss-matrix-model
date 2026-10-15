# Opening threshold fast dressing

Date: 2026-10-16. Batch: 051 continuation. Status: an actual fast-only exterior form inverse dresses a fixed finite positive child eigenspace. The complete source has a five-half-power mixed form gain, improved to three powers behind a smooth cutoff on the full nine-dimensional opening momentum. The internal neck, physical output cutoff, and inner interface are accounted for separately. Both estimates include unrestricted slow output and supply no full parent threshold limiting absorption principle. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

## Opening space and domain

Fix $\tau>0$ in the actual point spectrum of $h=H_2$, and let

$$
\Pi_\tau=\mathbf1_{\{\tau\}}(h),\qquad
\mathscr E_\tau=\operatorname{Ran}\Pi_\tau,\qquad
K_\tau=\tau-\tfrac12\Delta_y.
\tag{1}
$$

The whole eigenspace is used, including all its ordinary and fermionic multiplicities. It is finite dimensional and Schwartz by [positive SU(2) eigenfunction decay](su2-positive-eigenfunction-decay.md). It reduces every physical child charge. No projection onto a chosen magnetic vector or a nonlocal exact superspin component is inserted into a tube cutoff.

Choose one enlarged proper $2+1$ tube, with $r=\langle y\rangle>R_0$, $|B|<\delta r$, and a compact fast collar. Its minimal physical charge form gives a Dirichlet Hamiltonian. The covariant fast embedding $J$ has the exact slice density and a smooth compact fast kernel strictly inside the fast boundary. Put $P_f=JJ^*$ and $Q_f=1-P_f$. The projection is pointwise in $(B,y)$ and preserves the minimal form domain: it maps smooth compact tests to smooth compact tests, and the extraction/reconstruction graph bounds extend this property by closure.

Let $D_f$ be the closed physical form compression to $Q_fD(Q)$. The unrestricted annular estimate from [continuous source map](su3-continuous-source-map.md), followed by a compatible radial IMS partition, gives

$$
q_H[g]\ge c\|r^{1/2}g\|^2,
\qquad g\in Q_fD(Q),
\tag{2}
$$

after increasing $R_0$. The $O(r^{-2})$ partition cost is absorbed in the growing term. This is the complement of the fast vacuum inside the proper tube. The complement of the single opening eigenspace in the whole physical exterior has no such gap: it contains other open channels and the regular three-singleton channel.

Fix a bounded complex neighborhood $\mathcal U$ of $\tau$ and take $R_0$ so large that $D_f-\operatorname{Re}z\ge c'r$ there. The actual inverse

$$
R_f(z)=(D_f-z)^{-1}:
\mathcal D_f^*\longrightarrow\mathcal D_f
\tag{3}
$$

is holomorphic on $\mathcal U$, where $\mathcal D_f$ has the coercive physical form norm. It is defined on form-dual sources; no domain for a formal off-diagonal Hamiltonian product is presumed.

## Weighted inverse and collar

Scalar slow weights commute with $P_f$. A fast collar weight chosen identically one on both variables of its complete fast kernel also commutes with it. For a bounded real weight $\varphi$, the conjugated physical form satisfies

$$
\operatorname{Re}\bigl(q_H-z\bigr)
(e^{-\varphi}g,e^{\varphi}g)
=q_H[g]-\operatorname{Re}z\|g\|^2
-\tfrac12\|d\varphi\,g\|^2.
\tag{4}
$$

Thus sufficiently small bounded gradients preserve coercivity. Truncated logarithmic radial weights give every fixed polynomial weight after enlarging $R_0$. Truncated distance weights give exponential separated-support estimates in the physical form and form-dual norms. A distance weight in the internal slow variable is allowed because $P_f$ is pointwise there; no finite internal spectral projection has to commute with that weight.

In particular a source in a narrower internal and fast tube has an exponentially small $R_f$ response in a transverse collar a distance comparable with $R$ away, on $r\asymp R$. The same statement holds between separated radial annuli. The gap (2) permits stronger Agmon scales, but a fixed exponential rate suffices here. The construction uses one exterior inverse with one inner boundary throughout, not independent annular minimizers.

## Cut finite child embedding

Choose a real internal cutoff $\vartheta(B/r)$ supported in a strictly narrower tube than (2), with a macroscopic collar to its boundary. Its transitions have $|B|\asymp r$. On the finite child space define

$$
G_\tau(y)=\Pi_\tau\vartheta(B/r)^2\Pi_\tau,
\qquad
T_\tau(y)=\vartheta(B/r)\Pi_\tau G_\tau(y)^{-1/2},
\qquad I_\tau=JT_\tau.
\tag{5}
$$

For large $R_0$, $G_\tau$ is invertible and $I_\tau^*I_\tau=1$ exactly. Finite Schwartz moments, including the required derivative and polynomial-potential moments, give

$$
G_\tau-I=O_N(r^{-N}),\qquad
K T_\tau-T_\tau K_\tau=O_N(r^{-N}),
\quad K=h-\tfrac12\Delta_y,
\tag{6}
$$

for every prescribed $N$. The second estimate is from the outer $H^1$ graph into the slow form dual, and in fact into $L^2$ on the fixed finite child source class. Differentiating the Gram factor or a cutoff consumes only finitely many of the available Schwartz seminorms.

For the same reason the true internal-neck transport has arbitrarily small tails in both slots:

$$
\Pi_\tau[S_\alpha,\vartheta],\qquad
[S_\alpha,\vartheta]\Pi_\tau
=O_N(r^{-N})
\tag{7}
$$

in the corresponding slow charge graphs, with the adjoint placement understood separately. Indeed $[S_\alpha,\vartheta]$ is supported where $|B|\asymp r$, has size $O(r^{-1})$, and its finite child bra or ket has every required internal moment. This is an operator estimate against arbitrary opposite-slot input. It does not assign compact support to the output of $\Pi_\tau$: (5) restores the actual output cutoff before physical reconstruction.

## Exact dressing and source

For an opening form vector $f$, define the fast form-dual source by

$$
b_\tau f(g)=q_H(g,I_\tau f),
\qquad g\in\mathcal D_f.
\tag{8}
$$

Its energy term vanishes by fast orthogonality. On an annulus the actual charge blocks satisfy

$$
\begin{aligned}
\|(A-S)u\|&\le CR^{-3}m(u)+CR^{-5/2}\|u\|,\\
\|Bu\|&\le CR^{-3/2}m(u)+CR^{-1}\|u\|,\\
\|Ug\|&\le C\bigl(R^{-3/2}\|Qg\|+R^{-1}\|g\|\bigr),
\end{aligned}
\tag{9}
$$

where $m(u)=(q_K[u]+\|u\|^2)^{1/2}$. These bounds hold on all child types. The needed replacement for high-type coercivity is the local estimate

$$
\|\nabla_{B,y}u\|^2+\|\mathcal C(B)u\|^2
\le Cq_K[u]+CR\|u\|^2
\tag{10}
$$

on $|B|\le\delta R$. Its additional $\sqrt R$ is already absorbed in the displayed powers in (9).

The bounded form factors in the exact charge Schur identity give, on the finite opening input,

$$
\|R_f(z)b_\tau f\|\le CR^{-3/2}\|f\|_{H^1_y},
\qquad
\|Q R_f(z)b_\tau f\|\le CR^{-1}\|f\|_{H^1_y}.
\tag{11}
$$

These are graph estimates for the actual solution of (3). Weighted summation and the separated-annulus estimates extend them to the corresponding global weighted spaces.

Choose a physical output cutoff $\theta_{\rm out}$ equal to one on a neighborhood of the entire kernel of $I_\tau$ and its required derivatives, and vanishing before the enlarged transverse boundary. Its fast factor is one on the complete kernel of $P_f$, so it commutes with $P_f$. Its derivatives are $O(r^{-1})$ and are separated from the source in (8). Define

$$
\boxed{\ J_d(z)f=I_\tau f-\theta_{\rm out}R_f(z)b_\tau f.\ }
\tag{12}
$$

It is an actual physical form-domain map on the exterior, including the physical output cutoff. Fast orthogonality and $\theta_{\rm out}I_\tau=I_\tau$ give

$$
I_\tau^*J_d(z)=1,
\qquad J_d(\bar z)^*I_\tau=1.
\tag{13}
$$

No fiberwise Gram normalization of a differential dressing is used.

Let $V_f(z)$ be the exact fast-only Schur correction on the full retained slow space of this proper tube. Completion of the physical form square, or its holomorphic polarized version, gives the complete identity

$$
\boxed{\ (H-z)J_d(z)=I_\tau(K_\tau-z)+\mathcal E_\tau(z),\ }
\tag{14}
$$

where, in the actual exterior form dual,

$$
\begin{aligned}
\mathcal E_\tau(z)
={}&\theta_{\rm out}J V_f(z)T_\tau
+\theta_{\rm out}J(KT_\tau-T_\tau K_\tau)\\
&-[H,\theta_{\rm out}]R_f(z)b_\tau.
\end{aligned}
\tag{15}
$$

All products in (15) have their form interpretation. The cutoff commutator is retained as the exact form-dual source. For example $[H,\theta]=Q[Q,\theta]+[Q,\theta]Q$, and its pairing is controlled by the local physical charge graphs and $|d\theta|\le C/r$. The collar estimate makes its tail smaller than every prescribed inverse power. Equation (6) gives the same conclusion for the second term of (15).

Equations (12)--(15) first hold with the common inner Dirichlet boundary. Transverse zero extension is legitimate because $\theta_{\rm out}$ vanishes in a collar. If these fields are instead interpreted against full-space tests crossing the inner boundary, the true inner conormal distribution must be added to (15). Equivalently one may apply a smooth inner radial cutoff and retain its compact collar commutator. That bounded-radius interface term is not discarded or declared rapidly small. Its treatment belongs to the matching/reference core.

The left source in (14) is $I_\tau(K_\tau-z)$, not $J_d(z)(K_\tau-z)$. This placement is useful for a penalty reference: for $P_\tau^{\rm ext}=I_\tau I_\tau^*$ and fixed $\gamma$,

$$
(H+\gamma P_\tau^{\rm ext}-z)J_d(z)
=I_\tau(K_\tau+\gamma-z)+\mathcal E_\tau(z).
\tag{16}
$$

There is no extra $\gamma(J_d-I_\tau)$ defect, by (13).

## Mixed five-half-power estimate

For an opening input supported inside a smaller annular tube, and an arbitrary slow test $u$ in the larger annular form domain, the local fast Schur calculation gives

$$
\boxed{
|V_f(z)(u,T_\tau f)|
\le C_\tau R^{-5/2}m(u)\|f\|_{H^1_y}.
}
\tag{17}
$$

This follows from [local Schur comparison](threshold-local-schur-comparison.md) with the unrestricted bounds (9). In the mixed expansion, the retained diagonal terms have orders $R^{-3}$ and $R^{-5/2}$; the $T_zA$--$V_zB$ term has order $R^{-5/2}$; and the near-isometry remainder has order $R^{-3}$. The possible minimal-charge boundary-cokernel term is paired with the interior opening source $BT_\tau f$, whose overlap is arbitrarily small by the nested-collar argument. The opposite slow test need not have high ordinary type or interior support. Thus (17) is not inferred by polarizing a diagonal estimate outside its domain of validity.

For complex $z$, the form resolvent identity changes the real-energy Schur form by $(z-E)b^*R_f(z)R_f(E)b$. The two normalized mixed sources are $O(R^{-1})$ in their slow graphs, and the extra inverse costs $O(R^{-1})$; this difference is $O(R^{-3})$. Hence (17) holds on the fixed complex neighborhood as well.

To globalize, compare the one inverse (3) with an enlarged annular Dirichlet inverse only on the interior source in (8). Their fast projections agree. The radial and transverse comparison cutoffs commute with $P_f$, and the response is exponentially small on their derivative supports by (4). The geometric resolvent identity therefore changes (17) by an exponentially small form pairing. Separated radial blocks are exponentially bounded directly. Weighted dyadic summation now gives, for every fixed finite interval of $a$,

$$
V_f(z)T_\tau:\mathcal X_a^\tau\longrightarrow\mathcal Y_{a+5/2},
\tag{18}
$$

where $\mathcal X_a^\tau=\{f:r^af\in H^1_y(\mathscr E_\tau)\}$, the full slow space has norm $\|r^au\|+\|S(r^au)\|$, and $\mathcal Y_a$ is the dual of its weight-$-a$ space. The first bounded radial collar contributes a bounded form with its actual fixed-domain constants. It is not used to infer a radius-uniform far-tail coefficient.

The actual extraction maps a physical weighted charge graph to the corresponding full slow graph. Consequently (15) and (18) imply the physical mixed source estimate, with $\mathcal D_a=\{v:\rho^av\in D(Q)\}$,

$$
\boxed{
\mathcal E_\tau(z):\mathcal X_a^\tau
\longrightarrow (\mathcal D_{-a-5/2})^*.
}
\tag{19}
$$

On far tails its bilinear norm has the concrete form

$$
|\langle v,\mathcal E_\tau(z)f\rangle|
\le C R^{s+t-5/2}
\|v\|_{\mathcal D_{-t}}\|f\|_{\mathcal X_{-s}^\tau},
\qquad s+t<5/2,
\tag{20}
$$

when the relevant near-diagonal supports lie beyond $R$; separated pieces have the stronger exponential bound. Thus the opening threshold weight $s>1$ and the regular weight $t>1/2$ are compatible. For example any $1<s<5/4$ permits $t>1/2$ sufficiently close to $1/2$. If a threshold-to-threshold block is estimated by the same gain, it requires $2s<5/2$. All these statements concern physical form-dual sources, not an unjustified $L^2$ bound for a differentiated error.

## Smooth opening gain beyond five halves

There is a stronger actual source estimate with a smooth cutoff on the opening input. Let $\chi\in C_c^\infty(\mathbb R)$ and use $\chi(T_y)$, $T_y=-\Delta_y/2$, with the full nine-dimensional physical momentum. This imposes no angular-label or finite spherical-harmonic restriction. On far annuli,

$$
\boxed{
\mathcal E_\tau(z)\chi(T_y):
L^2_a(\mathbb R^9;\mathscr E_\tau)
\longrightarrow (\mathcal D_{-a-3})^*.
}
\tag{21}
$$

The fixed inner collar has the same explicit qualification as (19). The cutoff is essential to the assertion in (21); the unrestricted first-order input graph estimate proved above remains (19).

Here is a finite-source derivation of the extra half power. Work on $y=Rx$, $\eta=R^{-1/2}$, and take

$$
S=S_{\rm child}+\Gamma\cdot p_y,
\qquad p_y=-i\nabla_y=-i\eta^2\nabla_x.
\tag{22}
$$

Use the actual charge blocks and normal-graph recurrence of [next charge jet](positive-threshold-next-charge-jet.md), on the full fast complement. A nonradial physical momentum contributes to the previously allowed $\eta^3$ normal charge coefficient and later coefficients. It introduces no earlier power. Each derivative of an intervening coefficient in the normalized annular variable contributes the physical factor $R^{-1}=\eta^2$. Thus the same ordered recurrence applies with the full vector in (22), retaining every coefficient derivative and frame term. The finite child columns are Schwartz; all intermediate child words are left unprojected.

Write $F_Q(X)=B+CX-XA-XB^*X$. The existing coefficients $x_3,\ldots,x_6$ cancel its powers $\eta^2$ through $\eta^5$. Add the actual coefficient

$$
x_7=-c^{-1}\,[\eta^6]F_Q
\left(\eta^3x_3+\eta^4x_4+\eta^5x_5+\eta^6x_6\right),
\qquad
X_7=\sum_{j=3}^7\eta^jx_j.
\tag{23}
$$

The notation $[\eta^6]$ means the coefficient of the fully ordered physical composition. In particular it includes coefficient derivatives, the actual $\eta^6$ normal source, and the lifted slow/frame terms. The nonlinear graph term first enters at $\eta^8$ and does not obstruct solving (23). The scalar fast inverse $c^{-1}$ exists with the fixed finite oscillator and parameter bounds. A sufficiently high but finite collection of child, oscillator, and center Sobolev seminorms controls the actual Taylor remainder. This is a finite-source estimate, not a convergent expansion on the unrestricted slow Hilbert space.

Equation (23) gives $F_Q(X_7)=O(\eta^7)$. The exact charge-square graph identity

$$
F_H(X)=(C-XB^*)F_Q(X)+F_Q(X)(A+B^*X)
\tag{24}
$$

therefore gives $F_H(X_7)=O(\eta^6)$. The retained contribution has the same order: the normalized retained charge has no $\eta^5$ coefficient by fast-boson reflection, and its first possible interaction is $\eta^6$. This parity assertion holds on the full slow output, before any final child projection. Equivalently, the order-five contraction $\beta^*c^{-1}\beta$ has odd fast reflection parity and vanishes. Since the graph Gram correction starts at $X_7^*X_7=O(\eta^6)$, it cannot be hiding an order-five term. The direct retained metric correction also starts at $\eta^6$, including transverse physical momentum.

Consequently the actual unnormalized physical column $W_7=I_\tau+X_7$ satisfies, with the same cutoffs as above and a fixed finite integer $M$,

$$
\boxed{\begin{aligned}
X_7&=O(r^{-3/2}):H_y^M\longrightarrow L^2_{\rm phys},\\
B_7:=HW_7-W_7K_\tau
&=O(r^{-3}):H_y^M\longrightarrow L^2_{\rm phys}.
\end{aligned}}
\tag{25}
$$

The fast projection makes $I_\tau^*X_7=0$. Internal and fast output cutoffs, with sufficiently many of the fixed finite seminorms chosen initially, change (25) by $O_N(r^{-N})$ on a possibly larger fixed graph. Compact-group averaging of the corrections preserves the Hamiltonian identity and these estimates if a covariant construction is desired; no claim about an averaged individual charge identity is needed. The coefficients' values are not required for the order in (25).

The conversion from (25) to the exact fast inverse uses an unrestricted output estimate. If $g=R_f(z)v$ with $v\in L^2_{\rm fast}$ localized at $r\asymp R$, then

$$
\|g\|\le CR^{-1}\|v\|,
\qquad \|Qg\|\le CR^{-1/2}\|v\|.
$$

Using (9), $\|Ug\|\le CR^{-2}\|v\|$, whereas $\|Cg\|\le CR^{-1/2}\|v\|$. For an arbitrary slow test $u$, the exact mixed source pairing is $\langle Au,Ug\rangle+\langle Bu,Cg\rangle$. Hence

$$
\boxed{
\|b_{\rm full}^*R_f(z)\|_{L^2_{\rm fast}\to\text{slow form dual}}
\le CR^{-3/2}.
}
\tag{26}
$$

Before the harmless transverse recut, the exact complementary equation gives

$$
\begin{aligned}
J_d(z)
&=W_7-R_f(z)\bigl[X_7(K_\tau-z)+Q_fB_7\bigr],\\
\mathcal E_\tau(z)
&=P_fB_7-b_{\rm full}^*R_f(z)
\bigl[X_7(K_\tau-z)+Q_fB_7\bigr],
\end{aligned}
\tag{27}
$$

with the retained isometric identification understood in the second line. The exact source placement remains $I_\tau(K_\tau-z)$. The recut adds precisely the rapid neck terms already present in (15), and the inner interface qualification is unchanged.

After multiplication by $\chi(T_y)$, every fixed outer Sobolev norm and the factor $K_\tau-z$ are bounded. The three contributions in the second line of (27) have orders $R^{-3}$, $R^{-3}$, and $R^{-9/2}$, respectively. This proves the one-leg estimate (21) with unrestricted physical output. Smooth free spectral localization has a rapidly decreasing off-diagonal kernel and preserves every fixed polynomial weight. The same conclusion on an exterior Dirichlet center space follows from the smooth functional calculus and its separated-collar estimate; the fixed inner block remains explicit. Thus nonlocality of $\chi(T_y)$ causes no lost radial power in the weighted annular summation.

In mixed threshold and regular spaces, (21) supplies a far-tail coefficient $CR^{s+t-3}$ whenever $s+t<3$. It supplies an opening-to-opening coefficient $CR^{2s-3}$ for $1<s<3/2$. These are source estimates behind the fixed full-momentum cutoff. Removing that cutoff requires a separate exact elliptic treatment of the high opening kinetic energy; it is not inferred from smooth-source control.

## Frame and principal-part qualification

The internal proper/regular neck is harmless in this source class by (7). A directional frame cutoff $\omega(y/|y|)$ is different: its charge commutator is $O(r^{-1})$ even on $\mathscr E_\tau$. Such terms must be glued as the same covariant opening channel before a norm is taken. Use the global covariant embedding, or its compatible bundle charts with their actual transition maps; do not treat copies of one opening field on overlapping angular patches as independent physical channels. Distinct deep binary cluster regions can be handled with the fixed finite physical channel cover after its Weyl/gauge identifications.

The uncorrected fast opening coupling is only $O(r^{-1})$ at charge level and can be $O(r^{-1/2})$ in a Hamiltonian source norm. Finite child moments remove the neck transport; they do not by themselves improve that raw fast block. Its elimination in (12)--(17) is essential.

Finally, (19) is a two-slot first-order graph estimate and can contain a second-order principal perturbation. Compact support of such a form does not make it compact from $H^1$ to $H^{-1}$. Thus (20) supplies far-exterior smallness for a coercive/Neumann step, not Fredholm compactness by itself. A principal-matched reference, an appropriate smoothing sandwich, or another separate compactness argument is still required where compactness is used. The true inner interface source also remains part of that reference construction.

The completed result is the actual opening dressing, its exact left-source identity, and its unrestricted mixed weighted source estimate. A global strict current for the regular complement, a symmetric threshold inversion, and exclusion or subtraction of parent threshold eigenvectors are separate tasks; no unrestricted positive-threshold resolvent theorem is asserted here.
