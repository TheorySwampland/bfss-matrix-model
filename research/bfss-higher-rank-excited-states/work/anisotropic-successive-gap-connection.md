# Successive-gap connection

Date: 2026-10-20. Batch: 058. Status: an actual two-gap phase-covering construction, together with a one-gap action obstruction and a gap-dependent amplification budget. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

The new construction connects a growing direction in one gap to a decaying direction in the next. It produces a finite excitation pulse with exponentially small transverse action at both exterior sections and a fixed fractional radial slowdown. This is different from concatenating two of the previously constructed decaying passages: those passages have incompatible action scales at sufficiently small comparable speeds.

All trajectories and estimates below concern the exact classical symmetric subsystem. The construction is finite, its constants depend on the selected gaps, and it does not decide infinite logarithmic escape or the original quantum BFSS spectral question.

## Setting

Use

$$
u''=-(3e^2+2w^2+u^2)u,\qquad
w''=-4w^3-2u^2w,\qquad e''=-6eu^2,
$$

$$
s=e',\quad X=(u,u')^T,\quad R=|X|^2,\quad
A=u'^2+(3e^2+2w^2)u^2+u^4/2,
$$

$$
H=2A+s^2+2w'^2+4w^4,\qquad a_H=(H/4)^{1/4}.
$$

The exact child coordinates and their feedback are

$$
w=aC(\theta),\quad w'=2a^2C'(\theta),\quad
C=\operatorname{cn}(\theta\mid1/2),
$$

$$
a'=-u^2CC',\qquad \theta'=2a+(u^2/a)C^2,
\qquad 4a^4=H-2A-s^2.
$$

Fix two consecutive bounded positive gaps $G_n=(b_n^-,b_n^+)$ and $G_{n+1}$ of the frozen transverse equation

$$
z''+[3e^2+2a_H^2C(2a_Ht)^2]z=0.
$$

Choose fixed sections $e_L,e_M,e_R$ in the stable bands before, between, and after these gaps, respectively. At a stable section use the positive normalized Floquet metric and action

$$
J=\tfrac12X^TG(e,a,\theta)X,\qquad \det G=1.
$$

The [previous band-edge result](anisotropic-band-edge-transfer.md) established the exact estimates

$$
|J'|\le C(s+u^2)J,\qquad |R'|\le MR,
$$

on fixed stable segments and on the whole finite corridor, respectively. It also established, on a compact gap interior,

$$
Z=P^{-1}X,\qquad
Z'=\left[\operatorname{diag}(-\gamma,+\gamma)+B\right]Z,
\qquad \|B\|\le C(s+u^2).
$$

All frame constants depend on the chosen compact segments. The matrix $B$ includes the actual radial drift, child-amplitude drift, child-phase drift, and cubic force.

## Two-gap pulse

For every sufficiently small $\sigma>0$, there exists a nonzero exact energy-$H$ trajectory crossing $e_L$ to $e_R$ such that

$$
\boxed{
 s_L=2\sigma,\qquad s_R=\sigma,\qquad
 0<J_M\le C\sigma^2,\qquad
 0<J_L+J_R\le C e^{-\kappa/\sigma}J_M.
}
$$

Here $C,\kappa>0$ and the allowed speed threshold depend on the fixed pair and sections. Moreover, for every $\varepsilon>0$ there are $c_\varepsilon,\sigma_\varepsilon>0$ such that this pulse satisfies

$$
J_M\ge c_\varepsilon\sigma^2e^{-\varepsilon/\sigma}
\qquad(0<\sigma<\sigma_\varepsilon).
$$

Consequently the middle action has zero exponential rate on the $1/\sigma$ scale,

$$
-\sigma\log(J_M/\sigma^2)\longrightarrow0,
$$

whereas both exterior actions are exponentially smaller than $J_M$.

The trajectory is selected to lie exactly on the instantaneous frozen unstable line at a section $p_1$ just inside the left edge of $G_n$, and exactly on the instantaneous frozen stable line at a section $q_2$ just before the right edge of $G_{n+1}$. These conditions yield forward growth through the first gap and forward decay through the second. They include the realized child amplitude and phase.

The total speed ratio is prescribed across the whole two-gap corridor. No individual speed ratio is prescribed for either gap.

## One-gap endpoint budget

A useful obstruction explains why the pulse needs different orientations in the two gaps. Consider any outward crossing of a fixed one-gap stable–gap–stable corridor, with

$$
\sigma\le s\le\Lambda\sigma,\qquad
\Delta s=s_L-s_R\ge0,
$$

where $\Lambda$ is fixed. For every $\varepsilon>0$, sufficiently small $\sigma$ gives

$$
\boxed{
 c_\varepsilon\sigma\Delta s\,e^{-\varepsilon/\sigma}
 \le J_L+J_R\le C\sigma\Delta s.
}
$$

There is no selected-line or phase hypothesis in this bound.

The exact radial identity gives

$$
\int u^2\,dt\le\Delta s/(6e_L).
$$

Fixed-window oscillator observability then gives $\sup R\le C\Delta s=O(\sigma)$ on the passage. Its endpoint windows can be one-sided. Thus $a-a_H=O(\sigma)$ and the compact-gap coefficient error is $B=O(\sigma)$.

Truncate the gap to $[p,q]$ by fixed thin strips. In its Floquet coordinates, integrate the stable component forward from $p$ and the unstable component backward from $q$. If $\gamma\ge\gamma_*>0$ and $\eta=\sup\|B\|$, variation of constants gives

$$
\sup|Z|\le C\bigl(|Z(p)|+|Z(q)|\bigr)
 +\frac{C\eta}{\gamma_*}\sup|Z|.
$$

For small $\sigma$ the last term is absorbed. A large interior pulse therefore cannot hide behind two small endpoint vectors within one compact gap.

Stable-band transport changes $J$ by bounded factors, since $\int s\,dt$ is the fixed separation width and $\int u^2\,dt=O(\sigma)$. Each edge strip of width $2\delta$ costs at most $e^{2M\delta/\sigma}$ in $R$, in either time direction. Choose the strips sufficiently thin before taking $\sigma\to0$. This yields

$$
\sup R\le C_\varepsilon e^{\varepsilon/\sigma}(J_L+J_R).
$$

The crossing duration is at most $D/\sigma$, so the radial identity implies

$$
\sigma\Delta s\le C_\varepsilon e^{\varepsilon/\sigma}(J_L+J_R).
$$

For the opposite inequality, use a fixed positive-width stable buffer at each exterior endpoint. Its action is comparable to the endpoint action and its duration is bounded below by a positive constant times $1/\sigma$. Summing the short-window observation inequality gives $J_L+J_R\le C\sigma\Delta s$.

In particular, a half-speed passage with exponentially tiny incoming action must emerge with action that is not exponentially tiny at any fixed positive rate on this scale. It must amplify the incoming excitation. The outgoing action of one previously selected decaying half-speed passage cannot directly supply the incoming action of another selected decaying half-speed passage at a fixed consecutive gap and comparable speed. Stable transport between the two sections only changes the action by a bounded factor.

## Oriented Floquet winding

Let $K=K(1/2)$ and use the full child phase circle $\theta\in\mathbb R/(4K\mathbb Z)$. The transverse coefficient has period $2K$ in this phase. In the $n$th gap, either real Floquet eigenvector can be chosen as an oriented unit-vector loop over $4K$, and that loop has winding $-n$ in the physical $(u,u')$ plane.

The periodic and antiperiodic edge zero counts are the Hill oscillation theorem; a primary-paper statement appears in [Bialy–Bor–Tabachnikov, §2.4, printed pp. 14–15](https://arxiv.org/pdf/2010.02719v3). The Lamé labeling by the number of zeros on $[0,2K)$ is also recorded in [DLMF §29.3(iv)](https://dlmf.nist.gov/29.3#iv). Inside an open gap the Floquet line continues from its edge without changing this count. Since the oscillator coefficient is positive, its physical phase rotates clockwise. Over $4K$ there are $2n$ zeros and the oriented vector makes $n$ clockwise turns.

This is a winding of oriented vectors over twice the coefficient period, not an identification of vector winding with projective winding over a single period. The multiplier sign over $2K$ is removed by passing to $4K$. Both the stable and unstable vector loops have the same degree $-n$.

The rescaling $x=2a_Ht$ puts the frozen equation into Lamé form with

$$
h=3e^2/(4a_H^2)+1/2,\qquad \nu(\nu+1)=1.
$$

The noninteger value $\nu=(\sqrt5-1)/2$ makes the paired Lamé edges distinct; their ordering and noncoalescence are given in [DLMF §29.3(ii)](https://dlmf.nist.gov/29.3#ii). Only the two selected positive open gaps are needed below.

## Shooting solid torus

Choose $q_2$ near the right edge of the second gap, retaining a fixed central core to its left. The core supplies an attenuation constant $c_0>0$. At $e=q_2$ prescribe

$$
s=h,\qquad X=\rho\,v^s_{n+1}(q_2,a,\vartheta),
\qquad \theta=\vartheta,
$$

where $v^s_{n+1}$ is an oriented unit stable vector and

$$
(\rho,h,\vartheta)\in\mathcal D_\sigma
=[0,\rho_{\max}]\times[3\sigma/4,5\sigma/4]
 \times\mathbb R/(4K\mathbb Z),
\qquad
\rho_{\max}^2=\sigma e^{-c_0/(2\sigma)}.
$$

The energy equation determines $a$ smoothly near $a_H$, uniformly in this parameter set. Its derivative with respect to $a$ at zero transverse amplitude and zero speed is $16a_H^3>0$.

Let $S_L,S_R$ be the exact speeds at the exterior sections. The same speed rectangle as in the previous note works even though the backward corridor now contains an earlier gap. Here are the needed facts, including the behavior away from the speed roots.

* Every shot reaches $e_L$ backward: $s\ge h>0$ backward, and the fixed energy bounds the variables while $e$ remains in the finite positive corridor. The backward section map is smooth on the whole solid torus.
* If $S_L\le2\sigma$, then $s\le2\sigma$ on that backward segment. The exact budget and observability give $R\le C\sigma$ and $a-a_H=O(\sigma)$. Backward expansion of the selected stable line across the fixed core of the last gap implies $\rho^2\le C\sigma e^{-c_0/\sigma}$. Hence $S_L>2\sigma$ on $\rho=\rho_{\max}$. On $\rho=0$, $S_L=h<2\sigma$.
* All rectangle shots reach $e_R$ forward. Their initial transverse amplitude is exponentially small. A sufficiently thin right edge strip costs less than this exponent, and the exact stable metric then controls the remaining segment. The total forward loss is $h-S_R=O(e^{-c_1/\sigma})$, uniformly in all three parameters. Thus $S_R<\sigma$ on $h=3\sigma/4$ and $S_R>\sigma$ on $h=5\sigma/4$.

Define

$$
F_1=S_L-2\sigma,\qquad F_2=S_R-\sigma.
$$

The two components have opposite strict signs on their respective rectangle faces, uniformly in $\vartheta$. The large-$\rho$ shots are allowed to have $S_L>2\sigma$ and large backward excitation. No small-feedback estimate is assumed for those shots when defining the angular map.

## Global angular map

Fix $p_1$ just inside the left edge of the first gap. The target angular map must exist on the entire solid torus, including the large-$\rho$ face.

First, $Y(p_1)=X(p_1)/\rho$ extends smoothly to $\rho=0$. At zero amplitude it is the nonzero solution of the transverse variational equation initialized by $v^s_{n+1}$. For $\rho>0$, the transverse equation along the realized trajectory is a linear homogeneous equation with its realized coefficient, so $X$ cannot vanish as a two-component vector. Thus $Y/|Y|$ is defined everywhere. Moving the backward section continuously from $q_2$ to $p_1$ is a nonvanishing homotopy, so the loop $\vartheta\mapsto Y(p_1)/|Y(p_1)|$ has winding $-(n+1)$.

Second, the exact child never reaches $(w,w')=(0,0)$ in finite time. Uniqueness would otherwise force it to be identically zero, contrary to its nonzero terminal amplitude. Consequently its section amplitude is positive and its phase is globally defined on the whole parameter set. Moving the section from $q_2$ to $p_1$ again supplies a homotopy, showing that

$$
\vartheta\longmapsto\theta(p_1)
$$

has degree one on the child phase circle. A uniform positive lower bound as $\sigma\to0$ is unnecessary; positivity for each compact shooting domain suffices.

Choose an amplitude interval about $a_H$ on which $p_1$ stays inside the first gap. Let $\chi:(0,\infty)\to(a_H-\eta,a_H+\eta)$ be smooth and equal to the identity on a smaller neighborhood of $a_H$. Define the target vector by

$$
V(\rho,h,\vartheta)
=v^u_n\bigl(p_1,\chi(a(p_1)),\theta(p_1)\bigr).
$$

This clamps only the amplitude argument of the target Floquet vector. It neither changes the physical solution nor changes either speed map or its boundary signs. The target loop has winding $-n$: the amplitude interval is contractible and the child phase map has degree one.

Identify the physical transverse plane with $\mathbb C$ and define

$$
g(\rho,h,\vartheta)
=\frac{Y(p_1)/|Y(p_1)|}{V(\rho,h,\vartheta)}\in S^1.
$$

The target vector is unit length. For every fixed $(\rho,h)$,

$$
\deg_\vartheta g=-(n+1)-(-n)=-1.
$$

Finally, every simultaneous speed root has $\sigma\le s\le2\sigma$ throughout the corridor. The budget and observability then imply $a=a_H+O(\sigma)$ everywhere. For small $\sigma$, $\chi(a(p_1))=a(p_1)$. Thus every selected zero lies in the unmodified region, where $g=1$ is exact alignment with the actual frozen unstable vector.

## Phase covering at fixed speed

Use the following elementary relative-degree lemma. Let $F=(F_1,F_2)$ and $g$ be continuous on a rectangle times a circle. Suppose $F_1$ has opposite strict signs on the first pair of rectangle faces, $F_2$ on the second pair, and the circle degree of $g$ is a fixed nonzero integer $d$. Then for every $\zeta\in S^1$ there is a point with

$$
F_1=F_2=0,\qquad g=\zeta.
$$

To prove it, homotope $F$ to the affine coordinate map of the rectangle. Its face signs prevent a preimage of $(0,0,\zeta)$ from crossing the boundary. At the affine endpoint the only possible preimages lie on the central circle, and their degree is $d$. Homotopy invariance of relative degree therefore gives a nonzero degree for the original map into $\mathbb R^2\times S^1$. This argument does not require a continuous choice of speed roots or a regularity assumption on their zero set.

Apply the lemma to the exact shooting map above, with $d=-1$ and $\zeta=1$. The resulting shot simultaneously has the two prescribed exterior speeds and exact unstable alignment at $p_1$. Its stable alignment at $q_2$ was built into the initial data. Since the two exterior speeds differ, $\rho>0$.

More generally the constrained speed-root set covers every relative angle $\zeta$. This is a covering statement for the actual nonlinear shooting family, not a surjectivity assertion about a frozen transfer matrix.

## Growth, decay, and middle action

At the selected root, $R=O(\sigma)$ and the compact-gap error is $B=O(\sigma)$. Starting on the first gap's unstable axis, the forward cone $|Z_1|\le|Z_2|/2$ is invariant and expands across a fixed central core. Starting on the second gap's stable axis, the corresponding backward cone is invariant and expands backward. Thus the first core attenuates data when viewed from the middle toward the left, and the second attenuates them toward the right.

Choose thin strips at all four edges after fixing the two central-core attenuation constants. Raw edge factors are $e^{2M\delta/\sigma}$; they can be made smaller than the respective core exponents. The stable metrics carry the estimates between the strips and $e_L,e_M,e_R$. It follows that

$$
J_L\le C e^{-\kappa_1/\sigma}J_M,\qquad
J_R\le C e^{-\kappa_2/\sigma}J_M.
$$

A fixed stable buffer around $e_M$, combined with the exact total budget

$$
\int e u^2\,dt=\sigma/6,
$$

gives $J_M\le C\sigma^2$.

For the lower bound, split the passage at $e_M$ and apply the one-gap endpoint budget to each half, using the common bound $\sigma\le s\le2\sigma$. The two speed losses sum to $\sigma$, so

$$
\sigma^2\le C_\varepsilon e^{\varepsilon/\sigma}
 (J_L+2J_M+J_R)\le C_\varepsilon e^{\varepsilon/\sigma}J_M.
$$

This completes the two-gap pulse theorem. The one-gap obstruction is respected: the first gap amplifies an exponentially small input and the second gap attenuates the resulting middle excitation.

## Gap-dependent gain budget

An additional exact estimate makes the dependence on the gap size more explicit. Let

$$
\mathcal S_n(H)=\int_{b_n^-}^{b_n^+}\gamma_H(e)\,de,
$$

where $\gamma_H$ is the positive frozen Floquet growth rate in physical time. For every $\varepsilon>0$, an actual comparable-speed passage through this fixed gap obeys

$$
J_R\le C_\varepsilon J_L
 \exp\left[\frac{2\mathcal S_n(H)+\varepsilon}{\sigma}\right],
\qquad \sigma=\min s.
$$

Indeed, on a truncated interior, $|Z|'\le(\gamma+C(s+u^2))|Z|$. The feedback term integrates to $O(1)$, and $a-a_H=O(\sigma)$ changes the integrated growth by $O(1)$ after division by the speed. Stable transport costs bounded factors, and arbitrarily thin edge strips contribute the arbitrarily small additional exponent. The same argument controls all prefix sections, not just the final section.

For the previously selected one-gap decaying passage, integrating its cone rate more sharply gives

$$
J_R\le C_\kappa\sigma^2e^{-\kappa/\sigma}
\quad\hbox{for every fixed }0<\kappa<\mathcal S_n(H).
$$

To see the coefficient, the narrow invariant cone has rate $\gamma-O(\sigma)$; squaring its norm and using $s\le2\sigma$ supplies $\mathcal S_n(H)/\sigma$, up to arbitrarily small edge losses.

Suppose such a passage enters the next corridor with speed $v$ and action at most $Cv^2e^{-\kappa/v}$. If

$$
\kappa>2\mathcal S_{n+1}(H),
$$

then it crosses the next gap with only exponentially small relative speed loss, uniformly over its incoming phase. Choose a fixed $r$ with $2\mathcal S_{n+1}/\kappa<r<1$ and bootstrap $s\ge rv$. The prefix amplification estimate leaves a positive exponent after subtracting $2\mathcal S_{n+1}/r$ from $\kappa$. Its radial impulse is $O(v e^{-c/v})$, which closes the bootstrap. Therefore another half-speed loss at the immediately following gap is impossible in this regime.

This criterion retains the index through $\mathcal S_n$ and through all thresholds. No uniform high-index asymptotic or certified numerical inequality for these integrals is asserted here. It is compatible with the new pulse, whose first gap has the growing orientation rather than the previously selected decaying orientation.

## Remaining global problem

The solid-torus degree also works for a fixed pair of distinct open gaps with finitely many intermediate gaps: the relative winding is their nonzero index difference and the last gap supplies the speed-face estimate. This gives finite connections; it does not give a single orbit satisfying an infinite list of growing and decaying constraints.

For consecutive gaps, the present theorem supplies an actual phase-matched pulse, a covering statement on its constrained shooting set, and quantitative separation between the outer and middle action scales. To iterate it, one still needs a covering relation from the outgoing set of one pulse to the incoming set of a later pulse while retaining the actual child state, radial speed, and action. The degree argument establishes neither a unique nor a continuous selected branch, and it does not prescribe the next pulse's required input action. Speed thresholds, metric conditioning, and attenuation rates may deteriorate with gap index.

Compactness of longer finite connections can still collapse the transverse data to the invariant branch $u\equiv0$, or lead to a finite-height endpoint. No nondegenerate infinite escape orbit, and no invariant excluding all such orbits, has been obtained. The original higher-rank normalizable excited-state question remains outside the reach of this finite classical result.
