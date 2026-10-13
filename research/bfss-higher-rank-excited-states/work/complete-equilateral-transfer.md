# Complete equilateral transfer

Date: 2026-10-14. Batch: 033. Status: a complete selected two-transfer row, including its previously missing fermionic input, and a nonzero leading contraction with the actual transported contact output. The local crossing geometry and its transverse packet phase are also determined. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full. No unchanged certificate was rerun.

The result strengthens [higher-pair crossing](higher-pair-crossing.md): its bosonic input overlap was insufficient to determine the complete row. The additional fermionic term changes the first inverse-speed power from $v^{-3}$ to $v^{-1}$ and does not cancel. The packet formula below is a prepared local matrix-model coefficient; the necessary high-order comparison with the actual BFSS evolution is stated separately.

Batch 034 continuation: [higher-pair local comparison](higher-pair-local-comparison.md) now supplies an actual fourth-order physical reconstruction, normalized equilateral Weyl packet and prepared local amplitude $h^3+O(h^{7/2})$ from the coefficient below. The full earlier contact history and asymptotic emission remain open.

## Complete row

Use the center plane, horizontal frames, scalar phases and off-energy-only canonical convention of [equilateral pair transfer](equilateral-pair-transfer.md). At the equilateral point all root lengths are $s$. Let $z$ be the unit highest null vector perpendicular to the center plane, and write

$$
a_i=B_{i,z}^\dagger B_{-i,u}^\dagger\Omega,
\qquad b_i=B_{i,u}^\dagger B_{-i,z}^\dagger\Omega,
\qquad i=12,23,13.
\tag{1}
$$

Here $u$ on a root denotes its horizontally continued positive in-plane transverse mode. The two vectors are orthonormal. If $U_i,U_{-i}$ are the corresponding real fast spin frames, define the normalized fermionic vector

$$
\chi_i(z)=\frac1{\sqrt8}\sum_{\mu,\nu}
[U_i^t\gamma(z)U_{-i}]_{\mu\nu}
F_{i,\mu}^\dagger F_{-i,\nu}^\dagger\Omega.
\tag{2}
$$

The positive root is ordered first. Its norm is one, also for the unit complex null polarization $z$. The even pair space has exactly three copies of the $\operatorname{Spin}(7)$ vector: the two mixed bosonic copies in (1) and the unique vector in the fermion–fermion product. The other even pair representations cannot contribute to a vector target; odd pairs have the wrong fast parity for a Cartan-independent transfer.

Put $T_i=\Pi_{13}H_2^{\mathrm{eff}}\Pi_i$ for pair transfer, understood as its normal-ordered quartic tensor and lifted with spectators. Its complete row into the two mixed bosonic target copies is

$$
\boxed{
T_i\big|_{\{a_i,b_i,\chi_i\}\to\{a_{13},b_{13}\}}
=\frac1{s^2}
\begin{pmatrix}
-3/2&1/2&\epsilon_i\sqrt6/2\\
1/2&-3/2&\epsilon_i\sqrt6/2
\end{pmatrix},
\qquad \epsilon_{12}=1,\quad\epsilon_{23}=-1.
}
\tag{3}
$$

The identity on the full Cartan module is implicit. The first two columns are the accepted bosonic tensor. The last column is derived below. The opposite signs refer to the same positive-$u$, horizontal spin convention; they must not be replaced by equal signs.

As in the previous note, let

$$
d=\frac{a_{12}a_{23}-b_{12}b_{23}}{\sqrt2}\otimes c_4,
\qquad
p=\frac{a_{13}^2-b_{13}^2}{2\sqrt2}\otimes c_4,
\tag{4}
$$

where $c_4$ is the normalized Cartan highest coefficient. Define one additional normalized input coefficient

$$
\boxed{
e=\frac{(a_{12}-b_{12})\chi_{23}
-\chi_{12}(a_{23}-b_{23})}{2}\otimes c_4.
}
\tag{5}
$$

The two summands are orthogonal, each has norm squared two, and $e\perp d$. Both $d$ and $e$ have fast type $(2,0,0)$ and the same compensated sign; after tensoring with $c_4$ they have the required highest type $(6,0,0)$.

Let $D=(2,2,0)$, $M_1=(0,2,2)$, $M_2=(2,0,2)$ and $P_4=(0,0,4)$. The complete selected row on the entire decorated $D$ fiber is

$$
\boxed{
\langle p,
(B_{P_4M_1}B_{M_1D}+B_{P_4M_2}B_{M_2D})\,\cdot\,\rangle
=\frac8{s^4}\langle d+\sqrt3e,\,\cdot\,\rangle.
}
\tag{6}
$$

In particular its norm is $16/s^4$, and its restriction to $d$ is the previous $8/s^4$ value. Equation (6) is a complete selected row, not a claim that the rest of the six-occupation matrix has been computed.

## Fermionic column

The exact three-root Yukawa term, in the color and Clifford ordering fixed by [triangle–pair transition](triangle-pair-transition.md), can be written

$$
Y_3=\sum_{a,b,c\ {\rm distinct}}
 t_{ab,r}\theta_{bc}^t\gamma^r\theta_{ca}.
\tag{7}
$$

For the two target bosons its relevant terms are

$$
\frac1{\sqrt{2s}}B_{13,f}^\dagger
\theta_{32}^t\gamma(f)\theta_{21},
\qquad
\frac1{\sqrt{2s}}B_{31,u}^\dagger
\theta_{12}^t\gamma(u)\theta_{23}.
\tag{8}
$$

Both contain a target root-$13$ coordinate. Since this root is aligned with the slice axis, $(p_0)_{13}=0$, so the order-$h$ orbital-momentum–Gauss-spin cross term adds nothing to (8).

Start with $F_{12}^\dagger(v)F_{21}^\dagger(w)\Omega$. After the first vertex there is one target boson, the surviving source fermion and one fermion on root $23$ or $32$. Its energy is $3s$, hence its reduced denominator relative to the pair energy is $s$. The two orders have opposite CAR signs and give the spin matrix

$$
-\frac1{2s^2}U_{12}^t\gamma(f)
(P_{32}-P_{23})\gamma(u)U_{21}
=\frac1{2s^2}U_{12}^t\gamma(f)
\gamma(n_{23})\gamma(u)U_{21}.
\tag{9}
$$

Here $P_j=(1+\gamma(n_j))/2$ and $n_{-j}=-n_j$. For a source on $23$, the same ordered calculation instead gives

$$
\frac1{2s^2}U_{23}^t\gamma(f)
\gamma(n_{12})\gamma(u)U_{32}.
\tag{10}
$$

At the equilateral point

$$
n_{12}=-\tfrac12 e-\tfrac{\sqrt3}{2}u,
\qquad
n_{23}=-\tfrac12 e+\tfrac{\sqrt3}{2}u.
\tag{11}
$$

The factor $\gamma(f)\gamma(e)\gamma(u)$ commutes with the source root chirality, so it has zero matrix between its opposite chiralities. Only the $u$ component of the middle root direction survives in (9)–(10). Interchanging $f,u$ in the target gives the same surviving matrix. Consequently the two rows are both

$$
\frac{\epsilon_i\sqrt3}{4s^2}
U_i^t\gamma(f)U_{-i}.
\tag{12}
$$

Its contraction with (2), whose squared matrix norm is eight, is $\epsilon_i\sqrt6/(2s^2)$. This proves the last column of (3).

This coefficient is complete in the stated convention. A direct orbital–spin quartic would have to place both annihilated source fermions, of opposite charges on the same root, in a single off-diagonal Gauss-spin bilinear. Their total charge is zero, so that bilinear does not exist. The potential and orbital square carry no fermions, and the spin square supplies no target bosons. A bosonic cubic paired with one Yukawa vertex cannot remove an opposite-root source fermion pair: the three-root Yukawa has two different root supports. Two Cartan–root vertices cannot move the pair to a different root. These facts leave only the two three-root Yukawa orders in (9).

The static connection square would need a mixed bosonic pair from a first derivative of the root-$13$ vacuum. That derivative creates only a trace pair, as shown in the existing coefficient note. The mixed slow–fast correction vanishes for the same reason or because $(p_0)_{13}=0$. Momentum-contracted frame terms paired with a Yukawa have insufficient required root support. The first Weyl dressing correction has zero retained block. Thus neither a discarded Cartan expectation value nor an omitted momentum term occurs in (12).

## Completeness of the product

The spectator-lift argument extends to these fermionic columns. The bosonic and three-root Yukawa cubic monomials are even. Their highest supercommutative degree-six symbols cancel in the ordinary commutator with the off-energy cubic normal-form generator, leaving fast degree at most four. Thus the coefficient (3) is the same quartic tensor at every spectator occupation, with the usual bosonic ladder factors and the CAR ordering already fixed.

The endpoint occupation distance from $D$ to $P_4$ is eight. Two such quartic transfers must use every fast factor externally; they cannot annihilate an already-created target quantum or change a Cartan coefficient. Neutrality forces each step to remove an opposite-charge pair on one short root and create one opposite-charge target pair. The only intermediate occupations are $M_1,M_2$, and both newly created target pairs must already be bosonic. Consequently the complete selected row uses precisely the pair multiplicities in (3), even when the incoming $D$ coefficient contains arbitrary fermions and arbitrary Cartan entanglement.

Set $k=-3/(2s^2)$, $l=1/(2s^2)$ and $m_i=\epsilon_i\sqrt6/(2s^2)$. For either order, Bose normalization gives the row

$$
\sqrt2\left[
(k^2-l^2)(a_{12}a_{23}-b_{12}b_{23})^*
+(k-l)m_{23}((a_{12}-b_{12})\chi_{23})^*
+(k-l)m_{12}(\chi_{12}(a_{23}-b_{23}))^*
\right].
\tag{13}
$$

The two equal orders yield (6). The two-fermion-pair input cancels between the $a_{13}^2$ and $b_{13}^2$ target terms; the mixed bosonic–fermionic input does not.

All six neutral total-occupation-four blocks and their decorations remain retained. The other two blocks are $(4,0,0)$ and $(0,4,0)$. Equation (6) uses their absence from this minimal product, not an inverse of their zero gaps.

## Actual contact coefficient

Use exactly the source $\beta(a)=L_{D,u}Y_TJ_uC_0$ and matrices $A,B$ from [actual double-short overlap](actual-double-short-overlap.md). Their normalization is $\|\beta(a)\|^2=24a^{-4}$ and $A(a),B(a)=a^{-1/2}A(1),a^{-1/2}B(1)$. In the eight-family exterior realization of that note, write $P_j=P(e_j)$ and define

$$
C_{ij}=\frac1{\sqrt2}\sum_{(\alpha,\beta)=(1,2),(3,4)}
\left(f_{i,\alpha}^\dagger f_{j,\beta}^\dagger
+f_{j,\alpha}^\dagger f_{i,\beta}^\dagger\right).
\tag{14}
$$

This cross form has norm $\sqrt2$. The negative-root Pin map sends $z$ to $-z$ and fixes $u$. In the existing splitting phase convention this gives

$$
a_{12}=P_2,\quad b_{12}=-P_0,\quad
\chi_{12}=-C_{02}/\sqrt2,
\qquad
a_{23}=P_3,\quad b_{23}=-P_1,\quad
\chi_{23}=-C_{13}/\sqrt2.
\tag{15}
$$

The sign of the fermionic identification follows directly by comparing
$Kz/\sqrt\lambda=(uz+zu)/2+\gamma(z)\gamma(u)/4$
with $P((-e_i+e_j)/\sqrt2)=(P_i+P_j-C_{ij})/2$. Thus no new independent phase choice is inserted into the contact calculation.

For clarity, the new finite contraction is preserved in [its focused certificate](complete_equilateral_transfer.py), using the integer operations already defined in [the contact certificate](actual_double_short_overlap.py) without running that file's guarded main function or its previous tests. Let `pair` denote its unnormalized local two-form, let

$$
\operatorname{cross}(i,j)=
\operatorname{pair}(e_i+e_j)-\operatorname{pair}(e_i)-\operatorname{pair}(e_j),
$$

and form the integer vector

$$
\begin{aligned}
e_{\rm int}={}&-
[\operatorname{pair}(e_2)+\operatorname{pair}(e_0)]
\wedge\operatorname{cross}(1,3)\\
&+\operatorname{cross}(0,2)\wedge
[\operatorname{pair}(e_3)+\operatorname{pair}(e_1)].
\end{aligned}
\tag{16}
$$

Then $e=e_{\rm int}/(4\sqrt2)$, while the previous notation gives $\beta=-i\beta_{\rm int}/8$ and $A,B=iR_{A,B}/\sqrt2$. Direct ordered-bit-mask contraction gives the new integers

$$
\|e_{\rm int}\|^2=32,
\quad \langle d_{\rm int},e_{\rm int}\rangle=0,
\quad
\langle e_{\rm int},R_A\beta_{\rm int}\rangle=0,
\quad
\langle e_{\rm int},R_B\beta_{\rm int}\rangle=-288.
\tag{17}
$$

The last two physical moments have denominator $64$. Hence

$$
\boxed{
\langle e,A\beta(a)\rangle=0,
\qquad
\langle e,B\beta(a)\rangle=-\frac92a^{-5/2}.
}
\tag{18}
$$

In particular the additional row sees a first bend insertion, which the bosonic coefficient $d$ did not see.

The new certificate is run with `uv run --no-project python research/bfss-higher-rank-excited-states/work/complete_equilateral_transfer.py`. It checks exactly the four integers in (17) and prints the moments in (18) at unit spacing. It has no third-party dependency and imports only definitions from the preceding certificate.

Let $U_v$ be the complete internal $D$ transport along the actual symmetric principal trajectory, starting at equal collinear spacing $a$ with bend speed $v$. The exact two-matrix formula and trajectory dependence from [planar double-pair transport](planar-double-pair-transport.md) give

$$
U_v=I-\frac i v
\left[\sqrt2aA+a(\sqrt6-2)B\right]+O(v^{-2}).
\tag{19}
$$

The source has odd fast and odd Cartan parity; $d,e$ have even fast and even Cartan parity. The physical trajectory is analytic in $v^{-2}$ after its time rescaling, and every internal insertion flips both parities. Thus the selected overlap has only odd inverse-speed powers. Equations (18)–(19) prove

$$
\boxed{
\langle d+\sqrt3e,U_v\beta(a)\rangle
=\frac{9i\sqrt3(\sqrt6-2)}{2a^{3/2}v}
+O(v^{-3}).
}
\tag{20}
$$

This is nonzero for sufficiently large fixed $v$. For the normalized input $\widehat\beta=\beta/\|\beta\|$, its leading value is
$i\,[9(\sqrt6-2)/(4\sqrt2)]\sqrt a/v$.
The complete contraction is therefore not inferred from a nonzero projection onto $d$: it is computed on the actual source.

## Crossing geometry

Introduce the in-plane asymmetry $x$ by

$$
c_1=-ae,\qquad c_2=xe+zu,\qquad c_3=ae,
\quad
r_{12}=\sqrt{(a+x)^2+z^2},\quad
r_{23}=\sqrt{(a-x)^2+z^2},\quad s=2a.
\tag{21}
$$

The gaps for the two elementary transfers are

$$
\delta_{12}=2(s-r_{12}),\qquad
\delta_{23}=2(s-r_{23}).
\tag{22}
$$

At $x=0,z=\sqrt3a$, they have independent shape differentials

$$
\boxed{
\mathrm d\delta_{12}=3\,\mathrm da-\mathrm dx-\sqrt3\,\mathrm dz,
\qquad
\mathrm d\delta_{23}=3\,\mathrm da+\mathrm dx-\sqrt3\,\mathrm dz.
}
\tag{23}
$$

The symmetric $D$ trajectory obeys $\ddot a=-2a/r$ and $\ddot z=-6z/r$, as already derived. Its common crossing slope is consequently

$$
\alpha=3\dot a_* -\sqrt3\dot z_*
=-\sqrt3v+O(v^{-1})\ne0,
\qquad s_*=2a+O(v^{-2}).
\tag{24}
$$

This is an actual transverse crossing of the two gap hypersurfaces along their symmetric intersection, rather than a freely prescribed scalar gap.

For a packet with shape offsets $\sqrt h(A,X,Z)$, put

$$
b_0=3A-\sqrt3Z,
\qquad b_{12}=b_0-X,\quad b_{23}=b_0+X.
\tag{25}
$$

On $t-t_* =\sqrt h\tau$, the leading interaction phases are
$\exp[i(\alpha\tau^2/2+b_i\tau)]$.
The two selected transfer tensors commute at the required minimal external degree: each only annihilates its own source pair and creates a bosonic target pair. Adding the $M_1$ and $M_2$ time orders therefore fills the full two-time plane. Their scalar factor is the product of the two Fresnel integrals, not one arbitrarily selected ordered path:

$$
\begin{aligned}
\mathcal I_{12}\mathcal I_{23}
&=\frac{2\pi i h}{\alpha}
\exp\left[-\frac{i(b_{12}^2+b_{23}^2)}{2\alpha}\right]\\
&=\frac{2\pi i h}{\alpha}
\exp\left[-\frac{i(b_0^2+X^2)}{\alpha}\right].
\end{aligned}
\tag{26}
$$

Combining the interaction factors $(-ih)^2$ with either one of the two equal tensor products gives the complete leading local output, with diagonal propagation removed,

$$
\boxed{
\mathcal S_{pD}^{\rm lead}[\psi\,g]
=-\frac{8i\pi h^3}{\alpha s_*^4}
\langle d+\sqrt3e,\psi\rangle\,
\exp\left[-\frac{i((3A-\sqrt3Z)^2+X^2)}{\alpha}\right]g.
}
\tag{27}
$$

An overall scalar action phase depends on the endpoint phase convention. The displayed transverse multiplication has modulus one. In particular, an odd normalized $X$ envelope remains odd and has unchanged norm. The disconnected equilateral stabilizer repair used for $d,p$ applies to $e$ as well: (6) is equivariant, and the additional coefficient has the same target stabilizer character. There is no extra power of $h$ from the central zero of that odd envelope.

For example, in the local half-density shape coordinates one can take the normalized envelope

$$
g(A,X,Z)=\sqrt2X\,\pi^{-3/4}
\exp[-(A^2+X^2+Z^2)/2].
\tag{27a}
$$

Any additional rescaled coordinates carry normalized spectator Gaussians. The norm of (27) is then exactly
$8\pi h^3|\langle d+\sqrt3e,\psi\rangle|/(|\alpha|s_*^4)$
at leading order. This makes the envelope normalization and the absence of a transverse norm loss explicit.

## Lower-order exclusion

For this selected target there is a stronger useful degree statement than the equal-frequency third-order cancellation alone. In the root-$13$-aligned body frame,

$$
\boxed{\langle p,H_j^{\rm eff}\Pi_D\rangle=0,
\qquad j=1,2,3,}
\tag{28}
$$

throughout a regular planar shape neighborhood, with $p$ continued by its mixed-polarization formula. The incoming decoration is unrestricted.

The occupation distance excludes the first two orders. At third order, direct terms and terms involving one first- and one second-order raw coefficient have fewer than eight fast external factors; slow Weyl derivatives do not increase this number. Three triangular cubic factors have odd parity on each root and also cannot connect the endpoints. The only maximal-degree possibility is two triangular factors, each with root-total change $(-1,-1,+1)$, together with a quadratic root-$13$ pair creation. A Cartan–root quadratic would leave a final fast fermion, so it cannot contribute. A bosonic quadratic connection creates a trace pair on the aligned target root, and the longitudinal quadratic has $(p_0)_{13}=0$. A trace pair cannot be a subpair of either $z_+^2u_-^2$ or $u_+^2z_-^2$. Thus every remaining maximal-degree monomial vanishes separately in this selected row.

The statement concerns the canonical selected row and its continued target. It does not say that the entire third-order decorated $D\to P_4$ block vanishes. It excludes, in particular, an uncomputed $\sqrt h$ transverse jet of that selected third-order row contributing at the same $h^3$ packet order as (27).

## Scope of the packet coefficient

For a smooth finite retained-cluster Hamiltonian, canonical endpoint dressing, and a Schwartz packet prepared in $D$, (27) is the leading local stationary-phase coefficient. Variation of the internal generators and transfer tensors across the $\sqrt h$ layer enters one half-power later. A direct fourth-order term also first contributes at $h^{7/2}$. The identical-principal-energy short blocks must still be retained; their order-$h^2$ mixing over a fixed time is $O(h)$ in propagation and cannot add a new minimal two-transfer route to the selected target. No resonant gap is inverted in these statements.

Thus the expected local model remainder is $O(h^{7/2})$ in a fixed weighted packet norm, after matched endpoint dressing and ordinary diagonal packet propagation. Equation (28) is essential to that power claim. A complete proof with the actual full-space Hamiltonian still needs a sufficiently high-order tube normal form, endpoint comparison and remainder estimate; those have not been supplied by this note. Likewise the complete Weyl-compatible fixed-$\lambda$ packet saturation, beyond the displayed stabilizer component, must be implemented. The finite tensor calculation alone is not that theorem.

Taking $\psi=U_v\beta(a)$ in (27) gives a nonzero coefficient by (20), for sufficiently large fixed $v$ and then $h\to0$. Its leading coefficient before the unit-modulus packet phase is

$$
\frac{36\pi\sqrt3(\sqrt6-2)}
{\alpha s_*^4a^{3/2}v}\,h^3
+O(h^3v^{-4}),
\tag{29}
$$

where the displayed inverse-speed error uses $\alpha\asymp v$; the local $h$ remainder is separate. In terms of the initial spacing and speed alone, its leading magnitude is

$$
\frac{9\pi(\sqrt6-2)}{4a^{11/2}v^2}\,h^3.
\tag{30}
$$

These formulas establish noncancellation of the complete selected leading coefficient on the actual contact output in the canonical local model. They do not yet propagate the four-long output to an asymptotic escaping channel, prove a positive radiation width, or decide the existence of BFSS positive eigenvalues.

The earlier contact construction identifies $\beta$ as a particular prepared output coefficient. It is not the entire state evolving from the original packet. Equations (27)–(30) therefore describe the $D$-input scattering row on that coefficient; they do not establish the leading term of the original full-state evolution. Other initial output components, propagation routes and their coherent phases must be retained when assembling that larger statement.
