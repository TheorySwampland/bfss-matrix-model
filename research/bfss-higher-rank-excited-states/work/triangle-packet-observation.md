# Triangle packet observation

Date: 2026-10-14. Status: a uniform local occupation-conversion bound for prepared Gaussian SU(3) packets with arbitrary constant decorated triangle polarization. This combines the established ray and transverse packet laws; its conclusion is conversion into the double-short-pair occupation, not radiation. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full on continuing the exploration.

## Result

Fix a regular collinear contact with short lengths $a,b>0$, long length $s=a+b$, and nonzero invariant bend velocity $v\eta_0$, where $v>0$ and $|\eta_0|=1$. Use the middle-displacement bend coordinate of [the actual vertex](decorated-yukawa-vertex.md), and set

$$
\lambda=\frac{s^3}{2a^3b^3},\qquad
\chi=1+\frac{a^2+b^2}{s^2},\qquad
\kappa=\frac{s}{2ab}v^2>0.
\tag{1}
$$

The last coefficient is the quadratic double-short-pair minus triangle principal gap. The unit normal bend coordinate is $q=z/\sqrt\chi$. Take a normalized even Schwartz envelope $\varphi$ in the full orthonormal slow contact coordinates, with a strictly positive transverse second moment. A standard isotropic Gaussian is one choice. Let $M$ be the second-moment matrix of its eight unit-normal bend coordinates.

The complete triangle polarization space includes both circulations, every fast bosonic and fermionic decoration, and the full Cartan Clifford module. On this space define

$$
\Pi=1_{\{0\}}(L_{D,\eta_0}^*L_{D,\eta_0}),
\qquad a_{\rm d}=\Pi a,\quad a_{\rm b}=(1-\Pi)a.
\tag{2}
$$

Here $L_{D,\eta}$ is the physical derivative into the double-short-pair occupation. Its kernel is also the common triangle-to-other-occupation derivative kernel, as proved in [the decorated kernel calculation](decorated-crossing-kernel.md). The subscripts in (2) distinguish the central-ray cancellation space from its orthogonal complement.

For the actual prepared full-space packet passage on $[-\rho,\rho]$, $\rho=h^{3/10}$, let $\mathcal T_{D,h}a$ be its outgoing double-short-pair component pulled back by the exact diagonal reference propagator to contact time. The physical band embedding and the fixed interior cutoffs are those of [the full-space packet construction](quadratic-crossing-wavepacket.md#bfss-use). Then, uniformly in the constant polarization $a$,

$$
\boxed{
\|\mathcal T_{D,h}a\|^2
=\bigl(1+O(h^{1/30})\bigr)
\left[
h^{4/3}\|B_Da_{\rm b}\|^2
+h^{5/3}\gamma_\varphi\|a_{\rm d}\|^2
\right],
}
\tag{3}
$$

where

$$
\begin{aligned}
B_D&=c_1\kappa^{-2/3}vL_{D,\eta_0},
&c_1&=3^{1/6}\Gamma(2/3),\\
\gamma_\varphi
&=c_0^2\kappa^{-2/3}\chi\lambda
\bigl[\operatorname{Tr}M-\eta_0^tM\eta_0\bigr]>0,
&c_0&=3^{-1/6}\Gamma(1/3).
\end{aligned}
\tag{4}
$$

The relative-error meaning of (3) is a two-sided multiplicative bound on its nonnegative bracket. The polarization may depend on $h$; it is constant over the contact envelope. All constants are uniform on its unit sphere, including arbitrary entanglement with the Cartan variables.

Consequently, for sufficiently small $h$ there is $c>0$ such that

$$
\boxed{\|\mathcal T_{D,h}a\|^2\ge c h^{5/3}\|a\|^2.}
\tag{5}
$$

For physical scale $L$ proportional to energy, $h=L^{-3/2}$, this is a prepared-packet occupation-conversion bound of order $E^{-5/2}$. It is not a lower bound on a scattering width or on an eigenstate's outgoing flux.

## Two packet law

Write $R_h$ for the carrier, translation and coherent dilation taking a contact envelope into a packet. The [ray-derivative theorem](quadratic-crossing-wavepacket.md#result), applied to the complementary polarization, gives

$$
\mathcal T_{D,h}a_{\rm b}
=h^{2/3}R_h(\varphi B_Da_{\rm b})
+r_{{\rm b},h},\qquad
\|r_{{\rm b},h}\|\le Ch^{7/10}\|a_{\rm b}\|.
\tag{6}
$$

The [transverse packet theorem](transverse-crossing-wavepacket.md) gives on the cancellation space

$$
\begin{aligned}
\mathcal T_{D,h}a_{\rm d}
&=h^{5/6}R_hF_D(a_{\rm d})+r_{{\rm d},h},\\
F_D(a_{\rm d})(X)
&=-ic_0\kappa^{-1/3}\sqrt\chi\,
\varphi(X)\sum_{\mu=1}^8 X_\mu
L_{D,\eta_\mu}a_{\rm d},\\
\|r_{{\rm d},h}\|
&\le Ch^{9/10}\|a_{\rm d}\|.
\end{aligned}
\tag{7}
$$

The coordinates $X_\mu$ in (7) are the unit-normal bend components, and the real $\eta_\mu$ form an orthonormal transverse basis. The component in direction $\eta_0$ vanishes on $a_{\rm d}$. All other slow components remain part of $\varphi$ and its integration measure. The actual $O(h)$ compression, dressing and interior-boundary errors are already absorbed in both remainders; $h=o(h^{9/10})$.

Both laws use the same exact incoming triangle block and the same exact outgoing double-pair block. Hence the linear decomposition (2) is a decomposition of one prepared passage map. It does not compare states prepared by different classical trajectories or incompatible internal transport conventions.

## Orthogonal envelope

The first leading envelope in (6) is even. The second is odd under $X\mapsto-X$ because $\varphi$ is even and its multiplier is linear. Thus

$$
\langle\varphi B_Da_{\rm b},F_D(a_{\rm d})\rangle=0.
\tag{8}
$$

This uses parity of the contact envelope only. It does not require the exact propagator to preserve spatial parity near the contact: the comparison is made after both outputs have been pulled back by that same exact unitary block propagator. A centered envelope with zero first moment would also suffice for (8).

The [actual transverse Gram](transverse-crossing-observation.md#kernel-observation) gives

$$
\|F_D(a_{\rm d})\|^2
=\gamma_\varphi\|a_{\rm d}\|^2.
\tag{9}
$$

For the standard normalized isotropic Gaussian, $M=I_8/2$. The bracket in (4) is $7/2$. At $a=b=1$, $\chi\lambda=6$, so $\gamma_\varphi=21c_0^2\kappa^{-2/3}$.

The nonzero singular values of $L_{D,\eta_0}$ are $\sqrt\lambda$ and $\sqrt{2\lambda}$. Consequently

$$
\|B_Da_{\rm b}\|^2
\ge c_1^2\kappa^{-4/3}v^2\lambda\|a_{\rm b}\|^2.
\tag{10}
$$

Equations (8)–(10) show that the squared norm of the sum of the two leading terms is exactly the bracket in (3), and controls both scales separately.

## Uniform remainder

By linearity, the remainder for arbitrary $a$ is bounded by

$$
\|r_h\|\le C\left(h^{7/10}\|a_{\rm b}\|
+h^{9/10}\|a_{\rm d}\|\right).
\tag{11}
$$

Let $A_h$ denote the nonnegative bracket in (3). Equations (9)–(10) imply

$$
\|r_h\|
\le C\left(h^{1/30}+h^{1/15}\right)A_h^{1/2}
\le C'h^{1/30}A_h^{1/2}.
\tag{12}
$$

Taking the squared norm of the leading sum plus $r_h$ proves (3), uniformly even when $a_{\rm b}$ tends to zero with $h$. Replacing both error terms in (11) by one unweighted $O(h^{7/10})$ bound would lose this conclusion near the cancellation space; the separate linear estimates are essential. Since $h^{4/3}\ge h^{5/3}$ for $0<h\le1$, (5) follows.

The fixed input cutoff changes the contact construction only by the established negligible spatial tails. Its normalization factor tends to one at the same accuracy. Outgoing extraction from the full-space physical state is a contraction, obtained by restriction to the tube, the adjoint of the exact intrinsic band embedding, and projection onto the double-pair occupation. The reference block propagator is unitary. Therefore the norm in (3) is a physical retained-occupation observation, not merely overlap with one trial outgoing polarization.

## Limit

The lower bound applies to the specified family of prepared packets. It does not cover every normalized state localized near the contact, every fixed angular sector, envelopes with increasingly singular $h$-dependent squeezing, or an arbitrary polarization field depending on position. The transverse theorem separately allows fixed Schwartz envelopes taking values pointwise in the cancellation space; that broader fact does not by itself justify the bright/dark envelope orthogonality used here.

The observed destination is the double-short-pair occupation. Its principal graph confines all relative center coordinates. Moreover, [the transverse algebra](transverse-crossing-observation.md#kernel-observation) makes the leading long-pair coefficient zero on the entire central-ray kernel for every bend direction. The new bound removes polarization cancellation as an obstruction to this particular local occupation observation. It supplies no lower bound for conversion into the escaping long-pair channel. The [factorized channel calculation](factorized-crossing-channel.md) proves that repeated first bend derivatives alone preserve an exact long-pair-invisible auxiliary subspace, even with common packet dynamics. The actual Yukawa term adds new moments but also leaves a nonzero protected subspace in the equal-spacing, fixed-bend frozen model.

Actual subsequent transport, changes of bend and short lengths, higher interoccupation coefficients, and the full radiation matching map remain necessary. A positive uniform bound for this prepared family neither proves nor disproves an exact positive-energy eigenstate.
