# Binary source angular return frame

Date: 2026-10-22. Batch: 077. Status: a new exact two-harmonic Gram and radial-return identity for the original angular source. Its centered compensated-Casimir column is pointwise bright in the admissible $D220$ triangle frame. One additional specified return row resolves cancellation between the original degree-five and degree-seven source projections. The actual eigenvalue equation supplies that row only together with its complete forcing. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The inputs are the original [fixed-type crossing packet](fixed-type-crossing-packet.md), its accepted [shell identities](fixed-type-shell-calculation.md), the exact [source adjoint reduction](binary-source-adjoint-reduction.md), and the [triangle coupling frame](binary-source-coupling-propagation.md). The new rational two-harmonic arithmetic is fully displayed in (3)–(8), using only the weights $1/3,2/3$ and Casimir eigenvalues $55,91$. It imports no old coefficient code and reruns no previous certificate.

## Original normalized angular space

Retain the actual source coefficient

$$
T=T_5+T_7,\qquad
\mathcal C T_5=55T_5,\qquad
\mathcal C T_7=91T_7,
\tag{1}
$$

where $\mathcal C=C_8(T)$ is the complete compensated Spin(8) Casimir. It contains the fast, Clifford, ordinary and mixed angular actions. It is not the ordinary Casimir alone.

Use the normalized angular inner product

$$
\langle A,B\rangle_{\rm ang}
=\frac1{\Omega_7}\int_{S^7}
\operatorname{Tr}(A(\omega)^*B(\omega))\,d\omega,
\qquad \Omega_7=|S^7|.
\tag{2}
$$

The accepted source normalization gives

$$
\|T\|_{\rm ang}^2=1,\qquad
\|T_5\|_{\rm ang}^2=\frac13,\qquad
\|T_7\|_{\rm ang}^2=\frac23,\qquad
\langle T_5,T_7\rangle_{\rm ang}=0.
\tag{3}
$$

The same Hilbert–Schmidt pairings are constant in direction by equivariance. The full physical Spin(9) lift uses its original Schur factor. Consequently a common unit radial and tangential profile transfers these angular Grams to the corresponding physical multiplet Grams, tensored with $I_{V_\Lambda}$. This is a kinematic normalization before the original nonunitary filters and reconstruction; those later operators retain their actual mass matrix.

## New two-harmonic matrix

The mean and centered variance of the actual Casimir are

$$
\boxed{
\langle T,\mathcal CT\rangle_{\rm ang}=79,\qquad
\|(\mathcal C-79)T\|_{\rm ang}^2=288.
}
\tag{4}
$$

Thus the complete uncentered and centered Grams are

$$
\begin{aligned}
\operatorname{Gram}(T,\mathcal CT)
&=\begin{pmatrix}1&79\\79&6529\end{pmatrix},\\
\operatorname{Gram}(T,(\mathcal C-79)T)
&=\begin{pmatrix}1&0\\0&288\end{pmatrix}.
\end{aligned}
\tag{5}
$$

Define the normalized companion column

$$
\boxed{
T_\perp=\frac{(\mathcal C-79)T}{12\sqrt2}
=\frac{T_7-2T_5}{\sqrt2}.
}
\tag{6}
$$

Then

$$
\boxed{
\operatorname{Gram}(T,T_\perp)=I_2,\qquad
[\mathcal C]_{(T,T_\perp)}
=\begin{pmatrix}
79&12\sqrt2\\
12\sqrt2&67
\end{pmatrix}.
}
\tag{7}
$$

The last matrix has trace $146$, determinant $5005$ and eigenvalues $55,91$. In the orthonormal harmonic basis $e_5=\sqrt3T_5$, $e_7=\sqrt{3/2}T_7$, the change of basis is

$$
[\,T,T_\perp\,]
=[\,e_5,e_7\,]
\begin{pmatrix}
1/\sqrt3&-\sqrt{2/3}\\
\sqrt{2/3}&1/\sqrt3
\end{pmatrix}.
\tag{8}
$$

No part of the unknown physical field is truncated to these two columns. They are precisely the two original angular source directions whose projections are being measured.

## Admissible triangle component

Let $J_\omega$ be the normalized original dark inclusion, and let $L_{D,\omega}$ be the complete decorated derivative into $D=(2,2,0)$. Write

$$
\lambda_K=\frac{(a+b)^3}{2a^3b^3}.
\tag{9}
$$

The accepted coefficient identities are

$$
J_i^*J_j=\delta_{ij}I,\qquad
T(\omega)=J_\omega C_6(\omega),\qquad
T_5=\frac1{18}\sum_iJ_i\partial_iC_6.
\tag{10}
$$

The ordered identity in (10), rather than only its symmetrization, follows from equations (2)–(3) of [aspect-ratio Clifford rotation](aspect-ratio-clifford-rotation.md#rotation). In each orientation they give

$$
\lambda_K^{-1/2}K_{\pm,u}
=\mathcal U_{\pm,\theta}F_{\pm,u}(0),
\qquad
F_{\pm,u}(0)x=x\widehat\otimes u_B,
\qquad
\theta=\arctan\sqrt{b/a}.
\tag{10a}
$$

The unitary $\mathcal U_{\pm,\theta}$ is the same for every bend $u$. Thus $K_{\pm,i}^*K_{\pm,j}=\lambda_K\delta_{ij}I$ as an ordered product. The original dark inclusion has two orthogonal triangle orientations,

$$
J_i=\frac1{\sqrt{2\lambda_K}}
\binom{K_{+,i}\widehat\otimes I}{-I\widehat\otimes K_{-,i}},
\qquad
J_i^*J_j
=\frac{
K_{+,i}^*K_{+,j}\widehat\otimes I
+I\widehat\otimes K_{-,i}^*K_{-,j}
}{2\lambda_K}
=\delta_{ij}I.
\tag{10b}
$$

The splitting maps are even, so these contractions retain the displayed signs in the graded tensor product. The untouched full Cartan factor tensors through the identity. No antisymmetric contraction is being discarded.

Euler's homogeneous identity for $C_6$ therefore gives

$$
J_\omega^*T_5=\frac13C_6,\qquad
J_\omega^*T_7=\frac23C_6,\qquad
\boxed{J_\omega^*T_\perp=0.}
\tag{11}
$$

This is pointwise, with the entire right ordinary index and Cartan fiber retained.

Put

$$
\mathcal A_D(\omega)=\sum_iL_{D,i}\nabla_i^S T(\omega).
\tag{12}
$$

The accepted angular identity is
$\mathcal A_D=-18L_{D,\omega}T_5$, with pointwise squared Hilbert–Schmidt norm $72\lambda_K$. Since $L_{D,\omega}T=0$, equation (6) gives the new normalized row

$$
\boxed{
L_{D,\omega}T_\perp
=\frac{\mathcal A_D}{6\sqrt2},\qquad
\|L_{D,\omega}T_\perp\|_{\rm HS}^2=\lambda_K.
}
\tag{13}
$$

The complete triangle Gram from the preceding batch is
$L_D^*L_D=\lambda_K\Pi_1+2\lambda_K\Pi_2$, with dark projector $\Pi_0=J_\omega J_\omega^*$. Equation (11) puts $T_\perp$ in $\Pi_1+\Pi_2$, and equality in (13) forces its $\Pi_2$ component to vanish. Hence

$$
\boxed{
L_{D,\omega}^*L_{D,\omega}T_\perp=\lambda_KT_\perp.
}
\tag{14}
$$

Define

$$
D_\perp(\omega)=\lambda_K^{-1/2}L_{D,\omega}T_\perp(\omega).
\tag{15}
$$

It is a unit angular coefficient in the allowed $D220$ occupation and has degree six, because $\mathcal A_D$ does. The triangle analysis frame now acts on these two original angular directions by

$$
\boxed{
\begin{pmatrix}J_\omega^*\\
\lambda_K^{-1/2}L_{D,\omega}\end{pmatrix}
[\,T,T_\perp\,]
=\begin{pmatrix}C_6&0\\0&D_\perp\end{pmatrix}.
}
\tag{16}
$$

Its restricted normalized Gram is exactly $I_2$. Thus the companion in (6) is a definite admissible bright direction, not a proposed two-quantum long-pair observation. No forbidden $002$ target is used.

The maps $K,L_D$ here use the established unscaled middle-bend convention. In the original Jacobi normal coordinate $q$, the Hamiltonian vertex carries the additional factor $\sqrt\chi$, $\chi=3/2$, so its first-order term is $h\sqrt\chi\,L_{D,q}$. That factor must be restored when (16) is used as a Hamiltonian coupling row. It does not alter the Fourier identity below.

## Exact radial return

Let $w(q)$ be the actual compactly supported averaged pullback in [source adjoint reduction](binary-source-adjoint-reduction.md#radial-differential-constraint), including the original normal cutoff. Use the unitary semiclassical Fourier transform with phase $e^{-ip\cdot q/h}$. For an angular test column $A$, define its flattened radial extraction by

$$
X_Aw(r)
=\Omega_7^{-1/2}r^{7/2}
\int_{S^7}\langle A(\omega),\widehat w_h(r\omega)\rangle_{\rm HS}\,d\omega.
\tag{17}
$$

The same formula is read componentwise after the fixed physical multiplet lift. Set $X=X_T$ and $X_\perp=X_{T_\perp}$. On the original source-family annihilator, the compact-support continuation already proved in the adjoint reduction gives

$$
Xw(r)=0\qquad(r>0).
\tag{18}
$$

Multiplication by $|q|^2$ has Fourier transform $-h^2\Delta_p$. In dimension eight,

$$
\Delta_p=\partial_r^2+\frac7r\partial_r+\frac1{r^2}\Delta_{S^7},
\qquad
r^{7/2}\left(\partial_r^2+\frac7r\partial_r\right)r^{-7/2}
=\partial_r^2-\frac{35}{4r^2}.
\tag{19}
$$

Angular integration by parts transfers $-\Delta_{S^7}$ to the actual compensated Casimir acting on the test column. Consequently the exact general identity is

$$
\boxed{
X_A(|q|^2w)
=-h^2(X_Aw)''
+\frac{h^2}{r^2}
\left(\frac{35}{4}X_Aw+X_{\mathcal CA}w\right).
}
\tag{20}
$$

There is no negative sign on the angular term. The flattening shift is $35/4$, not the Casimir mean. For the original two columns, (7) gives the complete radial matrix

$$
X_{(T,T_\perp)}(|q|^2w)
=\left[
-h^2\partial_r^2 I_2
+\frac{h^2}{r^2}
\begin{pmatrix}
351/4&12\sqrt2\\
12\sqrt2&303/4
\end{pmatrix}
\right]X_{(T,T_\perp)}w.
\tag{21}
$$

Its inverse-square eigenvalues are $255/4$ and $399/4$, as required by the two original harmonics.

On (18), the radial derivative and diagonal terms vanish distributionally. Hence

$$
\boxed{
X(|q|^2w)
=\frac{12\sqrt2\,h^2}{r^2}X_\perp w,
\qquad
X_\perp w
=\frac{r^2}{12\sqrt2\,h^2}X(|q|^2w).
}
\tag{22}
$$

The extra source-return row needed to separate the original two angular projections is therefore exactly $X(|q|^2w)$. It uses the same pulled-back physical field, with one specified multiplication after the original operators. It does not commute $|q|^2$ through those operators or change their order.

For example,

$$
X_{T_5}w=\frac{Xw-\sqrt2X_\perp w}{3},
\qquad
X_{T_7}w=\frac{2Xw+\sqrt2X_\perp w}{3}.
\tag{23}
$$

Thus $Xw=0$ and $X(|q|^2w)=0$ imply separate vanishing of these two original projections. If the second zero is initially known only on a nonempty annulus, compact support of $|q|^2w$ gives the same analytic continuation as for the first row. Fourier–Bessel injectivity then gives separate vanishing of the corresponding spatial radial coefficients. Other copies in the same harmonic degrees and all other angular or occupation components remain unmeasured.

Let $\Pi_{\rm two}$ be the orthogonal projection onto the radial source space generated by $T,T_\perp$ before the fixed cutoffs and reconstruction. Its exact norm on the annihilator is

$$
\boxed{
\|\Pi_{\rm two}w\|^2
=\|X_\perp w\|_{L^2(dr)}^2
=\frac1{288h^4}
\int_0^\infty r^4|X(|q|^2w)(r)|^2\,dr.
}
\tag{24}
$$

This is a two-row coefficient norm, not the norm of the full physical eigenvector.

## Same admissible bright return

Equation (14) also identifies the extra row directly with a $D220$ coefficient. With $L_{D,\omega}$ acting pointwise on the Fourier triangle component,

$$
\boxed{
X_\perp w
=\frac{\Omega_7^{-1/2}r^{7/2}}{\sqrt{\lambda_K}}
\int_{S^7}
\langle D_\perp(\omega),L_{D,\omega}\widehat w_h(r\omega)\rangle_{\rm HS}
\,d\omega,
}
\tag{25}
$$

This is valid for an unrestricted field because
$L_{D,\omega}^*D_\perp=\sqrt{\lambda_K}T_\perp$.

Equivalently, if $L_{D,p}=\sum_iL_{D,i}(-ih\partial_{q_i})$, then

$$
\boxed{
X_\perp w(r)
=\frac1{\sqrt{\lambda_K}\,r}X_{D_\perp}(L_{D,p}w)(r).
}
\tag{26}
$$

Here $\omega=p/|p|$ is the Fourier-shell angle. The operator $L_{D,p}$ in (26) is a momentum differential row. It is different from the physical bend multiplier $L_{D,q}$, whose angle is $q/|q|$. In fact,

$$
\widehat{L_{D,q}w}_h(p)
=ih\sum_iL_{D,i}\partial_{p_i}\widehat w_h(p),
\qquad
\widehat{L_{D,p}w}_h(p)
=rL_{D,\omega}\widehat w_h(p).
\tag{26a}
$$

Thus the actual Hamiltonian vertex $h\sqrt\chi\,L_{D,q}$ is a Fourier derivative, not multiplication by $h\sqrt\chi\,rL_{D,\omega}$. Its additional factor $\sqrt\chi$ must also be retained. Equations (22) and (26) identify an admissible coefficient projection that resolves the angular cancellation; extracting it from the physical differential $D$ equation still requires the complete derivative and forcing terms. They do not supply the entire $L_Du_T$ row required by the triangle propagation argument.

## Actual forced equation

The previous batch retains the actual pulled-back equation

$$
(A_c-\lambda)u=d_{\rm src}(\psi),
\qquad w=\mathfrak A_hu,
\tag{27}
$$

where $\mathfrak A_h$ is the original tangential averaging and normal cutoff. The full forcing includes the tubular Dirichlet filter, its divided-difference collar source and boundary tail, the dressing defect, the fixed-filter commutator and the complementary pullback. These are the operators in equations (28)–(33) of the adjoint reduction; none is replaced by a full-space scalar filter.

At the central equal-spacing contact, put $\alpha=3/(2a_0)>0$ and define the reference expression

$$
K_{\rm ref}=\frac12p_q^2+4a_0+\alpha|q|^2.
\tag{28}
$$

This is only a way to isolate the specified return row. The complete difference $A_c-K_{\rm ref}$ remains. Since the averaging commutes with $|q|^2$, direct algebra gives

$$
\begin{aligned}
(K_{\rm ref}-\lambda)w&=\mathfrak f_h(\psi),\\
\mathfrak f_h(\psi)
&=\mathfrak A_hd_{\rm src}(\psi)
-\mathfrak A_h(A_c-K_{\rm ref})u
-[\mathfrak A_h,p_q^2/2]u.
\end{aligned}
\tag{29}
$$

The last commutator includes the actual normal cutoff collar. Equation (29) is read on the inherited common graph, or distributionally where those terms have not separately been bounded. In particular the true shape variation, all angular/Clifford transport, other occupations and boundary forcing remain in its right side.

On $Xw=0$, the Fourier multiplier $p_q^2/2+4a_0-\lambda$ contributes zero. Equations (22) and (29) therefore yield

$$
\boxed{
\frac{12\sqrt2\,\alpha h^2}{r^2}X_\perp w
=X\mathfrak f_h(\psi).
}
\tag{30}
$$

This is the actual conditional return relation. The eigenvalue equation does not set its right side to zero. On a fixed momentum annulus $r\le r_+$ it gives, when the indicated norms exist,

$$
\|X_\perp w\|_{L^2}
\le\frac{r_+^2}{12\sqrt2\,\alpha h^2}
\|X\mathfrak f_h(\psi)\|_{L^2}.
\tag{31}
$$

Thus the normalized second angular row costs two inverse powers of $h$, as well as the displayed momentum and contact-scale factors. No estimate uniform in a growing energy window is obtained by suppressing them.

## Scope

The new finite calculation is (4)–(8), the actual bright identification is (11)–(16), and the exact source-return identity is (20)–(22). Together they replace an unspecified second angular observation by one concrete row of the same original pullback, with its sign, normalization and admissible target fixed.

All equalities are in the original $(\Lambda,C)=((6,6,6,0),-1)$ coefficient convention and retain the full Cartan module. They introduce no free incoming boundary family, no forbidden $002$ observation and no identification of the Gaussian contact source with a complete stationary cut source or a Cook detector. The unknown field and the forcing still contain the full physical threshold tower and complementary components. Vanishing of the two rows resolves only the original $T_5/T_7$ cancellation; pointwise tangential recovery, the complete triangle row and global point-spectrum coverage remain separate steps.
