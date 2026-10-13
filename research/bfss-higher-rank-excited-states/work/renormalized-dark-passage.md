# Renormalized dark passage

Date: 2026-10-14. Status: a finite-matrix quadratic-contact transport theorem through the first order at which a constant second-order Hamiltonian coefficient can contribute on a derivative-dark source. It keeps the required endpoint dressing and identifies a frame-invariant coefficient. It does not by itself compute the corresponding coefficient for the full BFSS PDE. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full on continuing the exploration.

## Contact coefficient

Consider a smooth finite-dimensional Hermitian evolution

$$
ih\dot u=(\Lambda(t)+hC(t)+h^2B(t)+O(h^3))u,
\qquad \Lambda(t)=\bigoplus_j\lambda_j(t)I_j.
\tag{1}
$$

The uniformly bounded remainder and a fixed number of its derivatives are understood on a fixed interval about zero. Exact within-block order-$h$ transport has already been conjugated out; thus $C_{jj}=0$. All retained principal blocks meet at zero, every outgoing source gap is quadratic, and every cross coefficient vanishes there:

$$
\delta_j(t):=\lambda_j(t)-\lambda_k(t)
=\kappa_jt^2+\mu_jt^3+O(t^4),
\qquad \kappa_j\ne0,\qquad C(0)=0.
\tag{2}
$$

Let $\Pi$ be the orthogonal projection in the source block $k$ onto the common kernel of $\dot C_{jk}(0)$, $j\ne k$. Then

$$
C_{jk}(t)\Pi=A_{2,j}t^2+A_{3,j}t^3+O(t^4),
\tag{3}
$$

where $A_{2,j}$ and $A_{3,j}$ map this fixed source space into block $j$. Define

$$
F_j(t)=\frac{C_{jk}(t)\Pi}{\delta_j(t)}.
\tag{4}
$$

The quotient extends smoothly through zero by (2)–(3). Its contact value and derivative are

$$
F_j(0)=\frac{A_{2,j}}{\kappa_j},
\qquad
\dot F_j(0)=\frac{A_{3,j}}{\kappa_j}
-\frac{\mu_j A_{2,j}}{\kappa_j^2}.
\tag{5}
$$

The coefficient relevant to the dressed outgoing amplitude is

$$
\boxed{
\mathcal R_j=\dot F_j(0)-iB_{jk}(0)\Pi
=\frac{A_{3,j}}{\kappa_j}
-\frac{\mu_j A_{2,j}}{\kappa_j^2}
-iB_{jk}(0)\Pi.
}
\tag{6}
$$

A nonzero $B_{jk}(0)\Pi$ alone does not prove $\mathcal R_j\ne0$. The cubic jet of the first-order coefficient and the cubic jet of the principal gap contribute at the same scale.

## Endpoint term

First consider one projected Born integral in the original internal interaction frame. Write $\Phi_j(t)=\int_0^t\delta_j(s)ds$. Using (4), integration by parts gives the exact identity

$$
\begin{aligned}
&-i\int_{-\rho}^{\rho}e^{i\Phi_j(t)/h}
[C_{jk}(t)\Pi+hB_{jk}(t)\Pi]dt\\
&\quad=-h\left[e^{i\Phi_j(t)/h}F_j(t)\right]_{-\rho}^{\rho}
+h\int_{-\rho}^{\rho}e^{i\Phi_j(t)/h}
[\dot F_j(t)-iB_{jk}(t)\Pi]dt.
\end{aligned}
\tag{7}
$$

The first term is generically of order $h$. It is larger than the contact contribution of order $h^{4/3}$. Discarding it while retaining the smaller term is not an approximation of the bare finite-interval passage. It must be retained in the physical endpoint matching, or explicitly subtracted in a defined observable.

The remaining integral has constant contact amplitude $\mathcal R_j$. Let

$$
c_0=3^{-1/6}\Gamma(1/3),\qquad \rho=h^{3/10}.
$$

The constant-amplitude cubic integral and elementary error estimates give

$$
\boxed{
 h\int_{-\rho}^{\rho}e^{i\Phi_j(t)/h}
[\dot F_j(t)-iB_{jk}(t)\Pi]dt
=c_0|\kappa_j|^{-1/3}h^{4/3}\mathcal R_j
+O(h^{7/5}).
}
\tag{8}
$$

Indeed, varying the smooth amplitude costs $O(h\rho^2)$, replacing $\Phi_j$ by $\kappa_jt^3/3$ costs $O(\rho^5)$, and the canonical tails cost $O(h^2/\rho^2)$. Their powers at the chosen interval are $8/5$, $3/2$, and $7/5$. The nonzero constant $c_0$ is the same as in [the transverse packet calculation](transverse-crossing-wavepacket.md#integral-and-remainder).

Equivalently, changing variable to the cubic normal coordinate $\tau=(3\Phi_j(t)/\kappa_j)^{1/3}$ changes the cubic amplitude coefficient to $A_{3,j}-(\mu_j/\kappa_j)A_{2,j}$. The quadratic amplitude has zero full-line stationary coefficient. Equation (7) is preferable for a finite interval because it also displays its nonzero boundary term.

## Dressed evolution

The coefficient in (8) can be obtained from an actual finite-dimensional unitary evolution, rather than only by subtracting a Born boundary term. Define a smooth anti-Hermitian matrix $S(t)$ by

$$
S_{jk}(t)\Pi=-F_j(t),\qquad
S_{kj}(t)=-S_{jk}(t)^*,\qquad j\ne k,
\tag{9}
$$

with $S_{jk}$ zero on the source complement, all other blocks zero, and $S_{kk}=0$. Put $T_h(t)=e^{hS(t)}$ and $u=T_hv$. The transformed Hermitian generator is

$$
\begin{aligned}
H'_h&=T_h^*H_hT_h-ihT_h^*\dot T_h\\
&=\Lambda+hC'+h^2B'+O(h^3),\\
C'&=C+[\Lambda,S],\\
B'&=B+[C,S]+\tfrac12[[\Lambda,S],S]-i\dot S.
\end{aligned}
\tag{10}
$$

Its first-order coefficient annihilates the complete chosen source space for every nearby time:

$$
C'(t)\Pi=0.
\tag{11}
$$

This includes the source block, since $C'_{kk}=0$. The divided gaps in (9) cause no singularity precisely because the source derivative is dark. The same division is generally singular on its complementary bright space and is not used there.

At zero, all principal values coincide and $C(0)=0$. Consequently

$$
B'_{jk}(0)\Pi=B_{jk}(0)\Pi+i\dot F_j(0),
\qquad -iB'_{jk}(0)\Pi=\mathcal R_j.
\tag{12}
$$

Let $D_\Lambda(t,s)$ denote the exact block-diagonal principal phase propagation. Prepare $v(-\rho)=D_\Lambda(-\rho,0)a$ for $a\in\operatorname{Ran}\Pi$, and observe the target in its principal reference frame at zero. In that interaction frame the off-source first action is $O(h)$ by (11); the complete interaction generator is uniformly bounded. The second Duhamel remainder is therefore $O(h\rho^2)$, while the $O(h^3)$ Hamiltonian remainder contributes $O(h^2\rho)$. The order-$h^2$ source-block term can change the source component at order $h\rho$, but its first Born contribution does not enter any distinct target block, and its later influence is included in this remainder.

Using (8) for $B'_{jk}$ proves the actual dressed evolution law

$$
\boxed{
P_jD_\Lambda(0,\rho)U'_h(\rho,-\rho)
D_\Lambda(-\rho,0)a
=c_0|\kappa_j|^{-1/3}h^{4/3}\mathcal R_ja
+O(h^{7/5})\|a\|,
\quad j\ne k.
}
\tag{13}
$$

Here $\mathcal R_j$ acts on $a$ through the source restriction in (6). In the original variables the preparation is $T_h(-\rho)D_\Lambda(-\rho,0)a$ and the outgoing extraction includes $T_h(\rho)^*$. These two order-$h$ factors are part of the theorem. Removing them restores endpoint effects larger than the asserted amplitude.

For a unit source with $\mathcal R_ja\ne0$, its dressed target probability is

$$
c_0^2|\kappa_j|^{-2/3}h^{8/3}\|\mathcal R_ja\|^2
+O(h^{41/15}).
\tag{14}
$$

No claim is made that the chosen dressed measurement already agrees with a physically asymptotic radiation measurement.

## Frame invariance

For another smooth anti-Hermitian order-$h$ frame change $e^{hR(t)}$, the first-order coefficient changes by $[\Lambda,R]$. On the chosen source,

$$
A_{2,j}\mapsto A_{2,j}+\kappa_j R_{jk}(0)\Pi,
$$

$$
A_{3,j}\mapsto A_{3,j}
+\kappa_j\dot R_{jk}(0)\Pi+\mu_jR_{jk}(0)\Pi.
\tag{15}
$$

Thus $\dot F_j(0)$ changes by $\dot R_{jk}(0)\Pi$. At the common contact, (10) gives

$$
B_{jk}(0)\Pi\mapsto B_{jk}(0)\Pi-i\dot R_{jk}(0)\Pi.
\tag{16}
$$

The changes cancel in (6). This proves invariance of the contact coefficient in the already fixed internal interaction frame, with the corresponding endpoint convention. In a frame retaining within-block Yukawa and Berry transport, ordinary derivatives are replaced by the compatible covariant transport derivatives, as in [collinear internal transport](collinear-internal-transport.md#covariant-jet). Discarding those terms would destroy this invariance.

## BFSS use and limit

The selected actual second-order entry in [the second-order vertex calculation](second-order-crossing-vertex.md) is an input to $B_{jk}(0)$, not the whole quantity (6). Its cancellation or survival requires the first-order cubic transport jet and the principal gap jet in the same convention. The [selected bosonic contact calculation](long-pair-dark-contact-coefficient.md) now evaluates both terms and finds exact cancellation in that source/output family. It does not determine the complete BFSS matrix. The [second-order dressing construction](second-order-band-dressing.md) and [interior local virtual comparison](local-virtual-band-coefficient.md) address the separate precision needed to compare an effective generator with actual regular-tube dynamics; explicit endpoint dressing remains necessary there as well.

Equation (13) is a finite-matrix time-dependent transport result. A BFSS packet has transverse and tangential position and momentum fluctuations, and its spatial Taylor jets can contribute at comparable or larger orders. The preceding $h^{5/6}$ law shows that these cannot be replaced by evaluation on one scalar ray. A PDE extension must retain them, the full resonant fiber, virtual complements and any relevant multiple-transition paths. The present theorem neither supplies that extension nor establishes a nonzero long-pair passage for BFSS.

Its practical conclusion is narrower and concrete: a constant second-order vertex and a cubic first-order jet are not separately passage invariants. Their combination (6), together with matched endpoints, is the quantity a scalar-ray calculation must evaluate before claiming a nonzero $h^{4/3}$ contribution.

The subsequent [next-contact theorem](next-dark-passage-coefficient.md) treats the case in which this complete contact coefficient vanishes. After exact division of all outgoing dark columns, its finite-evolution amplitude is $h^{5/3}$ times the source-covariant slope $\partial_t(E_{PT}J+A_{PT}\eta)(0)$, with $O(h^{7/4})$ remainder on the stated window. The actual symmetric BFSS matrix remains uncomputed; the theorem also records how a different order-$h$ physical source preparation can cancel that slope.
