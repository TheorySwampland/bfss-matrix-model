# Binary static terminal position

Date: 2026-10-20. Batch: 066. Status: a new first physical position estimate for the original completed terminal source, after the existing global physical energy filter. A static exterior form reconstruction uses the complete \(O(h^2r^{-5/2})\) Schur interaction, then extends through actual collars before filtering by the full Hamiltonian. Its weighted future Cook integral converges. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no earlier coefficient certificate was rerun.

The original preparation, four retained histories, terminal birth, wave operator, and completed source are unchanged. The static reconstruction below is an auxiliary comparison map. The result does not give a \(T_KW^*\) graph estimate, a physical outgoing-sign propagation theorem, or a semiclassical bound for the core matching inverse.

## Result

Use the notation of [completed-source real boundary](binary-completed-source-real-boundary.md):

$$
\begin{aligned}
K_h&=A_h+p_y^2/2,
&U_K(s)&=e^{-isK_h/h},
&U_H(s)&=e^{-isH_h/h},\\
\rho&=\langle x\rangle,
&R_t&=1+t,
&b_4(t)&=r_3(t)u_3(t),\\
\mathcal F^\sharp(t)&=G(t)+(F_4(t)-W_h)b_4(t).
\end{aligned}
\tag{1}
$$

Let \(\mathfrak n_t(b)\) be the finite captured-birth seminorm of [terminal channel completion](binary-terminal-channel-completion.md), including the fixed filtered graphs and the finite collar orders used below. In particular,

$$
\mathfrak n_t(b_4(t))\le Ch^5R_t^{-2}.
\tag{2}
$$

All bounds are also operator bounds from the original finite seed space, with its prescribed norm. The seminorm in (2) is not replaced by the Hilbert norm of a sum of possibly cancelling seeds.

Choose the same fixed smooth compact global energy function \(\chi\) as in the completed-source note, equal to one on the whole admitted exact \(K_h\) energy rectangle. Then

$$
\boxed{
\|\rho(W_h-\chi(H_h)F_4(t))b\|
\le Ch\,\mathfrak n_t(b)
}
\tag{3}
$$

for every actual captured terminal birth. Consequently the unchanged completed source satisfies

$$
\boxed{
\|\rho\chi(H_h)\mathcal F^\sharp(t)\|
\le Ch^6R_t^{-2}.
}
\tag{4}
$$

Together with its already established unweighted bound \(Ch^6R_t^{-3}\), this gives

$$
\boxed{
\left\|
\rho\,\chi(H_h)
\bigl(W_ha_{{\rm out},h}-J_0(0)f_h\bigr)
\right\|
\le Ch^5.
}
\tag{5}
$$

Equation (5) concerns the globally filtered physical comparison error. No first position moment for its unfiltered high-energy part is asserted.

## Static exterior

Restore the exact physical ordinary projection before restricting the child window, as in [scaled exterior interaction](binary-scaled-exterior-interaction.md). For the original ordinary type \((6,6,6,0)\), the restored child lies in the reducing \(\Pi_{>2}\) sector. Individual constant-boost summands need not have this property separately.

Choose one complete fixed scaled child ceiling and a fixed energy buffer containing the whole original laboratory energy rectangle. Take the fixed radius \(R_0\) sufficiently large for that ceiling, the required weights, and the complementary gap. The [uniform child estimate](binary-uniform-child-moment.md) makes this choice independent of \(h\), including all multiplicities. Its cutoff and Gram errors are bounded by \(C\exp(-cr^{3/2}/h)\).

Use the actual global exterior \(\Omega_{R_0}\), its normalized physical embedding \(\mathcal I\), and its energy-independent orthogonal splitting from [global exterior Feshbach reduction](global-exterior-feshbach.md). Its invariant defining radius \(\widetilde r\) is comparable with \(\rho\) and equals the retained radius \(r=|y|\) on a neighborhood of the columns' support. In common forms,

$$
H_{\rm ext}
=
\begin{pmatrix}
K_{\rm ext}+E_{\rm raw}&b^*\\
b&D
\end{pmatrix},
\qquad
D\ge \sup I_*+\delta.
\tag{6}
$$

Here \(K_{\rm ext}\) is the complete retained Dirichlet operator, \(I_*\) contains the cutoffs below, and \(D\) is the actual full complementary compression. In particular \(D\) includes the high-child and off-tube part; it is not a frozen-fast inverse. The mixed term \(b\) is initially a form map.

The scaled exterior result supplies the one holomorphic nonlocal interaction

$$
V(z)=E_{\rm raw}-b^*(D-z)^{-1}b,
\qquad
\|\partial_z^jV(z)\|_{X_{h,q}\to Y_{h,q+5/2}}
\le C_{q,j}h^2
\tag{7}
$$

on a fixed complex neighborhood of \(I_*\), for every prescribed finite \(j,q\). The spaces \(X_{h,q}\) and \(Y_{h,q}\) are its retained weighted natural form graph and dual. Formula (7) includes the first Dirichlet block and the complete nonlocal complementary tail.

Choose real smooth compact \(\psi_0,\psi\), with \(\psi_0=1\) near the whole admitted free energy rectangle and \(\psi=1\) near \(\operatorname{supp}\psi_0\), both supported in \(I_*\). Define the separated Sylvester form map

$$
\begin{aligned}
Y
&=-\int (D-\lambda)^{-1}b\,\psi(\lambda)\,
dP_{K_{\rm ext}}(\lambda),\\
J_s
&=\mathcal I\psi(K_{\rm ext})+Y,\\
\mathcal R_s
&=\int V(\lambda)\psi(\lambda)\,
dP_{K_{\rm ext}}(\lambda).
\end{aligned}
\tag{8}
$$

The range of \(Y\) is complementary. These are right spectral integrals: the spectral measure acts on the input, and \(V(\lambda)\) need not commute with it.

The fixed spectral gap in (6) gives a common-form contour realization of \(Y\), using the fixed-contour argument of [Sylvester locality](binary-sylvester-locality.md), equations (8)–(10). Equivalently one integrates the actual gapped \(D\)-resolvent against the right spectral measure in (8). Its exact Sylvester identity and the retained block give

$$
DY-YK_{\rm ext}=-b\psi(K_{\rm ext}),
\qquad
H_{\rm ext}J_s-J_sK_{\rm ext}
=\mathcal I\mathcal R_s
\tag{9}
$$

in the physical form dual. No operator-domain claim for the unfiltered \(J_s\) is used.

## Right spectral bound

Let \(M(\lambda)=V(\lambda)\psi(\lambda)\), smoothly extended by zero outside \(I_*\). Its Fourier transform is a Bochner transform in the weighted operator topology of (7). Integration by parts and (7) imply, for every fixed finite \(m\),

$$
\|\widehat M(\sigma)\|_{X_{h,q}\to Y_{h,q+5/2}}
\le C_{q,m}h^2\langle\sigma\rangle^{-m}.
\tag{10}
$$

For a smooth bounded-energy retained factor, multiplication by a radial weight preserves the Dirichlet form domain. The exact exterior free kinetic form and the spectral cutoff give

$$
\|e^{i\sigma K_{\rm ext}}\psi_0(K_{\rm ext})\|
_{X_{h,q}\to X_{h,q}}
\le C_q\langle\sigma\rangle^{m_q}
\tag{11}
$$

for some fixed finite \(m_q\), uniformly in \(h\) and the child rank. One proof uses finite-speed functional calculus for the nonnegative Dirichlet square root, followed by a weighted separated-annulus sum. On the bounded spectral interval, the Fourier norms of \(e^{i\sigma\lambda}\psi_0(\lambda)\) grow polynomially in \(\sigma\). The natural form graph follows by inserting its energy-weighted cutoff. The child and angular terms are nonnegative; the complete-window estimates control their fixed graphs without summing eigenvectors. This argument uses multiplication by radial weights, and does not commute normal momentum across the Dirichlet boundary.

The auxiliary right cutoff is retained in the identity

$$
\mathcal R_s\psi_0(K_{\rm ext})
=\frac1{2\pi}\int
\widehat M(\sigma)e^{i\sigma K_{\rm ext}}
\psi_0(K_{\rm ext})\,d\sigma.
\tag{12}
$$

Taking \(m>m_q+1\) in (10) proves

$$
\boxed{
\|\mathcal R_s\psi_0(K_{\rm ext})\|
_{X_{h,q}\to Y_{h,q+5/2}}
\le C_qh^2.
}
\tag{13}
$$

This is the required bounded right spectral quantization of the actual energy-dependent interaction. A pointwise bound on \(V(\lambda)\) alone would not justify (13).

The actual mixed charge estimate also gives

$$
\|Y\psi_0(K_{\rm ext})f\|_{\mathcal D_{{\rm ext},q+1}}
\le Ch\|f\|_{X_{h,q}},
\tag{14}
$$

where \(\mathcal D_{\rm ext}\) is the exterior physical charge form graph. Indeed \(D^{-1/2}b\) has size \(h/r\) in these graphs, and \(D^{1/2}(D-\lambda)^{-1}D^{1/2}\) is bounded on the separated interval. The fixed-contour or right spectral construction preserves that estimate. The finite high-child block and cutoff errors are included in the same estimate. Transverse weights are permitted because the columns have support in \(\rho\le Cr\), while the actual complementary resolvent has the exponential separated-support bound of the scaled exterior note. Thus the physical position weight in (14) is controlled as well.

## Collar locality

Only a finite set of locality orders is needed. For each such order, \(J_s\psi_0(K_{\rm ext})\), its physical form graph, and its local physical kinetic graph have arbitrary prescribed separated-collar decay. This follows from the same actual resolvent commutators as [Sylvester locality](binary-sylvester-locality.md), equations (11)–(15), applied to (8).

More explicitly, the scalar exterior-radius multiplier commutes with the physical projection. A commutator through a \(D\)-resolvent inserts a local charge commutator; the complementary gap controls its two form slots. The separated pieces of this resolvent have the stronger exponential decay \(C\exp(-c\,{\rm dist}/h)\). The retained smooth spectral factors have the Dirichlet wave or almost-analytic resolvent locality. Iterating their finite commutators gives every required inverse power of the radial separation and power of \(h\). The local kinetic graph is recovered by the existing localized physical form identity; its finite radial loss is absorbed by increasing the number of commutators. The columns' transverse cutoff and Gram errors satisfy the exponential child estimate. These arguments keep the whole complementary inverse, including its boundary realization.

Let \(f_{t,s}=U_K(s)b\) be the original full free evolution of a captured birth. After its center has passed \(4R_0\), write \(\mathcal R=R_t+s\), with the fixed speed absorbed into comparison constants. The exact source capture from [capture time moment](binary-capture-time-moment.md), equations (13)–(16), and the preceding locality give, for any prescribed finite \(N,P\),

$$
\begin{aligned}
\|\mathbf1_{\rm collar}J_s\psi_0(K_{\rm ext})\theta f_{t,s}\|
_{\text{physical form and required local kinetic graph}}
&\le C_{N,P}h^N\mathcal R^{-P}\mathfrak n_t(b),\\
\|(K_{\rm ext}\theta-\theta K_h)f_{t,s}\|
_{\text{required retained graph or dual}}
&\le C_{N,P}h^N\mathcal R^{-P}\mathfrak n_t(b).
\end{aligned}
\tag{15}
$$

Here \(\theta(r)\) is zero near \(R_0\) and one beyond a fixed larger radius, and the output collar is another fixed collar near that boundary. When writing the second line as a Hilbert source, the explicit first derivative in the cutoff commutator uses the captured kinetic collar graph. The same finite-order estimates hold for the localized difference between \(\psi_0(K_{\rm ext})\theta f_{t,s}\) and \(\theta f_{t,s}\): compare the exact Dirichlet and full retained spectral multipliers on separated interiors, and use \(\psi_0(K_h)f_{t,s}=f_{t,s}\).

The constants in (15) are uniform in birth and future time, and are multiplied by the finite captured seminorm. The claim uses the actual compact prefilter and fixed momentum margins of that class. It does not infer time decay from an unweighted \(O(h^\infty)\) remainder.

## Full physical extension

Choose a physical scalar cutoff \(\kappa(\widetilde r)\), zero near the boundary and one on the far exterior, and let \(\mathsf E\) denote zero extension of an output vanishing near the boundary. Define

$$
J_{\rm b}
=\mathsf E\kappa J_s\psi_0(K_{\rm ext})\theta,
\qquad
J_{\rm new}=\chi(H_h)J_{\rm b}.
\tag{16}
$$

The unfiltered \(J_{\rm b}\) is a map into the global physical form domain. The full global spectral filter makes \(J_{\rm new}\) an actual operator-domain map. Its exact defect is

$$
\begin{aligned}
HJ_{\rm new}-J_{\rm new}K_h
&=\chi(H)\mathcal D,\\
\mathcal D
&=\mathsf E\kappa\mathcal I\mathcal R_s
\psi_0(K_{\rm ext})\theta\\
&\quad+\mathsf E[H_{\rm ext},\kappa]
J_s\psi_0(K_{\rm ext})\theta\\
&\quad+\mathsf E\kappa J_s\psi_0(K_{\rm ext})
(K_{\rm ext}\theta-\theta K_h).
\end{aligned}
\tag{17}
$$

The equality is first in the global form dual and becomes a Hilbert-space identity after \(\chi(H)\). The actual boundary and input commutator terms are displayed. There is no substitution of \(U_{K_{\rm ext}}\) for the original \(U_K\); (17) is evaluated directly on \(f_{t,s}\). There is also no use of a self-adjoint exterior supercharge or an identification of \(\chi(H_{\rm ext})\) with \(\chi(H)\).

For completeness, the needed global weighted filter acts on form-dual sources. Put \(\mathcal D_H=D((H+1)^{1/2})=D(Q)\). The full physical identities

$$
Q^2=H,\qquad [Q,\rho]=O(h)
\tag{18}
$$

imply

$$
\|\chi(H)F\|
\le C\|F\|_{\mathcal D_H^*},
\qquad
\|\rho\chi(H)F\|
\le C\bigl(\|\rho F\|_{\mathcal D_H^*}
+h\|F\|_{\mathcal D_H^*}\bigr).
\tag{19}
$$

Here weighted dual norms have their usual multiplication interpretation. To justify the second bound, the already established Hilbert commutator \([\rho,\chi(H)]=O(h)\) also maps \(L^2\) to \(D(Q)\) with norm \(O(h)\). Choose a compact spectral factor \(a=1\) near \(\operatorname{supp}\chi\), write
\([\chi,\rho]=a[\chi,\rho]+[a,\rho]\chi\), and use
\(Q[a,\rho]\chi=[Q,[a,\rho]]\chi+[a,\rho]Q\chi\).
The first commutator on the right equals \(a[Q,\rho]-[Q,\rho]a\), which is bounded by \(Ch\). The other terms have bounded spectral charge factors. Duality therefore gives \([\rho,\chi]:\mathcal D_H^*\to L^2\) with the same bound, proving (19). Bounded Lipschitz truncations justify the unbounded weight.

The form extraction and reconstruction bounds in the exterior splitting transfer the retained dual source in (17) into \(\mathcal D_H^*\). On the columns' support \(\rho\le Cr\), and bounded smooth extensions of \(\rho/r\) preserve that form domain. The complementary transverse tails have already been included in (14)–(15).

Apply (13) with \(q=-5/2\) and \(q=-3/2\), respectively. Captured weighted retained graphs are \(C\mathcal R^q\mathfrak n_t(b)\), with the finite tails in (15) included. Choose their finite orders large enough to be bounded by the following right sides. Equations (17)–(19) then give the actual physical residual \(d_{t,s}=\chi(H)\mathcal Df_{t,s}\):

$$
\boxed{
\|d_{t,s}\|\le Ch^2\mathcal R^{-5/2}\mathfrak n_t(b),
\qquad
\|\rho d_{t,s}\|
\le Ch^2\mathcal R^{-3/2}\mathfrak n_t(b).
}
\tag{20}
$$

In particular the collar terms have not been removed by their smallness before their weighted time decay was established.

## Endpoint comparison

The static correction in (14) is an actual \(O(h/r)\) physical charge-form correction to the common normalized covariant embedding. The original \(F_4\) is the final filtered leading reconstruction. Equation (21) of [Hamiltonian intertwining](binary-hamiltonian-intertwining.md) gives, on its actual localized captured input,

$$
\|QF_4\|\le Ch\mathcal R^{-3/2},
\qquad
\|PF_4-\mathcal I\|\le Ch^2\mathcal R^{-2},
\qquad
\|F_4-\mathcal I\|_{\rm physical\ form}
\le Ch\mathcal R^{-1}.
\tag{21}
$$

Moving-frame transformations preserve these estimates on the fixed laboratory energy rectangle. The cut-column Gram difference is exponentially small by the uniform child estimate. Fixed collar and local/full right-filter differences have the birth-uniform bounds (15). Thus (14), (21), and locality, rather than merely equality of leading symbols, prove

$$
\begin{aligned}
\|(J_{\rm b}-F_4(t+s))f_{t,s}\|
&\le Ch\mathcal R^{-1}\mathfrak n_t(b),\\
\|\rho(J_{\rm b}-F_4(t+s))f_{t,s}\|
&\le Ch\mathfrak n_t(b).
\end{aligned}
\tag{22}
$$

For the second estimate, use the weighted form version of (14) with \(q=0\), and the physically localized form estimate in (21), whose radius is \(C\mathcal R\); (15) supplies the noncompact tails. The full global filter preserves this bound by (19), or by its Hilbert \(D(\rho)\) bound for the endpoint vector.

The first line tends to zero as \(s\to\infty\). Therefore the known wave limit for \(F_4\) is also the limit for \(J_{\rm b}\), and the limit for \(J_{\rm new}\) is \(\chi(H)W=W\). No estimate of \((1-\chi(H))J_{\rm b}\) is needed: the endpoint difference is exactly

$$
J_{\rm new}-\chi(H)F_4
=\chi(H)(J_{\rm b}-F_4).
\tag{23}
$$

## Weighted future Cook integral

The accepted global energy-filtered position-growth estimate is equation (9) of [completed-source real boundary](binary-completed-source-real-boundary.md):

$$
\|\rho U_H(-s)a(H)f\|
\le C_a\bigl(\|\rho f\|+(1+s)\|f\|\bigr)
\tag{24}
$$

for a fixed compact global energy function \(a\). Apply it with a factor equal to one on \(\operatorname{supp}\chi\). Since \(s\le C(R_t+s)\), (20) yields

$$
\|\rho U_H(-s)d_{t,s}\|
\le Ch^2(R_t+s)^{-3/2}\mathfrak n_t(b).
\tag{25}
$$

The exact Cook identity for the static full-space map is

$$
(W-J_{\rm new})b
=\frac ih\int_0^\infty U_H(-s)d_{t,s}\,ds.
\tag{26}
$$

Its integral converges in \(D(\rho)\), and

$$
\|(W-J_{\rm new})b\|
\le ChR_t^{-3/2}\mathfrak n_t(b),
\qquad
\|\rho(W-J_{\rm new})b\|
\le ChR_t^{-1/2}\mathfrak n_t(b).
\tag{27}
$$

Equations (22)–(23) prove (3) when the birth is already beyond the fixed exterior collars. The estimate treats every physical component in the static residual. It does not approximate the backward physical propagation by a retained trajectory.

This bypasses the mixed Heisenberg target in [terminal backroll gap](binary-terminal-backroll-gap.md), equation (7). That pointwise estimate for the original \(O(h^2r^{-2})\) defect is not proved here. The new auxiliary residual has the extra half power of radial decay, which makes the full first-position Cook integral absolutely convergent using (24).

## Early birth

An original birth need not begin beyond \(4R_0\). In that case advance its original free evolution by a time \(\tau_0(t)\le C(R_0,v)\), chosen so the captured center and its fixed positive margins lie beyond that radius. The advanced birth has captured seminorm at most \(C\mathfrak n_t(b)\). This follows from the already established birth-uniform free capture, not from a new preparation.

The exact finite-time identity is

$$
\begin{aligned}
(W-\chi F_4(t))b
={}&U_H(-\tau_0)
(W-\chi F_4(t+\tau_0))U_K(\tau_0)b\\
&+\frac ih\int_0^{\tau_0}
U_H(-s)\chi(H)\mathcal R(F_4)(t+s)U_K(s)b\,ds .
\end{aligned}
\tag{28}
$$

The first term uses (3) at the advanced birth and (24) over the bounded interval \(\tau_0\). In the integral, the unchanged local reconstruction supplies
\(\|\mathcal R(F_4)U_K(s)b\|\le Ch^2(R_t+s)^{-2}\mathfrak n_t(b)\) and physical output radius \(C(R_t+s)\), including its separately retained collars. Equations (19) and (24) therefore bound the integral's first position norm by \(Ch\mathfrak n_t(b)\). This proves (3) for all original births, with a constant depending on the fixed \(R_0,v\), and no \(h\)-dependent onset.

## Original completed source

The compact physical term \(G(t)\) in (1) has norm \(Ch^6R_t^{-3}\) and output radius \(CR_t\). The global filter commutator gives

$$
\|\rho\chi(H)G(t)\|\le Ch^6R_t^{-2}.
\tag{29}
$$

Apply (3) to the actual \(b_4(t)\) using (2). This proves (4), retaining \(G\), the original \(F_4b_4\), and the exact noncompact \(-Wb_4\).

Finally the original endpoint identity is

$$
W a_{{\rm out},h}-J_0(0)f_h
=\frac ih\int_0^\infty U_H(-t)\mathcal F^\sharp(t)\,dt .
\tag{30}
$$

After its fixed global filter, (4), the unweighted \(Ch^6R_t^{-3}\) estimate, and (24) bound the integrand's first position norm by \(Ch^6R_t^{-2}\). Integration proves (5). The same filtered physical tail starting at \(T\) has first position norm at most \(Ch^5R_T^{-1}\).

The unchanged source transform also gains the endpoint spatial weight:

$$
\left\|
\rho\chi(H)\int_T^\infty e^{iEt/h}\mathcal F^\sharp(t)\,dt
\right\|
\le Ch^6R_T^{-1},
\tag{31}
$$

with continuous dependence on \(E\) in that weighted Hilbert space. A first energy derivative inserts \(t\), and the bound in (4) then has a logarithmically divergent majorant. Thus (31) does not assert \(C^1\) dependence in the first-position graph. Equations (3)–(5) likewise do not bound the channel clock \(T_KW^*\), whose full physical matching problem remains separate.

## Physical clock

Let \(T\) be the actual properly supported physical clock of [quadratic clock comparison](binary-quadratic-clock-comparison.md), equations (6) and (9). Its explicit local factor is
\(T_{\rm can}=y\cdot b(p)-(ih/2)\operatorname{div}b(p)\), with \(b\) smooth and compactly supported in momentum. The fixed cutoffs, normalized projections and chart maps preserve the radius-weighted space. Commuting \(y\) past \(b(p)\) introduces only the bounded multiplier \(ih\,\partial_pb(p)\); on the chart support \(r\asymp\rho\). Consequently its operator realization has \(T\rho^{-1}\) bounded uniformly, and its domain contains \(D(\rho)\).

For the filtered physical error
\(e_0=\chi(H)(Wa_{\rm out}-J_0(0)f_h)\), equation (5) therefore gives

$$
\boxed{e_0\in D(T),\qquad \|Te_0\|\le Ch^5.}
\tag{32}
$$

This controls the initial physical-clock term in the finite-time mixed identity. Its subsequent physical residence integral remains, so (32) does not supply the channel graph \(T_KW^*e_0\).
