# Spectator planar weighted port gain

Date: 2026-10-22. Batch: 079. Status: an actual radial-cell weighted gain from complete outgoing and matching rows, and a raw maximal-domain extension of the inverse-clock estimate. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are [zero endpoint flux](spectator-planar-endpoint-zero-flux.md), the [complete coupled port](spectator-planar-coupled-port.md), the [Cartesian current lower bound](spectator-planar-cartesian-matching-source.md), and the [inverse-clock identity](spectator-planar-inverse-clock-flux.md). Their endpoint, finite-return, and source calculations are not rerun.

The result distinguishes a true outgoing observation from a completion-consistency equation. It does not identify the first row of the original global matching operator with every outgoing side or Cartesian trace. All forty-four tangential pairs, Clifford coefficients, independent inflows, and actual continuations remain present.

## Actual radial cell

Fix an admissible complete planar aperture and radii

$$
R_j=R_0\rho^j,\qquad \rho>1,\qquad
t_j=c/R_j.
\tag{1}
$$

These are cells of the actual radial one-way model. They do not assert an infinite itinerary of Cartesian returns. Let \(a_j\) be the positive-flux aperture trace entering the cell at \(R_j\), and \(b_j\) its trace leaving at \(R_{j+1}\). Let \(y_j,z_j\) be the complete incoming and outgoing side columns on that cell. In particular,

$$
\|y_j\|^2=\int_{t_{j+1}}^{t_j}q_{\rm in}(t)\,dt,
\qquad
\|z_j\|^2=\int_{t_{j+1}}^{t_j}q_{\rm out}(t)\,dt.
\tag{2}
$$

The columns contain all signed faces of the physical aperture. If a captured component of \(z_j\) is transported to an actual Cartesian port, it is replaced by that return together with its exact complementary observation, as in the coupled-port theorem. Its finite-transfer error is appended to the source budget below. The Cartesian component is not declared absorbing or automatically external to a larger network.

The finite-cell balance follows directly from the accepted actual current identity. On the cell write

$$
m'=q_{\rm out}-q_{\rm in}+s+e,
\qquad
|s|\le\frac2h|\langle C_aw,C_af\rangle|,
\qquad
|e|\le Cht^2\|w\|^2.
\tag{3}
$$

Let \(F_j\) be the tested physical residual and all genuine extra source terms in a padded cell, and let \(B_j\) be the corresponding localized bulk norm. The fixed-scale source estimate, including its factorization remainder, gives

$$
\boxed{
\left|
\left(\|b_j\|^2+\|z_j\|^2\right)^{1/2}
-
\left(\|a_j\|^2+\|y_j\|^2\right)^{1/2}
\right|
\le\delta_j,
}
\tag{4}
$$

$$
\delta_j\le C\left(
\frac{F_j}{h\sqrt{R_j}}
+\frac{\sqrt h}{R_j}B_j
+hR_j^{-5/2}B_j
\right).
\tag{5}
$$

Here and below constants may depend on the fixed cell ratio and the normalized aperture. Every additional nontransported cutoff or uncovered branch keeps its true source or input.

For clarity, (4) uses no endpoint theorem within a finite cell. Set
\(\ell_j=t_j-t_{j+1}\asymp R_j^{-1}\),
\(I_j^2=\|a_j\|^2+\|y_j\|^2\), and
\(M_j=\int_{t_{j+1}}^{t_j}m(t)\,dt\).
Integrating (3) toward the outgoing end and dropping its nonnegative outward current gives

$$
M_j\le \ell_j I_j^2
+\frac{2\ell_jF_j}{h}\sqrt{M_j}
+C h\ell_j t_j^2B_j^2,
\tag{6}
$$

with the actual factorization contribution included in \(F_j\) or the last term of (5). Solving this quadratic inequality bounds the source in the finite-cell flux identity and gives
\(|O_j^2-I_j^2|\le C\delta_jI_j+C\delta_j^2\).
This proves (4). The complete Hermitian matrix transport does not alter the sign of the positive currents.

## Real matching coordinate

For one actual globally defined wave, the two radial traces on a common interface agree, so \(b_j=a_{j+1}\) after the fixed unitary trace identification. In a physically realized patching of Poisson germs, define the true radial matching coordinate

$$
m_j=b_j-a_{j+1}.
\tag{7}
$$

Both terms in (7) are traces at the same actual root and interface. Any finite canonical bridge used to identify them must itself be realized and its source included. A formal identification with a later, unconstructed return is not permitted.

The endpoint-zero theorem gives

$$
\|a_j\|\longrightarrow0
\tag{8}
$$

for an actual maximal-domain wave with finite ordinary incoming observation. For a patched germ family, (8) is available only after that family has been shown to realize such an actual wave. It is not a boundary condition assigned to an abstract unitary chain.

From (4) and (7),

$$
\|a_j\|
\le \|a_{j+1}\|+\|z_j\|+\|m_j\|+\delta_j.
\tag{9}
$$

The independent incoming column \(y_j\) was retained in (4). Dropping its nonnegative norm to obtain (9) requires no assumption that it is absent.

## Vector-valued weighted Hardy estimate

Suppose the actual columns satisfy

$$
\sum_{j\ge0}R_j
\left(\|z_j\|^2+\|m_j\|^2+\delta_j^2\right)<\infty.
\tag{10}
$$

Set \(\beta_j=\|z_j\|+\|m_j\|+\delta_j\).
Iterating (9) and using (8) gives

$$
\|a_j\|\le\sum_{k\ge j}\beta_k.
\tag{11}
$$

The series converges by Cauchy–Schwarz with the summable weights \(R_k^{-1}\). Therefore

$$
\sqrt{R_j}\|a_j\|
\le\sum_{k\ge j}\rho^{-(k-j)/2}
\sqrt{R_k}\,\beta_k.
\tag{12}
$$

The scalar convolution kernel on the right has sum
\((1-\rho^{-1/2})^{-1}\).
Young's inequality proves

$$
\boxed{
\sum_{j\ge J}R_j\|a_j\|^2
\le
\frac{\rho}{(\sqrt\rho-1)^2}
\sum_{j\ge J}R_j\beta_j^2
}
\tag{13}
$$

for every \(J\). In particular,

$$
h\sqrt{R_j}\|a_j\|\longrightarrow0
\quad\text{at each fixed }h>0.
\tag{14}
$$

No identification of the Hilbert spaces at distinct indices is needed for (13); only the true matching relation (7) and the actual flux inequality are used. Thus arbitrary excitation and entanglement in the complete transverse fiber are allowed.

The full remaining columns acquire the same weighted control. Equation (7) controls \(b_j\) by \(a_{j+1},m_j\), and (4) controls \(y_j\) by \(b_j,z_j,\delta_j\). Consequently

$$
\boxed{
\begin{aligned}
h^2\sum_{j\ge J}R_j
\bigl(\|a_j\|^2+\|b_j\|^2+\|y_j\|^2\bigr)
\le C_\rho\Bigl[
&h^2\sum_{j\ge J}R_j
\bigl(\|z_j\|^2+\|m_j\|^2\bigr)\\
&+\sum_{j\ge J}F_j^2
+h^3\sum_{j\ge J}R_j^{-1}B_j^2
\Bigr].
\end{aligned}
}
\tag{15}
$$

For \(0<h\le1\) and \(R_j\ge1\), the last term in (5) is absorbed into the displayed bulk error. Proper separated remainders are included at a sufficiently high fixed order.

This is the promised weighted gain. Its right side contains the complete weighted outgoing column and the actual matching jumps. It does not replace either by an unweighted small norm.

For an actual single wave, \(m_j=0\). With a finite-overlap physical cell cover, \(\sum B_j^2\le C\|u\|^2\), and a completely covered tested source has \(\sum F_j^2\le C\|Pu\|^2\). These reductions require their actual cover; an independent source remains in the corresponding sum.

## Physical current row

The matching coordinate in (7) has a physical source realization. The accepted collar construction gives

$$
\Gamma_jP u_{\rm glue}
=h\sqrt{R_j}\,\mathcal J_jm_j+r_j,
\qquad
c\|m_j\|\le\|\mathcal J_jm_j\|\le C\|m_j\|,
\tag{16}
$$

where \(r_j\) includes the stated parametrix error and all other actual sources on that collar. Incident and continued pieces on the same characteristic branch are combined coherently before \(m_j\) is defined. An independent continuation is not deleted.

For the geometric radial interfaces, the transition collars can be chosen disjoint in \(r\). Their physical source images are then orthogonal in bulk \(L^2\), and (16) gives

$$
h^2\sum_jR_j\|m_j\|^2
\le C\left(
\sum_j\|\Gamma_jP u_{\rm glue}\|^2
+\sum_j\|r_j\|^2
\right).
\tag{17}
$$

For a larger collection of side, Cartesian, or rest collars, individual lower bounds do not by themselves imply (17). Define its actual source synthesis operator

$$
\mathcal S_h d
=\sum_e h\sqrt{R_e}\,\mathcal J_e d_e.
\tag{18}
$$

The physical quadratic form is exactly

$$
\|\mathcal S_hd\|^2
=\langle d,\mathcal S_h^*\mathcal S_hd\rangle.
\tag{19}
$$

All overlap and cancellation terms belong to this Gram operator. Replacing (19) by \(\sum_eh^2R_e\|d_e\|^2\) requires a proved frame lower bound, such as disjoint source images. A finite-overlap upper bound alone does not supply that lower bound. Additional rest sources remain in the analogue of \(r_j\).

At the physical residual scale \(h^{4/3}\), the mismatch amplitude in (16) is weighted by

$$
h^{-1/3}\sqrt{R_j}.
\tag{20}
$$

This is the weight of a realized current row. A global matching norm that omits it does not control the contribution in (15).

## Raw inverse-clock upgrade

There is a separate actual domain gain once the complete weighted outgoing moment is finite. Let

$$
u\in D(P_{\max}),\qquad
J_{\rm in}(u)<\infty,\qquad
J_{\rm out}^{(-1)}(u)
=\int_0^T\frac{q_{\rm out}(t)}t\,dt<\infty.
\tag{21}
$$

The last condition is equivalent, up to the fixed cell constants, to
\(\sum R_j\|z_j\|^2<\infty\).
It is an actual observation condition, not membership in a weighted core completion.

For a fixed \(\delta>0\), put \(b_\delta=(t+\delta)^{-1}\).
The accepted endpoint theorem gives \(m(t)\to0\), and therefore

$$
\lim_{t\downarrow0}b_\delta(t)m(t)=0.
\tag{22}
$$

Integrate the actual maximal-domain current on \([s,T]\), then let \(s\downarrow0\). Ordinary incoming and outgoing flux, the tested source, and the bounded weight justify this first limit. The exact regularized identity is

$$
\int_0^T\frac{m}{(t+\delta)^2}\,dt
+\int_0^T\frac{q_{\rm in}}{t+\delta}\,dt
+\frac{m(T)}{T+\delta}
=\int_0^T\frac{q_{\rm out}}{t+\delta}\,dt
+\int_0^T b_\delta(s+e)\,dt.
\tag{23}
$$

The accepted tested-source bound holds on the raw maximal domain:

$$
F_h(u)=\|C_af_{\rm wide}\|_{L^2(dt)}
\le C\bigl(\|P_{\max}u\|+h^2T^2\|u\|\bigr).
\tag{24}
$$

As in the original inverse-clock calculation, uniformly in \(\delta\),

$$
\left|\int b_\delta s\,dt\right|
\le \frac{2F_h(u)}h
\left(\int\frac{m}{(t+\delta)^2}\,dt\right)^{1/2},
\qquad
\left|\int b_\delta e\,dt\right|
\le ChT\|u\|^2.
\tag{25}
$$

Young's inequality, (21), and monotone convergence now give directly on this raw class

$$
\boxed{
h^2\left(
\int_0^T\frac{m}{t^2}\,dt
+J_{\rm in}^{(-1)}(u)
+\frac{m(T)}T
\right)
\le C\left(
h^2J_{\rm out}^{(-1)}(u)
+\|P_{\max}u\|^2
+h^3T\|u\|^2
\right).
}
\tag{26}
$$

This removes the outgoing-core-completion hypothesis from this implication. The new ingredient is exactly (22); no stronger endpoint limit is assumed before deriving (26).

All terms in the derivative of \(m/t\) are now integrable. The two weighted face currents are integrable by (21) and (26); the source term \(s/t\) is integrable by Cauchy–Schwarz using \(C_aw/t\) and (24); and \(e/t\) is bounded by \(Cht\|w\|^2\). Thus \(m/t\) has a finite endpoint limit. Its nonnegativity and the finite integral of \(m/t^2\) force that limit to be zero:

$$
\boxed{
\frac{m(t)}t\longrightarrow0,\qquad
h\sqrt R\,\|C_a(c/R)w(c/R)\|\longrightarrow0
\quad(R\to\infty).
}
\tag{27}
$$

The second assertion is at fixed \(h\), with the fixed clock constant included. It is stronger than unweighted endpoint-zero flux.

The same positive face comparison as in the accepted inverse-clock note yields the covered side bound

$$
h\mathcal Y_{\rm face}(u)
\le C\left(
h\sqrt{J_{\rm out}^{(-1)}(u)}
+\|P_{\max}u\|
+h^{3/2}\sqrt T\,\|u\|
\right).
\tag{28}
$$

Only actual covered faces are included. Unobserved padding and other regions retain their own source or port. Equation (27) is an observed local statement; it does not declare every maximal-domain vector globally minimal.

## Matching-row hypothesis

The original global row has the schematic form

$$
\mathcal G_\lambda=
\begin{bmatrix}
Q_\lambda\\ I-\mathcal W_\lambda T_\lambda
\end{bmatrix}.
\tag{29}
$$

Here \(Q_\lambda\) is the completion-consistency row. It is not automatically the true outgoing column \(z=(z_j)\). In particular, a Cartesian return can be internal to a subsequent global match rather than an externally observed output.

To apply (15) to a near-kernel class of (29), one must establish an actual physical observation estimate of the form

$$
h^2\sum_jR_j
\left(\|z_j\|^2+\|m_j\|^2\right)
\le C\,\mathfrak G_h^2
+C\sum_jF_j^2
+\text{controlled physical remainder}.
\tag{30}
$$

The quantity \(\mathfrak G_h\) must be formed from realized rows of (29), with their physical weights and the actual source Gram operator where needed. All later continuations and complementary outputs must be included. The companion [physical matching topology](spectator-planar-physical-matching-topology.md) records the corresponding actual collar scaling. Equation (30) is the precise additional implication required; it is not proved merely by renaming a consistency row or by the local unitarity of a return map.

If (30) holds and its right side is finite, (15) supplies weighted radial and incoming control. The weighted outgoing term in (30) supplies (21), so the raw inverse-clock gain (26)–(28) follows. Smallness at the physical residual scale propagates with the explicit coefficients of these estimates.

Without (30), the accepted information controls weighted matching differences and gives unweighted endpoint decay. It does not yet control the weighted complete outgoing moment. The two known actual finite Cartesian returns do not establish (30) or an infinite return itinerary.

## Physical graph tail

For an actually realized, locally finite Poisson-germ cover with finite bulk and interior-source tails, the weighted conclusion has a direct sufficient graph consequence. Suppose its remaining cutoff sources are the complete physical collar rows just described, with a proved upper frame bound. Truncate the cover after a finite radial index. The new abrupt radial cutoff has source bounded by
\(Ch\sqrt{R_j}\|a_j\|\)
plus its actual symbolic and retained side terms. Equation (14), or the continuous statement (27), makes the radial term tend to zero. Weighted summability makes the complete side and matching tails tend to zero as well.

When every other physical boundary of that cover is included, these finite truncations converge in bulk \(L^2\) and in the physical operator graph norm. A localized component whose finite-front conditions are already in the physical core consequently lies in its minimal graph closure. This conclusion is about that complete realized cover; it is not a density assertion for an omitted region or an unmatched continuation.

Weighted flux summability is a sufficient condition, stronger than necessary. A longer taper can have vanishing cutoff cost even when the abrupt-cut quantity \(h\sqrt{R_j}\|a_j\|\) does not vanish. The separate [minimal cutoff capacity](spectator-planar-minimal-cutoff-capacity.md) addresses that larger possibility, including all matched interfaces and other actual boundary rows. Nothing here identifies the minimal domain with the raw weighted-observation class.

The completed gain is therefore conditional in one specific physical place: complete weighted outgoing observation by the true global matching rows. Once that observation is supplied, the actual radial-cell Hardy estimate and the raw inverse-clock identity give the stronger tail control without suppressing any side, Cartesian, Clifford, or rest component.
