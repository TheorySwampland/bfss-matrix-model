# SU(3) shrinking valley source

Date: 2026-10-25. Batch: 102. The actual Hamiltonian source created by cutting the full response to the shrinking low-commutator valley is small at the unchanged active height. Both its first-derivative and Laplacian terms are retained. The complete current has norm at most \(2^{-15}/\log(2p)\), with every physical input, point branch and continuum included. This yields a single physical Dirichlet valley equation with its explicit small source error; it does not replace the remaining binary/regular current by a free-product inverse.

The research [entry](../ENTRY.md) was read fully, together with the current [status](../STATUS.md) and its first next step. The full positive coercive-observation estimate from [coercive observation return](su3-coercive-observation-return.md) is used as an accepted input. Its Dirichlet construction is not repeated. The new work obtains the two complete resolvent legs on a specified padded collar, estimates the actual shrinking-cut source, and locates that source in one physical valley domain. The companion [shrinking valley chart](su3-shrinking-valley-chart-join.md) quantifies the original coarse-chart geometry. These deductions await independent review.

## Original scale and response

Keep the full physical Hamiltonian and potential coordinate

\[
H=H_3^{\rm phys}=-\frac12\Delta+V+F,\qquad
q=\frac{\sqrt{2V}}{\rho},\qquad
\rho=|X|,\qquad
\|F(X)\|\le28\rho.
\tag{1}
\]

All physical gauge, ordinary angular and Clifford components remain. Put

\[
\begin{gathered}
p=1+M,\quad M\ge1,\qquad
R=2^{800}p,\qquad
\sigma=2^{24}\log(2p),\\
a=\sqrt{\sigma/R}
=2^{-388}\sqrt{\log(2p)/p},\qquad
\mu=\frac{aR}{8},\\
E\in[M/2,M],\qquad
\zeta=\zeta_M=2^{-19500}\sqrt M\,p^{-5},
\qquad R_H(z)=(H-z)^{-1},\quad z=E+i\zeta.
\end{gathered}
\tag{2}
\]

In particular \(\sigma\ge2^{24}\), \(a\le1\), and \(a\mu=\sigma/8\). These are the same physical observation scale and height as in the preceding reduction.

Fix a smooth switch \(h\), zero below zero and one above one, with \(|h'|\le3\), \(|h''|\le12\). The smooth retained multiplier is

\[
b(X)=1-h(\rho/R-1)h(q/a-1).
\tag{3}
\]

It equals one on \(\{\rho\le R\}\cup\{q\le a\}\), the entire previously retained observation. It vanishes when both \(\rho\ge2R\) and \(q\ge2a\). The radial factor removes the origin from every differentiated occurrence of \(q\); the potential factor is constant near \(q=0\).

## Full response on one padded coercive collar

Use the physical multiplication projection

\[
J'=\mathbf1_{\{\rho\ge R',\ q\ge a'\}},
\qquad
R'=\frac78R,\quad a'=\frac78a,\quad
\mu'=\frac{a'R'}8=\frac{49}{64}\mu.
\tag{4}
\]

The accepted coercive theorem gives

\[
0\le J'\,[\zeta\,\operatorname{Im}R_H(z)]\,J'
\le\left(\zeta^2\mu'^{-4}+\epsilon'\right)1,
\quad
\epsilon'
=2^{28}a'^{-4}R'^{-2}e^{-a'^2R'/512}.
\tag{5}
\]

Its two onset inequalities hold because \(a'^2R'=(343/512)\sigma\) and \(a'^2R'^2=(7/8)^4\sigma R\). The \(7/8\) padding is kept explicitly: a larger enlargement would need a different comparison with the very small active height.

Here

\[
\epsilon'\le2^{30}\sigma^{-2}(2p)^{-21952},
\qquad
\frac{\sqrt{\epsilon'}}{\zeta\mu^{-2}}
\le2^{9333}M^{-1/2}p^{-10970}
\le2^{-1637}.
\tag{6}
\]

The exponent is exact: \(a'^2R'/512=343\sigma/2^{18}=21952\log(2p)\). Also \((8/7)^6<4\), which pays the prefactor in (6).

The physical optical identity is
\((R_H(z)J')^*R_H(z)J'=\zeta^{-1}J'\operatorname{Im}R_H(z)J'\). Apply it to (5), and use the reflected-height estimate for the other leg. Equations (4)--(6) give

\[
\boxed{
\|J'R_H(z)\|\le4\mu^{-2},
\qquad
\|R_H(z)J'\|\le4\mu^{-2}.
}
\tag{7}
\]

These are full physical input/output estimates. An arbitrary source may lie in the core, in a different valley, or on an unknown physical point branch. The absence of an inverse-height factor in (7) is asserted at (2), not in a fixed-energy limit \(\zeta\downarrow0\).

## Literal shrinking-cut derivatives

The accepted potential-coordinate bounds are

\[
|Dq|\le4,\qquad
\|D^2q\|_{\rm op}\le16(q^{-1}+\rho^{-1}).
\tag{8}
\]

On every differentiated potential factor in (3), \(q\ge a\) and \(\rho\ge R\). The product rule in dimension \(72\) therefore gives

\[
\boxed{
|Db|\le16a^{-1},\qquad
|\Delta b|\le2^{15}a^{-2}.
}
\tag{9}
\]

For example, the potential-factor Laplacian is bounded by
\(12a^{-2}|Dq|^2+3a^{-1}|\Delta q|
\le(192+12288)a^{-2}\).
The radial contribution is at most \(225R^{-2}\), and the product cross term at most \(72/(Ra)\); these fit (9).

Both derivative supports lie in

\[
\mathcal T=
\bigl(\{R\le\rho\le2R,\ q\ge a\}\bigr)
\cup
\bigl(\{\rho\ge R,\ a\le q\le2a\}\bigr).
\tag{10}
\]

In particular no ordinary shape or binary/regular partition has been differentiated in (9). This is the new normal-boundary source alone.

Choose the padded multiplier

\[
\eta(X)=h(8\rho/R-7)h(8q/a-7).
\tag{11}
\]

It equals one on \(\mathcal T\), has support in the region of \(J'\), and satisfies \(|D\eta|\le2^7/a\).

## Complete physical gradient response

Let \(u=R_H(z)f\), with arbitrary \(f\) in the full physical Hilbert space. The support of \(\eta\) is coercive, so \(V+F-E\ge0\) there. The exact physical localization identity gives

\[
\frac12\|\nabla(\eta u)\|^2
\le q_{H-E}[\eta u]
=\operatorname{Re}\langle\eta^2u,f\rangle
+\frac12\|D\eta\,u\|^2.
\tag{12}
\]

All derivatives are localized before being estimated. Multiplication by \(\eta\) preserves the physical form domain, and its coercive support supplies the local kinetic norm; no global kinetic control by \(H\) is assumed.

Use (7), \(|D\eta|\le2^7/a\), and \(a\mu=\sigma/8\). Then

\[
\begin{aligned}
\|\nabla(\eta u)\|^2
&\le\left(8\mu^{-2}
+2^{18}a^{-2}\mu^{-4}\right)\|f\|^2\\
&=\left(8+\frac{2^{24}}{\sigma^2}\right)\mu^{-2}\|f\|^2.
\end{aligned}
\tag{13}
\]

Since \(\sigma\ge2^{24}\), this proves the new derivative-output estimate

\[
\boxed{
\|\mathbf1_{\mathcal T}\nabla R_H(z)\|
\le3\mu^{-1}.
}
\tag{14}
\]

The gradient is the complete ambient physical gradient. No child derivative, ordinary component or internal source has been projected away.

## Small actual Hamiltonian source

The literal commutator is

\[
C_b=[H,b]
=-Db\cdot\nabla-\frac12\Delta b.
\tag{15}
\]

Equations (7), (9) and (14) retain its two terms and give

\[
\begin{aligned}
\|C_bR_H(z)\|
&\le\frac{48}{a\mu}
+\frac{2^{16}}{a^2\mu^2}\\
&=\frac{384}{\sigma}+\frac{2^{22}}{\sigma^2}
\le\frac{2^9}{\sigma}.
\end{aligned}
\tag{16}
\]

The reflected-height identity and \(C_b^*=-C_b\) on the physical core give the bounded adjoint extension of the other ordering. Therefore

\[
\boxed{
\|[H,b]R_H(z)\|\le\varepsilon_{\rm src},
\qquad
\|R_H(z)[H,b]\|\le\varepsilon_{\rm src},
\qquad
\varepsilon_{\rm src}
=\frac{2^9}{\sigma}
=\frac{2^{-15}}{\log(2p)}<2^{-15}.
}
\tag{17}
\]

The second operator is initially defined on a physical differential core and extended by this bound. No source derivative is required. This is a small norm for the actual complete source at the stated physical height, not a pointwise estimate of the large coefficients \(Db\) or \(\Delta b\).

The exact localized source equation is

\[
\boxed{
(H-z)bR_H(z)=b+N(z),
\qquad N(z)=[H,b]R_H(z),
\qquad \|N(z)\|\le\varepsilon_{\rm src}.
}
\tag{18}
\]

For an original retained source with \(bf=f\), the right side is \(f+N(z)f\). The error is supported in the actual transition set (10). It need not remain inside the plateau \(b=1\), so (18) is not silently iterated on that smaller source space.

## One joined physical valley equation

Define the open physical region

\[
\Omega_{\rm v}
=\{\rho<3R\}\cup\{q<3a\},
\tag{19}
\]

and let \(H_{\rm v}^D\) be the original physical Dirichlet operator there. Its domain is the closed form domain; it is not an independent product of binary cones. It retains the whole core and all low-commutator ends.

The multiplier \(b\) vanishes in a neighborhood of the artificial boundary of (19). Equations (14)--(18) put \(bR_H(z)f\) in the corresponding operator domain, with no omitted conormal source. If \(e_{\rm v}\) and \(r_{\rm v}\) denote zero extension and restriction, the exact physical equation is

\[
\boxed{
bR_H(z)
=e_{\rm v}(H_{\rm v}^D-z)^{-1}r_{\rm v}\bigl(b+N(z)\bigr).
}
\tag{20}
\]

Every coefficient and transition in this equation is inherited from the single original physical Hamiltonian. The source \(b+N(z)\) is explicit as a full-response map, and its defect from \(b\) is quantified by (17). Equation (20) does not estimate the inverse on the right.

There is also a full-resolvent compression estimate. The support of \(1-b\) is contained in the region of \(J'\). By (7),

\[
\boxed{
\|R_H(z)-bR_H(z)b\|
\le8\mu^{-2}
=2^{-791}\sigma^{-1}p^{-1}
\le2^{-815}p^{-1}.
}
\tag{21}
\]

Both omitted legs are included:
\(R_H-bR_Hb=(1-b)R_H+bR_H(1-b)\).
Possible large pole terms therefore remain in the smooth valley compression; they have not been ruled out by (21).

## Relation to the original coarse chart

Outside the full core, (19) has \(q<3a\), far below the original fixed fast and potential gate thresholds. The original cover can be used there with its fixed-gate derivatives absent. The companion shrinking-valley chart estimate proves the corresponding \(q\)-dependent normal and overlap bounds directly in the original physical coordinates, including the complete inner child where it is required.

The normal cutoff source (17) is now small on the actual response, despite the shrinking width. This removes one concrete source-domain obstruction to using those charts on the retained observation. It does not remove their ordinary shape derivatives. The exact order-one integrated regular-shape current from [regular shape current](su3-regular-shape-current.md) still has to be matched with its binary and correction companions.

The unresolved quantity is the complete response of \(H_{\rm v}^D\), or an equivalent radiation estimate for its actual retained sources, with those coherent regular/binary currents included. Neither the small error in (18) nor coordinate closeness on an overlap supplies that propagation estimate. No physical point branch, continuous branch or ordinary label has been discarded, and the positive-point-spectrum question remains open.
