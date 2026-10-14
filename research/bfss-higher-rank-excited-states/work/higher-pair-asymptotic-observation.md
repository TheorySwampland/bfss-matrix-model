# Higher-pair asymptotic observation

Date: 2026-10-14. Batch: 035. Status: a principal radial separation estimate, an exhaustive list of the later resonances on the symmetric four-quantum ray, and a precise sufficient construction for extending the prepared local coefficient to an absolutely continuous detector. The radial and occupation arguments below are new deductions awaiting independent review. The required fourth-order binary comparison is **not established**. The unit [ENTRY](../ENTRY.md) was read in full.

The batch-036 [binary locality construction](binary-sylvester-locality.md) supplies the actual fourth-order Cook comparison identified as missing below. It uses a fixed contour for the actual-output Sylvester inverse, localized corrections and three captured source insertions. The finite higher-pair interface and complete-state overlap remain open; no new $h^3$ asymptotic amplitude is inferred from that comparison alone.

Batch 037 continuation: the [prepared interface](prepared-higher-pair-interface.md) closes the finite matching problem for the specified corrected local source. A common occupation frame retains the later resonances, its complete-state feedback is $O(h^4)$, and actual binary range matching gives a normalized absolutely continuous observation $C_vh^3+O(h^{7/2})$. The earlier contact-to-equilateral preparation is still a separate task.

## Starting result

The [higher-pair local comparison](higher-pair-local-comparison.md) gives, for its explicitly reconstructed normalized $D=(2,2,0)$ preparation of ordinary type $\Lambda=(6,6,6,0)$ and physical conjugation sign $-1$,

$$
\mathscr S_{PD,h}^{\rm phys}[\psi_vg]
=C_vh^3\mathcal M_\alpha g+O_{L^2}(h^{7/2}),
\qquad
C_v=-\frac{8i\pi}{\alpha s_*^4}\langle d+\sqrt3e,\psi_v\rangle\ne0.
\tag{1}
$$

Here $P=(0,0,4)$ and $\|\mathcal M_\alpha g\|=1$. This note keeps the matched fourth-order preparation and third-order retained endpoint identification of that result. It does not replace the preparation by a bare oscillator vector or by the entire output of the earlier contact passage.

The actual [binary effective propagation](binary-effective-propagation.md) presently gives an $O(h^2)$ Cook comparison. That precision suffices for its $h^{4/3}$ observation, but is larger than (1). Neither the existence of the binary wave operator nor three further formal Born terms by themselves resolve this mismatch.

## Radial separation

Use orthonormal Jacobi variables after removing the common center,

$$
q=\frac{c_1-c_3}{\sqrt2},\qquad
y=\frac{c_1+c_3-2c_2}{\sqrt6},\qquad
s=\sqrt2|q|,
\quad
r_{12}=\left|\frac q{\sqrt2}+\sqrt{\frac32}y\right|,
\quad
r_{23}=\left|\frac q{\sqrt2}-\sqrt{\frac32}y\right|.
\tag{2}
$$

The slow kinetic energy is $(|p_q|^2+|p_y|^2)/2$. An occupation $n=(n_{12},n_{23},n_{13})$ has principal potential $V_n=n_{12}r_{12}+n_{23}r_{23}+n_{13}s$, and hence, at regular points,

$$
|\nabla_qV_n|\le\frac{n_{12}+n_{23}}{\sqrt2}+\sqrt2n_{13}.
\tag{3}
$$

In particular, the five other levels in the equilateral occupation-four cluster obey

| Level | Occupation | Bound in (3) |
| --- | --- | --- |
| $A,B,D$ | $(4,0,0),(0,4,0),(2,2,0)$ | $2\sqrt2$ |
| $M_1,M_2$ | $(0,2,2),(2,0,2)$ | $3\sqrt2$ |

For $Q_n=|q_n|>0$, the exact classical radial identity is

$$
Q_n''=\frac{|\dot q_n|^2-(Q_n')^2}{Q_n}-\widehat q_n\cdot\nabla_qV_n
\ge-|\nabla_qV_n|.
\tag{4}
$$

The selected $P$ ray starts with radial $q$ momentum. Since $V_P=4\sqrt2|q|$, it stays radial and, before its first child collapse,

$$
Q_P''=-4\sqrt2,\qquad \ddot y_P=0.
\tag{5}
$$

Initialize the six principal rays at the same event phase point. Twice integrating (3)–(5) gives

$$
\boxed{
Q_j(T)-Q_P(T)\ge
\begin{cases}
\sqrt2T^2,&j=A,B,D,\\
T^2/\sqrt2,&j=M_1,M_2,
\end{cases}}
\qquad 0<T<T_{\rm collapse}.
\tag{6}
$$

These are bounds on the invariant radius, not on a fixed component of $q$. In particular the possibly rotating $A$ and $B$ axes cause no difficulty: their angular kinetic contribution in (4) is nonnegative. The weaker bound $T^2/\sqrt2$ also holds for a continuous broken ray switching among the five background occupations, provided position and momentum are continuous at each switch. The acceleration inequality holds on each segment and integrates across the switches. Fixed-$T$ perturbations $o(1)$ of the common initial radius and radial velocity preserve a positive separation.

An invariant child-radius cutoff can therefore separate the $P$ orbit from these principal background orbits. The statement survives rotation, physical conjugation and the finite Weyl saturation by transporting the designated-child cutoff to each copy. It does **not** establish a complete-state background decomposition with an $o(h^3)$ error. Histories which enter $P$, histories starting at different macroscopic phase points, and the actual reconstructed remainders still require their own estimates.

## Later resonance

On the symmetric $P$ ray write, before removing the center, $c_1=-a e$, $c_2=zu$, $c_3=ae$, with $e\perp u$. Reset time to the equilateral event. Equation (5) gives

$$
a(t)=a_*+\dot a_*t-2t^2,\qquad
z(t)=\sqrt3a_*+\dot z_*t,\qquad
\frac rs=\frac12\sqrt{1+(z/a)^2}.
\tag{7}
$$

For the outgoing choice $\dot a_*\le0$, $\dot z_*>0$, this ratio is strictly increasing until $a=0$. A sufficiently large fixed bend speed reaches a strict binary cone at a fixed time before collapse; no $h$-dependent speed limit is needed for this geometric statement.

There are two later resonance radii which must be included in any regular continuation:

| Retained target | Equality with $E_P=4s$ | Radius ratio | Minimum fast-factor distance from $P$ |
| --- | --- | --- | --- |
| Triangle $(1,1,1)$ | $2r+s=4s$ | $r/s=3/2$ | $5$ |
| Short pair $(2,0,0)$ or $(0,2,0)$ | $2r=4s$ | $r/s=2$ | $6$ |

This list is exhaustive for neutral occupations on the symmetric ray with $r/s>1$. Neutrality makes all three root totals even or all three odd. The equation $(n_{12}+n_{23})(r/s)+n_{13}=4$, with nonnegative integer totals, then leaves precisely the displayed possibilities besides $P$. All decorations of each resonant occupation must be retained, including the degenerate pair of short occupations.

The direct first-order fast degree is at most three. The canonical second-order fast degree is at most four: the degree-six symbol of the commutator of two first-order cubic vertices cancels, and the remaining direct, rootwise and Clifford terms have degree at most four. This count does not require equal frequencies. Consequently neither later resonance has a first- or second-order direct $P$ coupling. An order-$h^3$ coupling is the first candidate, and a nonzero smooth coefficient at a transverse simple crossing would produce an $O(h^{5/2})$ amplitude for a unit incoming $P$ packet:

$$
h^{-1}\,h^3\,h^{1/2}=h^{5/2}.
\tag{8}
$$

No nonzero third-order tensor at either later event is asserted here. In particular the equilateral third-order cancellation cannot simply be transported to these different resonances. Even a nonzero unit-$P$ transfer of size (8) would change the already emitted $O(h^3)$ component by $O(h^{11/2})$. This power count does not control its pairing with other components of the complete state. At each event one must enlarge the retained bundle; one must not extend the isolated occupation-four inverse through a zero gap.

## Binary comparison threshold

Here is a sufficient precise target for the missing asymptotic step. Put $K_h=A_h+p_y^2/2$, with the **exact** SU(2) child $A_h$, and $R_t=1+t$. Suppose there is a physical reconstruction $J_h(t)$, on a fixed finite collection of nested energy windows, such that after the actual spatial cutoff, zero extension and time gluing,

$$
\mathbb H_hJ_h-J_hK_h-ih\dot J_h
=J_hr_h+\mathcal E_h,
\qquad
\|r_h(t)\|\le Ch^2R_t^{-2},\qquad
\|\mathcal E_h(t)\|\le Ch^5R_t^{-p},\quad p>1.
\tag{9}
$$

The maps must take their stated inputs into the actual operator domain, and $J_h(t)$ must be uniformly bounded on all retained input windows, independently of $h$ and $t$. Every source below must have the forward child/outer capture and local collar graphs proved at first order in [effective propagation](binary-effective-propagation.md#source-range), with enough nested filter margins for three insertions. A local matrix or form identity before output localization is not (9).

Set $u_0(t)=e^{-itK_h/h}f_h$ and, for $k=0,1,2$,

$$
u_{k+1}(t)=-\frac ih\int_0^t e^{-i(t-s)K_h/h}r_h(s)u_k(s)\,ds.
\tag{10}
$$

Then $\sup_t\|u_k(t)\|=O(h^k)$. For $v_h=J_h\sum_{k=0}^3u_k$, direct differentiation, with no self-adjointness assumption on $r_h$, gives

$$
(\mathbb H_h-ih\partial_t)v_h
=J_hr_hu_3+\mathcal E_h\sum_{k=0}^3u_k,
\qquad
\frac1h\int_0^\infty\|(\mathbb H_h-ih\partial_t)v_h\|\,dt=O(h^4).
\tag{11}
$$

Assume also the common leading binary embedding at infinity, as in the existing construction. The three convergent source integrals define an adjusted asymptotic coefficient $a_{{\rm out},h}=f_h+O(h)$. Equation (11) gives $W_ha_{{\rm out},h}=J_h(0)f_h+O(h^4)$. If the initial reconstructed vector is normalized, the isometric wave operator gives $\|a_{{\rm out},h}\|=1+O(h^4)$, so normalization preserves this precision. The established reducing-channel argument places $W_ha_{{\rm out},h}$ in the absolutely continuous subspace, including arbitrary retained child spectral type.

Finally one needs a **matched finite binary interface**: the normalized $J_h(0)f_h$ must have overlap $C_vh^3+O(h^{7/2})$ with the complete evolved prepared state. Together with (11), this would yield the desired normalized absolutely continuous detector and the lower bound $|C_v|h^3-Ch^{7/2}$. This is a conditional implication, not a conclusion of the present note. The regular-to-binary coordinate identification, exact-child filter, endpoint dressing and later resonance bundles must all be matched at that precision, or their mixed background pairings must be estimated separately. A bare $O(h)$ change of detector cannot be discarded.

The obstruction in the existing graph is concrete. Its high-output correction satisfies only

$$
\|Y\|+\|HY\|=O(h^2R^{-2}),\qquad
\|p_{\rm phys}Y\|=O(h^2R^{-3/2}).
\tag{12}
$$

A cutoff with gradient $O(R^{-1})$ consequently produces $[H,\eta]Y=O(h^3R^{-5/2})$. The time partition produces the same cubic order in $h$. Their Cook integrals are $O(h^2)$. Extra insertions in (10) do not change the coefficient of $Yu_0$, and hence do not repair this error. Higher dynamical defects, source capture at every insertion, and improved locality of the low-order corrections are all needed for (9).

## Locality route

There is a useful exact identity for a complementary compression. Let $Q$ be the fiberwise complementary projection in a fixed binary box, $D=QHQ\ge cR$, and $a$ a scalar slow-base cutoff. Then $[Q,a]=0$ and, as quadratic-form identities,

$$
[a,[D,a]]=Q[a,[H,a]]Q
=h^2Q|da|_G^2Q.
\tag{13}
$$

The last expression denotes the actual kinetic metric. The identity follows by commuting through $Q$ twice; no derivative of the stiff child quartic multiplier occurs. On the fixed cone the metric is uniformly bounded. The usual weighted energy calculation therefore bounds the conjugated heat evolution by $\exp(C h^2\lambda^2t-cRt)$ for a real Lipschitz base weight with Lipschitz constant $\lambda$. Optimizing the weight between base supports at distance $d$ gives

$$
\|\eta_{\rm out}e^{-tD}\eta_{\rm in}\|
\le C\exp[-d^2/(Ch^2t)-cRt].
\tag{14}
$$

This is a slow-base estimate; it supplies no fast-variable tail by itself. It is compatible with the bundle because the scalar weight commutes with the fiber projection.

However, the $Y$ in [binary dynamical graph](binary-dynamical-graph.md#high-output-sylvester-equation) is solved against the **actual output Hamiltonian**, not $D$. Its actual spectral separation from the retained input is a fixed margin, not $cR$. Thus substituting (14) into that construction is invalid.

The appropriate candidate there is the exact separated representation

$$
Y=\int_0^\infty e^{-t\widetilde H}S e^{tK_h}E_K\,dt,
\qquad
\widetilde H=f(H)\ge d_0>a_0\ge K_h|_{E_K},
\quad \delta=d_0-a_0>0.
\tag{15}
$$

For its existing source $S=ih[1-\chi_1(H)]\dot F_0$, the norm tail after $t_*=M\log(1/h)/\delta$ is at most $\delta^{-1}h^M\|S\|$. The cutoff time is proportional to $\log(1/h)$, **not** $R^{-1}\log(1/h)$. On the remaining interval, a possible proof uses separated-support functional calculus for the actual $H$, the high-pass multiplier $1-\chi_1(H)$, and the exact-child filtered multiplier $e^{t(K_h-a_0)}E_K$. One should use a smooth right energy cutoff with a slightly enlarged margin when taking derivatives. Logarithmic parameter losses can be absorbed by increasing a fixed locality order.

What remains to prove is a uniform version of those short-parameter locality estimates for the actual source, their time derivatives, and the neighboring-box differences, with time-integrable powers of $R^{-1}$. The smooth compact-filter estimates already proved for $F_0$ are evidence for this route, but are not a stated uniform theorem for every multiplier in (15). Once norm locality of $Y$ and $S$ is available, the actual identity $HY=S+YK_h$ supplies localized operator graphs; local IMS then supplies kinetic collar graphs. This avoids assuming an $H\dot Y$ estimate which the present construction does not possess. Fast-collar localization still needs the separate actual quartic-barrier argument.

## Scope

The supported extension of (1) is the invariant separation (6), including rotating short-root backgrounds, and the additional resonance accounting required to reach a binary cone. Equations (9)–(11) specify a sufficient fourth-order comparison and explain exactly why the existing second-order Cook result cannot establish an $h^3$ absolutely continuous observation. Equations (13)–(15) identify a concrete locality route without identifying the complementary and actual-output Sylvester problems. No new absolutely continuous $h^3$ amplitude, radiation width, asymptotic completeness, or positive-point-spectrum exclusion is claimed.
