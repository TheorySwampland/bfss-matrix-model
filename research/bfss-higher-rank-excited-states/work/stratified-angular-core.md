# Stratified angular core

Date: 2026-10-12. Status: new exact Casimir, supported-form, and conditional localization deductions, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note resolves the angular quantization loss on a neighborhood of the isotropic rank-four Gram stratum. It retains arbitrary anisotropic angular weights. It does not resolve all Gram shapes or establish the general anisotropic nonbinding theorem.

## Result

Let $\nu=(\nu_1,\nu_2,\nu_3,\nu_4)$ be an integral dominant orbital SO(9) weight. Order the spatial Gram eigenvalues of $X\in\mathbb R^{9\times8}$ as

$$
q_1\ge\cdots\ge q_8>0,\qquad q_9=0,\qquad \rho^2=\sum_{i=1}^8q_i.
$$

Put

$$
\begin{gathered}
s=q_4,\quad S=q_1,\quad \varepsilon=q_5,\quad u=S+\varepsilon,
\quad \delta=\frac{S-s+\varepsilon}{s},\\
d=\nu_1-\nu_4,\quad e=\nu_2-\nu_3,\quad
B_\nu=\max\{2,d+1\},\quad M_\nu=d(d+2)+e^2.
\end{gathered}
\tag{1}
$$

On the full-rank shape region

$$
\boxed{
\delta=\frac{q_1-q_4+q_5}{q_4}\le\frac1{4096},
}
\tag{2}
$$

the actual bosonic quadratic form on orbital type $\nu$ obeys

$$
\boxed{
T+V_4\ge F(\nu_2,\nu_3,\nu_4)
+\frac{\nu_1^2}{23\rho^2}.
}
\tag{3}
$$

This is a supported-form statement: the vector must be supported in (2). There is no negative Gram multiplier and no divergence as $q_5,\ldots,q_8\downarrow0$. Both the allowed spread of the four large eigenvalues and the allowed ratio of the small eigenvalues to them are fixed independently of the angular weight. Arbitrary positive $q_6,q_7,q_8$ below $q_5$ are allowed.

For ordinary or exact positive-superspin labels $\lambda^{(k)}/k$ in a compact dominant set with $\lambda^{(k)}_3/k\ge a>0$, this gives, after the fixed fermion shift, an actual supported BFSS estimate

$$
H_3\ge F(\lambda^{(k)}_2,\lambda^{(k)}_3,\lambda^{(k)}_4)
-Ck^{1/3}+\frac{c k^2}{\rho^2}-B_3\rho.
\tag{4}
$$

Thus the requested error exponent is $1/3$ on this stratum. Its radius barrier remains useful through $\rho\le c_0k^{2/3}$. A nested localization argument below gives superpolynomial eigenfunction escape in a smaller such region under the energy hypothesis

$$
E_k\le F(\lambda^{(k)}_2,\lambda^{(k)}_3,\lambda^{(k)}_4)+C_Ek^{1/3}.
\tag{5}
$$

No general anisotropic threshold upper remainder is assumed proved here. Consequently (5) is an explicit hypothesis, not an automatic assertion about all anisotropic subthreshold eigenstates.

## Subgroup comparison

Write $C_4$ and $C_5$ for the quadratic Casimirs of the commuting coordinate subgroups SO(4) on indices $1,\ldots,4$ and SO(5) on indices $5,\ldots,9$. The companion derivation [rank-four-subgroup-spectrum.md](rank-four-subgroup-spectrum.md) proves

$$
\boxed{C_4\le M_\nu I+B_\nu C_5\quad\text{on }V_\nu.}
\tag{6}
$$

Its ingredients are included here to specify the representation information retained before quantization. On $V_\nu^{\mathrm{SO}(5)}$, stable harmonic-tensor duality identifies the SO(4) multiplicity representation with the restriction of the GL(4) Schur module $S_\nu(\mathbb C^4)$. Its largest SO(4) Casimir is exactly $M_\nu$. For an SO(5) constituent $\tau=(\tau_1,\tau_2)$, tensoring with $V_{(\tau_1,\tau_2,0,0)}$ contracts that constituent to an SO(5) singlet without changing its SO(4) type. Some resulting SO(9) highest weight $\eta$ satisfies

$$
\|\eta-\nu\|_1\le t:=\tau_1+\tau_2.
$$

This follows from the tensor highest-weight bound: $\eta-\nu$ is a weight of the tensor factor, and its weight polytope has $\ell^1$ radius $t$. Hence

$$
M_\eta-M_\nu\le2(d+1)t+t^2
\le B_\nu\,[\tau_1(\tau_1+3)+\tau_2(\tau_2+1)].
\tag{7}
$$

For the final inequality use $t^2\le2(\tau_1^2+\tau_2^2)$ and $2t\le3\tau_1+\tau_2$. This proves (6) on every simultaneous SO(4)$\times$SO(5) component, hence on their direct sum. It controls the full complement of the invariant space; no projection error or estimate of an off-diagonal block is required.

The angular operator on a full-rank Gram fiber is

$$
A_q=\sum_{i<j}\frac{J_{ij}^2}{q_i+q_j}.
$$

For an edge internal to the first four indices its denominator is at most $2u$; for a cross edge it is at most $u$; for an edge internal to the last five it is at most $2\varepsilon$. Therefore

$$
\begin{aligned}
A_q
&\ge\frac{C_4}{2u}+\frac{\mathcal C_9(\nu)-C_4-C_5}{u}
+\frac{C_5}{2\varepsilon}\\
&=\frac{\mathcal C_9(\nu)-C_4/2}{u}
+\left(\frac1{2\varepsilon}-\frac1u\right)C_5\\
&\ge\frac{\mathcal C_9(\nu)-M_\nu/2}{u}
+\left(\frac1{2\varepsilon}-\frac{1+B_\nu/2}{u}\right)C_5.
\end{aligned}
\tag{8}
$$

If $\varepsilon/u\le(B_\nu+2)^{-1}$, the last coefficient is nonnegative. Consequently, under that stronger, weight-dependent collapse condition,

$$
\boxed{A_q\ge\frac{\mathcal C_9(\nu)-M_\nu/2}{u}.}
\tag{9}
$$

For a neighborhood of fixed relative thickness, retain the sharper version of (7). Since $t\le\sqrt{2\mathcal C_5(\tau)}$, it gives

$$
C_4\le M_\nu I+2\sqrt2(d+1)\sqrt{C_5}+2C_5.
\tag{9a}
$$

Insert this into the second line of (8). For $\varepsilon/u<1/4$, completing the scalar square in $y=\sqrt{C_5}$ yields

$$
\boxed{
A_q\ge\frac{\mathcal C_9(\nu)-M_\nu/2}{u}
-\frac{(d+1)^2\varepsilon}{u(u-4\varepsilon)}.
}
\tag{9b}
$$

Indeed the terms to minimize are $[1/(2\varepsilon)-2/u]y^2-\sqrt2(d+1)y/u$. Unlike the trace-weight coherent-state error, the last term of (9b) tends to zero at collapse. This is the estimate used for the fixed neighborhood (2).

At the exact rank-four stratum $q_1=\cdots=q_4=u$, $q_5=\cdots=q_9=0$, the orbital fiber is SO(9)/SO(5). On its multiplicity space the angular operator is $(\mathcal C_9(\nu)-C_4/2)/u$, whose minimum is exactly the right side of (9). Thus (9) retains the exact quantum spectral coefficient at this stratum. Half-integral representations are unnecessary here: scalar orbital representations are integral, and fermion shifts are introduced only after the bosonic estimate.

## Scalar comparison

Set

$$
\begin{aligned}
c_\nu&=\sum_{a=1}^4\nu_a^2-\frac12(d^2+e^2)
=\frac{(\nu_1+\nu_4)^2+(\nu_2+\nu_3)^2}{2},\\
\ell_\nu&=6\nu_1+5\nu_2+3\nu_3+2\nu_4.
\end{aligned}
\tag{10}
$$

Then $\mathcal C_9(\nu)-M_\nu/2=c_\nu+\ell_\nu$. The scalar potential from [full-classical-obstruction.md](full-classical-obstruction.md) is coordinatewise nondecreasing and satisfies

$$
V_4(X)\ge B(q)\ge B(s,s,s,s,0,\ldots,0)=2s^2.
\tag{11}
$$

We need the scalar classical inequality at four equal active radii. It follows from the same nuclear-majorization and exchange-concavity proof used in [classical-radius-gap.md](classical-radius-gap.md), which works with the lower potential $B$ itself. Here is an explicit admissible angular realization. Pair $(\nu_1,\nu_4)$ and $(\nu_2,\nu_3)$. For either pair $(\alpha,\beta)$, place the skew block

$$
L_{\alpha,\beta}=
\begin{pmatrix}
(\alpha-\beta)J_2&\sqrt{\alpha\beta}\,I_2\\
-\sqrt{\alpha\beta}\,I_2&0
\end{pmatrix}
\tag{12}
$$

on two active and two null directions, with the ninth direction zero. The two skew singular values of this block are $\alpha,\beta$: their squared sum is $(\alpha-\beta)^2+2\alpha\beta$ and their product is $\alpha\beta$. The full $L$ has spectrum $\nu$, its null-null block vanishes, and its angular cost is $c_\nu/u$. Its momentum realization has kinetic energy $c_\nu/(2u)$ at active radii $(u,u,u,u)$. The scalar radius comparison therefore gives, for every $u>0$,

$$
E_{0,\nu}(u):=\frac{c_\nu}{2u}+2u^2
\ge F(\nu_2,\nu_3,\nu_4)+\frac{\nu_1^2}{44u}.
\tag{13}
$$

This use of the scalar proof is important: (13) does not infer a lower bound with $B$ merely from an inequality with the larger physical potential. Nor does it require an independent claim that (12) minimizes the classical angular energy.

By the actual orbit-gradient inequality, $T$ dominates $A_q/2$ fiberwise. Define $\beta=(s/u)^2=(1+\delta)^{-2}$. Under the stronger condition of (9), equations (9)--(11) imply

$$
\begin{aligned}
T+V_4
&\ge\frac{c_\nu+\ell_\nu}{2u}+2s^2\\
&\ge\beta E_{0,\nu}(u)+\frac{\ell_\nu}{2u}.
\end{aligned}
\tag{14}
$$

Without a restriction on $\delta$, this gives the explicit stratified bound

$$
\boxed{
T+V_4\ge
\frac{F(\nu_2,\nu_3,\nu_4)}{(1+\delta)^2}
+\frac{\nu_1^2}{11(1+\delta)^3\rho^2}
+\frac{\ell_\nu}{2u},
}
\tag{15}
$$

provided only the subgroup condition $\varepsilon/u\le(B_\nu+2)^{-1}$ holds. Indeed $\rho^2\ge4s$ implies $u\le(1+\delta)\rho^2/4$.

For the fixed neighborhood we instead use (9b). A nonzero integral orbital weight has $\nu_1\ge1$, so

$$
(d+1)^2\le4\nu_1^2\le8c_\nu.
$$

Since $\varepsilon/u\le\delta$, equations (9b)--(11) give, whenever $0\le\delta<1/12$,

$$
T+V_4\ge\theta E_{0,\nu}(u)+\frac{\ell_\nu}{2u},
\qquad
\theta=1-\frac{8\delta}{1-4\delta}
=\frac{1-12\delta}{1-4\delta}.
\tag{15a}
$$

Here the angular coefficient is at least $\theta c_\nu/(2u)$, and the potential coefficient $\beta$ is no smaller than $\theta$: their difference has numerator $6\delta+23\delta^2+12\delta^3$ after multiplication by the positive denominator $(1-4\delta)(1+\delta)^2$.

## Fixed shape margin

The scalar radius remainder in (13) gives a fixed margin above breakup at the optimal equal-radius shape. For $\nu\ne0$,

$$
u_*=(c_\nu/8)^{1/3},\qquad
g_\nu:=\min_{u>0}E_{0,\nu}(u)=\frac32c_\nu^{2/3}.
$$

Since $c_\nu\le4\nu_1^2$, applying (13) at $u_*$ yields

$$
F\le g_\nu-\frac{\nu_1^2}{22c_\nu^{1/3}}
\le\frac{131}{132}g_\nu.
\tag{16}
$$

Average $E_{0,\nu}(u)\ge g_\nu$ with (13). Equation (16) gives

$$
E_{0,\nu}(u)\ge\frac{263}{262}F+\frac{\nu_1^2}{88u}.
\tag{17}
$$

For $\delta\le1/4096$, one has $\theta(263/262)>1$ and $22(1+\delta)/\theta<23$. Therefore (15a) and (17), together with $u\le(1+\delta)\rho^2/4$, prove (3). The zero weight is immediate. The constant $4096$ is convenient rather than optimal; the condition for retaining the full coefficient in this calculation is $\delta\le1/2108$.

This fixed margin is what permits a shape neighborhood of fixed relative width in the four large eigenvalues. If (15) alone were used to preserve $F$ up to $O(k^{1/3})$, that width would have to shrink like $k^{-1}$ and a naive localization in that width could cost leading energy.

## Form domain and total type

The actual angular kinetic comparison is the Bessel inequality on spatial SO(9) orbits from [angular-matching-core.md](angular-matching-core.md). The Gram multiplier and the potential are constant along each orbit. Applying (9b) on the finite-dimensional multiplicity fiber, combining it into the positive estimate (3), and integrating proves (3) for smooth orbital-isotypic vectors supported in the indicated shape region. A measurable eigenframe suffices; no derivative of the eigenframe is taken.

All retained terms are nonnegative, so kinetic-form approximation and Fatou's lemma extend the estimate to the supported bosonic form domain. It is unnecessary to remove a neighborhood of the rank-deficient set or subtract a nonintegrable negative form. Spectral inequalities used to define the support are invariant under spatial rotations.

Let $\lambda^{(k)}$ be a sequence as in (4). The fixed fermion module gives a constant $D$ such that every orbital constituent has $|\nu_i-\lambda_i^{(k)}|\le D$. Choose fixed $a_0,b_0>0$ with

$$
2a_0+2b_0<\frac1{4096}.
\tag{18}
$$

The common outer region

$$
\frac{q_1-q_4}{q_4}<2a_0,\qquad
\frac{q_5}{q_4}<2b_0
\tag{19}
$$

lies in (2) for every constituent. Local Lipschitz continuity and homogeneity of $F$ give $F(\nu_2,\nu_3,\nu_4)\ge F(\lambda_2^{(k)},\lambda_3^{(k)},\lambda_4^{(k)})-Ck^{1/3}$. Also $\nu_1\ge ak-D$. Summing (3) over orbital constituents and adding $V_F\ge-B_3\rho$ proves (4) on (19).

For exact positive superspin, first take its ordinary constituents in the fixed $256$-dimensional tensor factor, then the orbital constituents. The same conclusion holds after enlarging $D,C$. Shape and radial multiplication need only preserve this finite sum of ordinary sectors; they need not preserve exact superspin.

## Localization in the collapsed region

Suppose $\psi_k$ is a normalized actual eigenfunction in one of the sectors just specified and satisfies (5). Choose $c_0>0$ sufficiently small. Equations (4)--(5) imply, on (19) and $\rho\le c_0k^{2/3}$,

$$
q_3[v]-E_k\|v\|^2\ge c_1k^2\int\rho^{-2}|v|^2
\tag{20}
$$

for a fixed $c_1>0$ and sufficiently large $k$. The negative Yukawa term is absorbed because $\rho^3\le c_0^3k^2$, and the $O(k^{1/3})$ term is smaller than the minimum retained barrier, which is of order $k^{2/3}$.

The relevant shape cutoff has an acceptable derivative cost. Ordered singular values are Lipschitz, so $|\nabla q_i|\le2\sqrt{q_i}$ almost everywhere. For

$$
a(X)=\frac{q_1-q_4}{q_4},\qquad b(X)=\frac{q_5}{q_4},
$$

on (19) one consequently has

$$
|\nabla a|^2\le\frac C{q_4},\qquad
|\nabla b|^2\le\frac{Cb}{q_4}.
\tag{21}
$$

A cutoff in either $a$ or $b$ through a fixed interval costs $O(q_4^{-1})$. Since $q_4$ and $\rho^2$ are uniformly comparable in (19), nested shape and radial cutoffs $\chi_j$ can be chosen with

$$
|\nabla\chi_j|^2\le C_N\rho^{-2}\chi_{j+1}^2.
\tag{22}
$$

Take the inner region with $a\le a_0$, $b\le b_0$, and $\rho\le(c_0/2)k^{2/3}$. For every fixed number of nesting steps there is room between this region and (19) with the outer radial cutoff. The exact localized eigenfunction identity and (20) give

$$
\int\rho^{-2}|\chi_j\psi_k|^2
\le\frac{C_N}{k^2}\int\rho^{-2}|\chi_{j+1}\psi_k|^2.
\tag{23}
$$

The initial weighted norm is polynomially bounded. Indeed the global angular inequality $T\ge\mathcal C_9(\nu)/(2\rho^2)$ follows from $q_i+q_j\le\rho^2$. Apply it after a radial cutoff supported in $\rho\le2c_0k^{2/3}$. The eigenfunction identity, $V_4\ge0$, and $V_F\ge-B_3\rho$ bound the localized kinetic energy by $O(k^{4/3})$, while $\mathcal C_9(\nu)\ge c k^2$. Thus the weighted norm is $O(k^{-2/3})$. Cutoffs at the origin may first be inserted and then removed using this integrability.

Iterating (23) an arbitrary fixed number of times and using $\rho^2\le Ck^{4/3}$ on the inner region proves

$$
\boxed{
\left\|\mathbf1_{\left\{\rho\le(c_0/2)k^{2/3},\;
(q_1-q_4)/q_4\le a_0,\;
q_5/q_4\le b_0\right\}}\psi_k\right\|
=O(k^{-\infty}).
}
\tag{24}
$$

Lipschitz spectral cutoffs are sufficient for the form identity; smooth approximation gives the same result. Neither (22) nor the proof differentiates a selected Gram eigenvector. This is a conditional escape theorem on a collapsed shape region, not escape from the entire ball.

## Remaining limitation

The estimate specifically treats a neighborhood of the isotropic rank-four stratum. The representation inequality (6) holds globally, but replacing the distinct four large inverse inertias by a common lower coefficient loses information at a fixed unequal-radii shape. Equation (15) records that loss explicitly through $(s/u)^2$.

The existing ordinary coadjoint quantization estimate remains useful away from collapse. There is still a gap between that region and the present stratum, and a gap along rank-four strata with strongly unequal nonzero radii. Rank-three collapse also needs a separate treatment when the fourth angular row vanishes. A uniform all-shape inequality with the full anisotropic coefficient, and the corresponding global anisotropic nonbinding argument, remain open.

The new contribution is a concrete exact subgroup comparison, its sharp rank-four angular coefficient, a finite supported bosonic inequality through Gram collapse, and a shape localization cost small enough to retain a $k^{2/3}$ core on this region.
