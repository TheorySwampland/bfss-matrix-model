# Completed pulse phase obstruction

Date: 2026-10-20. Batch: 060. Status: an index-independent obstruction to the proposed phase-circle iteration, an explicit lift of completed-pulse phases, a finite analytic description of small-action pulse fibres, and an action constraint for actual finite chains. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

The [input-action covering construction](anisotropic-input-action-covering.md) supplies exact individual line graphs and completed pulses at prescribed incoming speed and sufficiently small action. It leaves a distinction between a single line constraint and the two constraints defining a completed pulse. The distinction is now decisive: a completed pulse with two different gap indices cannot have a continuous output circle that winds nontrivially around the child phase. This remains true when its speed and action vary, and when the exact lines are replaced by suitably narrow cones.

This is an obstruction to that iteration mechanism, not a proof against isolated multiple-pulse connections, other covering relations, or infinite escape. The result uses the full physical state and actual nonlinear phase transport.

## Setting

Use the exact equations, energy, child phase, and stable-section action from the preceding note. In particular,

$$
u''=-Q u,\qquad Q=3e^2+2w^2+u^2,\qquad
w''=-4w^3-2u^2w,\qquad s'=e''=-6eu^2.
$$

Normalize the child phase to a $2\pi$ circle by

$$
\alpha=\frac{\pi\theta}{2K}\pmod{2\pi},\qquad
\phi=\arg(u+iu')\pmod{2\pi}.
$$

Consider exact trajectories crossing finitely many fixed sections $e=q_i$ monotonically with $s>0$, with $(u,u')\ne(0,0)$ and child amplitude $a>0$. At section $i$, the actual amplitude lies in a contractible interval $I_i$ on which a chosen stable or unstable frozen Floquet line of gap index $k_i$ is defined. These are local gap neighborhoods, as in the earlier finite-passage constructions.

The selected oriented unit eigenvector has degree $-k_i$ over the full child period. Its angle can therefore be written

$$
\beta_i(a,\alpha)=-k_i\alpha+f_i(a,\alpha)\pmod{2\pi},
$$

with $f_i$ real, continuous, and $2\pi$-periodic in $\alpha$. It is smooth or analytic wherever the Floquet data are. Contractibility of $I_i$ removes any additional amplitude winding.

An exact line condition is $\phi_i=\beta_i\pmod\pi$. More generally, allow a projective cone

$$
\phi_i=\beta_i+\varepsilon_i\pmod\pi,\qquad
|\varepsilon_i|\le\delta_i<\pi/2.
$$

The signed deviation $\varepsilon_i$ is then a unique continuous real function on the constrained locus. Oriented line or cone conditions use congruence modulo $2\pi$ instead.

## Loop obstruction

**Proposition.** If two selected indices differ, every closed loop in the completed-pulse locus has zero child-phase winding and zero transverse-direction winding. The same holds for a finite completed-chain locus containing those two line or cone conditions.

Take any continuous loop of such trajectories. By uniqueness, $(u,u')$ never vanishes along any finite segment: otherwise the exact trajectory would have $u\equiv0$. Likewise $(w,w')$ never vanishes because its initial child amplitude is positive. Moving the section along each trajectory gives homotopies of the two normalized phase maps. Thus all child-phase windings are one common integer $d$, and all transverse-direction windings are one common integer $N$.

At section $i$, projectivization doubles the transverse winding, giving $2N$. The selected Floquet line has projective winding $-2k_i d$. Its narrow cone retracts continuously to the line, so

$$
2N=-2k_i d
$$

for every selected section. Two different indices imply $d=N=0$. For oriented lines the same proof gives $N=-k_i d$ directly.

This proof has no gap-size, transfer-norm, or small-speed constants. Its hypotheses still require the actual trajectory to remain in the specified gap neighborhoods and cone classes.

Consequently:

* There is no continuous completed-pulse output graph over the full child-phase circle, at fixed or varying positive speed and action.
* Passing to a finite cover of the child circle does not help: every nonzero winding is excluded.
* Adding more completed-pulse constraints cannot restore the missing winding.
* Narrow cone relaxation does not restore it either. It can leave an open region in the full section, but that region still has no loop with nonzero ambient phase winding.

A phase projection can nevertheless be surjective through folded or disconnected branches. The proposition does not prohibit that weaker property, a local box covering in lifted coordinates, or isolated exact matches.

## Explicit phase lift

The obstruction has a formula using the actual nonlinear flights. Choose section $0$ as reference and define the real integrals

$$
A_i=\int_{t_0}^{t_i}\alpha'(t)\,dt,\qquad
F_i=\int_{t_0}^{t_i}\phi'(t)\,dt.
$$

The exact angular velocities are

$$
\alpha'=\frac{\pi}{2K}\left(2a+\frac{u^2}{a}C(\theta)^2\right),
\qquad
\phi'=-\frac{u'^2+Qu^2}{u^2+u'^2}.
$$

These integrals are globally defined real continuous functions on the finite monotone crossing locus. In particular, they do not require a prior choice of phase lifts. Set

$$
d_i=k_i-k_0,
$$

$$
R_i=f_i(a_i,\alpha_i)-f_0(a_0,\alpha_0)
+\varepsilon_i-\varepsilon_0-F_i-k_iA_i.
$$

Subtracting the two selected line or cone identities gives

$$
\boxed{d_i\alpha_0=R_i\pmod\pi.}
$$

For oriented constraints the modulus is $2\pi$. This equality contains the complete child and transverse feedback, including the trajectory-dependent crossing times.

If $d_i\ne0$, define

$$
z=\exp(i\alpha_0)\exp(-iR_i/d_i).
$$

Then $z$ belongs to the finite set of $2|d_i|$-th roots of unity. Choose any real argument separately on this finite discrete set. The function

$$
\widetilde\alpha_0=R_i/d_i+\arg z
$$

is a global continuous real lift of the child phase on the entire constrained locus. This explicit construction does not require local path connectedness. Oriented constraints need only $|d_i|$ roots of unity. The reference line condition then gives a global real lift of $\phi_0$ as well, by choosing the remaining sign from the discrete set $\{+1,-1\}$.

Thus every further line mismatch has an ordinary real angle lift on a completed-pulse locus. It cannot acquire a nonzero circle degree there. The finite root label above is constant along any continuous family; it does not imply that each label consists of a single branch.

### Compatibility for another selected section

For two nonzero differences $d_i,d_j$, the phase identities imply

$$
\boxed{
 d_jR_i-d_iR_j\in
 \pi\gcd(|d_i|,|d_j|)\mathbb Z.
}
$$

Replace $\pi$ by $2\pi$ for oriented constraints. This is a necessary condition for an actual trajectory with three or more selected sections.

For a version not involving the actual cone deviations, put

$$
R_i^0=f_i-f_0-F_i-k_iA_i.
$$

Then

$$
\begin{split}
\operatorname{dist}\bigl(d_jR_i^0-d_iR_j^0,
\pi\gcd(|d_i|,|d_j|)\mathbb Z\bigr)
\le {}& |d_j|\delta_i+|d_i|\delta_j\\
 &+|d_i-d_j|\delta_0.
\end{split}
$$

A finite chain is excluded if its phase-flight functional misses this explicit lattice neighborhood. No estimate presently obtained forces such a miss for the actual infinite sequence. Scalar action and speed bounds alone do not determine these phase flights.

## Finite analytic pulse fibre

There is a stronger local description for exact oriented constraints in the common small-action regime of the previous implicit-function construction. At a shared stable section, two line families have graphs

$$
\phi=\Phi_n(v,j,\alpha),\qquad
\phi=\Phi_m(v,j,\alpha),\qquad n\ne m.
$$

For fixed $v>0$ and sufficiently small $j>0$, these maps are real analytic. This follows from the analytic polynomial flow, transverse hitting maps, analytic simple Floquet eigenlines, and the analytic implicit-function inversions. The graph parameter ranges are chosen inside their common validity neighborhood.

A completed connection is a root of

$$
g(v,j,\alpha)=
\exp\bigl(i(\Phi_n-\Phi_m)\bigr)=1.
$$

The relative map has nonzero degree $m-n$. It cannot be identically $1$. Its roots on the compact phase circle are therefore isolated and finite. There are at least $|m-n|$ distinct roots, since the degree must be accounted for by their local degrees. When all roots are regular, their signed count is the prescribed total degree.

Unoriented line constraints add the corresponding sign choices. They remain a finite union of these analytic root sets. In particular, the conclusion that the fibre is finite does not depend on choosing an oriented convention.

Over any compact set of $(v,j)$ inside the common graph domain, the pulse relation has compact inverse images and finitely many states in each fibre. The number of roots has a finite upper bound on that compact set: near each root some finite-order phase derivative is nonzero, and Rolle's theorem bounds the number of nearby zeros; compactness supplies finitely many such neighborhoods. Simple roots give smooth phase branches. Multiple roots may produce folds or persistent singular branches, so no global smooth branch selection is asserted.

This is an actual finite correspondence at prescribed speed and action. It explains why scalar action covering and the absence of an output phase circle are consistent.

## What degree alone cannot force

A simple model isolates the logical limitation. Let $B$ be any base of positive speed and action values, and use angular coordinates $(\alpha,\phi)$ on $B\times\mathbb T^2$. Define four individual line graphs by

$$
\phi=-\alpha,\qquad \phi=-2\alpha,
\qquad \phi=-3\alpha,\qquad \phi=-4\alpha+\pi.
$$

Every graph has the correct index winding. Every distinct-index pair has a full-state intersection at each point of $B$. Yet the first two graphs intersect at $(\alpha,\phi)=(0,0)$, while the last two intersect at $(\pi,\pi)$. The two completed families cover every scalar base point and never meet each other.

This is not a counterexample to the physical equations. It proves that the existing winding and scalar-covering information cannot, by itself, imply completed-pulse gluing.

More generally, pull $2N$ exact oriented line conditions for $N$ completed pulses back to one four-dimensional initial section. Their mismatch map has target $\mathbb T^{2N}$. At regular solutions, one completed pulse leaves two local dimensions and two completed pulses leave isolated states. For $N\ge3$, a transverse preimage of the target point is impossible because $2N>4$. On any compact smooth initial domain, the image has zero $2N$-dimensional measure, so almost every arbitrarily small independent rotation of the target lines removes all such exact chains there. This is a structural-instability statement about independent line perturbations, not nonexistence for the unperturbed system.

Treating each pulse loss as a new independent shooting parameter does not evade the full-state constraints. Any proposed construction must count the matching equations as well.

## Action constraint for an actual finite chain

The topological result does not use small speed. A complementary estimate applies to selected growing–decaying pulses in one fixed adjacent-gap corridor, with arbitrary positive output speed

$$
0<w\le v,\qquad \Delta=v-w.
$$

Assume the growing and decaying compact cores satisfy the usual forward and backward Floquet cone conditions. Let their gap growth integrals be $\mathcal S_1,\mathcal S_2$. For every sufficiently small fixed $\eta>0$, choose the edge strips first. There are corridor-dependent $C_\eta,v_\eta>0$ such that

$$
\boxed{
\log\frac{J_R}{J_L}
\ge \frac{2(\mathcal S_1-\eta)}v
-\frac{2(\mathcal S_2+\eta)}w-C_\eta,
\qquad 0<v<v_\eta.
}
$$

The threshold is independent of the ratio $w/v$. This is a necessary estimate for actual pulses, not an existence assertion at arbitrary loss ratios.

### Feedback estimate independent of the output speed

The exact radial budget gives $\int u^2dt\le C\Delta$ on a positive fixed corridor. Unit-time observability gives the endpoint and pointwise bound $u^2+u'^2\le C\Delta$ when the fixed exterior buffers are included. Integrating

$$
(uu')'=u'^2-Qu^2
$$

then gives

$$
\int(u^2+u'^2)\,dt\le C\Delta.
$$

The energy relation implies $|a-a_H|\le C(s^2+u^2+u'^2)$, while

$$
\int s^2dt=\int s\,de\le Cv.
$$

Consequently

$$
\int|a-a_H|dt\le Cv.
$$

The moving-frame errors satisfy $|B|\le C(s+u^2)$ and have a bounded time integral independent of $w$. On the fixed compact cores, replacing the actual frozen exponent by its $a_H$ value therefore costs only a bounded logarithmic error. The growing core contributes at least its retained area divided by $v$; the decaying core costs at most its area divided by $w$. Stable portions cost a bounded factor. All thin edge-strip losses can be bounded by $\eta/w$ after their widths are chosen. Splitting the error allowance proves the displayed inequality.

If the pulse contracts action, $J_R\le J_L$, then, whenever the denominator is positive,

$$
\boxed{
\frac wv\le
\frac{\mathcal S_2+\eta}
{\mathcal S_1-\eta-C_\eta v/2}.
}
$$

Thus a selected pulse whose first gap has much larger area than its second can contract action only with a correspondingly large fractional speed loss. The previous comparable-speed family lies on the amplification side of this test when the area inequality has a margin.

For an actual finite chain of such pulses joined through fixed stable segments, the inequalities telescope:

$$
\log\frac{J_{\mathrm{final}}}{J_{\mathrm{initial}}}
\ge 2\sum_{r=1}^N
\left(\frac{\mathcal S_{r,1}-\eta_r}{v_r}
-\frac{\mathcal S_{r,2}+\eta_r}{w_r}\right)
-C_{\mathrm{chain}}.
$$

The connector distortions are included in $C_{\mathrm{chain}}$. No assumption that separate shooting constructions can be joined enters this implication: it concerns only a chain that actually exists.

For any fixed finite chain, if all $w_r/v_r\ge r_0>0$ and

$$
\mathcal S_{r,1}-\eta_r>
(\mathcal S_{r,2}+\eta_r)/r_0
$$

for every pulse, then sufficiently small initial speed forces net action amplification. Hence a contracting chain must violate at least one of these moderate-loss conditions. The constants and required speed threshold depend on the complete finite corridor. No infinite-sequence gap inequality or uniform connector bound is claimed.

## Remaining construction

On a regular completed-pulse sheet parameterized by $(v,j)$, the two line mismatches required by a prospective next pulse are real lifted functions. A second completed pulse requires this two-dimensional map to hit a lattice point. A useful next theorem would establish a boundary covering or a quantitative derivative and range estimate for those functions. Their winding around closed loops is zero, so a repetition of the earlier circle-degree argument cannot supply it.

After two regular exact pulse pairs, the available state is isolated. Additional exact pairs require extra structure; narrow-cone chains may instead admit local region covering, but those regions also obey the phase-lift obstruction proved above. None of the present estimates provides arbitrary finite chains with a common nonzero initial-state lower bound, or a compatible infinite chain.

The new conclusion is precise: the full-child-circle iteration proposed as one possible continuation of Batch 059 is unavailable for completed pulses, even with narrow cone relaxation. The explicit phase-flight lattice and the finite-chain action inequality provide stronger necessary conditions for another construction. Infinite logarithmic escape and the higher-rank quantum BFSS assertion remain unresolved.
