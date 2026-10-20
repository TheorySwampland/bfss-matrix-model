# Binary principal radiation tensor

Date: 2026-10-20. Batch: 061. Status: a new nonzero decorated late triangle coefficient on the actual internally transported source. The coefficient includes the complete static Clifford and Cartan contractions. The selected output is trace-free, and its geometric terms vanish by the long-pair factorization described below. It supplies an actual $h^{5/2}$ channel amplitude and a positive full incoming observation for the source-exhaustive cap. It does not supply a kernel-wide matching theorem or a prescribed-energy radiation statement. The deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no forum, partner unit, or unchanged certificate was used.

## Result

Keep the original normalized physical source $s_h$, its second-order preparation, physical ordinary type $\Lambda=(6,6,6,0)$, conjugation sign $-1$, full Cartan module and squeezed profile from [complete contact observation](complete-contact-higher-pair-observation.md). The speed $v$ is fixed sufficiently large before $h\to0$. The same complete internal triangle transport and late crossing as in [late triangle transfer](binary-late-triangle-transfer.md) are used.

Let $u_{T,v}$ be its transported triangle coefficient at the first event $r/s=3/2$, and let $b_{3,PT}$ be the complete canonical order-three Hamiltonian coefficient from $T111$ to $P004$. The new conclusion is

$$
\boxed{\kappa_v:=\|b_{3,PT}u_{T,v}\|\ge \frac{c}{v}>0}
\tag{1}
$$

for all sufficiently large fixed $v$, with fixed source spacing. Norms refer to the original normalized physical angular convention. A fixed positive angular normalization factor does not affect (1).

The nonzero output has one long-root fermion, three long-root bosons and one changed Cartan factor. The earlier selected all-bosonic output and the one-$F_{13}$ output remain zero. Their cancellations did not cover the new one-$F_{31}$ family.

The established late-passage and terminal-completion argument now gives

$$
\boxed{
\|P_{\rm ch}s_h\|\ge c_vh^{5/2},\qquad
\|\widehat\beta_h\|\ge c_vh^3,\qquad
\operatorname{Im}[g_h,\mathfrak A_h\widehat\beta_h]\ge c_vh^5.
}
\tag{2}
$$

Here $P_{\rm ch}=WW^*$ is the original exact channel projection, $g_h=G_{{\rm sq},2}b_h$ is the actual original incoming boundary datum, and $\mathfrak A_h$ is the bounded ordered incoming observation of [stationary matching](binary-stationary-matching-product.md). The hat denotes the explicitly source-exhaustive cap of [uncaptured cap interference](binary-uncaptured-cap-interference.md), including its finite history collar. It cannot be removed for an arbitrary earlier cap without establishing that cap's late-passage plateau.

## Complete trace constraint

There is a useful structural reduction independent of the new coefficient. Let $E_2,E_4$ denote the complete decorated $P002,P004$ fibers, including the entire Cartan module. At a regular planar geometry let $e=n_{13}$, let $u\perp e$ point toward the transverse middle-center position, and set $W_0=\{e,u\}^{\perp}$. Define the pair creators

$$
\begin{aligned}
Q_u^\dagger&=B_{13,u}^\dagger B_{31,u}^\dagger,\\
Q_W^\dagger&=\sum_{j\in W_0}B_{13,j}^\dagger B_{31,j}^\dagger,\\
Q_F^\dagger&=F_{13}^{\dagger\,T}\gamma(u)F_{31}^\dagger.
\end{aligned}
\tag{3}
$$

The geometric vectors in (3) transform with the slow configuration. Each map preserves ordinary Spin$(9)$ type and is even under physical conjugation $C$. For $Q_F^\dagger$, the sign from interchanging fermions is canceled by $u\mapsto-u$. These span the even Spin$(7)$-scalar neutral pair creators. In particular $Q_F^\dagger$ uses the actual plane direction; there is no Spin$(8)$ scalar in $8_s\otimes8_c=8_v\oplus56_v$.

The complete $P002$ exclusion in [extremal angular selection](extremal-angular-selection.md#angular-and-conjugation-type) holds on the ordered cover before imposing Weyl compatibility. Applying each adjoint in (3) therefore proves

$$
\boxed{
E_{4,\Lambda,-}^{\rm phys}
\subset\ker Q_u\cap\ker Q_W\cap\ker Q_F.
}
\tag{4}
$$

The fermionic pair creator is odd under root reversal, because that reversal fixes $u$ while exchanging the fermions. Its image and orthogonal projector are nevertheless Weyl stable. Thus (4) does not require a Weyl-even lift of $Q_F^\dagger$ itself.

This reduction removes a term only when an uncontracted scalar pair factor has been established. It does not remove nonscalar fermionic pair tensors in the Spin$(7)$ $7,21,35$ contracted with matching triangular tensors.

## Symmetry reduction

At the symmetric planar phase point, let $S_e=I-2ee^t$. The exact Hamiltonian and Gauss-space symmetry

$$
\kappa=C\,U(-S_e)\,W_{13}
\tag{5}
$$

fixes that phase point. Its spin lift may be chosen as $\gamma(e)$. It preserves the fast projectors, denominators and the equivariant canonical recursion. In horizontal root coordinates its relevant action is

$$
B_{12}\leftrightarrow B_{23},\qquad
F_{12}\leftrightarrow-F_{23},\qquad
F_{13}\mapsto-F_{13},\qquad
F_{31}\mapsto F_{31},
\tag{6}
$$

while each long boson is fixed. Consequently the actual short-root combination

$$
R_\mu^\dagger
=F_{12,\mu}^\dagger B_{23,z}^\dagger
-B_{12,z}^\dagger F_{23,\mu}^\dagger
\tag{7}
$$

has $\kappa=+1$, whereas every output with exactly one $F_{13}$ has sign $-1$. This excludes the entire 512-dimensional one-$F_{13}$ output sector. It explains the matrix equality found in [the preceding odd column](late-triangle-odd-column.md), beyond that particular detector.

For clarity, the odd three-new-quantum output has the decomposition

| Output | Dimension | Copies of $48$ | $\kappa$ status |
| --- | ---: | ---: | --- |
| $F_{13}B_{13}B_{31}$ | $512$ | $4$ | Forbidden |
| $\operatorname{Sym}^2B_{13}\,F_{31}$ | $288$ | $2$ | Allowed |
| $\Lambda^2F_{13}\,F_{31}$ | $224$ | $2$ | Allowed |

Here a boson is $1\oplus7$ and a fermion is $8$ under the plane stabilizer. The actual source spinor lies in $\ker\gamma(z)$, so $z\otimes\chi$ is in the gamma-traceless $48\subset7\otimes8$. Only four scalar coefficients remain on this actual odd source. A nonzero one of them suffices; the calculation below does not need to enumerate the other three.

## Exact static coefficient

Use

$$
c_1=-\tfrac12e,\qquad c_2=\sqrt2u,\qquad
c_3=\tfrac12e,\qquad
z=(f_1+if_2)/\sqrt2.
\tag{8}
$$

Thus $r_{12}=r_{23}=3/2$, $s=r_{13}=1$, $z\cdot z=0$ and $\overline z\cdot z=1$. The new [exact coefficient note](late-triangle-bright-column.md), [script](late-triangle-bright-column.py) and [successful run record](late-triangle-bright-column.txt) preserve the calculation. It includes all eight transverse bosons, both fast chiral spin modules, all 32 real Cartan generators, the complete orbital/spin Gauss square and the Cartan contractions before compression.

Write $H_1=D+O$, where $D$ preserves fast energy, and solve $[H_0,S_1]=-O$. The complete static quintic compression is

$$
\mathcal B_3^{\rm stat}
=P\left(
[H_2,S_1]
+\frac12[[D,S_1],S_1]
+\frac13[[O,S_1],S_1]
\right)P.
\tag{9}
$$

The retained-diagonal term in (9) is essential. Terms retaining a Cartan generator have insufficient external fast degree to make the occupation change $(1,1,1)\to(0,0,4)$ at this order. Cartan contractions producing a scalar are included in (9), not discarded.

Let $M_{12},M_{23}:S_-\to S_+$ be the coefficient matrices for annihilating, respectively, $F_{12,\mu}B_{23,z}$ and $B_{12,z}F_{23,\mu}$ and creating

$$
B_{13,u}^\dagger B_{13,z}^\dagger F_{31,\lambda}^\dagger.
\tag{10}
$$

The existing $B_{31,z}^\dagger$ is a spectator. With $K=\gamma(f_1)\gamma(f_2)|_{S_-}$, exact field arithmetic gives

$$
\boxed{
M_{12}=\gamma(u)\left(\frac{\sqrt2}{2}I-\frac{i\sqrt2}{6}K\right),
\qquad M_{23}=-M_{12}.
}
\tag{11}
$$

The three contributions to $M_{12}$, in the order of (9), are

| Contribution | Exact matrix after identifying $S_+$ by $\gamma(u)$ |
| --- | --- |
| $[H_2,S_1]$ | $5\sqrt2 I/6$ |
| $\frac12[[D,S_1],S_1]$ | $\sqrt2 I/6$ |
| $\frac13[[O,S_1],S_1]$ | $-\sqrt2 I/2-i\sqrt2 K/6$ |

All entries of both spin matrices are included. This is a full Clifford coefficient rather than a bosonic compression or a selected scalar matrix entry.

Set

$$
J=\gamma(u)\gamma(z)|_{S_-},\qquad
L=\gamma(z):S_+\to S_-.
\tag{12}
$$

Both obey $KJ=iJ$, $KL=iL$, and have squared Frobenius norm eight. Hence

$$
(M_{12}-M_{23})J
=\frac{4\sqrt2}{3}\gamma(u)J,\qquad
(M_{12}-M_{23})L
=\frac{4\sqrt2}{3}\gamma(u)L.
\tag{13}
$$

The two normalized actual source columns are

$$
\begin{aligned}
S_{RC}&=-\frac14\sum_{\mu,\nu}
J_{\mu\nu}R_\mu^\dagger B_{31,z}^\dagger
\Omega\otimes c_{C_+,\nu},\\
S_{RE}&=-\frac14\sum_{\mu,\nu}
L_{\mu\nu}R_\mu^\dagger B_{31,z}^\dagger
\Omega\otimes c_{E_-,\nu}.
\end{aligned}
\tag{14}
$$

The other three Cartan factors remain at their original highest vectors. Their norms are one, since $R_\mu^\dagger B_{31,z}^\dagger\Omega$ has squared norm two and $\|J\|_{\rm F}^2=\|L\|_{\rm F}^2=8$.

Let $\mathcal Z_A(T)$ denote the target vector with coefficient matrix $T$ in

$$
\mathcal Z_A(T)
=\sum_{\lambda,\nu}T_{\lambda\nu}
B_{13,u}^\dagger B_{13,z}^\dagger
F_{31,\lambda}^\dagger B_{31,z}^\dagger
\Omega\otimes c_{A,\nu}.
\tag{15}
$$

The displayed boson modes are orthogonal, so $\|\mathcal Z_A(T)\|=\|T\|_{\rm F}$. The corresponding orthogonal projection of (9) on the source in (14) is

$$
\boxed{
\Pi_{Z_C}\mathcal B_3^{\rm stat}S_{RC}
=-\frac{\sqrt2}{3}\mathcal Z_{C_+}(\gamma(u)J),
\qquad
\left\|\Pi_{Z_C}\mathcal B_3^{\rm stat}S_{RC}\right\|
=\frac43.
}
\tag{16}
$$

The same result holds for $S_{RE}$, with $C_+,J$ replaced by $E_-,L$.

## Physical output

The target (15) is already in each kernel in (4). Specifically,

$$
Q_u\mathcal Z_A(T)=Q_W\mathcal Z_A(T)
=Q_F\mathcal Z_A(T)=0.
\tag{17}
$$

For $Q_u$ the relevant contraction is $u\cdot z=0$. For $Q_W$ it is $z\cdot z=0$, rather than the Hermitian norm $\overline z\cdot z=1$. For $Q_F$ there is no $F_{13}$ to annihilate. Thus projecting away the forbidden $P002$ images does not erase (16).

The angular projection can be made explicit. In (16), $\gamma(u)J=\gamma(z)$ is a vector tensor for $H=\operatorname{Spin}(7)$. Together with the two fast highest bosons and the three unchanged Cartan highest vectors, it gives a highest vector of $\sigma=(6,0,0)$; $B_{13,u}^\dagger$ is a scalar. Dividing this highest target by $\sqrt8$ defines an isometric $H$ embedding $j_A$. Let $I:V_\sigma\to V_\Lambda$ be the original isometric angular embedding. Schur's lemma gives $j_A^*b_3j=\kappa_A I_\sigma$ on a source copy. The Hilbert–Schmidt pairing of $d_\sigma^{-1/2}j_AI^*$ with the corresponding normalized source body map is exactly $\kappa_A$: the trace factor $d_\sigma$ cancels. Thus no angular multiplicity suppresses (16).

An individual ordered-cover test vector need not satisfy the disconnected physical condition. Let $P_{\rm phys}$ impose that condition with the original right ordinary action, conjugation sign and Weyl saturation. The output $w$ of the original source already obeys $P_{\rm phys}w=w$, by equivariance. Consequently $\langle P_{\rm phys}t_A,w\rangle=\langle t_A,w\rangle$, so the nonzero tested coefficient proves that the physical projection of the detector is nonzero. Its compensated-conjugation companion has the other long fermion and reflected Cartan label, and is orthogonal in the fast/Cartan fiber. The Weyl companions use the same fixed finite chart saturation and odd asymmetry profile as the source. Their normalization is independent of $h$.

In the positive triangle orientation, fixing the Cartan column $C_+$ isolates $RC$ and $CL$ from the exact source transport. In the negative orientation the corresponding changed Cartan columns are $C_-$ and $E_+$, orthogonal to $C_+$. Thus no omitted opposite-orientation term contributes to this tested coordinate at maximal degree five.

## Geometric term

The static calculation is not by itself the entire canonical coefficient. The fixed-slice Hamiltonian also has momentum-dependent frame, connection, density and slow-Weyl terms. Their contribution can be excluded for this output without a large-speed estimate.

At external fast degree five, a nonstatic contribution consists of a triangular cubic factor and an additional uncontracted quadratic pair. The two short occupations must each decrease by one, so that pair must create one quantum on each long orientation. In a quartic-geometric/cubic bracket, the contraction leaves the other rootwise quadratic factor uncontracted; contracting it as well would reduce the external degree below five. On the symmetric planar phase point the aligned long-root bosonic pair is proportional to $Q_B^\dagger=Q_u^\dagger+Q_W^\dagger$. The maximal slow-Weyl term differentiates the momentum-linear quadratic connection and has the same pair structure.

The direct Gauss/frame term has the same property: the eliminated fast linear longitudinal momentum on the aligned long root vanishes. This statement concerns the fast momentum in the slice constraint and does not set the slow radial momentum to zero. Static mixed orbital/spin–Cartan Gauss terms are already included in (9).

All such geometric terms pair to zero with (15). The bosonic pair is killed by (17). Any fermionic pair, with any spin tensor, creates an unwanted $F_{13}$ on the $RC/RE$ input. At degree five the original long spectator cannot be removed and replaced. No assertion that every geometric fermionic pair is scalar is needed. The same argument applies to $CL/EL$: their original $F_{31}$ remains a spectator, an additional fermionic pair is incompatible with the target, and the bosonic pair is again killed by (17).

There is also no hidden large-speed enhancement of an uncomputed static $CL/EL$ coefficient. The relevant $(\text{fast degree},\xi\text{ degree})$ ledger is

| Hamiltonian coefficient | Possible degree |
| --- | --- |
| $H_1$ | $(3,0)$, $(2,0)$ with one Cartan generator, $(2,1)$ |
| $H_2$ | $(4,0)$, $(3,1)$, $(2,2)$, $(3,0)$ with one Cartan generator |

A fast bracket loses at least two external fast legs; its Cartan-contracted exceptions are already included in the static calculation. Thus momentum-dependent fast-bracket terms have degree at most four. The sole maximal slow-Moyal term has the form $F_3\,\partial_\xi D_2(\xi)$, so differentiation removes its only slow momentum. The direct maximal $H_3$ terms have the forms $p_1t\mathcal A$ and $p_{\rm spin}t\mathcal A$, with no slow momentum. Therefore the complete tested degree-five coefficient is bounded independently of $v$ on the fixed shape family, even before using its geometric zero.

## Actual transported coefficient

The exact four-family internal transport of [late triangle transfer](binary-late-triangle-transfer.md#exact-transported-source) has coefficients

$$
\begin{aligned}
x_R&=-1+O(v^{-2}),&
x_C&=\frac{2\sqrt{3a_0}}v+O(v^{-3}),\\
x_E&=\frac{2\sqrt{a_0}(\sqrt2-1)}v+O(v^{-3}),&
x_L&=O(v^{-2}).
\end{aligned}
\tag{18}
$$

The actual $RC,RE$ coefficients are $-x_Rx_C,-x_Rx_E$. The only other source term with the selected Cartan column is $CL$ or $EL$, with coefficient $O(v^{-3})$. After the geometric exclusion above, its remaining static coefficient is bounded independently of $v$ on the fixed shape family. It cannot cancel the leading $v^{-1}$ term.

Rescaling the center lengths by $s$ gives $H_1\sim s^{-1/2}$, $H_2\sim s^{-2}$ and $S_1\sim s^{-3/2}$. Hence (9) scales as $s^{-7/2}$. Since $s_\ell=2a_0+O(v^{-2})$, (16) gives

$$
\left\|\Pi_{Z_C}b_{3,PT}u_{T,v}\right\|
=\frac{8\sqrt{3a_0}}{3s_\ell^{7/2}v}+O(v^{-3}).
\tag{19}
$$

A common fixed angular normalization can multiply both sides. In particular it preserves their strict positivity for sufficiently large fixed $v$. This proves (1) on the original source, including the internal transport that first creates its changed Cartan factor.

## Late passage and capture

The intact triangle has $V_T=2r+s$, whereas $V_P=4s$. Along the symmetric ray,

$$
t_\ell=\frac{2\sqrt2a_0}{v}+O(v^{-3}),\qquad
\beta_\ell=H_T(V_P-V_T)
=-\frac{4\sqrt2}{3}v+O(v^{-1})<0.
\tag{20}
$$

The matched one-switch operator on a fixed phase box is

$$
\mathscr T_{PT,h}Q_h
=h^{5/2}\mathcal F_{\ell,h}+O_{2\to2}(h^{7/2}),\qquad
\sigma(\mathcal F_{\ell,h})
=-i e^{-i\pi/4}\sqrt{\frac{2\pi}{|\beta_\ell|}}\,b_{3,PT}.
\tag{21}
$$

The exact switched action and its unitary half-density are kept. The fixed-box statement acts on the original $h^{2/3}$ position and $h^{1/3}$ momentum widths, with their original Hermite factors. It does not require a coherent Gaussian substitute or division by the source profile.

Choose the outgoing test coefficient from the nonzero vector in (19), propagate it by the actual target internal transport and retain the exact switched action. The existing history estimate in [late triangle transfer](binary-late-triangle-transfer.md#conditional-propagation) then becomes unconditional:

$$
\left\langle\Xi_{\ell,h},U(t_f)s_h\right\rangle
=h^{5/2}\bigl(c_v+o(1)\bigr),\qquad c_v>0.
\tag{22}
$$

Freezing the coefficient at the central phase gives an $O(h^{17/6})$ error. The original-versus-matched source discrepancy and the other finite histories contribute $O(h^3)$ or smaller; the intact triangle contact error contributes $O(h^{25/8})$. All are smaller than $h^{5/2}$. Virtual components of a matched frame remain attached to that frame and are not propagated as independent emitted waves.

The original final time is after this event: its strict binary section has $r_i/s>2$. The late target fits the original larger child and outer plateaux, with $a=a_0+O(v^{-2})$, $p_a=O(v^{-1})$ and outgoing bend velocity $v-6a_0/v+O(v^{-3})$. The same exact channel map $W$ and all four terminal histories apply. Their $O(h^5)$ completion error is smaller than (22). This proves the first inequality in (2).

## Full source-exhaustive observation

For the finite source-exhaustive cap, the exact comparison from [uncaptured cap interference](binary-uncaptured-cap-interference.md#source-exhaustive-cap) is

$$
\widehat\beta_h
=d_h\mathcal F_{\rm ch}s_h+O(h^{11/2}),
\qquad d_h=i\sqrt{\frac h{2\pi}}.
\tag{23}
$$

Its actual adjoint source satisfies

$$
\gamma_h=d_h\mathcal F_{\rm ch}s_h+O(h^{7/2}).
\tag{24}
$$

As in that result, the fixed speed is chosen after the finite graph/jet closure so that every retained source normal root is nonglancing. This is a finite explicit choice, not a uniform statement over arbitrary occupation cutoffs or a simultaneous limit $v\to\infty$ with $h\to0$.

Equations (22)–(23) give $\|\widehat\beta_h\|\ge c_vh^3$, and therefore

$$
\frac{\|\gamma_h-\widehat\beta_h\|}
{\|\widehat\beta_h\|}
\le C_vh^{1/2}.
\tag{25}
$$

The exact ordered-current identity now yields

$$
\begin{aligned}
\operatorname{Im}[g_h,\mathfrak A_h\widehat\beta_h]
&=\frac1h\operatorname{Re}
\langle\gamma_h,\widehat\beta_h\rangle\\
&\ge \frac{1-C_vh^{1/2}}h
\|\widehat\beta_h\|^2
\ge c_vh^5.
\end{aligned}
\tag{26}
$$

This is positivity for the full source-exhaustive cap vector; an uncontrolled orthogonal cap component is no longer being dropped. In particular $\mathfrak A_h\widehat\beta_h\ne0$ in the bounded incoming graph dual, and its norm is at least $c_vh^5/\|g_h\|$.

The conclusion is an energy-packet observation for the original prepared source. It does not imply a lower bound at every energy, coverage of a matching kernel, absence of embedded eigenvalues, or a positive point eigenvalue. The full BFSS research question remains open.
