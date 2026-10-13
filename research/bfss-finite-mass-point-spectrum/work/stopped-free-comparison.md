# Spectator comparison in the actual stopped current

## Result and scope

The thirty-fourth-batch [common-limit extension](stopped-current-limit.md) supplies the missing compatibility proof: the complete stopped current equals the ancestor current plus this spectator current minus an ordinary weighted descendant-free pairing, using a common rational regularization. The remaining descendant-free/angular contribution is still uncontrolled. The separate-limit proof below remains its spectator input.

The stopped-spectator current of an original forest insertion has a perturbative bound on the actual analyzed coefficient. The proof uses the actual fast contractions and their adjoints. It neither identifies different interacting products nor replaces a contraction Gram operator by the identity.

Fix an insertion at ancestor $v$, write

$$
U_\alpha=W^{\rm loc}_\alpha-K^{\rm loc}_\alpha,
\qquad H=G_{m-1}\cdots G_{k+1},\qquad
u=\eta_{k+1},\qquad \eta=Hu,\qquad
\mathcal B_\alpha=HU_\alpha H^*,
\tag{1}
$$

and let $A_o$ dilate exactly the terminal stopped factors outside $v$. The original core, every original angular weight, all fast gates, and all later stopping choices occur in (1). For

$$
A_{o,\epsilon}=A_o(1+\epsilon^2A_o^2)^{-1},
$$

the actual insertion current

$$
\mathcal J_{o,k}
=\frac q{16}\lim_{\epsilon\downarrow0}
\sum_\alpha\operatorname{Re}
\langle\eta\Gamma_\alpha,
i[\mathcal B_\alpha,A_{o,\epsilon}]\eta\rangle
\tag{2}
$$

exists and satisfies (29) below. Its sum over the at most $N-1$ insertions is $o(q^2\|\Psi\|^2)$ at a sufficiently large polynomial floor on the physical massive band. This is an estimate for the original retained insertions under their actual spectator generators, not an estimate for a model scalar partition.

The mechanism has three parts: disjoint refinements can be reordered with an inverse-square error; the local insertion passes through outside refinement with a five-halves weighted error; and the now fixed outside stopped dilation passes through inside refinement with a bounded row. The three-halves reconstruction estimate is exactly sufficient to pair the remaining compatibility defect with weighted dilation.

The released-free descendant current and its angular coefficient comparison remain unresolved. In particular this note does not assert that the finite-mass point-spectrum question is decided, or that the complete residual in (36) of [Actual transport of the stopped radial current](stopped-fast-transport.md) is small. That residual uses a common stopped-generator regularization. Identification with separately regularized insertion pieces also requires retaining the relevant limit argument; the compact-core generator identity alone is insufficient.

This is a thirty-third-batch derivation, pending review. The entry was reread in full. Inputs are [Adaptive physical forest frame](adaptive-forest-frame.md), [Recursive eigenstate source](recursive-eigenstate-source.md), [Stopped-child current and internal energy](stopped-child-current.md), and [Actual transport of the stopped radial current](stopped-fast-transport.md). The proof below concerns the canonical factorization and the original radial moving floor used in those notes.

## Notation and forced budget

Write $R=R_0$, $M=\|\Psi\|$, $q=\sqrt\varepsilon$, and use the current canonical weight

$$
\Omega^2=R^2+\sum\text{all surviving bosonic coordinate squares}.
$$

Output and input subscripts on weights are suppressed when their spaces are determined by the intervening map. On every extraction kernel,

$$
\Omega_{\rm old}^2=\Omega_{\rm new}^2+|t|^2,
\qquad |t|\le2.
\tag{3}
$$

Consequently a sequence of at most $N$ actual maps or adjoints transports every fixed weight with constants bounded by $(1+4N/R^2)^{|p|/2}$. Below $R^2\ge8N$ absorbs these constants. The word polynomial always includes fixed profile norms and powers of $\delta^{-1}=8\sqrt N$; no optimal rank exponent is claimed.

The actual prefix $u$ satisfies the corrected forced equation inherited from the physical eigenmultiplet. The source theorem supplies a polynomial $D_N$ with

$$
\|\Omega^{3/2}(I-H^*H)u\|\le D_NM.
\tag{4}
$$

The same forced recurrence applies if the still active factors are selected in a different deterministic order. Indeed its local input is the canonical product equation with $\Omega g_\alpha\in L^2$, not an eigenvalue equation for the selected child. Retain the inherited correction before starting the new sequence and compress it exactly at every step. Its inverse-radius bound supplies the required one-power forcing, and its action on each three-halves discard has weight five-halves. Thus the recurrence and its polynomial radius condition are unchanged by reordering the chosen factors.

In particular, every reordered intermediate coefficient $\zeta$ used below obeys, after a polynomial enlargement of $R$,

$$
\|\zeta\|\le M,\qquad
E_{\rm can}[\zeta]^{1/2}\le CqM,
\tag{5}
$$

on $a_*/(2N)\le q^2\le b_*/(2N)$. The existing weighted partial-dilation estimate applies to any chosen subset of its interacting or free coordinates:

$$
K_A(\zeta):=\|\Omega^{-3/2}A\zeta\|
\le C\left(R^{-1/2}E_{\rm can}[\zeta]^{1/2}
+N^{3/4}M+N^2R^{-3/2}M\right).
\tag{6}
$$

The derivative in (6) is distributional. The corresponding rational regularizations converge in this weighted space and are bounded there by twice the right side. No outer moment is assumed.

## Interchange of two disjoint refinements

Suppose $A$ and $B$ are distinct active factors. Factor the original one-step analysis as

$$
G_A=W_AR_A.
\tag{7}
$$

Here $R_A$ is the scalar partition column with the original radial core/exterior profiles, and $W_A$ contains the own-factor angular weights and the diagonal core/fast analysis maps. Thus $W_A$ is a contraction and contains only data of factor $A$. Its Gaussian, common band, orthogonal chart, angular partition, and fixed fast gate are independent of factor $B$.

An auxiliary extension collar does not obstruct this representation. On the actual exterior support, the selected slow radius is at least a fixed polynomial-in-rank multiple of $R$ and $|t_A|\le2$. Choose a smooth own-factor collar equal to one on a neighborhood of that support and vanishing below a smaller radius. Replacing an auxiliary spectator-dependent extension by this collar leaves the actual analysis map unchanged, including its derivatives. This replacement concerns only an extension outside actual support. It would not remove genuine spectator dependence in Gaussian or angular data; such dependence is absent in the construction used here.

After the canonical graded identification of the two output products, the own-factor maps $W_A,W_B$ commute. Define

$$
D_{B|A}=R_B^{[A]}W_A-W_AR_B.
$$

The exact interchange defect is

$$
\begin{aligned}
\Delta_{AB}
&=G_B^{[A]}G_A-\Pi G_A^{[B]}G_B\\
&=W_BD_{B|A}R_A-\Pi W_AD_{A|B}R_B.
\end{aligned}
\tag{8}
$$

The radial columns before extraction commute. On a core branch $D_{B|A}=0$. On a fast-removal branch its kernel contains the exact difference $R_B(A_{\rm out})-R_B(A_{\rm in})$, and $|A_{\rm in}|^2-|A_{\rm out}|^2=|t_A|^2$. For $z_B=r_B/R_{c,B}$,

$$
\partial_{|A|^2}\rho_B(z_B)
=-\frac{\delta^2}{2R_{c,B}^2}z_B\rho_B'(z_B),
\qquad
R_{c,B}^2=R^2+\delta^2|s_B|^2.
\tag{9}
$$

On its derivative support $r_B\asymp R_{c,B}$, so $\delta^2\Omega^2/R_{c,B}^2\le C$. The radial-column square-sum derivative bound and the original angular partition identity now imply, for every fixed real $p$,

$$
\boxed{
\|\Omega_{\rm out}^{p+2}\Delta_{AB}\Omega_{\rm in}^{-p}\|
\le C_p.
}
\tag{10}
$$

At most eight units of squared fast radius disappear in (8), which controls the weight comparison in (10). The direct-sum estimate uses the maximum component norm; there is no root-label count.

Mark the entire selected ancestor $v$ after insertion. Every later active factor is wholly inside or outside this mark. Interchange adjacent independent operations until all outside factors have been completely processed before the inside factors. The terminal rooted partitions and stopped flags are the same in the two orders; only their scalar moving-floor weights differ. The canonical graded relabelling identifies their terminal spaces. One can implement the interchange on the finite padded decision tree, keeping every core and exterior outcome. Each branch needs at most $N^2$ adjacent interchanges, and the direct sums are contractions. If $F$ is the outside-first analysis and $K$ the following inside-only analysis, then

$$
H=KF+E_{\rm re},\qquad
\boxed{
\|\Omega_{\rm out}^{p+2}E_{\rm re}\Omega_{\rm in}^{-p}\|
\le P_{{\rm re},N},\qquad P_{{\rm re},N}\le C_pN^2.
}
\tag{11}
$$

All subsequent uses of (11) keep $E_{\rm re}$ explicitly.

## Outside parameter of the original insertion

Let $s$ denote all coordinates outside $v$ at the insertion and let $\sigma=|s|^2$. The original local insertion has the structural form

$$
\boxed{
U_\alpha(s)=A_\alpha(\sigma)+B_\alpha(\sigma)c_{o,\alpha}(s).
}
\tag{12}
$$

$A_\alpha$ is odd on the selected-factor space; $B_\alpha$ is even. They are operator families on the selected direct sum, so (12) retains the cross-label kernels. This formula follows directly from the scalar frame: each weight depends on outside coordinates only through $R_c(\sigma)$, and

$$
-i c_\alpha(da_j)
=-i c_{v,\alpha}(d_va_j)
-i\beta_j(\sigma)c_{o,\alpha}(s).
$$

Therefore $\mathcal C=LV^*+VL^*$ has the same two-term form. The selected fast map $\Gamma_v$ is even, so $K^{\rm loc}=\Gamma_v\mathcal C\Gamma_v^*$ preserves that form. The collared diagonal $W^{\rm loc}$ contributes only to $A$.

There are polynomial constants $a_N,p_N$, uniform in charge and current labels, such that

$$
\begin{aligned}
\|\Omega U\|+\|\Omega^{5/2}U\Omega^{-3/2}\|&\le a_N,\\
\|\Omega^3\partial_\sigma A\|
+\|\Omega^2B\|
+\|\Omega^4\partial_\sigma B\|&\le p_N.
\end{aligned}
\tag{13}
$$

The same bounds hold with fixed weights inserted on both sides. For the derivative of $A$, differentiate the original radial profiles and the actual diagonal extension collar. Each new derivative is $\delta^2/R_c^2$ on a transition region, in addition to the original inverse-radius bound. For $B$, the outside differential has coefficient $O(\delta^2/R_c^2)$ and its $\sigma$ derivative has coefficient $O(\delta^4/R_c^4)$. The transition relation between $R_c$ and $\delta\Omega$, together with the original polynomial angular/gap constants, proves (13). No differentiation of an angular factor in an outside direction is involved. The fast maps in this assertion can be represented with the own-factor auxiliary collars of (7). For this use the collar plateau is chosen to contain the support of the scalar weights and their first derivatives: every nonzero exterior row or column of $\mathcal C$ remains in the same enlarged root cone and above the exterior radial threshold. Thus the replacement also leaves $\Gamma_v\mathcal C\Gamma_v^*$ unchanged, not merely $G_v$.

## Insertion transport through outside extraction

Consider one original outside refinement $G_o=\Gamma_oV_o$. Define $U_\alpha^{\rm new}$ by (12), using all surviving outside coordinates after that refinement. It is diagonal in the newly produced outside labels and remains an operator on the selected direct sum. Exactly,

$$
G_oU-U^{\rm new}G_o
=\Gamma_o[V_o,U]
+(\Gamma_oU-U^{\rm new}\Gamma_o)V_o.
\tag{14}
$$

The first term in (14) is not zero. The outside partition depends on the current selected radius, and $U$ has selected cross-label fast kernels. To estimate it, denote its scalar weight on selected output coordinates by $a_{\rm can}$ and the same formula in common selected physical coordinates by $a_{\rm phys}$. Since $a_{\rm phys}$ is common to all selected copied labels, it commutes with the scalar connection $\mathcal C$. Put

$$
D=a_{\rm can}\Gamma_v-\Gamma_va_{\rm phys}.
$$

For the geometric part $U=-\Gamma_v\mathcal C\Gamma_v^*$, the exact commutator is

$$
[a_{\rm can},U]
=-D\mathcal C\Gamma_v^*+\Gamma_v\mathcal C D^*.
\tag{15}
$$

The diagonal part commutes with $a_{\rm can}$. In (15), the physical selected radius squared differs from the canonical selected radius squared by $|t_v|^2\le4$. The derivative of the outside scalar weight with respect to that squared radius is $O(\Omega^{-2})$, as in (9). Hence $D$ has weighted order minus two, and (15) has weighted order minus three. The scalar-column estimate includes the outside core weight as well as its exterior weights.

For the second term of (14), the exact chart relations are

$$
|s_{\rm old}|^2=|s_{\rm new}|^2+|t_o|^2,
\qquad
c_o(s_{\rm old})=c_o(s_{\rm new})+c_{\rm fast}(t_o).
\tag{16}
$$

Evenness of $\Gamma_o$ gives the slow Clifford intertwining without an additional graded sign. Equations (12)--(13) bound the difference kernel by

$$
C p_N\bigl(\Omega^{-2}|t_o|+\Omega^{-3}|t_o|^2\bigr).
\tag{17}
$$

On actual outside exterior support, $B_o\ge c\delta\Omega$. The established common-Gaussian moments

$$
\||t_o|J_o\|\le CN^{5/2}B_o^{-1/2},\qquad
\||t_o|^2J_o\|\le CN^5B_o^{-1}
$$

make (17) a five-halves weighted row. The core has zero replacement defect in (16), but retains its possible commutator (15). Thus

$$
\|\Omega^{5/2}(G_oU-U^{\rm new}G_o)\|
\le C\left[
a_NR^{-1/2}
+p_NN^{5/2}\delta^{-1/2}
+p_NN^5\delta^{-1}R^{-3/2}\right].
\tag{18}
$$

Telescope through the at most $N$ outside operations, with actual weighted analysis contractivity. The resulting outside-terminal operator $U^o_\alpha$ satisfies

$$
FU_\alpha=U^o_\alpha F+E_{U,\alpha},\qquad
\boxed{\|\Omega^{5/2}E_{U,\alpha}\|\le P_{U,N}},
\tag{19}
$$

where one may take $P_{U,N}$ to be $CN$ times the right side of (18). A radius-independent polynomial upper bound follows by replacing $R^{-1/2},R^{-3/2}$ by one. The families $U^o$ have the bounds (13) and are self-adjoint. They have not been substituted for the complete retained correction; (19) records precisely the error incurred at this one insertion.

## Common spectator dilation after reordering

After $F$, every outside factor has a fixed terminal label. Let $A_o^0$ dilate its stopped internal coordinates and leave its free centers fixed. The inside analysis $K$ leaves these coordinates and labels unchanged. It can depend on them only through the moving radial floor. Therefore

$$
X=A_oK-KA_o^0,\qquad \|X\|\le x_N,\qquad x_N\le CN.
\tag{20}
$$

Indeed the outside stopped Euler derivative of an inside radial argument $z=r/R_c$ is

$$
E_{o,\rm stop}z
=-z\frac{\delta^2|s_{o,\rm stop}|^2}{R_c^2}.
$$

Its coefficient has magnitude at most one. The inside angular factors, charts, Gaussian, and fixed gate are not differentiated. The original partition square-sum bound controls each one-step row, including the core. Telescoping gives (20). The adjoint domain relation follows from the same bounded flow derivative.

Unlike the original suffix, $K$ now has one compatible spectator generator on both sides. Also (12) gives a bounded commutator with that generator:

$$
\begin{aligned}
[A_o^0,U^o]
={}&-i\bigl(
2|s_{o,\rm stop}|^2\partial_\sigma A
+2|s_{o,\rm stop}|^2(\partial_\sigma B)c_o(s)
+B c_o(s_{o,\rm stop})\bigr),\\
\|\Omega[A_o^0,U^o]\|&\le K_{o,N},
\end{aligned}
\tag{21}
$$

for a polynomial $K_{o,N}$. Formula (21) applies on every fixed outside terminal product and permits arbitrary cross-label selected kernels. In particular $U^o\in C^1(A_o^0)$.

## Exact compatibility defect and current estimate

Set

$$
\xi=Fu,\qquad
d_H=(I-H^*H)u,\qquad
d=K^*\eta-\xi.
$$

Use (11) and (19), without an isometry substitution. The original insertion satisfies the exact identities

$$
\begin{aligned}
\mathcal B_\alpha\eta
&=KU^o_\alpha\xi+e_{1,\alpha},\\
e_{1,\alpha}
&=KE_{U,\alpha}u+E_{\rm re}U_\alpha u-HU_\alpha d_H,\\
d
&=K^*E_{\rm re}u-(I-K^*K)\xi.
\end{aligned}
\tag{22}
$$

The reordered forced recurrence described after (4) gives a polynomial $D_{K,N}$ with

$$
\|\Omega^{3/2}(I-K^*K)\xi\|\le D_{K,N}M.
$$

Using (4), (11), (13), and (19), define

$$
\begin{aligned}
E_{1,N}&=C\left(P_{U,N}+a_ND_N
+a_NP_{{\rm re},N}R^{-1/2}\right),\\
D'_N&=C\left(D_{K,N}+P_{{\rm re},N}R^{-1/2}\right).
\end{aligned}
$$

Then

$$
\boxed{
\|\Omega^{5/2}e_{1,\alpha}\|\le E_{1,N}M,\qquad
\|\Omega^{3/2}d\|\le D'_NM.
}
\tag{23}
$$

For example, the reordered error followed by $U$ has order minus three, so its five-halves norm gains $R^{-1/2}$. These bounds retain both nonisometric defects separately.

Put $A_{o,\epsilon}^0=A_o^0(1+\epsilon^2(A_o^0)^2)^{-1}$. The resolvent identity applied to (20) gives

$$
A_{o,\epsilon}K-KA_{o,\epsilon}^0=X_\epsilon,\qquad
\|X_\epsilon\|\le x_N,\qquad X_\epsilon\longrightarrow X
\text{ strongly}.
\tag{24}
$$

Indeed $A_\epsilon=(2\epsilon^2)^{-1}[(A-i/\epsilon)^{-1}+(A+i/\epsilon)^{-1}]$, and each resolvent difference contains $X$ between two resolvents of norm at most $\epsilon$.

For each charge the regularized insertion current is

$$
-2q\operatorname{Im}
\langle\mathcal B_\alpha\eta\Gamma_\alpha,
A_{o,\epsilon}\eta\rangle.
$$

Substitute (22), move $K^*$ using (24), and retain the actual $d$:

$$
\begin{aligned}
\langle\mathcal B_\alpha\eta\Gamma_\alpha,A_{o,\epsilon}\eta\rangle
={}&\langle U^o_\alpha\xi\Gamma_\alpha,A_{o,\epsilon}^0\xi\rangle\\
&+\langle U^o_\alpha\xi\Gamma_\alpha,A_{o,\epsilon}^0d\rangle\\
&+\langle U^o_\alpha\xi\Gamma_\alpha,X_\epsilon^*\eta\rangle\\
&+\langle e_{1,\alpha}\Gamma_\alpha,A_{o,\epsilon}\eta\rangle.
\end{aligned}
\tag{25}
$$

The first imaginary part in (25) is half the bounded $U^o$ commutator and costs at most $CK_{o,N}M^2/R$. The third line costs at most $Ca_Nx_NM^2/R$. The fourth line, by (6) and (23), costs at most

$$
\frac{CE_{1,N}}R M K_{A_o}(\eta).
\tag{26}
$$

For the second line move the bounded $A_{o,\epsilon}^0$ to $U^o\xi$. Decompose

$$
A_{o,\epsilon}^0U^o\xi
=U^oA_{o,\epsilon}^0\xi+[A_{o,\epsilon}^0,U^o]\xi.
$$

Self-adjointness moves the first $U^o$ onto $d$. The critical weighted bound is therefore

$$
\begin{aligned}
\big|\langle U^oA_{o,\epsilon}^0\xi\Gamma_\alpha,d\rangle\big|
&\le \frac{Ca_ND'_N}{R}M K_{A_o^0}(\xi),\\
\big|\langle[A_{o,\epsilon}^0,U^o]\xi\Gamma_\alpha,d\rangle\big|
&\le \frac{CK_{o,N}D'_N}{R^{5/2}}M^2.
\end{aligned}
\tag{27}
$$

The first estimate uses $\Omega^{5/2}U^o\Omega^{-3/2}$ and $\Omega^{3/2}d$. It never asks for an unweighted derivative of $d$. The second uses the ordinary bounded commutator and $\|d\|\le D'_NR^{-3/2}M$.

Every term in (25), after taking its imaginary part, now has a limit. The two weighted generator terms converge by (6); $X_\epsilon$ converges strongly; and the bounded commutators converge strongly because $U^o\in C^1(A_o^0)$. Thus (2) exists and

$$
\boxed{
\begin{aligned}
|\mathcal J_{o,k}|\le Cq\bigg[&
\frac{K_{o,N}+a_Nx_N}{R}M^2
+\frac{a_ND'_N}{R}M K_{A_o^0}(\xi)\\
&+\frac{E_{1,N}}R M K_{A_o}(\eta)
+\frac{K_{o,N}D'_N}{R^{5/2}}M^2
\bigg].
\end{aligned}
\tag{28}
$$

Normalized charge averaging introduces no factor of sixteen. Equations (5)--(6) turn the stage sum into the explicit polynomial-budget form

$$
\boxed{
\begin{aligned}
\sum_k|\mathcal J_{o,k}|
\le\frac{CqN}{R}M^2\bigg[
&K_{o,N}+a_Nx_N+K_{o,N}D'_NR^{-3/2}\\
&+(a_ND'_N+E_{1,N})
\left(qR^{-1/2}+N^{3/4}+N^2R^{-3/2}\right)
\bigg].
\end{aligned}
}
\tag{29}
$$

All coefficients have radius-independent polynomial upper bounds above the source floor. Since $q^{-1}\le C_{a_*}\sqrt N$, division by $q^2M^2$ gives a polynomial in $N$ times $R^{-1}$. Thus for any fixed $\epsilon>0$, an explicitly definable polynomial enlargement of $R$ from the displayed budgets makes (29) at most $\epsilon q^2M^2$.

## Remaining comparison

On compact canonical cores, the original insertion has the exact generator decomposition

$$
A_{\rm stop}-A_v^{\rm all}
=-A_{v,\rm free}+A_{v^c,\rm stop}.
\tag{30}
$$

The second generator on the right is exactly $A_o$ in this note. Its natural actual insertion current is controlled by (29). The first is different: its released free coordinates belong to descendants of $v$ and vary across the selected output labels already coupled by $U$. Reordering independent outside factors does not identify those descendant free derivative operators.

The common-canonical graph requirement in (35) of [Actual transport of the stopped radial current](stopped-fast-transport.md) therefore remains. In particular neither the three-halves norm defect nor the inverse-square order defect (11) gives the required free derivative comparison between the radial coefficients in that note's (31). A derivative of the mismatch is still needed there, or a direct bound on the original descendant-free and angular current.

There is also a regularization bookkeeping point when using (29) inside the complete stopped identity. Equation (30) is linear on a core, whereas the rational regularization of a sum of generators is not the sum of their rational regularizations. The full stopped correction current is known through its corrected forced equation; the ancestor current has a bounded commutator; and (2) now has its own controlled limit. This note proves (2) and (29) directly. It does not replace the common regularization in the full residual by separately regularized pieces without proving compatibility of those limits.

The new completed estimates are (10), (19), (23), and (29). They control the actual stopped-spectator insertion current while preserving the original fast reconstruction, scalar floor, and all compatibility defects. The descendant-free comparison and the complete retained internal-energy conclusion remain open.
