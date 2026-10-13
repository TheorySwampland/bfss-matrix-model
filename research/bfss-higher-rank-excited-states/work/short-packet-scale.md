# Short-sector packet scale

Date: 2026-10-14. Status: a packet-scale and graph estimate for promoting the selected finite-ray coefficient in [short-sector coherent passage](short-sector-coherent-passage.md), conditional on the smooth coefficient and cubic-reduction statements specified below. This note does not independently recompute those coefficients. The unit [ENTRY](../ENTRY.md) was read in full.

## Input

Let $M$ be the constant protected projection used in the finite-ray calculation and $N=I-M$. In an axis-adapted smooth coefficient frame, suppose the raw interoccupation coefficient obeys

$$
NC(a,b,z)M=O(|z|^3)
$$

uniformly for nearby positive spacings. The required ingredients are reduction of $M$ by every first-bend coefficient at every nearby aspect, vanishing of the collinear coefficient, and transverse oddness of the complete raw coefficient. The physical prepared section must include the axis-adapted frame. A fixed laboratory polarization is a different preparation.

Remove the time-only central within-occupation transport $W(t)$. Since its generator at the contact reduces $M$, $NW(t)M=O(t^2)$. Apply the finite-ray time-only transformation $T_h(t)=e^{hS(t)}$, where $S(t)=O(t)$ cancels the central $N\leftarrow M$ interoccupation coefficient. Both transformations commute with the scalar kinetic operator exactly. Write the resulting localized Hamiltonian as

$$
H_h^d=D_h+hA(t,x)+hR(t,x,hD_x)+h^2E(t,x,hD_x)+O(h^3).
$$

Here $D_h$ is the exact diagonal scalar principal operator, $A$ is interoccupation, and $R$ is diagonal in occupation with its value on the common source ray subtracted. The central coefficient obeys $NA(t,q_T(t))M=0$. The cubic raw reduction, the $O(t^2)$ mixing of $W$, and $S(t)=O(t)$ give

$$
d_x(NA M)=O(t^2),\qquad d_x^2(NA M)=O(|t|),\qquad d_x^3(NA M)=O(1).
$$

The gap derivative entering $d_x([\Lambda,S])$ is $O(t)$, so this term satisfies the same bounds. No spatial derivative of $S$ occurs. The symbol $A$ is momentum independent.

## Coherent estimate

Use a normalized fixed-Schwartz coherent envelope at the contact, with position and momentum widths $\sqrt h$, and exact scalar diagonal preparation at both endpoints. On the main $P,T,D$ cluster, the potential-gradient differences vanish at the contact and are $O(t)$ along the source ray. Thus the differences of scalar centers are $O(t^2)$ in momentum and $O(t^3)$ in position. For $\rho=h^\beta$, $\beta>1/4$, these shifts fit inside the $\sqrt h$ packet scales. Finite ordered moments around the common source center consequently suffice for every fixed polynomial insertion below.

On these packet families,

$$
\begin{aligned}
\|A u(t)\|&\le C(|t|+\sqrt h),\\
\|R u(t)\|&\le C\sqrt h,\\
\|NA M u(t)\|&\le C(\sqrt h\,t^2+h|t|+h^{3/2}).
\end{aligned}
$$

The same bounds hold for the finite weighted profile families produced by Duhamel insertion. Smooth fixed energy and chart localization is understood.

There is no need to truncate the bright triangle–double-short evolution. Compress $A+R$ to $M$ and $N$, and let its exact reducing propagator be the reference. Every pure reference path starting in $M$ stays in $M$. The off-diagonal part of $A$ costs

$$
O(\sqrt h\,\rho^3+h\rho^2+h^{3/2}\rho).
$$

The cross-$M/N$ part of $R$ preserves occupation. Since $P_PM=0$, it cannot reach $P$ directly and its $P$ row and column vanish. After one such action, reaching $P$ requires an interoccupation action of $A$. The latter has integrated size $O(\rho^2+\sqrt h\,\rho)$. Therefore every contribution using the cross-$M/N$ part of $R$ is bounded by

$$
C(\sqrt h\,\rho)(\rho^2+\sqrt h\,\rho)
=O(\sqrt h\,\rho^3+h\rho^2).
$$

This can be formulated as an exact Duhamel estimate with the reducing propagator: its $P\leftarrow(N\cap P^\perp)$ block has the displayed extra interoccupation factor. Repeated reducing actions are already included. No two-edge graph prohibition is needed.

For a single $hE$ action in the interaction generator, replacing the first-order transport on either side by the scalar reference costs

$$
O(h\rho^3+h^{3/2}\rho^2).
$$

Further $E$ actions cost $O(h^2\rho^2)$, and the Hamiltonian $O(h^3)$ remainder costs $O(h^2\rho)$.

After removing the scalar central gap phase, the relative scalar generator has packet size $O(|t|/\sqrt h+1)$. Its integrated effect on the single $hE$ term is

$$
O(\sqrt h\,\rho^3+h\rho^2).
$$

This estimate suffices because there is no surviving order-$\sqrt h\,t$ or order-$h$ packet-fluctuation term from $NA M$; those have already been absorbed into the cubic-reduction estimate. Replacing the smooth contact amplitude by its value at zero costs $O(h\rho^2+h^{3/2}\rho)$. A generic $O(t^4)$ phase remainder costs $O(\rho^5)$; the symmetric ray has the smaller $O(\rho^6)$ cost. Cubic oscillatory tails cost $O(h^2\rho^{-2})$.

Consequently the relevant bound is

$$
O\!\left(\sqrt h\,\rho^3+h\rho^2+h^{3/2}\rho+\rho^5+h^2\rho^{-2}
+h\rho^3+h^2\rho^2+h^2\rho\right).
$$

The choice $\rho=h^{3/10}$ balances $\sqrt h\rho^3$ and $h^2\rho^{-2}$ and gives $O(h^{7/5})$. Under the stated inputs, the selected coefficient is therefore the finite-ray coefficient with a fixed normalized envelope multiplying it, and with $o(h^{4/3})$ packet error. The full finite-ray contact operator can have additional outgoing components; the selected scalar is $-3i\sqrt2/4$.

## Squeezed scale

For independent Cartesian widths $\sigma_i=h^{a_i}$ and momentum widths $\pi_i=h^{1-a_i}$, a conservative propagated bound is

$$
\mu=O(h^m),\qquad \eta=O(h^n),
$$

$$
m=\min_i\{a_i,\beta+1-a_i,3\beta\},\qquad
n=\min_i\{1-a_i,\beta+a_i,2\beta\}.
$$

Here $\mu$ controls position fluctuation and $\eta$ controls momentum fluctuation; use $w=\min(m,n)$ for a generic within-block symbol. The graph estimate becomes

$$
O\!\left(h^m\rho^3+h^{2m}\rho^2+h^{3m}\rho
+h^w\rho^3+h^{m+w}\rho^2\right).
$$

The relative scalar error for $hE$ is $O(h^m\rho^3+h^{2m}\rho^2)$. A sufficient open exponent region is

$$
\boxed{\frac5{18}<\beta<\frac13,\qquad
\frac43-3\beta<a_i<3\beta-\frac13\quad\text{for every }i.}
$$

Indeed $m,n>4/3-3\beta>\beta$ then gives every displayed graph and scalar error as $o(h^{4/3})$; the cubic tail requires $\beta<1/3$, and the generic phase error is also smaller. At $\beta=3/10$ the width interval is $13/30<a_i<17/30$.

The uncertainty relation prevents a generic improvement over the coherent choice: $\min(a_i,1-a_i)\le1/2$, so the best elementary fluctuation exponent is $1/2+3\beta$. Balancing it with $2-2\beta$ gives $\beta=3/10$ and remainder exponent $7/5$. The stronger $h^{2/3}$ position squeeze from the different radial theorem is outside the generic region here. It would require an additional reduction or vanishing identity for the contact momentum connection; squeezing alone is not a substitute for that identity.

## Exceptional occupation

The accidentally degenerate occupations must retain their actual smooth principal energies separately. Equality with the double-short energy on the symmetric ray does not make their principal gradients equal near the contact. For example, an occupation with energy $4r_{12}$ can have a different aspect gradient from the main triangle, so its momentum center may separate by $O(\rho)$ rather than $O(\rho^2)$. A common-source coherent-moment lemma must therefore not be asserted for those blocks.

The established first-order main-to-exceptional support separation avoids the problem. Such edges vanish identically in the regular neighborhood. Their entries of the ray dressing $S$ are zero. The single-$hE$ contribution projected onto $P$ cannot visit an exceptional block. Every exceptional excursion returning to the main $P$ block requires at least two $E$ actions and is bounded by $O(h^2\rho^2)$ after fixed energy localization. This uses only bounded localized propagation, without a coherent-center assertion for the exceptional occupations.

The physical second-order reconstruction, exact filters, and off-resonant endpoint maps still have to be retained as in [second-order dark wavepacket](second-order-dark-wavepacket.md). Their established $O(h^2)$ comparison is smaller than the proposed packet remainder. Full angular projection and the global radiation map are not supplied by this estimate.
