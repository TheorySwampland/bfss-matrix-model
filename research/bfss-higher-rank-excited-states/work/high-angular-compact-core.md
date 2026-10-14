# High-angular compact core

Date: 2026-10-14. Batch: 043. Status: an explicit physical normal-profile construction in ordinary type $(10,10,10,0)$, with canonical conjugation sign minus, either inherited half-return, normalized order-$h^{4/3}$ transfer, and every fixed finite Hamiltonian graph estimate. Its complete Clifford completion has ordinary third row at least six, so the established high-row physical matching and outgoing-boundary construction applies to the entire completed module. No eigenvalue, resonance, or zero radiation width is established. The new deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. Inputs are the actual negative-sign fermion seed in [extremal angular selection](extremal-angular-selection.md#core-sign), the scalar equivariant graph transfer in [squeezed quantum core](squeezed-quantum-core.md), the [weighted quartic operator](weighted-quartic-core-operator.md), and the exact [compact Clifford completion](compact-clifford-core-frame.md). Their unchanged proofs are not repeated. The new issue resolved here is the nonempty physical profile domain in a sufficiently high ordinary type.

## Result

Let

$$
\Lambda=(10,10,10,0),\qquad d_\Lambda=500\,256\,900,
\qquad P_h=-\frac{h^2}{2}\Delta+V_4+hV_F.
\tag{1}
$$

There is an explicitly constructed nonzero compact smooth normal profile with ordinary type $\Lambda$, fermion parity even, canonical conjugation sign $C=-1$, and either prescribed half-return character $\chi=\pm1$. For either choice, the same geometric half-return quantization as in the previous construction gives $h_j\downarrow0$ and normalized actual physical vectors $u_{h_j}$ with

$$
\begin{gathered}
u_h\in C_c^\infty(\mathbb R^{72};\mathscr F),\qquad
\operatorname{supp}u_h\subset K_0\Subset\mathbb R^{72},\\
\lambda_h:=\langle u_h,P_hu_h\rangle
=1+O(h^{4/3}),\\
\boxed{
\|P_h^j(P_h-\lambda_h)u_h\|\le C_jh^{4/3},
\qquad \|P_h^ju_h\|\le C_j
\quad\text{for every fixed }j\ge0.
}
\end{gathered}
\tag{2}
$$

The constants may depend on the fixed profile, $j$, and $\Lambda$. No uniformity over angular labels or variable profiles is asserted.

Apply the accepted full Clifford construction to this actual compact family. Every selected superspin satisfies

$$
\boxed{\kappa_3\ge8,}
\tag{3}
$$

and every ordinary constituent $\nu$ of its complete physical representation $S_{256}\otimes V_\kappa$ satisfies

$$
\boxed{\nu_3\ge6>4.}
\tag{4}
$$

Both physical fermion parities and the full carrier $V_\kappa$ remain present. Thus the low-row obstruction in batch 042 is removed by an actual profile, without deleting any constituent of the complete charge module.

## Physical normal representation

Use the same compact phase-space breathing base and its connected stabilizer

$$
K=\operatorname{Spin}(3)_{\rm diag}\times\operatorname{Spin}(6),
$$

including the inherited central quotient. The complete physical coordinate normal representation is

$$
E=V_2^+\oplus V_3^-\oplus V_1^-
\oplus(V_2\otimes\mathbb R^6)^-.
\tag{5}
$$

The superscripts denote canonical-conjugation signs. Write its last component as a real linear map

$$
b:\mathbb R^6\longrightarrow V_2,
\qquad \dim_\mathbb R V_2=5.
$$

The action is $b\mapsto\rho_2(k_3)bR^{-1}$ for $(k_3,R)\in K$. Let $(\ ,\ )_2$ denote the invariant positive real inner product on $V_2$, extended complex bilinearly. The half-return coordinate involution is the established

$$
B(s,c,a,b)=(-s,c,-a,-bR_6),
\qquad R_6=\operatorname{diag}(-1,1,1,1,1,1).
\tag{6}
$$

The map notation in (6) is equivalent to the component formula $-R_6b$ in the preceding normal-frame convention.

The actual full fermion module admits a negative-sign, even highest vector

$$
z_-\in\mathscr F,
\qquad K\text{ type }\mathbf1\boxtimes V_{(6,6,6)},
\qquad \|z_-\|=1.
\tag{7}
$$

For reference, this vector was constructed in the creation polarization

$$
\mathscr F=\Lambda^\bullet(E_f\otimes\mathbf4),\qquad
E_f=(V_{1/2})_+\oplus(V_{3/2})_+
\oplus(V_{3/2})_-\oplus(V_{5/2})_-.
$$

Two Spin(3)-invariant degree-twelve tensors with respectively ten and nine negative-color creators have opposite conjugation signs. Projecting their sum by $(1-C)/2$ produces (7), irrespective of the vacuum sign. All twelve creators have the same highest Spin(6) polarization. This is an actual Clifford-module vector; a chosen instantaneous fermion eigenspace is not used.

## Polynomial raising of the angular type

Choose an orthonormal isotropic three-frame in the complexified unused six-space:

$$
z_i=\frac{e_{2i-1}+ie_{2i}}{\sqrt2},\quad i=1,2,3,
\qquad z_i\cdot z_j=0,\quad
\langle z_i,z_j\rangle=\delta_{ij},
$$

with positive roots chosen so that $\omega=z_1\wedge z_2\wedge z_3$ has highest Spin(6) weight $(1,1,1)$. Define

$$
G_{ij}(b)=(b(z_i),b(z_j))_2,
\qquad
\boxed{p(b)=\det(G(b))^2.}
\tag{8}
$$

This is a homogeneous degree-twelve polynomial on the actual thirty-dimensional $b$ block. It has three required properties.

First, $p\ne0$. Choose real orthonormal $v_1,v_2,v_3\in V_2$ and set $b(e_{2i-1})=\sqrt2v_i$, $b(e_{2i})=0$. Then $G=I_3$ and $p=1$. The dimension-five color-spin space is large enough for this construction; no rank-three Gram determinant is being taken in an insufficient space.

Second, $p$ is invariant under the active Spin(3) and is a highest vector of Spin(6) weight $(4,4,4)$ in the polynomial representation on $E$. The active action preserves $(\ ,\ )_2$. For the spatial action on polynomials, $(R\cdot p)(b)=p(bR)$; thus its polarization is transformed by $z_i\mapsto Rz_i$. The Gram determinant is the bilinear squared norm of $\Lambda^3b(\omega)$. Since $\omega$ is highest, the determinant is highest of weight $(2,2,2)$, and its square is highest of weight $(4,4,4)$. Equivalently, changing the basis of the isotropic three-plane by $A\in\mathrm{GL}(3)$ multiplies $p$ by $(\det A)^4$, while all positive raising generators outside that Levi kill its highest volume polarization.

Third, $p(C_Ey)=p(-b)=p(b)$. Its normal conjugation sign is positive. Its degree is fixed; no $h$-dependent angular excitation is introduced.

Let $\eta(|y|^2)$ be a nonzero smooth radial compact bump, positive on some interval of positive radii. Then

$$
\Psi_+(y)=c\,\eta(|y|^2)p(b)z_-
\tag{9}
$$

has a positive finite norm; choose $c$ to make it one. Under the combined function and fermion action

$$
(\mathcal R(k)\Psi)(y)
=U_{\mathscr F}(k)\Psi(k^{-1}y),
$$

it is a highest vector of

$$
W_+=\mathbf1\boxtimes V_{(10,10,10)}.
\tag{10}
$$

The tensor weights in (9) add as $(4,4,4)+(6,6,6)$, and both factors are annihilated by the positive roots. It is even and has total $C=-1$. Its $K$ orbit spans a finite-dimensional irreducible subspace of $C_c^\infty(E;\mathscr F)$, because the radial bump is invariant and its polynomial/fermion factor belongs to a finite representation. Normalized lowering operators define an isometric intertwiner

$$
J_+:W_+\longrightarrow L^2(E;\mathscr F),
\qquad \operatorname{ran}J_+\subset C_c^\infty(E;\mathscr F).
\tag{11}
$$

This constructs a genuine profile-valued stabilizer coefficient. It does not assume that a constant coefficient in the old fermion type supplies the new angular representation.

## Source embedding and sign

The ordinary representation $V_\Lambda$ contains the same $K$ type (10). Realize it as the Cartan component of $\operatorname{Sym}^{10}(\Lambda^3\mathbb C^9)$. The tensor

$$
\omega^{\otimes10}
\tag{12}
$$

is a nonzero highest vector of $\Lambda=(10,10,10,0)$: all contractions vanish because the three-frame is isotropic. The active spatial Spin(3) fixes it, and its unused Spin(6) weight is $(10,10,10)$. Normalizing and lowering gives an isometric source embedding

$$
I_+:W_+\longrightarrow V_\Lambda.
\tag{13}
$$

Both embeddings are in the actual representations, so the central identifications are inherited. The profile is bosonic and (7) is fermion-even; the nontrivial Spin(9) center acts as $+1$, as required for integral $\Lambda$. The gauge center acts trivially. No extra scalar character on the stabilizer is assigned.

The Spin(6) dimension in (10) is

$$
d_W=\binom{23}{3}=1771.
$$

Evaluate $J_+I_+^*$ as a Hom-valued function and set

$$
\phi_0(y)=\frac1{\sqrt{d_W}}(J_+I_+^*)(y).
\tag{14}
$$

Its $L^2$ Hilbert–Schmidt norm is exactly one. Its covariance is

$$
\begin{aligned}
\phi_0(ky)&=U_{\mathscr F}(k)\phi_0(y)D_\Lambda(k)^{-1},\\
U_{\mathscr F}(C)\phi_0(C_Ey)&=-\phi_0(y).
\end{aligned}
\tag{15}
$$

Thus (14) is already a compact smooth coefficient in the required physical signed profile domain, before imposing half-return.

## Half-return and normalization

Use the same normalizer $n$ as the prior breathing construction: it covers the spatial matrix with four minus signs on the first three active axes and one unused axis, and its chosen Spin lift satisfies $n^2=1$. Define the profile involution

$$
(\mathscr B\phi)(y)
=U_{\mathscr F}(n)\phi(By)D_\Lambda(n)^{-1}.
\tag{16}
$$

It is unitary, squares to one, preserves (15), and commutes with total canonical conjugation. It maps the source support $I_+W_+$ to a $K$ subspace of type

$$
W_-=\mathbf1\boxtimes V_{(10,10,-10)}.
$$

These two source types are inequivalent and orthogonal in $V_\Lambda$. Therefore $\phi_0$ and $\mathscr B\phi_0$ are orthogonal in the Hilbert–Schmidt profile norm, regardless of possible overlap of their target values. Both

$$
\boxed{
\phi_\chi=\frac{\phi_0+\chi\mathscr B\phi_0}{\sqrt2},
\quad \chi=\pm1,
\qquad \|\phi_\chi\|_{L^2(\mathrm{HS})}=1,
\quad \mathscr B\phi_\chi=\chi\phi_\chi
}
\tag{17}
$$

are nonzero. In particular, whichever half-return sign was fixed for the earlier core can be kept exactly.

There is no small group-projection denominator. For a unit magnetic vector $v\in V_\Lambda$, the induced section is

$$
\mathcal I_{\phi_\chi,v}(g,y)
=U_{\mathscr F}(g)\phi_\chi(y)D_\Lambda(g)^{-1}v,
\tag{18}
$$

where the source representation is trivial on the gauge factor. By (15) it is well defined on the associated normal bundle over $G/K$, with $G=\mathrm{SU}(3)\times\mathrm{Spin}(9)$. Schur orthogonality gives

$$
\int_{G/K}\int_E
\|\mathcal I_{\phi_\chi,v}(g,y)\|^2\,dy\,dg
=\frac1{d_\Lambda}.
\tag{19}
$$

Multiplication by $\sqrt{d_\Lambda}$ and by the fixed time-circle normalization makes the global model section unit. All constants are independent of $h$. Its gauge invariance, ordinary type, even parity and negative conjugation sign are exact.

The full fermion orbit transport remains

$$
U(t)=e^{-iM\Theta(At)},\qquad U(T_A)=I.
$$

The scalar graph/transport half-return phase is the same geometric $e^{i\beta}$ as before. The polynomial profile introduces no additional scalar holonomy because its complete half-return action has already been imposed in (17). Consequently

$$
e^{i\mathcal S_{1/2}/h}e^{i\beta}\chi=1,
\qquad
h_j=\frac{\mathcal S_{1/2}}
{2\pi j-\beta-\arg\chi},
\tag{20}
$$

is the same applicable positive sequence for the chosen $\chi$. The central characters of the new integral source obey the same physical gluing, so they impose no additional quantization condition.

## Actual weighted transfer

Define the domain $\mathcal D_{\Lambda,\chi}$ by the compact smooth conditions (15) and (16) with eigenvalue $\chi$. Equation (17) proves that this domain is nonempty, rather than assuming that a scalar invariant profile can be tensored with a nonexistent coefficient. The full weighted quartic expression $\mathcal K_4$ acts on this domain with its inherited matrix fermion terms. No projection back to the one-dimensional highest seed (9) is made after applying it.

The accepted transfer operator is a scalar graph FIO tensored with the full fermion module and made exactly $G$- and $C$-equivariant. Its construction takes place on the whole associated normal bundle, prior to selection of an ordinary representation. Changing the fixed finite source representation from $(6,6,6,0)$ to $\Lambda$ changes only the coefficient domain and fixed tangential matrix bounds. It does not change the canonical graph, its scalar phase line, the weight filtration, or the coefficient expression.

Here are the estimates for the new profile, rather than an assumption of that extension. Squeeze the **entire** function (17) by

$$
\phi_{\chi,h}(Q)=h^{-45/6}\phi_\chi(Q/h^{1/3}).
\tag{21}
$$

It has exactly the original $L^2$ norm. Although its polynomial factor has degree twelve and vanishes on the zero section, (21) contains $p(Q_b/h^{1/3})$; there is no uncompensated $h^4$ loss. Its normalized mass is at normal distance $O(h^{1/3})$ and still converges to the compact breathing phase-space base.

For every fixed set of multi-indices, with the exact cubic multiplication phase, complete matrix transport and orbit induction included,

$$
\|Q^\alpha(hD_Q)^\gamma
(hD_t)^k(hD_g)^\delta v_h\|
\le C_{\alpha,\gamma,k,\delta}
h^{(|\alpha|+2|\gamma|+3k+3|\delta|)/3}.
\tag{22}
$$

Normal derivatives in (22) differentiate a fixed compact smooth function. Group derivatives act on fixed finite polynomial, fermion and $V_\Lambda$ matrices; their operator norms are finite and independent of $h$. Derivatives of the cubic phase shift $hD_Q$ by a quadratic normal polynomial, of the same weight two, and shift tangential semiclassical derivatives by weight-three terms. The matrix transport is unitary and smooth on the finite period. These facts prove (22) for (17) directly.

The scalar exclusions at weight four use the same normal and tangent $K\times C$ representations, and are independent of the selected ordinary type. The accepted cubic cancellation likewise acts on this entire bundle. Thus the weighted expansion on the new fixed profile is

$$
P_h-1=hD_t+h^{4/3}K_4(t)+O_{\phi_\chi}(h^{5/3}),
\tag{23}
$$

with the same full periodic-cell operator and its average $\mathcal K_4$. Solve the finite-period correction

$$
D_tw=-(K_4(t)-\mathcal K_4)\phi_\chi
\tag{24}
$$

on the inherited half-return domain. Its zero-average primitive and complementary half-return integration constant exist by the same finite fast-kernel decomposition: the right side has zero component average. All coefficients are finite-degree differential operators, so $w(t)$ is smooth with the same fixed compact normal support, satisfies the same equivariance, and uses the full fermion module. Replace the leading profile by $\phi_\chi+h^{1/3}w(t)$.

Let $\mathcal T_{h,\Lambda}$ denote the leading physical transfer of a profile and a normalized magnetic column, including (18)–(22). The actual raw corrected state $\widehat u_{h,\phi_\chi}$ then satisfies, for each fixed real $a$,

$$
\begin{aligned}
\|\widehat u_{h,\phi_\chi}\|&=1+O_{\phi_\chi}(h^{1/3}),\\
(P_h-1-h^{4/3}a)\widehat u_{h,\phi_\chi}
&=h^{4/3}\mathcal T_{h,\Lambda}
[(\mathcal K_4-a)\phi_\chi]
+O_{\phi_\chi,a}(h^{5/3}).
\end{aligned}
\tag{25}
$$

The leading transfer is asymptotically isometric in the normalization (19). The accepted $O(h^2)$ compact graph-FIO error is smaller than the remainder in (25). Its bound is an operator estimate before squeezing, so no negative power from (21) is lost. Fixed microlocal cutoffs and a fixed invariant configuration cutoff have $O(h^\infty)$ error on this fixed smooth profile. They give actual smooth compact states in the physical domain and preserve all exact symmetries.

Normalize by the first line of (25); the denominator tends to one. Taking $a=0$ gives $\|(P_h-1)u_h\|=O(h^{4/3})$, and the Rayleigh center in (2) has the stated bound. More precisely,

$$
\lambda_h=1+h^{4/3}
\langle\phi_\chi,\mathcal K_4\phi_\chi\rangle
+O_{\phi_\chi}(h^{5/3}),
$$

with the inner product understood in the normalized induced profile. The residual is governed by the full quartic variance of this particular profile; no effective eigenvector has been constructed.

## Finite graph bound

Choose a fixed compact semiclassical phase-space cutoff $\Psi_h$ equal to one near the entire group-saturated breathing base and the microlocal support of the transferred profile. The normal scales in (21) are $Q=O(h^{1/3})$ and semiclassical normal momentum $O(h^{2/3})$; the fixed polynomial degree does not enlarge that wavefront support. Finite corrections and the physical cutoff retain

$$
(1-\Psi_h)u_h=O(h^\infty),\qquad
(1-\Psi_h)(P_h-\lambda_h)u_h=O(h^\infty)
\tag{26}
$$

in every fixed semiclassical Sobolev norm. This follows by repeated nonstationary phase off the fixed canonical image, with the fixed profile seminorms. No uniform estimate for profiles whose degree or support grows is used.

For each fixed $j$, $P_h^j\Psi_h$ is uniformly bounded on $L^2$: it is a semiclassical operator with compact position and momentum support and bounded finite symbol seminorms. Apply it to the $O(h^{4/3})$ residual in (25). The complementary term (26) stays negligible under the finitely many derivatives and polynomial multipliers of $P_h^j$. This proves both graph estimates in (2), including the required $j=8$ estimate. It also puts every retained vector in every fixed physical charge-word domain, because the state is smooth and compact.

## Complete high-row charge module

The positive-energy active Clifford module is $S_{256}=44\oplus84\oplus128$. The established finite tensor-support bound used in [the compact frame](compact-clifford-core-frame.md#exact-symmetry-completion) gives

$$
\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_\Lambda,S_{256}\otimes V_\kappa)\ne0
\quad\Longrightarrow\quad \kappa_3\ge\Lambda_3-2=8.
\tag{27}
$$

Completing that superspin carrier with all of $S_{256}$ then gives (4), by the same bound once more. There are finitely many possible $\kappa$, independent of $h$. Therefore the exact occupation/superspin selection and polynomial denominator clearing of the compact-frame construction apply to (2), with the same lower-moment argument and no missing Gram estimate.

The resulting isometry

$$
J_h:S_{256}\otimes V_\kappa\longrightarrow\mathcal H_{\rm phys}
$$

has a smooth compact range in one fixed ball, keeps canonical $C=-1$, and retains both fermion parities. On its coefficient space it satisfies the existing exact formulas

$$
J_h^*Q_{\alpha,h}J_h=a_h\Gamma_\alpha,
\qquad
J_h^*P_hJ_h=a_h^2I+\Delta_h\mathsf E,
\qquad
a_h^2=\lambda_h+O(h^{4/3}),
\quad 0<\Delta_h=O(h^{8/3}).
\tag{28}
$$

The leakage and Hamiltonian coupling are $O(h^{4/3})$. Positivity is strict for the same compact elliptic-uniqueness reason as before; the new angular choice does not produce exact compact charge closure. A subsequence can keep the selected superspin and finite selection indices fixed if desired.

## Actual outgoing boundary scope

Let $\mathscr M$ be the entire finite ordinary support of $S_{256}\otimes V_\kappa$, with $C=-1$. Every label in $\mathscr M$ now satisfies the established sufficient hypothesis $\nu_3>4$. Thus [global exterior Feshbach reduction](global-exterior-feshbach.md), its physical finite matching construction, and the [threshold weighted resolvent](positive-threshold-weighted-resolvent.md) apply to this complete reducing sum, with constants permitted to depend on it and on the energy interval.

The complementary form background after removing the finite compact frame is covered by the same finite-source augmentation used in [the compact scalar core](core-deformed-resonance-obstruction.md#compact-core-before-filtering): the decoupled operator differs from the actual Hamiltonian by a finite-rank perturbation with smooth compact sources. Its finite matching equation retains those moments, every genuine background pole, and the same exterior reference problem. No low-row constituent is omitted to invoke that construction.

Accordingly the exact parity identity of [compact core parity width](compact-core-parity-width.md#two-scalar-feshbach-blocks),

$$
F_{\mathsf E,h}(z)
=\frac{a_h^2F_{\mathsf O,h}(z)}{z+F_{\mathsf O,h}(z)},
\tag{29}
$$

can now be used with the actual admitted-sector outgoing boundary values on this full module. At a positive finite boundary point with odd conservative part zero and $F_{\mathsf O,h}(e+i0)=-i\gamma$, it yields

$$
\boxed{
A_{\mathsf E,h}(e)=\frac{a_h^2\gamma^2}{e^2+\gamma^2},
\qquad
\gamma_{\mathsf E,h}(e)=\frac{a_h^2e\gamma}{e^2+\gamma^2}.
}
\tag{30}
$$

The existing finite-pole and threshold conventions still apply. Equation (30) does not assert that a point at a background pole has finite boundary values, nor that the two conservative blocks vanish together. It removes the representation-domain gap in using the established physical boundary theorem for the **complete** Clifford module. Determining its one remaining scalar radiation function, excluding invisible atoms, or proving a resonance location remains a separate analytic task.
