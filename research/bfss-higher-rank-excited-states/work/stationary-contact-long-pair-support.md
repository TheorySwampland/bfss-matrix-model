# Stationary contact long-pair support

Date: 2026-10-14. Batch: 043. Status: a new exact angular-support identity distinguishing the established double-pair observation from the long-pair branch that can enter the leading binary vacuum channel. A complementary bright source has an explicit nonzero first-order long-pair vertex, in the opposite physical conjugation sign. The derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full.

The actual sector restriction is decisive: [extremal angular selection](extremal-angular-selection.md#angular-and-conjugation-type) already proves that the genuine two-quantum long-pair occupation $P_{002}$ is identically absent in $(\Lambda=(6,6,6,0),C=-1)$, including after full BFSS evolution. Thus no later transfer from the batch-042 $D$ signal can populate that occupation in the original sector. An exit in that sector must use an allowed higher occupation such as $P_{004}$ or another channel. The new bright $P_{002}$ source below changes the physical sign to $C=+1$.

## Simultaneous splitting

At the symmetric regular collinear contact, use the complete Clifford splitting tensor from [the stationary angular calculation](stationary-contact-clifford-angular-symbol.md#collective-factor):

$$
K_{\pm,v}x=\sqrt\lambda\,x\otimes v,
\qquad
K_{\pm,v}^*K_{\pm,w}=\lambda\langle v,w\rangle I,
\qquad \lambda=4/a^3.
\tag{1}
$$

The adjoint identity includes every fast Bose/Fermi decoration and acts identically on the complete Cartan module. Fix the relative phases already used for the two triangle orientations. The long-pair merging vertex is

$$
L_{P,v}(A,B)
=(K_{+,v}^*\otimes I)A+(I\otimes K_{-,v}^*)B.
\tag{2}
$$

For a unit bend direction $u$, define the two orthogonal isometric source columns

$$
J_u^{\pm}C=
\frac1{\sqrt{2\lambda}}
\bigl((K_{+,u}\otimes I)C,
\ \pm(I\otimes K_{-,u})C\bigr).
\tag{3}
$$

Equation (1) gives the full operator identities

$$
\boxed{
L_{P,v}J_w^-=0,
\qquad
L_{P,v}J_w^+=\sqrt{2\lambda}\langle v,w\rangle I,
\qquad
(J_u^+)^*J_u^-=0.
}
\tag{4}
$$

These hold for every pair of normal vectors $v,w$. In particular, the first identity is stronger than darkness only in the actual bend direction. Its proof is the cancellation of two equal scalar Gram operators, with no restriction to a selected bosonic row.

## Dark angular zero

Let $C(\omega)$ be any smooth angular coefficient in the original long-pair coefficient space and put $T_-(\omega)=J_\omega^-C(\omega)$. Equation (4) implies

$$
L_{P,v}T_-(\omega)=0
\quad\text{for every }v,\omega.
\tag{5}
$$

Consequently the regular fixed-energy Herglotz field satisfies the exact frozen-contact identity

$$
\boxed{
L_{P,q}\int_{S^7}e^{i\nu q\cdot\omega/h}
T_-(\omega)\,d\omega=0.
}
\tag{6}
$$

This follows pointwise under the integral, without a radial-energy derivative. Differentiating (5) also gives

$$
A_P(u):=\sum_{i\perp u}
L_{P,i}\nabla_{S,i}(J_\omega^-C(\omega))\big|_{\omega=u}=0.
\tag{7}
$$

Thus the angular mechanism responsible for the nonzero double-pair coefficient in batch 042 has zero long-pair component. The previously established [complete long-pair ray cancellation](complete-dark-contact-coefficient.md) is a separate value-symbol identity. Equation (7) adds its missing angular comparison; it does not compute higher stationary orders or all off-center contact symbols.

The contrast with the double-pair vertex is explicit:

$$
L_{D,v}J_u^-
=\sqrt{\frac\lambda2}
\bigl(|u_+v_-\rangle-|v_+u_-\rangle\bigr)
\tag{8}
$$

on the relative fast factors, with the collective and Cartan factors retained. This is nonzero for $v\perp u$. The batch-042 Cartan angular observation therefore cannot be relabeled as a long-pair observation.

## Bright long-pair direction

For the complementary column in (3), the actual mass-normalized first vertex along the central scalar trajectory $q(t)=\nu t u+O(t^3)$ is

$$
C_{PT}(t)J_u^+
=\sqrt{2\chi\lambda}\,\nu t\,I+O(t^2),
\qquad \chi=\frac32.
\tag{9}
$$

The long-pair gap has the opposite sign from the double-pair gap:

$$
V_P-V_T=-\alpha\nu^2t^2+O(t^4),
\qquad \alpha=\frac3{2a}.
\tag{10}
$$

Writing $\kappa=\alpha\nu^2>0$, the complete cubic moment is

$$
\int_{\mathbb R}t\,e^{-i\kappa t^3/(3h)}\,dt
=-i\,3^{1/6}\Gamma(2/3)\,h^{2/3}\kappa^{-2/3}.
\tag{11}
$$

The positive-flux Born factor $-i$ consequently gives the nonzero central coefficient

$$
\boxed{
\mathsf K_{P,+}
=-3^{1/6}\Gamma(2/3)
\sqrt{2\chi\lambda}\,\nu\kappa^{-2/3}I.
}
\tag{12}
$$

The [bright source family](stationary-bright-source-family.md) supplies the exact ordinary-type, normalizer and conjugation lift of $J^+$. On the extremal $\sigma=(6,0,0)$ row of $\Lambda=(6,6,6,0)$, it has physical sign $+1$ and requires an even scalar shape profile. The [bright stationary passage](stationary-bright-long-pair-passage.md) then establishes the actual $h^{2/3}\mathsf K_{P,+}+O(h^{3/4})$ Poisson observation, preserved by the exact local stationary correction. Formula (12) by itself is a contact-symbol calculation, not a radiation amplitude.

## Binary consequence

For the designated long-root child, $P=(0,0,2)$ places the two short, cross-block roots in their vacuum. The leading regular-to-binary identification can therefore retain the long-root excitation as an internal child state. In contrast, $D=(2,2,0)$ retains excited cross-block roots and has zero projection onto that leading binary vacuum component. Physical virtual dressing and later interactions must be computed if they are to change this support.

The principal scalar potentials make the distinction concrete. At shape coordinate $C_{\rm sh}=0$ and $r=|q|$,

$$
V_P=2\sqrt2R,
\qquad
V_T=\sqrt2\bigl(R+\sqrt{R^2+3r^2}\bigr),
\qquad
V_D=2\sqrt2\sqrt{R^2+3r^2}.
\tag{13}
$$

The long-pair branch has a free leading outer variable. At fixed energy the other two potentials bound the outer radius; in particular $V_D\ge2\sqrt6r$. This does not prove that a physical double-pair component never radiates. In the original negative-sign sector, a later transition must respect the exact $P_{002}$ exclusion, so the next single-root candidate is $P_{004}$. The alternative bright source gives an allowed $P_{002}$ direction in the positive-sign sector.

The [stationary higher-pair transfer](stationary-higher-pair-transfer.md) now evaluates an allowed secondary $D\to P_{004}$ row on the actual dark contact coefficient $\mathcal R_C$. Its complete two-order tensor has squared norm $320\lambda/s^8$ and remains nonzero after the actual large-speed planar internal transport. Its proposed composed $h^{13/3}$ stationary order still requires a two-stage remainder and detector estimate; it is not an established physical radiation law.

The new identities (4)--(7) locate the two-quantum restriction in the actual contact tensor. The bright coefficient (12) and the allowed higher-pair tensor give two concrete continuation routes with their respective physical sectors. Neither proves that a prepared incoming coefficient occurs in the image of the global core matching kernel.
