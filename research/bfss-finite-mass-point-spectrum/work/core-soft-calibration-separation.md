# Massive-band separation of the soft core cluster

Batch-95 update: the [stopped-current theorem](stopped-soft-current-cancellation.md) now controls all whole-zero legs and a quantified large-child soft cluster in the original canonical current through a bounded charge commutator. It retains every state and every soft/complement cross leg, and pays the complete source by an enlarged original floor. The remaining hard complementary inputs have a weighted form gap but still carry an explicit $R_n^2/N$ core cost.

## Result

The compact core directions that can make the global calibration gap small lie quantitatively below the massive physical band. Their actual whole-zero-subtracted image has overlap $O(n^{-2/3})$ with that band, uniformly over the entire cluster and without a dimension factor. This uses the proved necessary lower bound on the exterior onset, rather than an unproved upper bound.

There is an exact inverse statement. After restriction to a true positive physical band, the apparently singular compact-gap factors cancel. The augmented and physical band Green operators differ by a relative $O(n^{-2/3})$ term, independently of the intrinsic compact gap. For the inverse-radius core observation, the absolute difference is $O(n^{-4/3})$.

A compact eigenvalue approaching one nevertheless has a genuine physical consequence: it forces a uniformly observed positive spectral band at the smaller energy scale $(1-\lambda)/R^2$. The full-band multiplet transfer then forces a low physical Dirichlet cluster on its wavelength scale. These are positive spectral observations, not positive point states.

The result does not bound the intrinsic exterior onset or next finite-core level. It identifies the physical content of a collapsing calibration gap and removes that gap from the specific massive-band inverse comparison below. Proper-child low-energy sectors in a total massive forest remain present.

This is a batch-94 derivation, pending independent review. It uses the published [compact-source response](core-zero-resolvent-certificate.md), [physical core calibration](core-resolvent-calibration.md), [necessary onset scale](exterior-radius.md), [massive-band inverse-weight bound](mass-window-hardy-weight.md), and [entire-window core transfer](core-window-transfer.md).

## Actual core operator and whole-zero angle

Fix physical rank $n$. Retain the canonical global $H=Q^2$, its entire zero projection $P_0$, and $P_+=1-P_0$. Use the certified onset $R\ge1$ with weighted exterior coefficient $c=13/(4\sqrt2)$, and set

$$
\begin{gathered}
\gamma=\frac{81}{32},\qquad
\beta=\gamma+\frac{\pi^2}{8},\qquad
V=\frac{\beta}{R^2}\zeta_R^2,\qquad W=H+V,\\
U=W^{-1}V^{1/2},\qquad
K=V^{1/2}U,\qquad
v_{\max}=\frac{\beta}{R^2},\qquad
Z=\ker(1-K)=V^{1/2}\ker H.
\end{gathered}
\tag{1}
$$

Here $\zeta_R=1$ on $r\le2R$ and vanishes on $r\ge3R$. The inverse defining $U$ is the actual energy-space inverse. The compact-source theorem proves that $U$ is bounded into $L^2$ and its image belongs to the ordinary global charge domain. Since $HU=V^{1/2}(1-K)$ is bounded, the image in fact belongs to $D(H)$.

A logarithmic cutoff rising from zero to one on $[R,2R]$, applied to any normalized vector in the whole kernel, gives

$$
\boxed{
P_0\mathbf1_{\{r\le2R\}}P_0\ge m_0P_0,
\qquad
P_0VP_0\ge m_0v_{\max}P_0,
\qquad
m_0=\frac{2c^2(\log2)^2}{1+2c^2(\log2)^2}>0.
}
\tag{2}
$$

Indeed, the weighted exterior charge estimate bounds the probability beyond $2R$ by $[1+2c^2(\log2)^2]^{-1}$. The exact zero equation and scalar symbol justify the cutoff; no ground-state moment or assumed core capture is inserted. The same argument works uniformly over the whole kernel.

There is a useful ordinary-space consequence. If $P_0Vu=0$, write $u=\phi+v$ with $\phi=P_0u$ and $v=P_+u$. Let $G=P_0VP_0$ on the kernel and $A=G^{-1}P_0VP_+$. Then $\phi=-Av$, and $V^2\le v_{\max}V$ gives

$$
AA^*
\le v_{\max}G^{-1}-I
\le(m_0^{-1}-1)I.
\qquad\text{Hence}\qquad
\boxed{\|P_+u\|^2\ge m_0\|u\|^2.}
\tag{3}
$$

This pays the angle between weighted zero orthogonality and ordinary zero orthogonality. It does not identify these two complements.

For later constants, the compact-source moment theorem and its inner weighted bound give

$$
\boxed{
\|Uf\|^2\le C_U R^2\|f\|^2,
\qquad
C_U=\frac{17}{\gamma}+\frac1{16}\frac{2228224}{81}
=\frac{4369}{\gamma}.
}
\tag{4}
$$

The first term bounds $r\le4R$ and the second bounds its complement using the proved $rUf$ moment. All displayed constants are independent of rank and of the cluster dimension.

## Physical image of the near-unit cluster

For $0<\tau\le1/2$, define the compact spectral projection and its actual positive physical image

$$
E_\tau=\mathbf1_{[1-\tau,1)}(K),
\qquad
\mathcal S_\tau=\operatorname{Ran}(P_+UE_\tau).
\tag{5}
$$

The endpoint one is excluded, so the entire whole-zero channel is removed. The space is finite dimensional because $K$ is compact. It is not asserted to be invariant under $H$.

For $f\in\operatorname{Ran}E_\tau$, put $u=Uf$ and $v=P_+u$. The exact identities are

$$
V^{1/2}u=Kf,\qquad
P_0Vu=0,\qquad
Hv=V^{1/2}(1-K)f.
\tag{6}
$$

The middle identity follows from $f\perp Z$ and invariance of that complement under $K$. Since $\|Kf\|\ge(1-\tau)\|f\|$, (3) implies

$$
\|v\|\ge
\frac{\sqrt{m_0}(1-\tau)R}{\sqrt\beta}\|f\|,
\qquad
\boxed{
\|Hv\|\le
\frac{\beta\tau}{\sqrt{m_0}(1-\tau)R^2}\|v\|.
}
\tag{7}
$$

The estimate holds on the entire image, including arbitrary combinations of compact eigenvectors. No count of those eigenvectors occurs.

Let $\Pi_{\mathcal S_\tau}$ be its ordinary orthogonal projection. For any genuine positive physical band $P=\mathbf1_{[E_-,E_+]}(H)$ with $E_->0$, spectral calculus gives

$$
\boxed{
\|P\Pi_{\mathcal S_\tau}\|
=\|\Pi_{\mathcal S_\tau}P\|
\le
\frac{\beta\tau}{\sqrt{m_0}(1-\tau)E_-R^2}.
}
\tag{8}
$$

Now take the actual massive band $P_n=\mathbf1_{[a/(2n),b/(2n)]}(H_n)$, $0<a<b<\infty$. The accepted zero-state and inner-barrier argument proves the necessary onset scale $R\gtrsim\mathfrak s_n$, where $\mathfrak s_n=\sqrt{n^2-1}\,n^{-1/6}$. Its improved constant is recorded in [the physical core separation result](core-separation.md#improved-fermion-bound-and-radial-barrier). Therefore

$$
\boxed{
\|P_n\Pi_{\mathcal S_\tau}\|
\le C_a\tau\,\frac n{R^2}
=O_a(\tau n^{-2/3}),
\qquad 0<\tau\le\frac12.
}
\tag{9}
$$

The probability of this component in a normalized massive-band vector is consequently $O_a(\tau^2n^{-4/3})$. The bound applies to an entire physical multiplet or band, not only one eigenvector. A larger certified onset strengthens this separation.

## What a compact eigenvalue close to one forces

The cluster is soft, but its positive physical content is not fictitious. Suppose $Kf=\lambda f$, $\|f\|=1$, with $1/2\le\lambda<1$, and put $\delta=1-\lambda$, $u=Uf$, $v=P_+u$. The actual equation gives

$$
q_H[v]=\lambda\delta,\qquad
\|Hv\|^2\le\frac{\beta\delta^2}{R^2},
\qquad
\|v\|^2\le C_U R^2.
\tag{10}
$$

The form identity uses $q_W[u]=\lambda$ and $\|V^{1/2}u\|^2=\lambda^2$. It does not replace $v$ by an eigenvector of $H$.

Define the strictly positive physical interval

$$
I_\delta=
\left[\frac{\delta}{8C_U R^2},
\frac{8\beta\delta}{R^2}\right],
\qquad y=\mathbf1_{I_\delta}(H)v.
\tag{11}
$$

The energy below this interval is at most $\delta/8$ by the final bound in (10), and the energy above it is at most $\delta/8$ by the middle bound. Since $\lambda\delta\ge\delta/2$,

$$
q_H[y]\ge\frac{\delta}{4}.
\tag{12}
$$

On the other hand $Hv=\delta V^{1/2}f$, so $q_H[y]=\delta\langle y,V^{1/2}f\rangle\le\delta\|V^{1/2}y\|$. Using $\|y\|\le\sqrt{C_U}R$ proves the genuine core-capacity lower bound

$$
\boxed{
\left\|\zeta_R\mathbf1_{I_\delta}(H)\right\|^2
\ge\frac1{16\beta C_U}.
}
\tag{13}
$$

The complete zero kernel is excluded by the positive interval. The observed spectrum may be continuous. Equation (13) supplies an actual positive spectral consequence of a near-unit compact eigenvalue, rather than assigning such an eigenvalue the status of a physical atom.

There is a corresponding physical finite-core count. The proof of the [entire-window transfer theorem](core-window-transfer.md) works with any positive energy scale: its constants use the fixed endpoint ratios, finite propagation and the sixteen-charge algebra, not a change of the BFSS coupling. Applying its contrapositive to (11)--(13) gives fixed constants $A_*,B_*<\infty$ such that

$$
\boxed{
\lambda_{256}\!\left(
H^D_{B_{A_*R/\sqrt\delta}}\right)
\le B_*\frac{\delta}{R^2}.
}
\tag{14}
$$

To see the choice, assume an outer 256th-level gap above a fixed enlargement of $I_\delta$. Increase the outer radius beyond $3R$ by a sufficiently large fixed multiple of $R/\sqrt\delta$. The transferred inner-band norm is then smaller than the fixed lower bound in (13), a contradiction. All 256 levels are those of the ordinary physical Dirichlet Hamiltonian with the complete Clifford and Gauss spaces. No local supersymmetric boundary partner is counted.

Thus an intrinsic gap obstruction produces low core capacity at its own softer scale. Since $R^{-2}=O(n^{-5/3})$, this scale is below $n^{-1}$ even when $\delta$ is a fixed number.

## Exact cancellation in the positive-band Green operator

The inverse comparison is sharper than a bound obtained by inserting the global compact gap. Let $P=\mathbf1_{[E_-,E_+]}(H)$ as above, and let $(1-K)^\dagger$ denote the inverse on $Z^\perp$, extended by zero on $Z$. It is bounded at each fixed rank, but no bound on its rank growth is used.

There is an exact band identity

$$
\boxed{
PH^{-1}P
=PW^{-1}P+PU(1-K)^\dagger U^*P.
}
\tag{15}
$$

Here $H^{-1}$ is the bounded positive-band multiplier, and $PW^{-1}P$ denotes the bounded compression of the energy inverse. It is not a spectral projection of $W$.

For a domain justification, take $z\in\operatorname{Ran}P$, set $x=H^{-1}z$ and $b=V^{1/2}x$. Since $Wx=z+V^{1/2}b$, the energy equation gives $x=W^{-1}z+Ub$ and $(1-K)b=U^*z$. The omitted component $P_Zb$ is mapped by $U$ into the actual whole kernel of $H$. Applying $P$ removes it exactly and proves (15). The boundedness of $U$ from the compact-source theorem also makes these vectors ordinary $L^2$ vectors.

The actual equation for $U$ gives the further exact identity

$$
PU=H^{-1}PV^{1/2}(1-K).
\tag{16}
$$

For the near-unit part of the correction in (15), define $\Delta_\tau= PUE_\tau(1-K)^\dagger E_\tau U^*P$. The singular factor cancels before estimation:

$$
\begin{aligned}
\Delta_\tau
&=H^{-1}PV^{1/2}E_\tau(1-K)E_\tau V^{1/2}PH^{-1},\\
0\le\Delta_\tau
&\le\tau v_{\max}PH^{-2}P
\le\frac{\tau v_{\max}}{E_-}PH^{-1}P.
\end{aligned}
\tag{17}
$$

This is a positive operator inequality. It has no factor $g_R^{-1}$ and no factor equal to the number of compact eigenvalues in the cluster. The whole correction obeys the same estimate with $\tau$ replaced by one:

$$
\boxed{
0\le PH^{-1}P-PW^{-1}P
\le\frac{\beta}{E_-R^2}PH^{-1}P.
}
\tag{18}
$$

For the physical massive band, the relative coefficient is

$$
\frac{\beta}{E_-R^2}
=\frac{2\beta n}{aR^2}
=O_a(n^{-2/3}).
\tag{19}
$$

Every bounded observation can be inserted by congruence, without commuting it through $P$. In particular put $B_R=\zeta_R\langle r\rangle^{-1}$. The established actual massive-band inverse-weight estimate gives $\|B_RP_nH_n^{-1}P_nB_R\|=O_{a,b}(n^{-2/3})$. Equations (18)--(19) therefore prove

$$
\boxed{
\|B_RP_n(H_n^{-1}-W^{-1})P_nB_R\|
=O_{a,b}(n^{-4/3}).
}
\tag{20}
$$

The near-unit contribution has the additional factor $\tau$. Thus a collapsing full-complement calibration gap does not produce a large pole in this particular true massive-band inverse observation.

## Scope inside the actual forest

The comparison above concerns the intrinsic physical Hamiltonian at its own positive band. It does not assert that a canonical child in a total massive forest occupies that band. A soft child can coexist with free-center or other-child energy of order $1/N$.

For a child of rank $n$ observed against parent energy $1/N$, the overlap bound (8) has the explicit factor $N/R_n^2$. The necessary onset bound makes this small when $n\gg N^{3/5}$ and the child is actually restricted to a band with lower endpoint comparable to $1/N$. No such lower endpoint is imposed on an arbitrary stopped coefficient.

Consequently the near-unit cluster cannot simply be deleted from the terminal current. The complete original source comparison, its actual Gram, and every retained child zero and soft sector remain. In particular the preceding forest resolvent debit $\bar\kappa_N+\alpha_N/\sigma$ still applies when a canonical observation is introduced; the intrinsic cancellation (17) does not replace that source equation.

The new useful distinction is precise. A uniform lower bound for the global compact gap is stronger than needed for (18)--(20). An improvement of the whole terminal current must still control how its energy is distributed among children and how its signed multiplier couples to the retained soft sectors.

## Remaining task

No all-rank lower bound for the genuine finite-core next level or upper bound for the exterior onset was found. The independent scalar ground-state trial route also supplied no large-rank improvement: its elementary Gram-rank bound only helps at ranks two and three.

The proved forward result is the quantitative physical separation (9), the necessary soft capacity (13)--(14), and the gap-independent band inverse comparison (18)--(20). They keep the complete zero channel and provide actual rank decay without asserting that the full low-window calibration or finite-mass point-spectrum problem is solved.

## Provenance

The unit entry was reread in full and the published batch-93 note was inspected in full. One focused helper investigated a distinct ground-state trial route, then checked the whole-zero angle, operator cancellation and domain argument used here. The route lead derived the cluster-wide physical separation, necessary soft spectral capacity, finite-core count consequence and massive-band weighted inverse estimate. The Markdown style skill is applied. Only this new own-unit note is written; no older file, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted. The mathematical conclusions await independent review.
