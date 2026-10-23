# BFSS old source spatial core return

Date: 2026-10-23. Batch: 094. The [entry](../ENTRY.md) and current status were read in full for this continuation. The input is the unchanged terminal trace of the [uniform old-source transport](bfss-old-source-uniform-transport.md), with its actual phase, fast-circle incidence, complete coefficient and source/rest ledger. This note uses the unexpanded full matrix equations on an explicit short corridor. It uses neither the separately prepared radius-three aperture nor a replacement coherent packet. No old computation is rerun. The deduction awaits independent review.

The old current can be continued to an occupied **inward radial section** \(\mathcal R=1\) in the energy-one scaled coordinates. Every fast phase has such a crossing within time \(5\), with a uniform nonzero inward velocity. The final normal stopping amplitude can be chosen once, sufficiently small, so that the entire admitted old terminal support lies in the explicit matrix corridor below. The actual terminal cut source moves to this radial section and remains nonzero. This is a fixed scaled spatial return; it is not return to the shrinking normal extractor or to a fixed-radius ball in the original coordinates.

## Explicit full matrix corridor

Use the Hilbert–Schmidt norm on the nine traceless Hermitian matrices and their momenta. The full bosonic principal Hamiltonian and its equations are

$$
H_{\mathrm{bos}}=\frac12|P|^2+V_4(X),\qquad
V_4(X)=\frac12\sum_{i<j}\|[X_i,X_j]\|_{\mathrm F}^2,
\qquad
\dot X=P,\quad \dot P=F(X)=-\nabla V_4(X).
\tag{1}
$$

The exact commutator estimates used in the earlier full-matrix neighborhood give

$$
|F(X)|\le2|X|^3,\qquad
\|DF(X)\|\le6|X|^2.
\tag{2}
$$

They hold in the full ambient matrix space, before imposing any moment constraint. No axial restriction is made in (1)–(2).

Let \(\mathcal O_{\mathrm{br}}\) be the compact group-saturated energy-one breathing phase orbit. A representative is

$$
X_i=r(t)T_i\quad(i\le3),\qquad X_i=0\quad(i>3),
\qquad
3\dot r^2+3r^4=1,\qquad
\ddot r=-2r^3.
\tag{3}
$$

Its maximum amplitude is \(A=3^{-1/4}\). Write
\(\mathcal R=|X|\) and \(\mathcal Q=\langle X,P\rangle\).
Along this orbit,

$$
\mathcal R=\sqrt6\,|r|,\qquad
\mathcal R_{\max}=\sqrt6\,3^{-1/4}<1.862,\qquad
|P|\le\sqrt2,\qquad
\dot{\mathcal R}^{\,2}=2-\frac{\mathcal R^4}{6}.
\tag{4}
$$

The last equation is used only away from \(\mathcal R=0\). The radius has period
\(T_{\mathcal R}=\sqrt2 K(1/2)/A\).
Convexity of \((1-u)^{-1/2}\) on \(0\le u\le1/2\) gives

$$
K(1/2)\le\frac{\pi(1+\sqrt2)}4<2,\qquad
T_{\mathcal R}<4.
\tag{5}
$$

For every initial breathing phase, choose the first descending crossing of \(\mathcal R=5/4\) after time \(1/4\). It occurs before \(1/4+T_{\mathcal R}<17/4\). The subsequent descending crossing of \(\mathcal R=3/4\) occurs less than \(1/2\) later, because \(|\dot{\mathcal R}|>1\) throughout that interval. The whole window lies strictly inside \(0<t<5\). On that window,

$$
\mathcal Q
=-\mathcal R\sqrt{2-\mathcal R^4/6}<-1.
\tag{6}
$$

Indeed \(2R^2-R^6/6\) increases on \(3/4\le R\le5/4\), and its value at \(R=3/4\) is \(8973/8192>1\).

For a full matrix phase point \(z=(X,P)\), define its weighted distance from a breathing reference point \(z_{\mathrm{br}}\) by

$$
N_8(z-z_{\mathrm{br}})
=\sqrt{64|X-X_{\mathrm{br}}|^2+|P-P_{\mathrm{br}}|^2}.
\tag{7}
$$

Suppose \(N_8(z(0)-z_{\mathrm{br}}(0))\le10^{-24}\). As long as both configurations lie in \(\mathcal R<3\), (2) gives

$$
\frac{d}{dt}N_8
\le\frac{64+54}{16}N_8
<8N_8,\qquad
N_8(t)\le e^{8t}10^{-24}.
\tag{8}
$$

For \(0\le t\le5\), the right side is less than \(2.4\times10^{-7}\). Thus the assumed \(\mathcal R<3\) condition closes by continuation. More precisely,

$$
\begin{aligned}
|\mathcal R-\mathcal R_{\mathrm{br}}|
&<3\times10^{-8},\\
|\mathcal Q-\mathcal Q_{\mathrm{br}}|
&\le\frac{\sqrt2}{8}N_8+
\mathcal R_{\max}N_8+\frac{N_8^2}{8}
<5\times10^{-7}.
\end{aligned}
\tag{9}
$$

Consequently the actual full matrix trajectory starts the reference window above \(\mathcal R=1\), ends it below \(\mathcal R=1\), and has strictly negative \(\mathcal Q\) throughout. It has a unique inward crossing in that window, satisfying

$$
\boxed{
0<t_{\mathrm{ret}}<5,\qquad
\mathcal R(t_{\mathrm{ret}})=1,\qquad
\dot{\mathcal R}(t_{\mathrm{ret}})
=\mathcal Q(t_{\mathrm{ret}})<-0.999999.
}
\tag{10}
$$

The whole preceding trajectory has \(\mathcal R<2\). The statement is uniform over every fast phase, group translate, and full ambient perturbation in (7). In particular it survives restriction to the actual zero classical moment set, and small quantum moment fluctuations are not excluded by the geometric neighborhood. The selected crossing is not asserted to be the first inward crossing since time zero; this avoids a discontinuous global choice at an initial radial crossing.

## Incidence of the unchanged terminal trace

The finite physical canonical chart is smooth on the compact breathing orbit. Hence there are finite constants \(C_{\mathrm{gr}},\delta_{\mathrm{gr}}>0\), in the already fixed gauge, such that its admitted terminal support at normal amplitude at most \(17\Delta\) satisfies

$$
\inf_{z_{\mathrm{br}}\in\mathcal O_{\mathrm{br}}}
N_8(z-z_{\mathrm{br}})
\le C_{\mathrm{gr}}\Delta+C_{\mathrm{gr}}|E-E_0|,
\qquad 0<\Delta<\delta_{\mathrm{gr}}.
\tag{11}
$$

This estimate includes all normalized transverse variables and the bounded full fast-action band of the preceding construction. The scalar chart coefficients are fixed; the source's \(h\)-dependent phase and coefficient do not change them.

Choose the terminal amplitude once so that it is allowed by the preceding tube construction and

$$
C_{\mathrm{gr}}\Delta<\frac12\,10^{-24}.
\tag{12}
$$

For \(E=1+O(h^{4/3})\) and sufficiently small \(h\), the entire principal terminal support then obeys the hypothesis of (8). The radius in (12) is fixed independently of \(h\). It is not numerically evaluated because \(C_{\mathrm{gr}}\) and the previous admissible chart radius have not been evaluated. If a larger terminal stopping amplitude was provisionally used, choose this earlier port along the same already constructed old chain. This changes the cut, not the old incoming datum, its phase, its fast-circle condition, or its full coefficient.

Thus (10) applies to the complete occupied old terminal class, without an assumption that its fast-angle density is uniform. It also applies to its actual off-factor scalar support. The separate radius-three aperture and its central launch play no role.

For completeness, the old terminal slow section remains a valid incoming section on this short extension. Its oriented slow normal velocity is at least \(c\Delta^2\). The exact finite-chart equations give slow acceleration \(O(\Delta^3)\), with the remaining fast-dependent contribution \(O(\Delta^4)\). On \(0\le t\le5\), decreasing the fixed \(\Delta\) if needed keeps that velocity positive. A ray therefore cannot recross the initial slow section on this corridor. Its flow tube is embedded, and the selected radial crossings can be treated as actual outgoing sections of that tube.

## Occupied inward current

The chosen radial window varies smoothly with the initial point on a local fast-phase chart. Its strict margins in (9)–(10) persist on an open neighborhood. Compactness of the full initial fast circle and the admitted terminal support gives a finite cover by such charts. A finite covariant partition handles the winding seam and the inherited group/bundle charts. It is applied to the actual old trace; no angular sector is re-prepared.

On every member of this explicit cover, the scalar physical trajectory is the flow of (1), remains in \(\mathcal R<2\), has duration less than \(5\), and meets the outgoing radial section with the lower normal-velocity bound in (10). All fixed derivatives of the polynomial vector field are bounded on that compact corridor. These verified properties supply the compact equivariant Poisson construction already used in the unit, now for this specified old support and these specified radial events. No assertion about an arbitrary finite flow is used in place of the corridor.

Let \(b_h\) denote the unchanged terminal trace delivered by the preceding quantum chain. If \(A_\ell\) are its finite covariant analysis cutoffs and \(M_{\ell,h}\) are the corresponding full radial transfer operators, the positive-current normalization gives

$$
\sum_\ell\|M_{\ell,h}A_\ell b_h\|^2
=\|b_h\|^2+O_{N,\Delta}(h^N)\|b_h\|^2
+\text{retained input/source error}.
\tag{13}
$$

The analysis cutoffs can be normalized to an exact positive partition, with their actual complementary trace retained. Equation (13) is a finite family of observed inward currents from the same continued physical field. If two local descriptions overlap, their transition and cross-Gram operators are kept; no destructive-interference assertion is inferred by dropping those entries. In particular some member of this finite family has a nonvanishing occupied current whenever the old occupied component does. Constants may depend strongly on the chosen fixed \(\Delta\), but not on \(h\).

The moving-frame transport is the complete time-ordered Hermitian Clifford transport of the actual trajectory. Its whole fiber and representation connection remain. Equivariance preserves the fixed total gauge and ordinary-type incidence, including the normal orbital contribution. The old conjugation sign and half-return gluing remain those of the inherited source; the radial flight creates no new periodic-orbit quantization rule.

Combining (13) with the earlier chain retains its \(O(h^{1/9})\) added current error and \(O(h^{1/18})\) discarded norm, together with all previously declared input/forcing errors. The new fixed corridor contributes an arbitrarily high finite power of \(h\) after choosing its finite construction order. This is an occupied continuation of the old trace to a concrete inward spatial section, not the separate coherent source of the earlier aperture calculation.

## Endpoint source and spatial scale

Use the same field and forcing on the common entrance collar. The old slow terminal-cut commutator cancels when the corridor is appended, up to the already retained construction error. A new radial cut near \(\mathcal R=1\) produces its actual differential source. For a fixed radial or flow-time collar width \(w>0\), positive unit current and the strict velocity bound give

$$
c_{\Delta,w}h
\le\|f_{\mathrm{rad}}\|
\le C_{\Delta,w}h,
\qquad
C_{\Delta,w}\ \text{has the usual scale }w^{-1/2}.
\tag{14}
$$

The lower bound refers to a nonzero occupied radial component and a fixed nontrivial cutoff, with the input norm restored when it is not one. It follows from the positive Green pairing, or from the leading term \(-ih\,p_{\mathcal R}\chi' u\) of the actual radial commutator. Full Clifford transport is unitary and cannot remove that scalar current. Intermediate partition and proper-cutoff sources and all complementary outputs remain in the physical equation.

The coordinates in this note are the energy-one core coordinates of
\(P_h=-h^2\Delta/2+V_4+hV_F\). The original BFSS dilation has

$$
E_{\mathrm{original}}=h^{-4/3},\qquad
X_{\mathrm{original}}=h^{-1/3}X,\qquad
\mathcal R_{\mathrm{original}}(t_{\mathrm{ret}})=h^{-1/3}.
\tag{15}
$$

Thus the return sphere is fixed in scaled coordinates and grows in the original coordinates. It is not the unchanged original unit ball. Nor does \(\mathcal R=1\) constrain the normal distance to the breathing orbit to be \(o(h^{1/5})\). No occupied projection into the old shrinking normal extractor has been computed. Under the energy dilation the retained source in (14) still has order \(h^{-1/3}\), before any further normalization; it is not a quasimode residual tending to zero.

## Complete core passage

The same time-five corridor also contains a full passage through the scaled unit ball, so the inward cut need not be the final cut. Put \(\zeta=10^{-4}\) and \(R_+=1+\zeta\). Choose the first descending reference crossing of \(R_+\) after time \(\zeta\). The duration from that crossing to the next ascending crossing of \(R_+\) is bounded, again by the convex chord estimate, as

$$
\begin{aligned}
T_{\mathrm{pass}}
&=2\int_0^{R_+}\frac{dR}{\sqrt{2-R^4/6}}\\
&\le
\sqrt2\,R_+
\left[1+\frac{(1-R_+^4/12)^{-1/2}-1}{5}\right],
\qquad
\zeta+T_{\mathcal R}^{\mathrm{upper}}
+T_{\mathrm{pass}}^{\mathrm{upper}}<5.
\end{aligned}
\tag{16}
$$

The fresh interval calculation below supplies the last strict inequality. At both radial guard intervals \(1-\zeta\le\mathcal R_{\mathrm{br}}\le1+\zeta\), the reference flux has magnitude greater than one, with opposite signs for the two crossings. Equation (9) therefore supplies one transverse inward and one transverse outward actual crossing of \(\mathcal R=1\). Between them, the actual trajectory stays inside \(\mathcal R<1\): the middle reference portion has \(\mathcal R_{\mathrm{br}}\le1-\zeta\), while each guard is strictly monotone. At the reference zero of \(r\), it even has \(\mathcal R<3\times10^{-8}\). Both crossings and the full intervening matrix flow lie before time \(5\).

Applying the same finite phase cover and complete matrix transport to this specified passage gives an occupied interior current relation from the inward trace to an outward trace on the same scaled sphere. Both traces are restrictions of the same continued old field. This is a local microlocal interior relation on its occupied tube, not an inverse for all boundary data on the ball. Continuing across the inward collar cancels its provisional cut source; a final outward cut has the same nonzero order-\(h\) source described in (14). The phase, Clifford transport, fast-circle incidence, branch overlaps and all complementary sources remain. The change of cutoff still gives no return to the shrinking normal source and no cancellation of the final current.

## Larger excursion

The companion [exact factor return criterion](bfss-axial-return-criterion.md) gives a different concrete next condition. In the three-coordinate invariant factor, a specified outer valley entry with positive transverse-energy and outward-speed floors has uniform return time and inward-speed bounds. The same factor also has finite microcanonical volume and a return-in-measure estimate. Neither result supplies incidence of the old full terminal class with that outer entry family.

The present all-phase matrix corridor closes a short occupied radial continuation and a complete scaled-core passage, with its cut source moved to an actual radial section. A genuine large excursion, radiation, return to the shrinking normal source, and cancellation of the radial source remain separate. The [new scalar bound calculation](bfss-old-source-spatial-core-return.py) and its [record](bfss-old-source-spatial-core-return.json) verify only the fresh period, Gronwall and radial-flux margins in this corridor. They integrate no trajectory and evaluate no old normal coefficient.
