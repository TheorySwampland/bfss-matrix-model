# Logarithmic coherent return response

Date: 2026-10-16. Batch: 053. Status: the same compact core source has a forced physical response after an explicitly controlled logarithmic interval of full quantum evolution. The complete transverse and Clifford dynamics are retained, the physical bulk error is unchanged, and the propagated central corridor remains separated from the incoming breathing port and the proper breakup-vacuum centers. A separate exact local clock places central access to the incoming port at a polynomially later time. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

The source and initial response are those of [target-height compact core response](target-height-compact-core-response.md). The previous [finite central return](finite-central-return-response.md) remains the fixed-time case. The new result combines [exact current transport](exact-current-transport.md), [full transverse logarithmic propagation](full-transverse-logarithmic-propagation.md), and [parabolic core access time](parabolic-core-access-time.md). No earlier trajectory, coefficient certificate, or unchanged test was rerun.

## Growing-time statement

Keep the same height-independent actual source

$$
G_h(x)=(T_h-x)I_h^{(5)}(\chi_Lu_{x,24})-J_{\mathrm{in},h},
\qquad \varepsilon=h^{1/3},\quad L=h^{-1/24},
\tag{1}
$$

with $0<c\le\|G_h\|\le C$ and $\|T_hG_h\|\le C$. Fix a scalar energy ceiling $E_*$ for the initial current collar. Put

$$
\kappa=\frac{1+8\sqrt{E_*}}2,
\qquad c_*=(192\kappa)^{-1},\qquad
0\le\tau_h\le c_*\log(1/h).
\tag{2}
$$

There is a uniformly bounded, actual scalar phase-space probe $D_{\tau_h,h}$ around the Hamilton-flow image of that collar, preserving the physical compact-group constraints, such that for every fixed $0<\beta<3/4$,

$$
\boxed{
\|D_{\tau_h,h}(T_h-x-ih^\beta)^{-1}g_h(x)\|
\ge c_\beta h^{1/6},\qquad g_h=G_h/\|G_h\|.
}
\tag{3}
$$

The same complete physical frame, compressed operator $B_h$, and coupling $\mathbf F_h$ as in the initial construction satisfy

$$
\boxed{
\|D_{\tau_h,h}(B_h-x-ih^\beta)^{-1}\mathbf F_h\|
\ge c_\beta h^{\beta+1/6}.
}
\tag{4}
$$

In particular the target height $h^{2/3}$ keeps the bounds $ch^{1/6}$ and $ch^{5/6}$. Choosing $\tau_h=c_*\log(1/h)$ makes the propagation time tend to infinity. The detector follows an elapsed-time image of the actual current collar. It is not asserted to be one globally regular, prescribed $d=0$ return section.

## Exact quantum continuation

The decisive step uses the actual physical unitary group, rather than accumulating errors from repeated stationary parametrices. The initial source construction provides

$$
A_hU_h=G_h+J_h+e_h,
\quad A_h=T_h-x,
\quad \|e_h\|=O(h^{3/8}),
\quad \|J_h\|=O(h^{-1/6}).
\tag{5}
$$

Set

$$
V_h(t)=e^{-it\varepsilon A_h},\qquad
W_{\tau,h}=-i\varepsilon\int_0^\tau V_h(t)J_h\,dt.
\tag{6}
$$

Spectral functional calculus gives $W_{\tau,h}\in D(A_h)$ and the exact identity

$$
A_h(U_h+W_{\tau,h})=G_h+V_h(\tau)J_h+e_h,
\qquad
\|W_{\tau,h}\|\le C\sqrt\varepsilon\,\tau.
\tag{7}
$$

The terminal current norm is unchanged by unitarity. On (2), the added wave is $o(1)$, so the original signed source pairing remains bounded away from zero. The source, its centered graph, and the $O(h^{3/8})$ bulk error are exactly the same as before. The correlated resolvent inequality therefore gives (3) first for the exactly conjugated initial detector.

The physical interpretation of that detector has a finite explicit budget. Start with a scalar cutoff of radius $h^{1/64}$ around the initial central current family. The energy estimate in the next section gives inverse-flow symbol derivatives of order $m$ bounded by a fixed polynomial in $1+\tau$ times $h^{-m/48}$ on (2). The ambient operator is the exact scalar quartic Hamiltonian plus the complete linear Yukawa matrix. Its commutator with a scalar Weyl cutoff has only the first matrix term $h\{F,a\}$ and the third scalar Moyal term $h^2\mathcal M_3(p,a)$ beyond classical transport. A single finite commutator calculation, with derivatives through order 149, gives

$$
\left\|
V_h(\tau)a_{0,h}^wV_h(-\tau)
-(a_{0,h}\circ\phi_{-\tau})^w
\right\|=O(h^{31/32}).
\tag{8}
$$

Thus take $D_{\tau,h}=(a_{0,h}\circ\phi_{-\tau})^w$. Its support lies within $C(1+\tau)h^{1/96}$ of the flowed central family. Since $31/32>3/4+1/6$, the resolvent amplification of (8) is smaller than the response in (3) throughout the stated height range. The same finite cutoff precision separates this detector from the complete core frame, which gives (4) through the exact matrix Schur identity. The companion proves the operator-domain, derivative, and current-capture estimates explicitly.

Equation (6) keeps the full physical Clifford module, the entire normal system, and all coherent phases. Its use does not replace the propagator by a scalar amplitude or by the leading metaplectic term. In particular neither a crossing nor a caustic resets the accumulated phase or the Clifford holonomy.

## Quantitative phase gap

The full ambient Hessian admits the exact decomposition

$$
D^2V_4(X)=L_X^*L_X+B_X,
\qquad \|B_X\|\le4\sqrt{E_*},\qquad
\|\dot L_X\|\le4\sqrt{E_*}.
\tag{9}
$$

Here $L_X$ is the variation of the commutator map. For the full variational equation, $\mathcal Q_Y=|\dot Y|^2+|L_XY|^2+|Y|^2$ obeys $|\dot{\mathcal Q}_Y|\le2\kappa\mathcal Q_Y$. The large commuting coordinate therefore does not force a cubic-in-time exponential estimate. The full flow and its inverse have exponential bounds, with only polynomial prefactors, and their $m$th derivatives have exponent $m\kappa$ for the finite orders used in (8).

The actual constrained normal space is still the smooth 64-dimensional symplectic space, or 32 canonical modes, of [full transverse central return](full-transverse-central-return.md). Orthogonal horizontal projection realizes its linear transport without an extra inverse orbit-Gram loss. Its 22-even/10-odd splitting and full Clifford cocycle continue throughout (2). No nonlinear quotient through a singular configuration gauge is substituted for this phase-space bundle.

There is also a quantitative global rank gap. Let $x_c,d$ be the exact central coordinates and form the $8\times18$ matrix of all color position and momentum columns. Its five nonzero singular values are

$$
\sqrt2\sqrt{x_c^2+\dot x_c^2}\quad\text{three times},
\qquad
\sqrt2\sqrt{d^2+\dot d^2}\quad\text{twice}.
\tag{10}
$$

For $a_*=(1+\sqrt{2E_*})/2\le\kappa$, the central equations give a uniform lower bound

$$
\sigma_5(t)\ge c e^{-a_*t}
\ge c h^{a_*/(192\kappa)}
\ge c h^{1/192}
\tag{11}
$$

on (2). The initial constants are uniform over the compact outgoing phase family. The propagated tube radius $O((1+\tau)h^{1/96})$ is smaller than this gap.

Every proper binary-vacuum center lies in a color $\mathfrak u(2)$ phase space and has rank at most four; a three-singleton Cartan center has rank at most two. The distance from (10) to the rank-at-most-four set is at least $\sigma_5$. Compact color and spatial group actions preserve these singular values. Hence the controlled moving tube remains separated from all these vacuum centers by a quantitative gap, including at intermediate commuting configurations with $x_c=0$ but $\dot x_c\ne0$.

This is an actual microlocal separation result for the propagated packet and the corresponding vacuum phase tubes, at the finite quantum precision of (8). It is not a claim that a global scattering projection or the complete forced resolvent has no channel component. Outside this central family, [anisotropic valley action](anisotropic-valley-action.md) gives a separate classical obstruction to sufficiently fast one-way valley escape; that result is not used to infer a quantum radiation bound here.

## Later incoming-port scale

The exact local central normal form gives a stronger obstruction to breathing-core reinjection. In that chart let $Q=r^4+p^2$. Its complete weighted-order-five remainder implies

$$
|\dot Q|\le C Q^{5/4}.
\tag{12}
$$

The exact energy equation keeps the fast action in the fixed positive-action interval while the trajectory is in this neighborhood. Integrating (12) after the last inward crossing of a fixed local boundary shows that reaching $|r|\le Cs$, $|p|\le Cs^2$ after the fixed departure requires time at least $cs^{-1}$. Thus

$$
T_{\mathrm{incoming}}\ge ch^{-1/3}
\quad\text{for the true }(\varepsilon,\varepsilon^2)\text{ port},
\qquad
T_{\mathrm{entry}}\ge ch^{-7/24}
\quad\text{for the enlarged source-entry radial tube}.
\tag{13}
$$

A configuration cutoff alone does not impose the momentum part of these port conditions. The bounds concern exact central trajectories and are not extended to arbitrary transverse departures. Their consequence is nevertheless decisive for the present continuation: logarithmic control reaches neither central port. Near the breathing family the center stays at normal phase distance at least $c(1+\tau)^{-2}$, much larger than the shrinking propagated tube.

The new result therefore carries the same forced physical response through a genuinely increasing coherent history, with no additional bulk loss, and identifies a concrete later time scale that still blocks incoming matching. It supplies no positive radiation loss, no real-axis reflection coefficient, and no exclusion or construction of a normalizable excited eigenstate. A further step must control that later scale or prove actual conversion out of this corridor.
