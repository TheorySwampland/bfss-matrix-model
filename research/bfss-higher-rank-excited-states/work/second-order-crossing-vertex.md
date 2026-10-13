# Second-order crossing vertex

Date: 2026-10-14. Status: an exact selected order-$h^2$ coefficient in a specified oscillator frame and canonical off-resonant dressing. It gives nonzero long-pair output from part of the complete decorated derivative kernel, including a nonzero source in each equal-spacing matched class of the frozen Yukawa model. It is not an invariant passage coefficient or a radiation estimate. The unit [ENTRY](../ENTRY.md) was reread in full; no review of the accepted subprincipal expansion is undertaken.

## Result

Use the fixed-$e$ spectral slice at

$$
c_1=-e,\qquad c_2=z\eta,\qquad c_3=e,
\qquad |\eta|=1,\quad \eta\perp e,
\qquad \dot z(0)=\nu.
\tag{1}
$$

The irrelevant common center and its velocity can be subtracted. Thus $a=b=1$, $s=2$, and the common fast energy of the main crossing cluster is $4$. Take the instantaneous rootwise oscillator frame and remove its order-$h$ coupling to the complementary fast energies by the off-diagonal normal form specified below. Denote its order-$h^2$ matrix by $H_2^{\mathrm{eff}}$.

Let $K_\pm=K_{\pm,\eta}$ be the actual splitting derivative from [the decorated vertex](decorated-crossing-kernel.md#actual-vertex), and write

$$
\psi_C=\bigl((K_+\widehat\otimes I)C,
 -(I\widehat\otimes K_-)C\bigr),
\qquad \|\psi_C\|^2=8\|C\|^2.
\tag{2}
$$

Every such vector lies in the complete central-ray derivative kernel. In the following selected identity, $C$ has two bosonic long-root polarizations and an arbitrary Cartan Clifford coefficient:

$$
C\in U_{+,B}\otimes U_{-,B}\otimes\mathcal F_C,
\qquad p_\eta=|\eta\rangle\langle\eta|.
$$

Let $\Pi_{P,BB}$ project onto the pure-bosonic long-pair output, retaining all of $\mathcal F_C$. Then

$$
\boxed{
\Pi_{P,BB}H_2^{\mathrm{eff}}\psi_C
=\frac{i\nu}{4}
\bigl(p_\eta\otimes I-I\otimes p_\eta\bigr)C.
}
\tag{3}
$$

The tensor identity on the Cartan module is implicit. Other output components are not asserted to vanish. For a unit $f\perp\eta$ and a unit Cartan vector $\sigma$, take $C=\eta\otimes f\otimes\sigma$. The normalized source and target have the exact selected matrix element

$$
\boxed{
\left\langle C,H_2^{\mathrm{eff}}\frac{\psi_C}{\sqrt8}\right\rangle
=\frac{i\nu}{8\sqrt2}.
}
\tag{4}
$$

The map in (3) has fast rank $14$ on the $64$-dimensional bosonic $C$ space. Its fast kernel has dimension $50$. Consequently this is a concrete breaking of the frozen auxiliary cancellation, not a uniform observation of every decorated dark polarization.

The Cartan vector in (4) can be chosen inside any one of the three matched classes of [the factorized frozen model](factorized-crossing-channel.md#cyclic-reduction). Thus none of those three entire frozen invariant subspaces remains invariant after this actual selected coefficient is added. This statement still leaves possible smaller kernels and says nothing about the surviving oscillatory passage coefficient.

The subsequent [dark contact calculation](long-pair-dark-contact-coefficient.md) computes the required cubic first-order jet in this same convention. Its divided coupling cancels the selected second-order term in the endpoint-renormalized ray coefficient for every bosonic $C$ above, including (4). Thus this nonzero matrix entry supplies no surviving selected order-$h^{4/3}$ passage amplitude.

## Convention

Keep every neutral occupation at fast energy $E=4$, including the accidental equal-spacing occupations. In a neighborhood use the corresponding constant occupation-label projection $P$ in the instantaneous oscillator frame, with $Q=1-P$. Only a finite collection of intermediate occupations is needed below. Set

$$
R=Q(H_f-4)^{-1}Q.
\tag{5}
$$

The slow scalar kinetic symbol shifts all fast energies equally and cancels from this denominator. Write the local Weyl symbol as $H_0+hH_1+h^2H_2+\cdots$. At the event,

$$
H_1=Y+B,\qquad B=-i\nu\mathcal A_z,
\tag{6}
$$

where $\mathcal A_z$ is the full skew-Hermitian oscillator-frame connection, including its off-energy entries. Its compression to each occupation is zero. In this fixed-$e$ frame the bosonic oscillator changes only at order $z^2$; hence $\mathcal A_z$ at $z=0$ consists of the short-root fermionic particle–hole pair terms. The long-root direction and frequency are constant. Equation (6) uses [the actual collinear generator](collinear-internal-transport.md), while retaining the off-energy connection that was irrelevant to its order-$h$ resonant compression.

Choose the first normal-form generator $S$ skew Hermitian, with $PSP=QSQ=0$, to solve $[H_0,S]=-H_{1,\mathrm{off}}$. The resonant second coefficient at the event is

$$
\boxed{
H_2^{\mathrm{eff}}=PH_2P-PH_1RH_1P.
}
\tag{7}
$$

For completeness, Weyl conjugation contributes the additional formal term

$$
\frac1{2i}\bigl(\{H_0,S\}-\{S,H_0\}\bigr),
\qquad \{a,b\}=a_\xi b_c-a_c b_\xi.
\tag{8}
$$

It is off diagonal for the constant $P$ and block-diagonal $H_0$, so its $PP$ compression is zero. This remains true when a derivative of an off-energy cubic coefficient is nonzero even though that coefficient vanishes at the event. Derivatives in the Weyl commutator of $hH_1$ with $hS$ first enter at order $h^3$. Equations (5)–(8) fix the dressing convention; an order-$h$ unitary inside $P$ is excluded from that convention.

## Direct coefficient

The source is `fast:gauge-momentum` and `fast:density` in [the adopted exact slice](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), with authority as recorded in [input/README](../input/README.md). At collinearity the leading eliminated longitudinal momentum is zero. Its remaining terms have the form

$$
h\bigl(G_{\mathrm{orb}}+G_{\mathrm{slow}}+G_{\mathrm{spin}}\bigr),
\tag{9}
$$

with respective fast bosonic degrees $2,1,0$. Here $G_{\mathrm{orb}}$ contains $[t,p_t]$, $G_{\mathrm{slow}}$ contains $[t,\xi]$, and $G_{\mathrm{spin}}$ is quadratic in Clifford variables. Their square contributes to $H_2$.

For a pure-bosonic long excitation splitting into two pure-bosonic short excitations, the necessary three-root change and odd bosonic parity leave only the orbital–slow cross term. The quartic potential, orbital square, slow square, density correction, and connection-square terms have even bosonic parity. The orbital–spin cross term has degree two, while the slow–spin term has degree one and cannot make this pure-bosonic three-root change. Ordering and density derivatives have insufficient fast degree as well.

The already extracted cubic-fast coefficient in [triangle–pair transition, equation (24)](triangle-pair-transition.md#smaller-contact-term), specialized to (1) and Hermitian conjugated to the splitting direction, is therefore the complete selected direct block

$$
\boxed{
(Q_{BB}^{\mathrm{dir}}w)_{ij}
=\frac{3i\nu}{4}(\eta_iw_j+\eta_jw_i).
}
\tag{10}
$$

The two charge orientations have the same coefficient. One can see its sign without assigning a conjugation rule to oriented states: reverse all color arrows by transposing the coordinate and momentum matrices while keeping their creation/annihilation momentum signs. Both the orbital commutator and the slow commutator change sign under this operation. The signed color denominator also changes sign, so their reduced Gauss matrices both become their original transposes. The trace of their product is unchanged.

The direct block from a long boson to two short fermions is zero:

$$
Q_{FF}^{\mathrm{dir}}=0.
\tag{11}
$$

The only direct square term with its required one-boson change is slow–spin. Its bosonic factor must be on the long root, whose transverse slow momentum difference is $\xi_1-\xi_3=0$. All other terms have the wrong boson parity or degree. These support arguments concern precisely the two blocks used in (3), not the entire matrix $H_2$.

## Virtual coefficient

The selected pure-bosonic triangle-to-pair matrix itself has no virtual correction in (7). Two Yukawa insertions or two Berry insertions have even bosonic parity. A Cartan–root Yukawa insertion together with Berry changes fast fermion parity. A three-root Yukawa insertion with bosonic Berry leaves unmatched fermions; with fermionic Berry it has insufficient bosonic support to change all three pure-bosonic root occupations. Thus equation (24) of the earlier note is complete for that particular canonical dressed matrix.

The decorated source in (2) also contains two-fast-fermion components, and its virtual correction cannot be omitted. Let $U_B(z)$ be a long-boson state and $W_{FF}(z)$ a two-short-fermion state in the instantaneous frame. The fast-linear Yukawa multiplier $Y$ has no explicit $z$ dependence in the fixed-$e$ slice. Its resonant first derivative is

$$
K_{FF}=\left(Y\mathcal A_z-\mathcal A_zY\right)_{W_{FF},U_B}.
\tag{12}
$$

The second term in (12) is zero. At the event, $W_{FF}'$ has zero bosons: the transverse boson frame and oscillator frequencies have zero first derivative. In contrast, $YU_B$ has no zero-boson component. Its possible removal of the long boson would create two same-chirality short fermions, forbidden by the collinear Yukawa selection rule. Hence

$$
K_{FF}=(Y\mathcal A_z)_{W_{FF},U_B}.
\tag{13}
$$

Every intermediate state contributing to (13) is obtained by adding a fermionic particle–hole pair on one short root to $U_B$. At unit spacing it has energy $E+2$, so the reduced inverse in (5) is exactly $1/2$ on these intermediates. Equations (6)–(7) then give

$$
\boxed{
Q_{FF}^{\mathrm{eff}}
=-\left(YRB+BRY\right)_{W_{FF},U_B}
=\frac{i\nu}{2}K_{FF}.
}
\tag{14}
$$

The reverse ordering $BRY$ vanishes by the same boson-support argument as the second term of (12). The other virtual products have even bosonic parity. Thus (14) exhausts this selected block.

These intermediate particle–hole states can involve opposite orientation chains. Their return removes the opposite short excitation and leaves the bosonic long spectator unchanged. There is no extra spectator contribution to the selected output: the unique Yukawa insertion must create the missing long boson on merging, and the Berry insertion has no bosonic factor. A Cartan–root Yukawa insertion cannot perform that root change. This proves that the one-factor computation applies to the neutral tensor state (2), retaining arbitrary Cartan entanglement.

## Contraction

At unit spacing the actual splitting blocks for a bosonic long polarization $w$ are

$$
\begin{aligned}
(K_{BB}w)_{ij}
&=\frac12\left[-\delta_{ij}(\eta\cdot w)
+2\eta_iw_j+2\eta_jw_i\right],\\
K_{FF}w&=-\frac12\gamma^{\eta,w_\perp},
\qquad w_\perp=w-(\eta\cdot w)\eta.
\end{aligned}
\tag{15}
$$

The gamma product is restricted to the appropriate real eight-dimensional chirality. Its squared Hilbert–Schmidt norm is $8$ for a unit $w\perp\eta$. In particular,

$$
K_{FF}^*K_{FF}=2(I-p_\eta),
\qquad K^*K=4I.
\tag{16}
$$

Contracting (10) and (15), and then using (14), gives

$$
\begin{aligned}
K_{BB}^*Q_{BB}^{\mathrm{dir}}
&=i\nu\left(\frac32I+\frac34p_\eta\right),\\
K_{FF}^*Q_{FF}^{\mathrm{eff}}
&=i\nu(I-p_\eta),\\
K^*Q^{\mathrm{eff}}\big|_{U_B}
&=i\nu\left(\frac52I-\frac14p_\eta\right).
\end{aligned}
\tag{17}
$$

For example, the first line follows directly from

$$
\sum_i\eta_i(K_{BB}w)_{ik}
=w_k+\tfrac12\eta_k(\eta\cdot w).
$$

Merging uses the adjoint of (17). Apply it to the two summands of (2). The scalar $5I/2$ cancels between orientations, while the two $p_\eta$ terms give (3). Had the virtual term been omitted, the result would instead have coefficient $-3i\nu/4$. It changes both the magnitude and sign of the surviving selected map.

The nonzero eigenspaces of $p_\eta\otimes I-I\otimes p_\eta$ are $\mathbb C\eta\otimes\eta^\perp$ and $\eta^\perp\otimes\mathbb C\eta$, of dimension seven each. Its kernel is $(\mathbb C\eta)^{\otimes2}\oplus(\eta^\perp)^{\otimes2}$, of dimension fifty. This proves the rank statement and shows why the symmetric purely bosonic dark vector, corresponding to $C=\eta\otimes\eta$, still cancels at this order.

## Matched class

In [the frozen cyclic reduction](factorized-crossing-channel.md#cyclic-reduction), the source projections $\Gamma_j$, $j\in\{14,-2,0\}$, are spectral projections of

$$
\Phi=\sum_{A<B<C<D}\phi_{ABCD}\xi_A\xi_B\xi_C\xi_D,
\qquad \xi_A=\zeta_A/\sqrt3.
\tag{18}
$$

The coefficients come from $K^*R_AR_BR_CR_DK=\lambda\phi_{ABCD}I_U$. Therefore (18) acts only on the physical Cartan factor on the long source:

$$
\Gamma_j=I_U\otimes\gamma_j,
\qquad \operatorname{rank}\gamma_j=16,112,128,
\tag{19}
$$

respectively. No source fast–Cartan recoupling is required for this statement.

Choose any nonzero $\sigma$ in $\operatorname{Ran}(\gamma_{j,+}\otimes\gamma_{j,-})$. Then $C=\eta\otimes f\otimes\sigma$ belongs to the matched $(j,j)$ source class. Since the cyclic identification sends $Kx/\sqrt\lambda$ to $x\otimes1$, the vector $\psi_C$ is in its antisymmetric auxiliary subspace. Equation (4) remains nonzero for this $\sigma$. Thus the selected actual second coefficient does break invariance of every one of the three entire matched subspaces established for the frozen order-$h$ model. Neither (3) nor this argument removes its remaining polarization kernel or computes the full higher-order invariant subspace.

## Passage qualification

The coefficient in (3) is fixed by the stated off-resonant dressing convention. A further unitary $e^{hT}$ acting inside the main long-pair, triangle, and double-pair block, with no entries to the accidental occupations, changes the order-$h^2$ coefficient at the quadratic-contact point by

$$
\Delta H_2=[Y_{\mathrm{res}},T]-iX_\lambda T,
\tag{20}
$$

where $X_\lambda$ is the common principal Hamiltonian flow of those main occupations there. Their principal energies and first derivatives agree at the contact; this assertion is not needed for the accidental occupations. Even if $T$ vanishes at the event, its first derivative can change (3). The same transformation changes the higher time jet of the order-$h$ interoccupation coefficient. Hence (3) cannot be read as an invariant isolated $h^{4/3}$ passage amplitude.

For the precise endpoint-renormalized combination of the constant $H_2$ term with cubic coupling and phase jets, see [renormalized dark passage](renormalized-dark-passage.md). Bare endpoint mixing of order $h$ is larger than that candidate passage order. Retained endpoint dressing, geometric jets, spatial packet terms, and multiple-transition paths must be handled together before making a propagation claim. The present result supplies a missing actual coefficient for that calculation; it does not replace it.
