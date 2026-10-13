# Stationary core spectral response

Date: 2026-10-14. Batch 031. Status: an exact constrained boundary reduction at an actual interior Dirichlet pole, its compulsory inertia contribution, and a finite optical reduction which removes the pole coordinates while decreasing the nonnegative radiation feedback. These deductions use the established BFSS matching construction and await independent review. No entry of the conservative residual matrix or its radiation map is evaluated; no positive eigenvalue is constructed or excluded.

Batch 032 continuation: [threshold conormal response](threshold-conormal-response.md) keeps a fixed augmented chart through nearby energies and derives the full-Gram real-axis expansion on its radiation-free space. Exact pole identities below must not be differentiated by leaving their pole block artificially zero. The actual residual joint kernel remains unevaluated.

The unit [ENTRY.md](../ENTRY.md) was read in full. The input is the actual [finite core radiation matrix](finite-core-radiation-matrix.md), its fixed-pole chart in [matching kernel energy derivative](matching-kernel-energy-derivative.md), and the Hermitian high-boundary comparison in [matched collar transmission](matched-collar-transmission.md). This calculation concerns global stationary matching at a fixed energy, including every threshold and the complete eliminated exterior response.

## Result

Fix one of the finite ordinary SU(3) reducing sums admitted by the matching construction, with a conjugation sign if desired. Let $E>0$ be an interior Dirichlet eigenvalue, let $Z=\ker(H_{{\rm int},D}-E)$, and put $p=\dim Z$. The actual augmented matching operator is

$$
\widehat M=
\begin{pmatrix}H_b&C^*\\ C&0\end{pmatrix}
-iR^*R,
\qquad
H_b=\Lambda_{\rm int}^{\rm reg}(E)+\operatorname{Re}\Lambda_{\rm ext}^+(E),
\tag{1}
$$

where $R$ is the flux-normalized open radiation map, extended by zero on $Z$. The pole conormal $C^*$ is injective by elliptic Cauchy uniqueness. Consequently the pole imposes $p$ independent constraints on the full boundary trace.

Let $W_b=\ker C$ and let $H_c$ be the self-adjoint operator associated with the restriction of the $H_b$ form to $W_b\cap H^{1/2}(\Sigma)$. Then

$$
\boxed{\quad
\ker(H_3-E)\cong\ker H_c\cap\ker(R|_{W_b}),
\qquad
n_-(S)=p+n_-(H_c),
\qquad
\dim\ker S=\dim\ker H_c.
\quad}
\tag{2}
$$

Here $S$ is the exact finite conservative matrix of the Hermitian high-boundary reduction. The indices in (2) are finite: $H_c$ is a finite-codimension restriction of a semibounded elliptic boundary form of order one on a compact interface. Thus every interior pole supplies $p$ negative directions to $S$, regardless of whether a global eigenstate exists.

The same pole also gives an unconditional restriction on the real part $A=\operatorname{Re}M$ of the original finite outgoing matrix. If $\ell=\operatorname{rank}P_L$ and

$$
s=\dim\ker(QC^*),
\tag{3}
$$

then

$$
\boxed{\quad
n_-(S)\ge p,\qquad n_-(A)\ge p,
\qquad
\dim\ker S,\ \dim\ker A\le\ell-s.
\quad}
\tag{4}
$$

There is moreover an exact outgoing reduction to $\ell-s$ boundary coordinates. In the notation defined below it has the same optical structure as the original matrix:

$$
\boxed{\begin{aligned}
M_{\rm res}&=S_{\rm res}
-iF_{\rm res}^*(I-iK_{\rm res})^{-1}F_{\rm res},\\
K_{\rm res}&=V(I-P_U)V^*,\qquad 0\le K_{\rm res}\le K,\\
\ker M&\cong\ker M_{\rm res}
=\ker S_{\rm res}\cap\ker F_{\rm res}.
\end{aligned}}
\tag{5}
$$

The matrix $P_U$ projects onto the high-boundary pole-conormal space. Thus eliminating the pole removes exactly the feedback through that space. It does not introduce an indefinite radiation feedback or discard a possible embedded eigenfunction. An explicit reconstruction preserving the original outgoing amplitudes is supplied below.

## Complete boundary constraint

The map $C^*:Z\to C^\infty(\Sigma)$ assigns to an interior Dirichlet eigenfunction its complete outward conormal. If $C^*a=0$, that eigenfunction has both zero trace and zero conormal. Its extension by zero through the interface solves the actual polynomial matrix elliptic equation without an interface source; elliptic Cauchy uniqueness gives $a=0$. This is the same physical uniqueness input used for pure-pole exclusion in the preceding note.

Hence $CC^*>0$ on $Z$ in the boundary $L^2$ pairing. Set $Y=\operatorname{Ran}C^*$. The boundary Hilbert space splits as $W_b\oplus Y$, and $C|_Y:Y\to Z$ is invertible. All vectors in $Y$ are smooth. The maps pairing them against $H_b$ are therefore continuous on the boundary form space.

In the order $W_b\oplus Y\oplus Z$, the conservative augmented form has the block structure

$$
\widehat H=
\begin{pmatrix}
H_c&D&0\\
D^*&H_Y&C_Y^*\\
0&C_Y&0
\end{pmatrix},
\qquad C_Y=C|_Y.
\tag{6}
$$

The finite saddle block on $Y\oplus Z$ is invertible, with $p$ positive and $p$ negative eigenvalues. Its inverse has zero $Y,Y$ block. Eliminating that saddle therefore leaves exactly $H_c$; there is no Schur correction $D(\cdots)D^*$ on $W_b$. This proves

$$
n_-(\widehat H)=p+n_-(H_c),
\qquad \dim\ker\widehat H=\dim\ker H_c.
\tag{7}
$$

These are form congruences with bounded finite-rank changes on the form domain. Since $H_b=(1-\Delta_\Sigma)^{1/2}+O(1)$, its restricted form is closed and bounded below and its form domain embeds compactly into $W_b\subset L^2(\Sigma)$. Thus $H_c$ has compact resolvent and finitely many nonpositive eigenvalues. The positive coercive high block in the established finite reduction contributes no negative index or nullity. Equation (7) consequently proves the two conservative statements in (2).

For the kernel statement, the pole row of (1) imposes $Cb=0$. If a global eigenfunction is reconstructed, zero radiation gives $Rb=0$ and the boundary equation is

$$
H_bb+C^*a=0.
\tag{8}
$$

Testing (8) on $W_b$ gives $H_cb=0$. Conversely, if $b\in\ker H_c\cap\ker R$, the functional $H_bb$ annihilates $W_b\cap H^{1/2}$. It therefore lies in $\operatorname{Ran}C^*$, viewed inside $H^{-1/2}(\Sigma)$. There is a unique pole coefficient

$$
a=-(C^*|_Z)^{-1}H_bb,
\tag{9}
$$

where the inverse is only taken on that range. Equations (8) and $Cb=0$ give the exact augmented matching kernel. The existing reconstruction theorem makes it a global $L^2$ eigenfunction, including threshold and complementary components. If $b=0$, (8) and injectivity of $C^*$ give $a=0$; thus the boundary parametrization is injective.

## Finite pole decomposition

Use the notation of [matched collar transmission](matched-collar-transmission.md): $L=\operatorname{Ran}P_L$, $Q=1-(P_L\oplus I_Z)$, and

$$
G=Q\widehat H Q>0,\qquad
U=G^{-1/2}QC^*,\qquad
V=RQG^{-1/2},\qquad K=VV^*.
\tag{10}
$$

The exact finite matrix and physical radiation are

$$
M=S-iF^*(I-iK)^{-1}F,
\qquad T=(I-iK)^{-1}F,
\qquad A=S+T^*KT.
\tag{11}
$$

Split $Z=Z_1\oplus Z_0$, where

$$
Z_0=\ker U=\ker(QC^*),\qquad
Z_1=Z_0^\perp,\qquad
r=\dim Z_1=p-s.
\tag{12}
$$

Write $U_1=U|_{Z_1}$, $W=U_1^*U_1>0$, and

$$
B=P_LC^*|_{Z_0}:Z_0\to L,
\qquad D=S_{LZ_1}.
\tag{13}
$$

The letter $W$ denotes a positive finite matrix; the full constrained boundary space remains $W_b$. For $a_0\in Z_0$, $QC^*a_0=0$. Hence $Ba_0=0$ would imply $C^*a_0=0$, so $B$ is injective and $s\le\ell$.

The exact conservative pole block and its radiation are

$$
S_{ZZ}=-U^*U,
\qquad F_Z=-VU.
\tag{14}
$$

In particular, $F|_{Z_0}=0$, and in the order $L\oplus Z_1\oplus Z_0$,

$$
S=
\begin{pmatrix}
S_{LL}&D&B\\
D^*&-W&0\\
B^*&0&0
\end{pmatrix},
\qquad
F=(F_L,F_1,0),\qquad F_1=-VU_1.
\tag{15}
$$

All inverses below act on the indicated finite space. Empty $Z_1$ or $Z_0$ blocks are omitted.

## Pole removal with radiation

Define

$$
\begin{aligned}
H_S&=S_{LL}+DW^{-1}D^*,\\
\widetilde F&=F_L+F_1W^{-1}D^*,\\
P_U&=U_1W^{-1}U_1^*,\\
K_{\rm res}&=K-F_1W^{-1}F_1^*
=V(I-P_U)V^*.
\end{aligned}
\tag{16}
$$

Because $U_1$ is injective, $P_U$ is the orthogonal projection onto $\operatorname{Ran}U$. The positivity and order bound in (5) follow immediately. Let

$$
L_0=\ker B^*\subset L,\qquad
S_{\rm res}=P_{L_0}H_S|_{L_0},\qquad
F_{\rm res}=\widetilde F|_{L_0}.
\tag{17}
$$

The dimension of $L_0$ is $\ell-s$. These formulas involve the actual pole conormals and actual conservative high inverse; no fitted residue or closed-channel truncation enters.

Here is an elimination proof which also checks the optical normalization. For $x=(b,a_1,a_0)$ write $t=Tx$. Equation (11) says

$$
(I-iK)t=F_Lb+F_1a_1.
\tag{18}
$$

The $Z_1$ row of $Mx=0$ is

$$
D^*b-Wa_1-iF_1^*t=0,
\qquad
a_1=W^{-1}D^*b-iW^{-1}F_1^*t.
\tag{19}
$$

Substitution into (18) gives the smaller feedback equation

$$
(I-iK_{\rm res})t=\widetilde Fb.
\tag{20}
$$

The remaining $L$ and $Z_0$ rows are exactly

$$
H_Sb+Ba_0-i\widetilde F^*t=0,
\qquad B^*b=0.
\tag{21}
$$

Thus $b\in L_0$. Projecting (21) onto $L_0$, then using (20), gives precisely $M_{\rm res}b=0$ with (5).

More generally every $b\in L_0$ has the explicit outgoing lift

$$
\boxed{\begin{aligned}
t&=(I-iK_{\rm res})^{-1}F_{\rm res}b,\\
a_1&=W^{-1}D^*b-iW^{-1}F_1^*t,\\
a_0&=-(B^*B)^{-1}B^*(H_Sb-i\widetilde F^*t),\\
\mathcal Jb&=(b,a_1,a_0).
\end{aligned}}
\tag{22}
$$

It kills every original $M$ row outside $L_0$, its remaining row is $M_{\rm res}b$, and its original physical radiation is exactly $T\mathcal Jb=t$. In particular

$$
\langle b,M_{\rm res}b\rangle
=\langle\mathcal Jb,M\mathcal Jb\rangle,
\tag{23}
$$

so this is an exact stationary reduction, including its flux pairing. Put

$$
T_{\rm res}=(I-iK_{\rm res})^{-1}F_{\rm res}.
$$

The real and imaginary parts are

$$
M_{\rm res}=A_{\rm res}-iT_{\rm res}^*T_{\rm res},
\qquad
A_{\rm res}=S_{\rm res}+T_{\rm res}^*K_{\rm res}T_{\rm res}.
\tag{24}
$$

The imaginary part forces $t=0$ at a kernel vector. Equation (20) then forces $F_{\rm res}b=0$, and (21) gives $S_{\rm res}b=0$. This proves (5). On this joint kernel, the lift (22) is entirely Hermitian:

$$
a_1=W^{-1}D^*b,
\qquad
a_0=-(B^*B)^{-1}B^*H_Sb.
\tag{25}
$$

The zero-flux threshold components remain in $H_b$, $G$, $S$ and the complete Poisson reconstruction throughout. No division by a channel wave number or threshold gap occurs in this pole removal.

## Compulsory inertia

For $S$, completing the negative $Z_1$ square in (15) gives a congruence to

$$
-W\ \oplus
\begin{pmatrix}H_S&B\\B^*&0\end{pmatrix}.
\tag{26}
$$

The injective map $B$ makes the second matrix a saddle with $s$ positive and $s$ negative directions, plus its compression $S_{\rm res}$ to $L_0$. Therefore

$$
\boxed{\begin{aligned}
n_-(S)&=p+n_-(S_{\rm res}),\\
n_+(S)&=s+n_+(S_{\rm res}),\\
\dim\ker S&=\dim\ker S_{\rm res}\le\ell-s.
\end{aligned}}
\tag{27}
$$

This also identifies the finite negative index in (2) with $n_-(S_{\rm res})$ after subtracting the compulsory pole contribution.

The corresponding statement for $A$ requires its own Hermitian congruence. The prior high-boundary calculation gives

$$
A_{ZZ}=-U^*J_VU,
\qquad J_V=[I+(V^*V)^2]^{-1}>0.
\tag{28}
$$

Its kernel on $Z$ is exactly $Z_0$. The common cross block to that kernel is $A_{LZ_0}=B$, because those columns have zero radiation and zero high correction. Set

$$
\begin{aligned}
W_A&=U_1^*J_VU_1>0,\qquad D_A=A_{LZ_1},\\
\mathcal D_A&=P_{L_0}(A_{LL}+D_AW_A^{-1}D_A^*)|_{L_0}.
\end{aligned}
\tag{29}
$$

The same square completion and saddle congruence give

$$
\boxed{\begin{aligned}
n_-(A)&=p+n_-(\mathcal D_A),\\
n_+(A)&=s+n_+(\mathcal D_A),\\
\dim\ker A&=\dim\ker\mathcal D_A\le\ell-s.
\end{aligned}}
\tag{30}
$$

The Hermitian residual $\mathcal D_A$ in (29) is generally different from the outgoing residual real part $A_{\rm res}$ in (24). Dissipative elimination and taking a real part do not commute. In particular $A_{\rm res}$ must not replace $\mathcal D_A$ in the inertia formula (30).

## Scope

Equations (2), (5), (27) and (30) add actual pole information to the stationary matching problem. All $p$ interior pole coordinates can be removed without losing their compatibility equations, their physical reconstruction, or their radiation. Their mandatory contribution to the conservative and outgoing-real negative index is explicit. The reduced feedback has the concrete positive expression $V(I-P_U)V^*$ and is no larger than the original $K$.

None of these statements asserts that $S_{\rm res}$ is positive, that $F_{\rm res}$ is injective on its kernel, or that the pole energies are global eigenvalues. The injectivity of the complete conormal $C^*$ is a local elliptic fact; it does not imply injectivity of the finite open radiation map after the full core matching. The residual joint kernel in (5) is still the unresolved BFSS calculation. At a nearby energy the pole block is $(E-z)I_Z$, so the zero-block congruences above apply at the specified pole energy only. No uniform high-energy estimate or real-axis differentiability through thresholds has been supplied.
