# Input action covering

Date: 2026-10-20. Batch: 059. Status: smooth exact direction graphs at prescribed speed, action, and child phase; an exact full-state matching criterion; and prescribed-input-action pulses with a quantitative loss scale. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

The previous [successive-gap construction](anisotropic-successive-gap-connection.md) prescribed two exterior speeds and obtained a growing–decaying pulse by degree. Its selected root need not vary continuously. The new local construction instead prescribes the speed and action at a chosen stable section, solves smoothly for the shooting amplitude and speed, and then uses the child phase as a genuine coordinate. This produces a continuous object on which the remaining phase-matching problem can be stated precisely.

The results remain classical and finite. They neither construct infinite logarithmic escape nor decide the original quantum BFSS excited-state question.

## Setting and section coordinate

Use the exact system and energy

$$
u''=-(3e^2+2w^2+u^2)u,\qquad
w''=-4w^3-2u^2w,\qquad e''=-6eu^2,
$$

$$
s=e',\quad X=(u,u')^T,\quad
A=u'^2+(3e^2+2w^2)u^2+u^4/2,
\qquad H=2A+s^2+2w'^2+4w^4.
$$

Write

$$
w=aC(\theta),\quad w'=2a^2C'(\theta),\quad
C=\operatorname{cn}(\theta\mid1/2),\quad
4a^4=H-2A-s^2.
$$

The child phase has period $4K$, where $K=K(1/2)$. Its exact feedback is

$$
a'=-u^2CC',\qquad \theta'=2a+(u^2/a)C^2.
$$

At a fixed stable section $e=e_*$ use the positive normalized frozen Floquet metric

$$
J=\tfrac12X^TG(e_*,a,\theta)X,\qquad \det G=1.
$$

Near the zero-transverse state, the four quantities

$$
(v,j,\psi,\phi)=(s,J,\theta,\arg(u+iu'))
$$

are coordinates on the fixed-$H$ section for $j>0$. To check uniqueness, write $X=r(\cos\phi,\sin\phi)$. The action equation determines $r^2$ to leading order with a strictly positive coefficient, and the energy equation has derivative $16a_v^3>0$ with respect to $a$ at $r=0$, where

$$
a_v=((H-v^2)/4)^{1/4}.
$$

The implicit-function theorem therefore determines $r^2$ and $a$ uniquely for small $j$. In particular, equality of $(v,j,\psi,\phi)$ means equality of the full physical state, not just of approximate actions.

## Smooth direction graph

Choose a fixed section $q$ inside a positive open frozen gap of index $k$, on either side of $e_*$. Choose either its stable or unstable oriented unit Floquet vector $v_k(q,a,\vartheta)$. The interval from $q$ to $e_*$ is finite. All section choices stay away from the relevant frozen edges.

For each fixed sufficiently small $v>0$, there is a $j_0(v)>0$ and a smooth circle-valued function

$$
\Phi_k(v,j,\psi),\qquad 0<j<j_0(v),
$$

such that the exact state at $e_*$ with coordinates

$$
(s,J,\theta,\phi)=(v,j,\psi,\Phi_k(v,j,\psi))
$$

reaches the prescribed instantaneous frozen line at $e=q$. This holds for every child phase $\psi$. The direction graph has winding $-k$ as $\psi$ runs through its full $4K$ period.

The graph is a set of exact trajectories satisfying a finite-section line condition. No invariant stable-manifold assertion is being made. Its allowed action size and derivative bounds may deteriorate sharply as $v\to0$ or as the gap changes.

### Regular amplitude variable

At $q$ prescribe

$$
s=h,\qquad \theta=\vartheta,\qquad
X=\sqrt\lambda\,v_k(q,a,\vartheta),
$$

and choose $a$ by the exact energy equation. Use $u=\sqrt\lambda\,z$. The equations become

$$
z''=-(3e^2+2w^2+\lambda z^2)z,\qquad
w''=-4w^3-2\lambda z^2w,\qquad
e''=-6\lambda e z^2.
$$

Together with the energy-determined initial child amplitude, these equations are smooth in $\lambda$ through zero. At zero amplitude,

$$
e_0(t)=q+ht,\qquad
w_0(t)=a_hC(2a_ht+\vartheta),\qquad
 a_h=((H-h^2)/4)^{1/4}.
$$

The normalized transverse solution $z_0$ solves the corresponding linear variational equation and never vanishes together with its derivative.

Let $S_*,J_*$ denote speed and action at $e_*$. For fixed $v>0$, uniformly in $\vartheta$ and for $h$ near $v$,

$$
J_*=\lambda B(h,\vartheta)+O_v(\lambda^2),\qquad
S_*=h+\lambda L(h,\vartheta)+O_v(\lambda^2),
$$

where

$$
B=\tfrac12Y_*^TG(e_*,a_h,\theta_*^0)Y_*>0,
\qquad Y_*=(z_0(t_*),z_0'(t_*))^T,
$$

$$
t_*=(e_*-q)/h,\qquad
L=-6\int_0^{t_*}e_0(t)z_0(t)^2\,dt.
$$

The sign of $L$ depends on which side of $q$ contains $e_*$. Its sign is irrelevant to invertibility. The Jacobian is

$$
\left.\frac{\partial(J_*,S_*)}{\partial(\lambda,h)}\right|_{\lambda=0,h=v}
=\begin{pmatrix}B&0\\L&1\end{pmatrix},
\qquad \det=B>0.
$$

The implicit-function theorem, uniformly over the compact phase circle, produces exact solutions of $J_*=j$ and $S_*=v$ with

$$
\lambda=\frac{j}{B(v,\vartheta)}+O_v(j^2)>0,
\qquad
h=v-\frac{L(v,\vartheta)}{B(v,\vartheta)}j+O_v(j^2).
$$

These local solutions agree on overlaps by local uniqueness, giving a periodic smooth family. The nonlinear child and radial feedback are present in the solved equations; they are not supplied as external trajectories.

### Child phase as a parameter

At $j=0$, the child phase at $e_*$ is the rigid rotation

$$
\psi=\vartheta+2a_v(e_*-q)/v\pmod{4K}.
$$

For small $j$ its derivative is $\partial\psi/\partial\vartheta=1+O_v(j)>0$. It is therefore an orientation-preserving circle diffeomorphism. Reparameterizing by $\psi$ proves the graph statement and permits the incoming child phase to be prescribed exactly.

The oriented Floquet vector at $q$ has winding $-k$ over $4K$, as established from the Hill zero count in the previous note. Nonvanishing transverse transport preserves that winding. The child-phase reparameterization has degree one, so $\deg\Phi_k=-k$.

## Exact matching criterion

Suppose an actual family of output states at the shared section has the same prescribed $(v,j)$ and can be written as

$$
(s,J,\theta,\phi)=(v,j,\psi,\Psi(v,j,\psi)).
$$

If its direction graph has winding different from $-k$, then it intersects $\Phi_k$. The relative circle-valued direction has nonzero degree and must attain $1$. At an intersection the two states have identical $(v,j,\psi,\phi)$, and section-coordinate uniqueness shows that all physical coordinates agree. The two exact solution segments therefore join into one trajectory.

One verified instance is obtained by constructing two line graphs from distinct gap indices on opposite sides of the shared section. Both are available at every sufficiently small common action $j$ and fixed speed $v$. Their degrees differ, so they intersect. This includes:

* A growing line behind the section and a decaying line ahead, giving a growing–decaying connection with prescribed middle speed and action.
* A decaying line behind the section and a growing line ahead, giving an exact connection across the stable band between two prospective pulses, again with prescribed common speed and action.

The matching child phase is selected by the intersection; it is not prescribed independently in this last step. This is full-state matching between the two line-constrained passage families. It does not yet assert that a completed pulse, which satisfies an additional earlier line condition, has an output graph on every common $(v,j)$ level.

## Local section response

For a graph constructed from a terminal stable line and followed forward from $e_L$ to $e_R$, the exact output has smooth expansions

$$
s_R=v-jD(v,\psi)+O_v(j^2),\qquad
J_R=jT(v,\psi)+O_v(j^2),
$$

where $D,T>0$ are smooth periodic functions. If the zero-amplitude transverse solution is normalized to unit incoming action, then

$$
D=6\int_{t_L}^{t_R}e_0(t)z_0(t)^2\,dt,
$$

and $T$ is its outgoing Floquet action. The outgoing child phase is a rigid rotation plus $O_v(j)$ and remains a circle diffeomorphism for sufficiently small $j$.

These expansions give an actual derivative in the action variable, with the child and radial response included. They are fixed-$v$ statements. Their coefficients and remainder constants can be large as $v\to0$; no uniform expansion along a growing sequence of gaps follows from the implicit-function theorem alone.

## Prescribed exterior input action

There is also a degree construction that prescribes action at the exterior input of a full adjacent two-gap pulse, while retaining its incoming speed. It does not require a continuous selected pulse branch.

Fix a small incoming speed $v>0$. Let the total speed loss vary over $0<\Delta\le v/2$ and prescribe the exterior speeds

$$
s_L=v,\qquad s_R=v-\Delta.
$$

At the second gap's terminal stable-line section, use the shooting rectangle

$$
h\in[v-5\Delta/4,v-3\Delta/4],\qquad
0\le\rho\le\rho_{\max},\qquad
\rho_{\max}^2=\Delta e^{-c_0/(2v)},
$$

together with the full child phase circle. Here $c_0>0$ comes from a fixed core of the last gap. The lower bound $h\ge3v/8$ holds uniformly in $\Delta$.

The previous speed-face proof is uniform in this new parameter. Conditional on $S_L\le v$, the radial budget is $O(\Delta)$, observability gives $R\le C\Delta$, and the actual Floquet error is $O(v)$. Backward expansion across the last core forces

$$
\rho^2\le C\Delta e^{-c_0/v},
$$

contradicting the maximum-amplitude face. The zero-amplitude face has $S_L=h<v$.

All forward shots cross the final edge and stable segment. Bootstrap $s\ge v/4$ and choose that edge strip sufficiently thin. The forward loss is bounded by

$$
0\le h-S_R\le C\frac\Delta v e^{-c/v}<\Delta/8
$$

for small $v$, uniformly in $\Delta$. Thus $S_R-(v-\Delta)$ is strictly negative at the lower $h$ face and strictly positive at the upper face. The relative-angle map and its clamped extension are exactly those of the previous solid-torus construction. Its degree remains $-1$.

Every resulting speed-and-angle root is an exact growing–decaying pulse. It has $v/2\le s\le v$, total budget $\int eu^2dt=\Delta/6$, and

$$
J_L\le C v\Delta.
$$

### Fourth degree component

At $\Delta=v/2$, the speed-and-angle root set is nonempty and compact. Its incoming action has a positive minimum $m(v)>0$: action zero would force $u\equiv0$, which cannot produce a positive speed loss.

For every $0<j<m(v)$, choose $\Delta_{\min}>0$ so small that $Cv\Delta_{\min}<j$. On the product of the solid torus with $[\Delta_{\min},v/2]$, append the equation

$$
J_L-j=0.
$$

To define this action away from the speed roots, use a positive Floquet metric whose amplitude argument is smoothly clamped into a fixed stable neighborhood at $e_L$. This gives a continuous nonnegative function everywhere. At every speed root, the exact budget gives $a=a_H+O(v)$, so the clamp is inactive and the function is the actual action.

On the lower $\Delta$ face this fourth component is negative wherever the original three equations vanish; on the upper face it is positive there. All remaining boundary faces already exclude the target by the speed signs. Homotope the fourth component to an affine $\Delta$ coordinate. The resulting degree is the nonzero solid-torus degree on its interior slice. Hence there is a full pulse with

$$
\boxed{s_L=v,\qquad J_L=j,\qquad
s_R=v-\Delta\in[v/2,v),}
$$

and the two exact Floquet-line conditions. No regularity at $\Delta=0$ and no continuous choice of roots is required.

This proves action covering at fixed incoming speed. It still selects, rather than prescribes, the pair of incoming phases.

## Quantitative action scale

For the first gap define its physical-time growth integral

$$
\mathcal S_n(H)=\int_{b_n^-}^{b_n^+}\gamma_H(e)\,de.
$$

For every $\eta>0$, choose the fixed matching sections and edge strips sufficiently close to their edges before taking $v\to0$. The corresponding adjacent-gap pulse family satisfies

$$
c_\eta v\Delta\,e^{-(2\mathcal S_n+\eta)/v}
\le J_L\le
C_\eta v\Delta\,e^{-(2\mathcal S_n-\eta)/v},
\qquad 0<\Delta\le v/2.
$$

The constants and speed threshold are uniform in $\Delta$ and phase, but depend on the chosen pair and on $\eta$.

Here is the speed-localization step behind the coefficient $2\mathcal S_n$. Global observability gives $R\le C\Delta$. On any fixed compact portion of the first growing gap, extend the unstable cone to a later interior section. Its remaining expansion forces the earlier amplitude to be at most $C\Delta e^{-c/v}$. Choose the left edge strip thin enough that its raw growth cost is smaller than this exponent. The mixed endpoint estimate from the preceding note then controls the whole earlier entry segment. The accumulated loss before that compact portion is $O(\Delta e^{-c'/v})$, uniformly in $\Delta$. Thus its actual speed is $v+o(v)$.

Integrating the narrow growing cone over the retained gap interior gives

$$
\log(J_M/J_L)=\frac{2\mathcal S_n}{v}
 +O(\eta/v)+O_\eta(1).
$$

The omitted edge pieces account for the prescribed $\eta$ margin. Separately, the one-gap endpoint budget on each half of the pulse gives, uniformly in $\Delta$,

$$
c_\eta v\Delta e^{-\eta/v}\le J_M\le Cv\Delta.
$$

Splitting the error allowance proves the asserted input-action bounds.

Consequently the covering threshold can be taken at least as large as

$$
m(v)\ge c_\eta v^2e^{-(2\mathcal S_n+\eta)/v},
$$

and every covered pulse satisfies

$$
c_\eta\frac jv e^{(2\mathcal S_n-\eta)/v}
\le\Delta\le
C_\eta\frac jv e^{(2\mathcal S_n+\eta)/v}.
$$

This distinguishes action coverage from a fixed fractional slowdown. An input action much smaller than $v^2e^{-2\mathcal S_n/v}$ is covered by pulses with much smaller total speed loss.

The constants are not uniform in the gap index. Also, the phrase “for every $\eta$” permits choosing a new fixed family of edge strips and matching sections for that $\eta$; it does not claim an arbitrarily accurate full-gap exponent for one unchanged interior-section family.

## Outer action and the next matching problem

The second gap has the analogous localization at the terminal speed $v-\Delta$. For the same choice of error margins,

$$
\log\frac{J_R}{J_L}
=\frac{2\mathcal S_n}{v}
 -\frac{2\mathcal S_{n+1}}{v-\Delta}
 +O(\eta/v)+O_\eta(1).
$$

Thus if $\mathcal S_n>2\mathcal S_{n+1}$, an appropriately thin fixed family has exponentially increasing outer action for all $0<\Delta\le v/2$ and sufficiently small $v$. Both exterior actions can be tiny relative to the middle action while the output action exceeds the input action. No numerical gap-width evidence is used to assert that inequality for the infinite Lamé sequence.

The actual gluing problem now has a precise form. At a stable joining section, a prospective next line-constrained passage has the smooth graph

$$
\phi=\Phi_{\rm next}(v,j,\psi).
$$

A previous completed pulse can be joined only if its actual output belongs to this graph. A previous-output circle at the same $(v,j)$ levels with different winding would guarantee an intersection and exact matching of speed, action, child state, and transverse state. The graph construction supplies such circles for individual line constraints. It has not supplied them for arbitrary already completed pulses, whose earlier constraints can leave only a disconnected subset of the circle.

The unresolved step is therefore no longer merely the existence of small output action. It is a covering result for the constrained output set at common speed and action levels, together with estimates that remain usable as the gap index grows. The local implicit-function radius, the global degree threshold $m(v)$, the phase derivative bounds, and the gain integrals all carry gap dependence. Finite graph intersections do not imply that an infinite sequence has a nonzero compatible state. Infinite logarithmic escape and the original BFSS spectral assertion remain unresolved.
