# Stationary bright source family

Date: 2026-10-14. Batch: 043. Status: exact decorated source, physical symmetry sign, Weyl compatibility and direct normalization for a stationary long-pair preparation. The passage estimate itself is a separate calculation. The unit [ENTRY](../ENTRY.md) was reread in full.

The orientation-symmetric triangle source below belongs to ordinary type $\Lambda=(6,6,6,0)$ and physical charge-conjugation sign $+1$. Its scalar shape profile is even under $C\mapsto-C$. It is consequently a different physical sector from the dark source of [the preceding stationary family](stationary-contact-source-family.md), which has charge-conjugation sign $-1$. Shape parity cannot change this sign.

## Decorated inclusion

Use regular short lengths

$$
a=R/\sqrt2+\sqrt{3/2}\,C,\qquad
b=R/\sqrt2-\sqrt{3/2}\,C,\qquad
\lambda(R,C)=\frac{(a+b)^3}{2a^3b^3}.
\tag{1}
$$

The complete splitting maps $K_{\pm,u}$ are those of [the decorated vertex](decorated-yukawa-vertex.md). All tensor products retain their grading and the full Cartan Clifford spectator. For a long-pair coefficient $Z$, define

$$
J^+_{R,C,u}Z
=\frac1{\sqrt{2\lambda}}
\left((K_{+,u}\widehat\otimes I)Z,
(I\widehat\otimes K_{-,u})Z\right).
\tag{2}
$$

The two summands are different triangle occupations and are orthogonal. The exact Gram identity

$$
K_{\pm,v}^*K_{\pm,u}=\lambda(v\cdot u)I
\tag{3}
$$

therefore gives

$$
\boxed{(J^+_u)^*J^+_u=I,\qquad
L_{P,v}J^+_u=\sqrt{2\lambda}\,(v\cdot u)I.}
\tag{4}
$$

The bright and dark inclusions are also orthogonal: $(J^+_u)^*J^-_u=0$.

Here $L_{P,v}$ is the actual first merging derivative to the two-quantum long-pair occupation. Its two orientation contributions add. The source is bright already at this first derivative, without using a subleading Cartan or angular term. Equations (2)--(4) hold at every positive spacing, so the source is adapted to the actual aspect ratio across a fixed transverse support.

## Physical sign

Let $\mathcal T$ be transpose followed by reflection perpendicular to the contact plane, with its exact even Clifford implementer. The graded orientation-exchange calculation in [the generic contact coefficient](generic-dark-contact-coefficient.md#physical-symmetry) gives, for homogeneous $x,y$ of parities $p,q$,

$$
\mathcal T_TJ^+_u(x\widehat\otimes y\widehat\otimes c)
=\frac{\zeta(-1)^{pq}}{\sqrt{2\lambda}}
\begin{pmatrix}
K_{+,u}j_-y\widehat\otimes j_+x\\
j_-y\widehat\otimes K_{-,u}j_+x
\end{pmatrix}\widehat\otimes\mathcal T_Cc.
\tag{5}
$$

The common vacuum phase $\zeta$ and the common graded exchange sign also occur in $\mathcal T_P$. Thus

$$
\boxed{\mathcal T_TJ^+_u=J^+_u\mathcal T_P.}
\tag{6}
$$

Keep the isometric stabilizer embeddings

$$
i_C:V_\sigma\longrightarrow\mathcal F_P,\qquad
I_0:V_\sigma\longrightarrow V_\Lambda,\qquad
\sigma=(6,0,0),\quad d_\sigma=714.
\tag{7}
$$

Put $\mathcal A=\mathsf C U(g_\pi)$, where $g_\pi$ is the half-turn in the contact plane and $\mathsf C$ denotes physical color conjugation. The exact signs established in [the extremal selection calculation](extremal-angular-selection.md#unique-target) are

$$
\mathcal A_Pi_C=i_C,\qquad D_\Lambda(g_\pi)I_0=I_0.
\tag{8}
$$

Since $J^+_u$ intertwines the connected plane stabilizer, (6) implies $\mathcal A_TJ^+_ui_C=J^+_ui_C$. The physical action on a body map is the left $\mathcal A_T$ action together with the right $D_\Lambda(g_\pi)^{-1}$ action. Hence

$$
\boxed{\mathcal A_TJ^+_ui_CI_0^*D_\Lambda(g_\pi)^{-1}
=J^+_ui_CI_0^*.}
\tag{9}
$$

The equivariant angular extension and its regular Fourier--Bessel realization preserve (9), exactly as in [the fixed-type physical reconstruction](fixed-type-crossing-packet.md#physical-reconstruction). Physical conjugation leaves both $R$ and the scalar shape coordinate $C=X\cdot Y/|X|$ unchanged. Multiplying by an odd shape profile would therefore still leave physical conjugation positive; it would instead violate the Weyl condition below. In the original $(\Lambda,\mathsf C=-1)$ sector the long-pair occupation is exactly excluded by the established representation selection rule.

## Weyl condition

Let $\delta=U(Q)W_{13}$ be the endpoint-color transposition followed by the half-turn $Q$ in the $(e,f)$ plane. It acts on shape by

$$
\delta:(R,C,q)\longmapsto(R,-C,S_fq).
\tag{10}
$$

At $C=0$ the short-edge reversal has positive graded sign on each complete splitting map. The orientation-symmetric choice in (2) consequently gives

$$
\delta_TJ^+_u=J^+_u\delta_P,
\qquad
\delta_Pi_C=i_C\operatorname{Sym}^6(S_f|_W),
\qquad
D_\Lambda(Q)I_0=I_0\operatorname{Sym}^6(S_f|_W).
\tag{11}
$$

The two last factors cancel in the body coefficient. The result is the positive disconnected character. At unequal spacing the exact short-edge relation is $\tau_{\rm gr}K_\pm(a,b)=K_\pm(b,a)$ in the transported chirality frames. The bosonic tensor exchanges its two short denominators; the graded transpose of the fermion--fermion tensor changes the sign of its scalar coefficient $d$, exactly as $d(b,a)=-d(a,b)$, and preserves its skew two-gamma term. The mixed tensors exchange with their denominators and no extra graded minus. Since $\lambda(a,b)=\lambda(b,a)$, this proves $\delta_T(a,b)J^+(a,b)=J^+(b,a)\delta_P(a,b)$. Thus one may use the transported exact frames on the two reflected supports, without freezing $K_\pm$ at equal spacing.

For $k e_2=\omega$, define the Hilbert--Schmidt unit coefficient

$$
T^+(R,C,\omega)
=714^{-1/2}U_T(k)J^+_{R,C,e_2}i_CI_0^*D_\Lambda(k)^{-1}.
\tag{12}
$$

Stabilizer intertwining makes (12) independent of $k$, smooth and pointwise of norm one. Its transported Weyl relation has positive sign over $(C,\omega)\mapsto(-C,S_f\omega)$. The required scalar condition is therefore

$$
\boxed{g(R,-C)=g(R,C).}
\tag{13}
$$

An even smooth profile can be nonzero at $C=0$. Alternatively choose any profile on $C>0$ and its Weyl-related reflected copy on $C<0$, normalized on the two disjoint supports. The chart can keep the designated long root strictly longest. Its other two long-root Weyl images are then disjoint; extending by the actual finite gauge action and multiplying by $3^{-1/2}$ in the full labeled covering measure gives the physical normalization. Equivalently use quotient measure. These are fixed factors, independent of $h$.

## Fixed-energy source

Choose a compact symmetric regular shape patch and a fixed smooth even profile $g_\epsilon$ with $\|g_\epsilon\|_{L^2(dR\,dC)}=1$. Retain the exact scalar root, central momenta and scalar Hamilton flow of [the stationary family](stationary-contact-source-family.md#actual-scalar-flow):

$$
p_R=p_C=0,\qquad q=0,\qquad
p_q=\nu_E(R,C)\omega,\qquad
\nu_E=\sqrt{\frac{2(E-2\sqrt2R)}{1+C^2/R^2}},\qquad
v_E=(1+C^2/R^2)\nu_E.
\tag{14}
$$

The normalized oriented-ray amplitude is

$$
a^+_{E,\epsilon}(R,C,\omega)
=|S^7|^{-1/2}g_\epsilon(R,C)T^+(R,C,\omega),
\qquad \|a^+_{E,\epsilon}\|_{L^2(\mathrm{HS})}=1.
\tag{15}
$$

Its shape derivatives obey the same fixed-profile semiclassical graph bounds as the preceding dark family. The normal root is uniformly positive on the fixed patch; every finite derivative of the adapted inclusion is bounded there. Use actual scalar backward transport, internal transport, positive physical flux, both physical Cauchy rows, and the complete density, oscillator, angular and endpoint reconstruction. Finite partial waves provide the regular Cartesian realization through the focus. These operations preserve the exact $(\Lambda,\mathsf C=+1)$ sector and the Weyl condition.

The direct lift of a normalized multiplicity coefficient $\Psi$ is

$$
(\mathcal A v)(X,Y)
=\sqrt{\frac{d_\Lambda}{|S^8|}}R^{-4}
U(g)\Psi(R,C,g^{-1}q)D_\Lambda(g)^{-1}v,
\qquad ge_1=X/|X|.
\tag{16}
$$

Its Gram is $I_{V_\Lambda}$ by the exact Jacobian and Schur orthogonality. For stationary data the same identity is applied to the positive-flux norm on the incoming section and its density map, rather than to an unnormalized infinite longitudinal carrier. This fixes the whole ordinary multiplet directly. No coherent-projection norm is divided out.

The [bright stationary passage](stationary-bright-long-pair-passage.md) establishes the $O(h^3)$ physical residual required in [the local stationary correction](local-stationary-schur-correction.md). That linear correction supplies an exact local stationary family with complete Cauchy change $O(h^{3/2})$. The correction can be symmetrized in the prescribed sector, and its theorem is not restricted to a dark polarization. The proved leading $h^{2/3}$ bright passage and remainder $O(h^{3/4})$ therefore survive this correction. Local source existence and a positive local coefficient still do not establish that the family is reached by actual core matching data or escapes to infinity; the finite contact pullback is specified in [the reachable Gram](contact-core-reachable-gram.md).
