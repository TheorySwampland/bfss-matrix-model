# Fixed-type angular crossing seed

Date: 2026-10-14. Batch: 029. Status: explicit finite-band preparation, an exact representation intertwiner, and the leading norm of its full angular projection. The unit [ENTRY](../ENTRY.md) was read in full. The argument constructs contact data in the ordinary type used by [the trapped-core construction](stationary-high-energy-observation.md); it does not establish projected evolution or stationary radiation. The new deductions await independent review.

## Result

The target ordinary Spin(9) type

$$
\lambda_0=(6,6,6,0),\qquad d_{\lambda_0}=4\,744\,224,
\tag{1}
$$

**does occur in the old decorated dark inclusion** $J_u$, once its long-pair/Cartan coefficient is allowed to transform nontrivially under the phase-point stabilizer $H=\operatorname{Spin}(7)$. No higher occupation band is needed. The required coefficient is the symmetric traceless sixth power of the seven-dimensional vector representation,

$$
\sigma_0=(6,0,0),\qquad d_{\sigma_0}=714.
\tag{2}
$$

Its six vector factors comprise the two long fast factors and **all four Cartan half-Clifford factors**. The invariant-coefficient seed in [the earlier full projection](full-angular-projected-packet.md) selected the trivial $H$ representation and therefore missed this possibility.

At a generic unequal-spacing contact with the zero-angular phase point and Gaussian convention of that note, put $R_0=|a|$, $K_0=|b|$. There is an exactly normalized physical coherent seed $f_h$, with dark leading contact polarization, for which

$$
\boxed{
\|P_{\lambda_0}f_h\|^2
=\frac{2\,143\,272\,960}
{\sqrt\pi R_0^7K_0^7\sqrt{R_0^2+K_0^2}}
h^{15/2}(1+o(1)).
}
\tag{3}
$$

Thus $P_{\lambda_0}f_h/\|P_{\lambda_0}f_h\|$ is a well-defined unit vector in exactly the required ordinary type for all sufficiently small $h$. An entire normalized $V_{\lambda_0}$ multiplet is constructed below.

The protected $294$ also reaches this target, but only in its **double-short occupation**, not in its triangle intersection. Each protected orientation supplies one copy through

$$
\tau_0=(6,2,2),\qquad d_{\tau_0}=19\,635.
\tag{4}
$$

For its unit coherent seed $g_h$ the corresponding norm is

$$
\boxed{
\|P_{\lambda_0}g_h\|^2
=\frac{857\,309\,184}
{11\sqrt\pi R_0^7K_0^7\sqrt{R_0^2+K_0^2}}
h^{15/2}(1+o(1)).
}
\tag{5}
$$

Both statements concern concentration at a **phase point**, including nonzero transverse momentum. Every smooth $\lambda_0$ section in the entire main resonant band vanishes at the collinear configuration itself. This compatibility with the singular shape endpoint is explained below; the packet must not be replaced by a nonzero constant collinear trace.

## Physical fiber

Write $G=\operatorname{Spin}(9)$, $G_0=\operatorname{Spin}(8)$ for the long-axis stabilizer, and $H=\operatorname{Spin}(7)$ for the subgroup fixing both the axis $e$ and the bend-momentum direction $u$. The eight-dimensional normal vector is $V$, and the two fast half-spinors are $S_+$ and $S_-$. Set

$$
U_\pm=V\oplus S_\pm.
$$

The physical Cartan module is

$$
\mathcal F_C\simeq
U_+^{\widehat\otimes2}\widehat\otimes
U_-^{\widehat\otimes2}.
\tag{6}
$$

This is the same four-factor realization used in [the moving short sector](moving-short-sector.md). Each one-orientation Cartan factor has dimension $16^2$, and the full Cartan dimension is $16^4=65\,536$. It is not legitimate to remove those factors before angular branching. As an independent identification of the representation, a single physical Cartan $\mathrm{Cl}_{16}$ module restricts to $G_0$ as

$$
(V\oplus S_+)\widehat\otimes(V\oplus S_-),
$$

whose ordinary character is the restriction of $44\oplus84\oplus128$.

Under the actual vector-stabilizer embedding,

$$
V\downarrow H=\mathbf1\oplus\mathbf7,
\qquad S_\pm\downarrow H=\mathbf8,
\qquad U_\pm\downarrow H=U:=\mathbf1\oplus\mathbf7\oplus\mathbf8.
\tag{7}
$$

The four main occupations therefore have the following $H$ representation spaces, including Cartan:

$$
\mathcal F_P\simeq U^{\otimes6},\qquad
\mathcal F_{T_+}\simeq\mathcal F_{T_-}\simeq U^{\otimes7},\qquad
\mathcal F_D\simeq U^{\otimes8}.
\tag{8}
$$

These are representation identifications; the graded tensor convention remains in the physical maps. The full type reduction uses $\operatorname{Hom}_H(V_\lambda,\mathcal F)$, as in [the fixed-type shape operator](fixed-type-shape-crossing.md), rather than $V_\lambda^H$.

## Third-row range

Use orthogonal highest-weight coordinates. Consecutive restriction gives

$$
\begin{aligned}
\lambda_1&\ge\mu_1\ge\lambda_2\ge\mu_2\ge\lambda_3
\ge\mu_3\ge\lambda_4\ge|\mu_4|,\\
\mu_1&\ge\nu_1\ge\mu_2\ge\nu_2\ge\mu_3\ge\nu_3\ge|\mu_4|.
\end{aligned}
\tag{9}
$$

In particular,

$$
\boxed{\lambda_3\le\nu_1.}
\tag{10}
$$

The index on the right is the **first** $H$ weight. Replacing it by $\nu_2$ would incorrectly exclude the desired sector.

Every weight of $U$ has first coordinate at most one, so every highest weight in $U^{\otimes k}$ has $\nu_1\le k$. The bound is attained by the highest tensor $z^{\otimes k}$ from $\mathbf7^{\otimes k}$. Conversely, the $H$ type $(j,0,0)$ occurs for each integer $0\le j\le k$: use $j$ vector factors and the trivial summand in the others. This type occurs once in the restriction of $(j,j,j,0)$. Consequently the following integral upper bounds are sharp, including in the rectangular family relevant here.

| Contact coefficient space | Largest allowed integral $\lambda_3$ |
| --- | ---: |
| Long pair with Cartan | $6$ |
| Either triangle with Cartan | $7$ |
| Double short with Cartan | $8$ |
| Old dark range $\operatorname{im}J_u$ | $6$ |
| Protected triangle intersection | $5$ |
| Protected double-short part | $6$ |

For the entire main band, the exact realized integral third-row range is $0,1,\ldots,8$: each value is achieved by some ordinary type, and values above eight are absent. The other rows still obey (9); this is not a claim that every label with third row at most eight occurs. On the half-integral lattice, the first three maxima are $11/2,13/2,15/2$, respectively, and the last three are $11/2,9/2,11/2$. A half-integral tensor requires an odd number of spinor factors; replacing one maximal vector factor by a spinor lowers the extremal first coordinate by $1/2$. These bounds are attained by the corresponding vector-spinor highest tensors.

For the protected space, $\operatorname{Sym}^4_0(S_\pm)$ restricts irreducibly to the $H$ type $(2,2,2)$. Tensoring with the opposite long orientation adds three copies of $U$; tensoring with the opposite short orientation adds four. This proves the last two bounds and their attainability. Thus the protected triangle cannot represent $\lambda_0$, whereas its double-short part can.

More specifically, restriction of (1) gives

$$
\operatorname{Res}_H V_{\lambda_0}
=\bigoplus_{6\ge b\ge c\ge0}(b-c+1)V_{(6,b,c)}.
\tag{11}
$$

Indeed $\mu=(6,6,t,0)$ and $c\le t\le b$. On the face $\nu_1=6$ of $U^{\otimes6}$, every factor must be the highest vector weight; the only $H$ irreducible there is $(6,0,0)$, once. On the same face of $V_{(2,2,2)}\otimes U^{\otimes4}$, the only irreducible is $(6,2,2)$, once. Equations (9)–(11) therefore identify the target multiplicity precisely, rather than merely proving a weight inequality.

## Dark coefficient

Choose a common positive-root system for $H$ and a Hermitian-unit highest vector

$$
z\in\bigl(\operatorname{span}_{\mathbb R}(e,u)^\perp\bigr)_{\mathbb C},
\qquad z\cdot z=0.
$$

For example, $z=(e_3+i e_4)/\sqrt2$ after choosing the positive-root convention accordingly. Put

$$
C_0=z_{P,+}\widehat\otimes z_{P,-}
\widehat\otimes z_{C,+,1}\widehat\otimes z_{C,+,2}
\widehat\otimes z_{C,-,1}\widehat\otimes z_{C,-,2}.
\tag{12}
$$

Every factor is in its physical $V$ summand. Their norm is one. The complex-bilinear null identity makes $C_0$ traceless, and it is a highest vector of $\sigma_0$. Polarization and $H$ lowering give an isometric embedding

$$
i_C:W_{\sigma_0}=\operatorname{Sym}^6_0(\mathbb C^7)
\longrightarrow\mathcal F_P.
\tag{13}
$$

For short spacings $r,s>0$, use the actual maps and normalization from [the generic dark coefficient](generic-dark-contact-coefficient.md):

$$
J_uC=\frac1{\sqrt{2\kappa}}
\left((K_{+,u}\widehat\otimes I)C,
-(I\widehat\otimes K_{-,u})C\right),
\qquad
\kappa=\frac{(r+s)^3}{2r^3s^3}.
\tag{14}
$$

The complete decorated identities give $J_u^*J_u=I$, $L_uJ_u=0$, and

$$
U_T(k)J_u=J_uU_P(k),\qquad k\in H.
\tag{15}
$$

Thus $j_0=J_ui_C$ is an isometric $H$ intertwiner, and $v_0=j_0z^{\otimes6}$ is the requested explicit unit dark contact polarization. Both triangle occupations and all Cartan factors remain present. The fact that $z\perp u$ is compatible with the splitting: covariance and the exact Gram identity apply to every source coefficient.

There is a unique isometric $H$ embedding

$$
I_0:W_{\sigma_0}\longrightarrow V_{\lambda_0},
\tag{16}
$$

up to phase, through the $G_0$ type $(6,6,0,0)$. One concrete tensor prescription removes any existential ambiguity in (16). Realize $V_{\lambda_0}$ as the harmonic Young component with six columns of height three in $\operatorname{Sym}^6(\Lambda^3\mathbb C^9)$, and let $Q_{\lambda_0}$ be its orthogonal projector. Normalize

$$
Q_{\lambda_0}\bigl[(e\wedge u\wedge z)^{\otimes6}\bigr]
\tag{17}
$$

to length one and use it as the image of $z^{\otimes6}$. The tensor in (17) is a nonzero $H$ highest vector of weight $(6,0,0)$. For nonvanishing, choose unit real $a,b$ orthogonal to $e,u,z,\bar z$ and to one another. The isotropic three-plane with basis $z,(e+ia)/\sqrt2,(u+ib)/\sqrt2$ gives a highest-orbit decomposable three-form whose sixth power pairs nontrivially with the unprojected tensor in (17). Its sixth power lies in the Cartan component selected by $Q_{\lambda_0}$. Applying the same normalized $H$ lowering operators to both highest vectors defines (16).

In the shape multiplicity fiber, an explicit Hilbert–Schmidt unit map is therefore

$$
\boxed{
T_0=\frac1{\sqrt{714}}\,J_ui_CI_0^*
\in\operatorname{Hom}_H(V_{\lambda_0},\mathcal F_T).
}
\tag{18}
$$

Its image is dark for the contact direction $u$. This is the nontrivial stabilizer coefficient absent from the invariant preparation.

## Protected coefficient

Let $s_+$ be a unit highest spinor for $H$, of weight $(1/2,1/2,1/2)$, chosen in the physical $S_+$ factor. Then

$$
p_+=s_+^{\otimes4}
\in\operatorname{Sym}^4_0(S_+)
\tag{19}
$$

has norm one. Its four factors are the two positive-orientation short fast spinors and the two positive-orientation Cartan spinors. Tracelessness follows from the null highest-spinor bilinear. Place a vector $z$ in each of the two negative-orientation short fast factors and its two Cartan factors. The resulting tensor

$$
w_+=p_+\widehat\otimes z^{\otimes4}
\tag{20}
$$

is a unit highest vector of $\tau_0=(6,2,2)$ in double-short occupation. Its first factor is annihilated by every merging map and the stated collinear Yukawa generator, with the scope established in [the moving short sector](moving-short-sector.md).

The unique $H$ occurrence of $\tau_0$ in $V_{\lambda_0}$ passes through $G_0$ type $(6,6,2,0)$. Normalizing the highest vectors and their lowering operators supplies isometries $j_+:W_{\tau_0}\to\mathcal F_D$ and $I_+:W_{\tau_0}\to V_{\lambda_0}$. Hence

$$
T_+=\frac1{\sqrt{19\,635}}j_+I_+^*
\tag{21}
$$

is a second explicit Hilbert–Schmidt unit body coefficient. Interchanging orientations gives another one. Their target-type contributions are independent: the intersection of the two protected spaces is $294_+\otimes294_-$, whose $H$ first weight is at most four and which therefore cannot contain $\lambda_0$ after induction.

This is protection in the specified collinear coefficient model. [The higher-coupling calculation](short-sector-higher-coupling.md) already exhibits terms which leave that protected sector. No invariance under full BFSS dynamics is inferred from (20).

## Exact preparation

Take mass-normalized Jacobi phase data

$$
x_*=(a_1e,a_2e),\qquad \xi_*=(b_1u,b_2u),
\qquad a\cdot b=0,
\tag{22}
$$

with distinct, non-equally-spaced centers, $R_0=|a|>0$, $K_0=|b|>0$. The effective phase-point stabilizer is precisely $H$. The excluded equal-spacing geometry can introduce a second component through an axis reversal and color permutation, so it is not included in the numerical constants (3) and (5).

Use either isometry $j:W_\sigma\to\mathcal F_{x_*}$ from (18) or (21). Start with any smooth local extension of this finite-dimensional map, average over $H$, and shrink an $H$-invariant neighborhood until the extension is injective. Its polar normalization gives smooth fiber isometries $E(x)$ with

$$
E(x_*)=j,\qquad
U_{\rm fast}(k)E(k^{-1}x)=E(x)D_\sigma(k),\quad k\in H.
\tag{23}
$$

Multiplying $E(x)w$ by the scalar Gaussian, carrier and cutoff of [the full angular preparation](full-angular-projected-packet.md#exact-preparation) gives a linear map

$$
S_h:W_\sigma\longrightarrow\mathcal H_{\rm phys},
\qquad S_h^*S_h=I,
\qquad \mathcal U_kS_h=S_hD_\sigma(k).
\tag{24}
$$

Here the common scalar normalization is included, and the exact rotation-equivariant oscillator, half-density and gauge embedding is retained. The seed is exactly in the triangle occupation for $j=j_0$ and in double-short occupation for $j=j_+$. A unit column $S_hw$ is exactly normalized and has the prescribed leading phase-point polarization. The construction makes no energy filtering or dynamical endpoint correction implicit.

Let $I:W_\sigma\to V_{\lambda_0}$ be the unique isometry already specified. An exact full-group intertwiner is

$$
\boxed{
A_h=\frac{d_{\lambda_0}}{d_\sigma}
\int_G\mathcal U_gS_hI^*D_{\lambda_0}(g)^{-1}\,dg.
}
\tag{25}
$$

Multiplicity one in (11) and Schur orthogonality give

$$
A_hI=P_{\lambda_0}S_h,\qquad
A_h^*A_h=N_h^2I_{V_{\lambda_0}},\qquad
N_h^2=\|P_{\lambda_0}S_hw\|^2
\tag{26}
$$

for every unit $w\in W_\sigma$. Consequently $A_h/N_h$ is the requested normalized exact $G$ multiplet whenever $N_h>0$. This construction explicitly implements the multiplicity fiber; it does not identify $\operatorname{Hom}_H(V_\lambda,\mathcal F)$ with scalar invariant vectors.

## Projection norm

The scalar coherent overlap at (22) has vanishing phase because $a\cdot b=0$, and real exponent

$$
-\frac{R_0^2|e-ge|^2+K_0^2|u-gu|^2}{4h}.
$$

Its stationary set is $H$. On $g=k\in H$, the fiber overlap for $f_h=S_hw$ is exactly

$$
\langle f_h,\mathcal U_kf_h\rangle
=\langle w,D_\sigma(k)w\rangle.
\tag{27}
$$

In an $O(\sqrt h)$ neighborhood of $H$, the smooth fiber factor tends to this matrix coefficient. The same local Gaussian domination used for the invariant seed applies to the finite-dimensional isometric extension (23). The quotient integral is

$$
\mathcal C(R_0,K_0)h^{15/2}(1+o(1)),\qquad
\mathcal C(R_0,K_0)=
\frac{322\,560}{\sqrt\pi R_0^7K_0^7\sqrt{R_0^2+K_0^2}}.
\tag{28}
$$

For any fixed ordinary label, the remaining stabilizer integral is

$$
\int_H\overline{\chi_\lambda(k)}
\langle w,D_\sigma(k)w\rangle\,dk
=\frac{m(\lambda,\sigma)}{d_\sigma},
\tag{29}
$$

where $m(\lambda,\sigma)=\dim\operatorname{Hom}_H(W_\sigma,V_\lambda)$. The trace in the character averages every diagonal matrix coefficient; orthogonality leaves $\|w\|^2/d_\sigma$ for each occurrence. Therefore

$$
\boxed{
\|P_\lambda S_hw\|^2
=d_\lambda\frac{m(\lambda,\sigma)}{d_\sigma}
\mathcal C(R_0,K_0)h^{15/2}(1+o(1)).
}
\tag{30}
$$

If the multiplicity is zero, the projection vanishes exactly by (24). If it is positive, (30) proves nonvanishing for small $h$ without an unproved generic-projection premise. For $\sigma=\sigma_0,\tau_0$, the multiplicity at (1) is one. Rational Weyl dimensions give

$$
\frac{d_{\lambda_0}}{714}=\frac{46\,512}{7},\qquad
\frac{d_{\lambda_0}}{19\,635}=\frac{93\,024}{385},
$$

which produce (3) and (5). These dimensions can be evaluated directly from the $B_r$ Weyl product

$$
\dim V_\eta=
\prod_i\frac{\eta_i+\rho_i}{\rho_i}
\prod_{i<j}\frac{(\eta_i+\rho_i)^2-(\eta_j+\rho_j)^2}{\rho_i^2-\rho_j^2},
\qquad \rho_i=r-i+\tfrac12.
$$

The exact arithmetic was evaluated with `uv run python` and rational numbers. No large physical matrix or previous numerical certificate is needed.

## Collinear trace

At the configuration stratum the stabilizer is $G_0$, and the allowed trace is

$$
\operatorname{Hom}_{G_0}
\left(\operatorname{Res}_{G_0}V_{\lambda_0},\mathcal F_0\right).
\tag{31}
$$

Every $G_0$ constituent of $V_{\lambda_0}$ has highest weight $(6,6,t,0)$, $0\le t\le6$. Its first two coordinates sum to twelve. In $V\oplus S_\pm$, every weight has $w_1+w_2\le1$. Hence a product of at most eight such factors has no constituent whose first two highest coordinates sum to twelve. The space (31) is zero for the whole main band.

There is therefore no conflict between the nonzero phase-point projections (3), (5) and their zero pointwise trace. The transverse carrier and its group projection create the required angular harmonic dependence. In the normal Taylor series, a degree-$l$ polynomial adds at most $l$ to the support functional $w_1+w_2$. The universal lower bounds on its first nonzero harmonic degree are consequently

$$
\boxed{
l\ge6\quad(P),\qquad
l\ge5\quad(T),\qquad
l\ge4\quad(D).
}
\tag{32}
$$

All three bounds in (32) are sharp for the indicated occupation. For $k=6,7,8$, the vector tensor power in that occupation contains the $G_0$ type $(6,k-6,0,0)$. Tensoring with the spherical harmonic $\mathcal H_{12-k}$ contains $(6,6,0,0)$: the Young diagram is completed by a horizontal strip in its second row, with no trace needed on a highest isotropic tensor. The corresponding $G_0$ constituent is admitted by $\lambda_0$. The extended normalized map $(v,C)\mapsto J_vC$ is an isometry from $V\otimes\mathcal F_P$ into the triangle fiber, by $J_v^*J_w=(v\cdot w)I$. It therefore also contains the $(6,1,0,0)$ constituent giving the sharp degree five.

The protected double-short part has a stronger sharp minimum:

$$
\boxed{l_{\mathrm{protected}}=6.}
\tag{33}
$$

Its relevant $G_0$ target is $(6,6,2,0)$, since this is the unique restriction constituent containing the body type $(6,2,2)$. The coarse support bound would permit degree four. At degree four, however, $w_1+w_2=12$ saturates every tensor factor. The residual $\operatorname{Spin}(4)\simeq\mathrm{SU}(2)\times\mathrm{SU}(2)$ on that face acts on $294_+$ with spin two under its first factor. The saturated faces of the opposite $U_-$ factors and of $\mathcal H_4$ are trivial under that same factor. The target $(6,6,2,0)$ instead has spin one there, so it is absent. Interchanging orientations interchanges the two residual factors and gives the same exclusion. Odd degrees are excluded by the central element of Spin(8) which is $+1$ on $S_+$ and $-1$ on both $V$ and $S_-$: the protected double-short fiber and the target have character $+1$, whereas $\mathcal H_l$ has character $(-1)^l$. Finally, the fiber contains $(6,2,2,2)$ and orthogonal harmonic-tensor multiplication gives

$$
(6,2,2,2)\otimes\mathcal H_6\supset(6,6,2,0)
$$

once, with common interlacing diagram $(6,2,2,0)$. This proves (33).

A pointwise condition $F(x)\in\operatorname{im}J_{x/|x|}$ is stricter than belonging to the span of all $J_u$ images. For example, take a homogeneous harmonic $C_6(x)$ of normal degree six and total $G_0$ type $(6,6,0,0)$ in $\mathcal H_6\otimes\mathcal F_P$. Then

$$
\begin{aligned}
F(x)&=J_xC_6(x)=F_7(x)+|x|^2F_5(x),\\
F_5(x)&=\frac1{18}\sum_{a=1}^8J_{e_a}\partial_aC_6(x).
\end{aligned}
\tag{34}
$$

Both terms are nonzero. On $S^7$ their squared norm fractions are $2/3$ and $1/3$, respectively: $\|F\|^2=\|C_6\|^2$, while $\|\nabla C_6\|^2=6(12+6)\|C_6\|^2$ gives $\|F_5\|^2=\|F\|^2/3$. Thus the lowest spherical degree is five, but this smooth pointwise-dark completion starts at radial degree seven. Polynomial divisibility after applying the isometric inverse of the extended $J$ map shows that every polynomial pointwise-$J_x$ section has the form $J_xC(x)$; the source already needs degree at least six. Equation (34) describes that particular constrained section, not the arbitrary extension used in (23).

These are restrictions of smooth Cartesian sections and agree with the regular $\rho^lg(\rho^2)$ endpoint in [the reduced shape operator](fixed-type-shape-crossing.md). They are not a claim that a normalized projected packet remains a constant-polarization Gaussian near $\rho=0$.

## Next-slope intersection

The nonzero next scalar-ray coefficient computed independently in [the symmetric next passage](symmetric-next-passage.md) misses the particular high-row dark type constructed here. This is a new intersection between the coefficient and angular calculations, not an assertion of vanishing projected evolution.

At equal spacing, with that calculation's canonical endpoint convention and no order-$h$ source preparation correction, the complete boson-pair to boson-pair next slope is

$$
D_{BB}=-\frac{i}{\sqrt8}I_{64}\otimes S,
\qquad S=E^t\gamma_u\zeta,
\tag{35}
$$

where

$$
E=\theta_{11}-\theta_{33},\qquad
\zeta=\theta_{11}-2\theta_{22}+\theta_{33},
\qquad \{E_\alpha,E_\beta\}=2\delta_{\alpha\beta},
\quad\{\zeta_\alpha,\zeta_\beta\}=6\delta_{\alpha\beta},
\quad\{E_\alpha,\zeta_\beta\}=0.
$$

Since $H$ fixes $u$, the two normalized Clifford families $x=E$ and $y=\gamma_u\zeta/\sqrt3$ transform in the same real $H$ representation $\mathbf8\oplus\mathbf8$. Their complex Fock polarization identifies the Cartan space with $\Lambda^*(\mathbf8\oplus\mathbf8)$. For $a=(x+iy)/2$ and exterior degree $k$,

$$
iS=\sqrt3(2k-16).
\tag{36}
$$

The opposite creation convention reverses this sign, with the same kernel. The sixteen one-particle weights consist of eight with first coordinate $1/2$ and eight with first coordinate $-1/2$. Consequently

$$
\max_{\Lambda^k(\mathbf8\oplus\mathbf8)}w_1
=\frac12\min(k,16-k).
\tag{37}
$$

The Cartan $H$ type $(4,0,0)$ can therefore occur only at $k=8$, and $S$ annihilates its entire irreducible space. The six-factor source type $(6,0,0)$ saturates the fast bound two and the Cartan bound four, so it lies in

$$
(BB)_{(2,0,0)}\otimes(\mathcal F_C)_{(4,0,0)}.
\tag{38}
$$

All of (38) relevant to the Cartan product is killed by (35). Moreover, every possible long-pair output of type $(6,0,0)$ is boson–boson: the boson–fermion and fermion–fermion targets have first weights at most $11/2$ and $5$ after including Cartan. The complete slope is $H$ equivariant, so it has no other target for this source. Hence

$$
\boxed{D\big|_{\sigma_0}=0,\qquad
\text{equivalently the next canonical long-pair slope vanishes on }J_uW_{(6,0,0)}.}
\tag{39}
$$

In the $J_u$ family every ordinary label with integral $\lambda_3=6$ must use precisely this source $H$ type, so the same body-coefficient zero applies throughout that extremal row. This conclusion concerns the newly calculated equal-spacing slope and the contact multiplicity fiber. The number polarization depends on $u$; no globally fixed exterior-degree decomposition of an arbitrary Spin(9) packet is asserted. The norm statements (3) and (5) use generic unequal spacing, and (39) does not extrapolate the equal-spacing coefficient to unequal spacing.

## Scope

The result supplies an exact unit packet and a full ordinary multiplet in the target high-third-row sector, with a positive explicit normalization constant. It also locates the protected alternative within the correct occupation. The main band reaches integral third row eight; the old $J_u$ reaches six; its protected triangle counterpart only reaches five. The newly nonzero equal-spacing next scalar-ray slope nevertheless vanishes on the extremal dark source needed by $\lambda_0$.

The full projection costs $h^{-15/4}$ in normalization. The earlier absolute packet remainder cannot be divided by that shrinking norm to prove projected propagation. Nor does $L_uJ_u=0$ imply an exact pointwise kernel for the fully projected spatial field: the invariant-coefficient radial cancellation was a special coherent identity. A fixed-type evolution must retain the compensated angular operator, its inherited endpoint, internal transport and the specified preparation. The finite-band source corrections of [the exact dark preparation](exact-dark-preparation.md), when used, must be transported through that same angular construction with their own estimates.

Thus local crossing preparation now reaches the exact angular label of the trapped-core obstruction. The missing step is an evolution and stationary observation theorem in that normalized multiplicity space, not a representation-theoretic obstruction to preparing the label.

The subsequent [extremal selection rule](extremal-angular-selection.md) fixes the physical conjugation sign, proves exact long-pair exclusion in the negative sector, and identifies the extra equal-spacing Weyl condition. The [direct fixed-type packet](fixed-type-crossing-packet.md) supplies normalized double-short propagation with an odd aspect Hermite factor. These continuations do not import the generic coherent projection constant into the symmetric phase point.
