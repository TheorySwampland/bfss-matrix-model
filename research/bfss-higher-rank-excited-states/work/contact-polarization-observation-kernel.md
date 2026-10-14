# Contact polarization observation kernel

Date: 2026-10-14. Batch: 039. Status: an exact Gram and kernel for a family of leading finite-fiber contact-to-higher-pair coefficients, pending independent review. The unit [ENTRY](../ENTRY.md) was reread in full. The calculation retains the complete Cartan Clifford module and uses the existing exact planar internal transport and complete selected two-transfer row. No unchanged certificate was rerun.

Changing the bend speed, with the final highest polarization fixed, does not increase this coefficient family's rank. Rotating that polarization under the pointwise plane stabilizer gives an exact rank-$714$ Gram. In the previously prepared ordinary type $(6,6,6,0)$ this is its unique contact multiplicity coefficient; $714$ is the dimension of a stabilizer representation, not a count of independent ordinary-type multiplicities.

## Intrinsic coefficient

Fix the oriented center plane $\Pi=\operatorname{span}(e,u)$ and its pointwise stabilizer $H=\operatorname{Spin}(7)$. At equal collinear spacing $a>0$, let

$$
\mathcal E
=U_+\widehat\otimes U_-\widehat\otimes\mathcal F_C,
\qquad
\mathcal F_C
\simeq U_+^{\widehat\otimes2}\widehat\otimes
U_-^{\widehat\otimes2}.
\tag{1}
$$

The two initial factors are the decorated long-pair coefficient factors. All four Cartan half-Clifford factors are included. As an ordinary $H$ representation,

$$
\mathcal E\simeq U^{\otimes6},
\qquad U=\mathbf1\oplus\mathbf7\oplus\mathbf8.
\tag{2}
$$

The physical maps retain their graded tensor convention. Let $J_u:\mathcal E\to\mathcal F_T$ be the isometric decorated dark inclusion, and put

$$
\mathcal B=L_DY_TJ_u.
\tag{3}
$$

Here $L_D$ is the first bending derivative into the double-short occupation and $Y_T$ is the complete collinear internal Yukawa operator. The [decorated kernel identity](decorated-crossing-kernel.md) gives

$$
\mathcal B^*\mathcal B=\frac{24}{a^4}I_{\mathcal E}.
\tag{4}
$$

Thus the contact coefficient itself has no kernel, including for entangled fast and Cartan data. Any kernel found below is a kernel of the specified later observation.

Let $U_v$ be the complete internal double-short transport along the actual symmetric principal ray starting with bend speed $v$, continued to its equilateral event of side length $s_v$. Define the intrinsic two-transfer tensor there by

$$
\mathcal Q_v
=B_{P_4M_1}B_{M_1D}+B_{P_4M_2}B_{M_2D},
\qquad
\mathcal T_v=\mathcal Q_vU_v\mathcal B.
\tag{5}
$$

The intermediate occupations are $M_1=(0,2,2)$ and $M_2=(2,0,2)$; $D=(2,2,0)$ and $P_4=(0,0,4)$. Equation (5) is a finite-fiber coefficient, before the contact and crossing stationary-phase multipliers and before slow packet propagation. It does not denote the complete finite-$h$ BFSS observation map.

Every map in (3) and (5) is $H$ equivariant in the fixed planar geometry. The connection and constrained source-gauge terms are those already included in [collinear internal transport](collinear-internal-transport.md) and [planar double-pair transport](planar-double-pair-transport.md). In particular $U_v$ is not a bosonic compression or a Cartan expectation value.

## Single row

Let $z\in\Pi^\perp_{\mathbb C}$ be the unit highest null vector. Write

$$
C_0=z_{P,+}\otimes z_{P,-}\otimes c_4,
\qquad \|C_0\|=1,
\qquad \beta(a)=\mathcal B C_0,
\tag{6}
$$

where $c_4$ is the unit Cartan highest vector of type $(4,0,0)$. The source vector $C_0$ is the highest vector of

$$
\sigma=(6,0,0),
\qquad
d_\sigma=\binom{12}{6}-\binom{10}{4}=714.
\tag{7}
$$

This type occurs once in the whole space (2). Indeed each $U$ factor has first weight coordinate at most one. To reach six, every factor must use the unique highest vector weight of its $\mathbf7$ summand. Thus the entire weight-$6e_1$ space is the single line $\mathbb C C_0$, and the entire highest-first-coordinate face is one copy of $\sigma$. Denote its orthogonal projector by $P_\sigma$.

Use the normalized final vector and the two normalized double-short vectors from [the complete equilateral row](complete-equilateral-transfer.md):

$$
\begin{aligned}
p&=\frac{a_{13}^{2}-b_{13}^{2}}{2\sqrt2}\otimes c_4,\\
d&=\frac{a_{12}a_{23}-b_{12}b_{23}}{\sqrt2}\otimes c_4,\\
e_D&=\frac{(a_{12}-b_{12})\chi_{23}
-\chi_{12}(a_{23}-b_{23})}{2}\otimes c_4.
\end{aligned}
\tag{8}
$$

The notation $e_D$ distinguishes this coefficient from the spatial axis $e$. All three vectors are highest vectors of $\sigma$ in their respective fibers. The complete selected row, with its fermionic input, is

$$
\langle p,\mathcal Q_v\,\cdot\,\rangle
=\frac8{s_v^4}\langle d+\sqrt3e_D,\,\cdot\,\rangle.
\tag{9}
$$

Since $\mathcal T_v$ is equivariant, $\mathcal T_v^*p$ is a highest vector of type $\sigma$ in $\mathcal E$. The unique source line just identified proves the exact row identity on the entire decorated source:

$$
\boxed{
\langle p,\mathcal T_v C\rangle
=t_v\langle C_0,C\rangle,
\qquad C\in\mathcal E,
}
\tag{10}
$$

where

$$
t_v=\frac8{s_v^4}
\langle d+\sqrt3e_D,U_v\beta(a)\rangle.
\tag{11}
$$

No claim about a small selected source block is needed for (10): uniqueness was proved in the full space (2).

The established large-speed expansion is

$$
\langle d+\sqrt3e_D,U_v\beta(a)\rangle
=\frac{9i\sqrt3(\sqrt6-2)}{2a^{3/2}v}+O(v^{-3}).
\tag{12}
$$

Since $s_v=2a+O(v^{-2})$ along the actual ray, this yields

$$
\boxed{
t_v=\frac{9i\sqrt3(\sqrt6-2)}{4a^{11/2}v}+O(v^{-3}),
\qquad
|t_v|^2=\frac{243(\sqrt6-2)^2}{16a^{11}v^2}+O(v^{-4}).
}
\tag{13}
$$

Here the source is $C_0$ of unit norm; the vector $\beta(a)$ has norm squared $24/a^4$ and has not been renormalized. In particular $t_v\ne0$ for sufficiently large fixed $v$.

The same rank-one conclusion holds for any other planar history for which the corresponding coefficient is defined and remains $H$ equivariant. Only its scalar $t$ can change. Thus neither a speed family nor an arbitrary family of such histories can increase the rank of the fixed row (10).

## Polarization Gram

Let $p_g=U_{P_4}(g)p$ for $g\in H$, and use normalized Haar measure $dg$. Equivariance and (10) give

$$
\mathcal R_{g,v}C
:=\langle p_g,\mathcal T_v C\rangle
=t_v\langle U_{\mathcal E}(g)C_0,C\rangle.
\tag{14}
$$

Schur orthogonality, with the trace normalized by $\|C_0\|^2=1$, proves

$$
\boxed{
\int_H\mathcal R_{g,v}^*\mathcal R_{g,v}\,dg
=\frac{|t_v|^2}{714}P_\sigma.
}
\tag{15}
$$

Consequently, for any sufficiently large fixed admissible $v$,

$$
\int_H|\mathcal R_{g,v}C|^2\,dg
=\frac{|t_v|^2}{714}\|P_\sigma C\|^2,
\qquad
\ker\{\mathcal R_{g,v}:g\in H\}
=\mathcal E\ominus V_\sigma.
\tag{16}
$$

Thus this family determines and controls the full $714$-dimensional source polarization component even when arbitrary other contact components are present. They cannot cancel its measured component.

Equivalently, let $I_P:V_\sigma\to\mathcal F_{P_4}$ be the isometric intertwiner taking the highest source vector to $p$. If $\{C_j\}_{j=1}^{714}$ is an orthonormal basis of the source copy, then the $714$ final vectors $p_j=I_PC_j$ give

$$
\sum_{j=1}^{714}
|\langle p_j,\mathcal T_v C\rangle|^2
=|t_v|^2\|P_\sigma C\|^2.
\tag{17}
$$

These vectors lie in the linear span of the physical polarization orbit. The factor $714$ in (15) is therefore only the normalization of the redundant Haar family.

More generally, let $\mu$ be a positive speed measure for which the following integral is finite, and set $\tau_\mu=\int|t_v|^2d\mu(v)$. Then the two family Grams are exactly

$$
\begin{aligned}
G_{\mathrm{speed}}&=\tau_\mu|C_0\rangle\langle C_0|,\\
G_{\mathrm{polarization,speed}}&=\frac{\tau_\mu}{714}P_\sigma.
\end{aligned}
\tag{18}
$$

If $\tau_\mu>0$, their ranks are respectively $1$ and $714$, with kernels $C_0^\perp$ and $V_\sigma^\perp$. A single nonzero row speed suffices. Varying speed changes the positive scalar and does not remove either kernel.

## Endpoint gauge

The argument is intrinsic to the retained physical fibers. To state explicitly its covariance, let $S,F_i,F_f,P$ be unitary changes of the source, initial double-short, final double-short and final higher-pair frames. With all vectors transformed in the same convention,

$$
\begin{aligned}
\mathcal B'&=F_i^*\mathcal B S,&
U_v'&=F_f^*U_vF_i,\\
\mathcal Q_v'&=P^*\mathcal Q_vF_f,&
p'&=P^*p.
\end{aligned}
\tag{19}
$$

Hence $\mathcal T_v'=P^*\mathcal T_vS$, the selected row becomes $\mathcal R_{g,v}'=\mathcal R_{g,v}S$, and every source Gram is conjugated by $S$:

$$
G'=S^*GS,
\qquad C_0'=S^*C_0,
\qquad P_\sigma'=S^*P_\sigma S.
\tag{20}
$$

The dark inclusion must be transformed with this source frame; holding $J_uC_0$ fixed while changing its endpoint reconstruction is a different preparation. For a smooth equivariant semiclassical source gauge, (19)–(20) apply to its induced leading fiber map. The higher-order terms in the exact physical source reconstruction must still be retained in the actual passage comparison; they are not eliminated by (15). The [complete contact history](complete-contact-higher-pair-observation.md) supplies that separate physical comparison for the established source preparation.

## Physical qualification

The [angular branching calculation](angular-crossing-seed.md) gives

$$
\operatorname{Res}_H V_{(6,6,6,0)}
=\bigoplus_{6\ge b\ge c\ge0}(b-c+1)V_{(6,b,c)}.
\tag{21}
$$

Its intersection with (2) is exactly the single copy $V_\sigma$. Thus (15) is positive on the unique contact multiplicity coefficient of this ordinary type. The fixed-type, physical conjugation sign and disconnected Weyl preparation are those of [extremal angular selection](extremal-angular-selection.md): the dark source has $C=-1$, and at symmetric shape its lift requires the appropriate odd shape profile. Simultaneously transporting the source, detector and angular lift under physical rotations preserves the ordinary type, conjugation sign and Weyl admissibility. The polarization orbit (14) supplies no replacement for the required shape profile.

## Separate source type

The following physical lift is a separate representation calculation, pending independent review. It is not needed for (15), and it is outside the ordinary type $(6,6,6,0)$.

There is an algebraic obstruction to extending vector-pair detection to arbitrary contact data. The source (2) contains once

$$
\sigma_{\mathrm{sp}}=(3,3,3),
\qquad
\dim V_{\sigma_{\mathrm{sp}}}
=\binom{13}{6}-\binom{11}{4}=1386,
\tag{22}
$$

generated by the tensor of the six highest spinor vectors. For the weight functional $\ell(\nu)=\nu_1+\nu_2+\nu_3$, this vector has $\ell=9$. Every product of two mixed bosonic vector-pair polarizations is an image of $\operatorname{Sym}^2(\mathbf7\oplus\mathbf7)$, with $\ell\le2$; the full Cartan factor $U^{\otimes4}$ adds at most six. Thus this enlarged vector-pair target has no $\sigma_{\mathrm{sp}}$, even with arbitrary Cartan output. Every equivariant planar transport followed by detection in that target annihilates $V_{\sigma_{\mathrm{sp}}}$, whereas (4) proves its contact output is nonzero. This is not an obstruction for all four-boson polarizations, whose other pair representations were not included in this target.

An admissible ordinary type for this source is

$$
\lambda_{\mathrm{sp}}=(3,3,3,0).
\tag{23}
$$

The $\operatorname{Spin}(9)\downarrow\operatorname{Spin}(8)\downarrow H$ interlacing conditions force the intermediate weight to be $(3,3,3,0)$ when the final weight is $\sigma_{\mathrm{sp}}$. This embedding occurs once. Its angular highest tensor is

$$
(z_1\wedge z_2\wedge z_3)^{\otimes3},
\qquad z_j\in\Pi^\perp_{\mathbb C},
\tag{24}
$$

with the $z_j$ mutually orthogonal isotropic highest directions. It uses only transverse indices, so the plane rotation $g_\pi$ acts as $+1$ on this embedded $H$ type.

The canonical compensated involution $\mathcal A=C U(g_\pi)$ also has sign $+1$ on the unique $\sigma_{\mathrm{sp}}$ in $\mathcal E$. To check the fast pair, choose $\gamma_ev=v$ and identify its opposite spinor by $\gamma_uv$. The one-creator spin map $-\gamma_e\gamma_u$ sends $v\mapsto\gamma_uv$ and $\gamma_uv\mapsto-v$, while exchanging the two root creators contributes the other minus. The symmetric Pin-identified pair therefore has sign $+1$. Each pair of Cartan half-spinors in the highest coefficient is the transverse $\Lambda^3(\Pi^\perp)=\mathbf{35}_0\subset\mathbf{84}$ of one physical Cartan Clifford module. It is fermion-even and has plane weight zero, so each Cartan factor also has sign $+1$. The established identity $\mathcal A_TJ_u=-J_u\mathcal A_P$ gives sign $-1$ on the dark source. Combining this with (24) yields physical $C=-1$ in (23).

At equal spacing, let $\delta=U(Q)W_{13}$, where $Q$ is the rotation by $\pi$ in $\operatorname{span}(e,f)$ with $f\in\Pi^\perp$. Its transverse action is the reflection $S_f$. On the two fast spinors, the common Pin-identified map is $R_{\mathrm{sp}}=\gamma_u\gamma_e\gamma_f$, a lift of $-S_f\in SO(7)$, together with a minus from exchanging the creators. Their symmetric highest component is $\Lambda^3(\Pi^\perp)$; on it $R_{\mathrm{sp}}\otimes R_{\mathrm{sp}}$ acts as $\Lambda^3(-S_f)=-\Lambda^3(S_f)$, so the exchange minus cancels. Each Cartan $\mathbf{35}_0\subset\mathbf{84}$ has the same $\Lambda^3(S_f)$ action; the Cartan color parity in $W_{13}$ is positive on its even $\mathbf{84}$. Consequently $\delta_P$ on (22) matches the angular action on (24). The dark inclusion introduces the same extra minus as in the established identity $\delta_TJ_u=-J_u\delta_P$. In the established Jacobi coordinates $X=Re$ and $Y=C_{\mathrm{sh}}e+q$, with $q\perp e$, the asymmetry is $C_{\mathrm{sh}}=X\cdot Y/|X|$. Multiplying the angular lift by an odd function of this asymmetry, for example the first normalized Hermite profile, repairs the disconnected condition. Equivariant source reconstruction, angular induction and Weyl saturation then give an admissible source in the separate sector $(\lambda_{\mathrm{sp}},C=-1)$.

This lift concerns the physical admissibility of the source coefficient, including its shape zero. The zero detector coefficient remains a statement about the specified planar finite-fiber family. It does not assert a kernel for its complete spatial evolution.

## Scope

Finally, exactness in (10), (15) and (18) refers to the finite-fiber operator (5). The actual finite-$h$ contact-to-higher-pair map has scalar stationary-phase factors, slow profile transport, endpoint reconstruction, and a remainder. Its leading coefficient inherits these Grams after those factors are included. A lower bound for an actual family requires uniform control of that remainder on the chosen profile space. Its higher-order terms need not annihilate the finite-fiber kernel above. No exact full-evolution kernel, asymptotic emission bound, or eigenstate conclusion follows from this note.
