# Finite central return response

Date: 2026-10-16. Batch: 052. Status: the same height-independent compact core source constructed in batch 051 has a nonzero physical response at a finite collection of actual returning central sections beyond the fixed local detector. The full 32-mode and Clifford propagation is retained. These sections are separated from the incoming breathing-core port; a central crossing is not identified with coherent reinjection into that port. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The starting source, graph bound, complete physical frame, and signed test identity are those of [target-height compact core response](target-height-compact-core-response.md). The exact global central geometry is given by [central branch global return](central-branch-global-return.md) and [nonlinear valley turnaround](nonlinear-valley-turnaround.md). The new global normal geometry and full finite-fiber cocycle are proved in [full transverse central return](full-transverse-central-return.md). The actual physical continuation and complete-current matching are supplied by [finite-time quantum return](finite-time-quantum-return.md). No numerical continuation is used to assert a particular large excursion or a certified value of its endpoint.

## Return statement

Keep

$$
\varepsilon=h^{1/3},\qquad
T_h=\varepsilon^{-4}(P_h-1),\qquad
R_h(z)=(T_h-z)^{-1},\qquad L=h^{-1/24}.
\tag{1}
$$

Fix the same real offset $x$, the same selected order-24 normal packet, and the same actual core source

$$
G_h(x)=(T_h-x)I_h^{(5)}(\chi_Lu_{x,24})-J_{\mathrm{in},h},
\qquad g_h=G_h/\|G_h\|.
\tag{2}
$$

In particular no new forcing is placed at the old detector or along the global excursion. This is exactly the batch-051 source, with

$$
0<c\le\|G_h\|\le C,
\qquad \|T_hG_h\|\le C.
\tag{3}
$$

There is a finite collection $\Sigma$ of physical returning sections, chosen independently of $h$ after the central flow has left a larger local outgoing tube, and an actual microlocal detector $D_{\Sigma,h}$ there, such that

$$
\boxed{
\|D_{\Sigma,h}R_h(x+ih^{2/3})g_h(x)\|
\ge c_{\Sigma,x}h^{1/6}.
}
\tag{4}
$$

Every section is a simple central crossing $d=0$, with its nonzero $p_d$ and its direction of crossing retained. The construction uses a finite cover of the outgoing phase family; it does not require one smooth global first-return time. The same conclusion holds for every fixed $0<\beta<3/4$ at height $h^\beta$.

For the same complete physical frame $\mathcal J_h$, compression $B_h$, and coupling $\mathbf F_h$ as in batch 051,

$$
\boxed{
\|D_{\Sigma,h}(B_h-x-ih^{2/3})^{-1}\mathbf F_h\|
\ge c_{\Sigma,x}h^{5/6}.
}
\tag{5}
$$

At height $h^\beta$ its lower bound is $c_{\Sigma,x,\beta}h^{\beta+1/6}$. These are responses at actual returned phase-space sections. They are not asymptotic channel amplitudes.

## Exact finite return geometry

The central trajectory is the exact physical family

$$
X_i=x_cT_i\ (1\le i\le3),\qquad X_4=dD,\quad X_5=dE,
\qquad
\ddot x_c=-2x_c^3-4x_cd^2,\quad \ddot d=-6x_c^2d.
\tag{6}
$$

Here $x_c$ denotes the central classical coordinate and is distinct from the real spectral offset $x$. Its momenta are $p_{x_c}=6\dot x_c$ and $p_d=4\dot d$. All Gauss and ordinary angular momenta vanish on the principal central family. The fixed quantum ordinary representation and full Clifford module remain in the subprincipal transport.

The local exact outgoing graph has positive radial velocity $c_*r^2(1+O(r))$. Starting at its fixed small section, every orbit therefore reaches a larger fixed local section in finite time, uniformly over the compact outgoing phase parameter. Choose this larger section strictly inside the known local chart. The exact turnaround theorem supplies a later crossing of $d=0$ for every one of these nonaxial trajectories.

Such a crossing is simple. If $d=\dot d=0$ at one time, uniqueness for the second equation in (6) would give $d\equiv0$, contrary to the outgoing normal displacement. Choose one future crossing after the local exit for a given phase. The implicit function theorem gives its smooth hitting time and section map on a sufficiently small phase arc. A finite number of these arcs covers the compact phase family. Shrinking their closures if necessary gives bounded hitting times and a compact union of finite propagation segments. Take the cover and its partition together with their required finite symmetry translates, so the inherited half-return and conjugation lifts remain the original ones.

This choice is exact but nonnumerical. It does not assert that every phase reaches $|d|=1$, the particular excursion tabulated in batch 050, or a particular equilateral transfer layer. Each chosen crossing ends the signed-$d$ excursion immediately preceding it and lies after the chosen local exit. Different arcs may use different subsequent crossings.

There is a useful global phase-space separation. Form the color-coordinate matrix with all configuration and momentum columns,

$$
Z=(X_1,\ldots,X_9,P_1,\ldots,P_9).
\tag{7}
$$

The two pairs $(x_c,\dot x_c)$ and $(d,\dot d)$ never vanish simultaneously in either pair on a nonaxial trajectory. Hence $Z$ has rank five at every finite time. Its nonzero singular values are

$$
\sqrt{2(x_c^2+\dot x_c^2)}\quad\text{three times},
\qquad
\sqrt{2(d^2+\dot d^2)}\quad\text{twice}.
\tag{8}
$$

By contrast the breathing orbit has color phase rank three. Color conjugation and spatial rotation preserve these singular values. On the compact family of segments just chosen, their smallest positive value has a positive minimum. The complete group-saturated segments and returned sections are therefore separated from the breathing-core phase orbit. The shrinking support of (2), of radius $O(h^{7/24})$, is disjoint from them for sufficiently small $h$.

At the returned section this distinction is particularly concrete: $d=0$ but $p_d\ne0$. A position-space return to the central plane does not set the normal momentum to zero and does not enter the small incoming quartic port.

## Full quantum continuation

The global phase-space stabilizer of (6) is $SO(4)$ up to the fixed finite lifts, even where a configuration slice becomes singular. The constrained symplectic slice has dimension 68, and removing the exact four-dimensional central tangent leaves 32 canonical transverse modes. Its global involution splits these into 22 even and 10 odd modes. The full real Hessian and full Clifford connection are smooth on the compact propagation segments, including $x_c=0$ crossings and $d$ turns.

Consequently a finite cover by ordinary real-principal-type flow boxes quantizes the actual canonical flow through these segments. The physical Poisson operators use the full phase and the full matrix transport. Endpoint Fourier changes and Maslov factors are retained where configuration projections develop caustics. The exact principal flow is not replaced by a single quadratic configuration phase.

In a fixed flow box, after its unitary scalar half-density normalization, the normal form is a first-order propagation operator with a Hermitian complete subprincipal coefficient. The finite compact-symbol construction gives an $L^2$-bounded Poisson map and a remainder of any prescribed fixed finite order. Choosing a remainder $O(h^3)$ before original-energy scaling is more than sufficient here. Since the departure wave has section norm $O(\sqrt\varepsilon)$, the finite continuation has

$$
\|W_{\mathrm{global},h}\|\le C\sqrt\varepsilon,
\qquad
\|(T_h-x)W_{\mathrm{global},h}\|_{\mathrm{interior}}
\le C\varepsilon^{-4}h^3\sqrt\varepsilon
=O(h^{11/6}).
\tag{9}
$$

These are actual physical norms. The compact symbol remainder is a bounded operator before applying it to the squeezed boundary datum. It is not an unestimated Taylor remainder on a packet with growing derivatives. Finite partitions of the departure phase are imposed on the Poisson boundary data and then propagated; they are not fixed angular cutoffs left inside a homogeneous transport equation.

For orientation, the leading complete normal return operator on a branch is

$$
\mathcal M_{\gamma,2}
=e^{i\mathcal S_\gamma/h+i\vartheta_\gamma}
\operatorname{Mp}(\Phi_{\gamma,32})\otimes C_\gamma,
\qquad C_\gamma^*C_\gamma=I.
\tag{10}
$$

The path-ordered $C_\gamma$ retains the entire noncommuting Clifford and ordinary-representation connection. The full quadratic map preserves flux inner products; it is not presumed to preserve a chosen component at the endpoint. The even widths remain $O(\sqrt h)$ and the odd widths $O(\varepsilon)$ on a fixed finite segment. The exact involution forbids a pure-odd scalar cubic, so the leading omitted normal cubic generator is $O(h^{1/6})$, not order one. These facts explain why the same squeezed family has a controlled leading normal return. The stronger stationary remainder (9) uses the full finite Poisson construction.

## Complete departure matching

The old current at the fixed local detector is the current of a finite approximate tube. Its bulk residual there is only controlled by $O(h^{3/8})$. It would be incorrect to replace that current by a homogeneous one with an $O(h^{3/8})$ discrepancy and then pair the discrepancy with the full resolvent norm $h^{-2/3}$.

Instead, retain the old tube through a fixed departure overlap and match its actual outgoing flux datum to the physical Poisson solution. A one-sign factorization is elliptic on this fixed overlap. Its Duhamel estimate bounds the difference of the two waves by the local old residual plus the remainder in (9), with the physical factor $\varepsilon$ from first-order propagation. The cutoff current costs the reciprocal factor $\varepsilon^{-1}$. The complete current discrepancy is therefore $O(h^{3/8})$, with no additional power loss. This is the fixed-radius version of the complete overlap estimate used in the batch-051 outer switch.

Use the partitioned Poisson solutions to continue the tube and cut them off just after the returned sections. The sum of their departure data is the original datum. The new actual test $U_{\Sigma,h}$ agrees with the batch-051 test in the core and at the entry collar. Its source is therefore exactly (2), and

$$
\begin{aligned}
(T_h-x)U_{\Sigma,h}
&=G_h+J_{\Sigma,h}+e_{\Sigma,h},\\
\|e_{\Sigma,h}\|&\le Ch^{3/8},\qquad
\|U_{\Sigma,h}\|\le C,\\
\|U_{\Sigma,h}-U_h\|&\le C\sqrt\varepsilon,
\qquad \|J_{\Sigma,h}\|\le C\varepsilon^{-1/2}.
\end{aligned}
\tag{11}
$$

The last current bound is the actual original-energy commutator bound at a transverse fixed section: $\varepsilon^{-4}h$ times a wave of size $\sqrt\varepsilon$. Its smooth nonzero velocity and all finite connection terms have fixed constants on the chosen compact patches. The resulting tests and sources lie in the required physical domains after the fixed graph and configuration cutoffs.

No return current is substituted for an outgoing current merely by reversing a propagation formula. The returned momentum and section orientation are the ones obtained from the actual forward flow. The sign used below follows from the exact physical identity (11).

## Signed return pairing

The old source pairing satisfies $\operatorname{Im}\langle U_h,G_h\rangle\to-\mathfrak f/2$, with a uniform positive selected flux $\mathfrak f$. Equations (3) and (11) give the same limit for $U_{\Sigma,h}$. Self-adjointness of the physical $T_h$ consequently implies

$$
\operatorname{Im}\langle J_{\Sigma,h},U_{\Sigma,h}\rangle
\le-b<0.
\tag{12}
$$

Apply the exact correlated resolvent inequality to (11):

$$
\operatorname{Im}\langle J_{\Sigma,h},R_h(x+i\eta)G_h\rangle
\le-b+
\frac{(\eta\|U_{\Sigma,h}\|+\|e_{\Sigma,h}\|)^2}{4\eta}.
\tag{13}
$$

At $\eta=h^{2/3}$ the error tends to zero, as it does for every fixed $0<\beta<3/4$ at $\eta=h^\beta$. Choose the physical detector to contain the returned current, up to negligible fixed-phase cutoff errors, and use its norm in (11). Equations (3) and (13) prove (4).

The phase-space separation (8) gives

$$
\|D_{\Sigma,h}\mathcal J_h\|=O(h^M)
\quad\text{for every prescribed fixed }M,
\tag{14}
$$

with the same finite-selection graph control as before. Applying the exact complete-frame Schur identity to this new detector proves (5). The physical source and complete frame are unchanged; only the observed section and the test used to establish its signed response have moved.

## Incoming port and channel scope

Let $C_{\mathrm{core},-,h}$ be a bounded incoming-port cutoff whose wavefront shrinks to the same breathing-core phase orbit as the original normal incoming construction. The finite propagated return packet is separated from that orbit by (8). Hence, with sufficiently many fixed moments and a sufficiently accurate finite physical construction,

$$
C_{\mathrm{core},-,h}W_{\mathrm{return},h}=O(h^M)
\quad\text{for every prescribed fixed }M.
\tag{15}
$$

This evaluates the direct finite returned packet against that incoming port. It does not assert that the entire global resolvent solution has zero incoming core coefficient: other paths, later returns, and interference remain present. In particular (15) supplies no scalar reflection multiplier for the full problem.

The related binary and three-body fast-vacuum phase gaps are treated in [anisotropic corridor and channel](anisotropic-corridor-channel.md). The full transverse shear can couple to a Cartan imbalance, but a fixed finite excursion still has shrinking transverse width. The finite transported packet does not acquire a leading order-one departure into a separated physical breakup tube. The equilateral transfer coefficient computed for a specific decorated commuting-channel input cannot be inserted here without the actual matching coefficient and its phase.

The new result is a controlled physical return response of the same selected compact source, together with an explicit distinction between central return and breathing-core reinjection. Entering the shrinking core on a new return would require times that are not bounded uniformly in $h$; the finite-segment separation does not control such times. Channel conversion can likewise involve longer histories. Controlling those coherent histories, or establishing a nonzero global radiation coefficient, remains necessary for a real-axis conclusion. No normalizable excited eigenstate or exclusion of such states follows from the present finite return.
