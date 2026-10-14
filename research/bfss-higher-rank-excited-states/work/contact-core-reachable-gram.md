# Contact core reachable Gram

Date: 2026-10-14. Batch: 043. Status: an exact adjoint formula for the contact rows of the actual finite matching reconstruction, an explicit pole-column correction, and a finite reachability and interference test. The full unfiltered contact Cauchy Gram is strictly positive on the conservative matching kernel. No positivity of its prepared-polarization compression or of the global radiation Gram is asserted. The unit [ENTRY](../ENTRY.md) was reread in full.

The local positive coefficient in [the retained contact passage](stationary-contact-retained-passage.md), with [the exact local correction](local-stationary-schur-correction.md), supplies particular local stationary fields. It does not assert that an actual core-compatible field has one of those incoming Cauchy pairs. The formulas below turn this distinction into actual finite matrices, using the [finite matching construction](finite-core-radiation-matrix.md) and [its Hermitian lift](matched-collar-transmission.md).

Every matching matrix and contact column is formed within the same fixed physical sector. The [bright long-pair source](stationary-bright-source-family.md) has physical conjugation sign $+1$ and therefore uses the matching matrix in that positive sector. It cannot be inserted as a reachable column of the negative-sector matching problem. The adjoint row and reach formulas below apply unchanged to either sector.

## Matching chart

Use the physical Hamiltonian and its corresponding physical energy throughout the boundary calculation. If the contact preparation is specified in scaled $(E,h)$ variables, undo its exact dilation before taking these traces; its two-row normalization is carried along with that map. Enlarge the sufficiently distant matching interface, if necessary, so that the complete contact slab lies strictly inside the bounded interior $\Omega_i$. This is allowed by the existing exterior construction and introduces no inverse through an unknown global eigenvalue.

Let $Z=\ker(H_{i,D}-E)$ and write the actual augmented interior reconstruction as

$$
\mathcal P_i(b,a)=P_i^{\rm reg}(E)b+a,
\qquad a\in Z,
\tag{1}
$$

where

$$
P_ZP_i^{\rm reg}b=0,\qquad
(H_3-E)P_i^{\rm reg}b=Cb,
\qquad Cb\in Z.
\tag{2}
$$

The boundary and pole matching operator has Hermitian part

$$
\widehat H=
\begin{pmatrix}H_b&C^*\\ C&0\end{pmatrix}.
\tag{3}
$$

With the existing finite projection $\Pi=P_L\oplus I_Z$, $Q=1-\Pi$, and positive high block $G=Q\widehat H Q$, put

$$
\mathcal L_H=\Pi-G^{-1}Q\widehat H\Pi,
\qquad
S=\mathcal L_H^*\widehat H\mathcal L_H,
\qquad \mathcal K=\ker S.
\tag{4}
$$

Retain the established radiation maps $F=R\mathcal L_H$, $T$, and the finite nonnegative feedback $K=RQG^{-1}QR^*$. Their exact identities are

$$
T=(I-iK)^{-1}F,\qquad
\mathcal L=\mathcal L_H+iG^{-1}QR^*T,
\qquad A=S+T^*KT.
\tag{5}
$$

The pole coordinate and every closed, threshold and complementary response remain in these formulas.

## Adjoint contact row

Let $\Gamma_c$ be an interior regular incoming contact cap. Its normal orientation is fixed once. Write $d_c=\partial_{n_c}/2$ and $d_\Sigma=\partial_{n_i}/2$ for physical conormals. All density, fast, angular, endpoint and scaled-flux factors of a desired contact extractor are included in its two test rows. A row has the form

$$
\ell_\mu u
=\langle d_\mu,\gamma_cu\rangle
-\langle f_\mu,d_cu\rangle,
\tag{6}
$$

with smooth compactly supported Clifford-valued tests on the cap. For a dual local solution these are its actual Cauchy traces. More general normalized finite-family projection rows have the same form after their known two-row factors are included. Neither trace is dropped.

Define the interior distribution $s_\mu$ by

$$
\langle s_\mu,u\rangle=\ell_\mu u,
\qquad
s_\mu=\gamma_c^*d_\mu-d_c^*f_\mu.
\tag{7}
$$

Let

$$
w_\mu=R_{i,D}^{\perp}(E)(1-P_Z)s_\mu,
\qquad
R_{i,D}^{\perp}(E)=
\bigl((H_{i,D}-E)|_{Z^\perp}\bigr)^{-1}.
\tag{8}
$$

Equation (8) is a transposition solve. The derivative-of-surface distribution in (7) need not be in $H^{-1}$, so (8) is not an application of an $H^{-1}$ form inverse. The complementary Dirichlet inverse sends an $L^2$ test into $H^2$, on which (6) is bounded; duality therefore defines $w_\mu$. It is orthogonal to $Z$, has zero outer Dirichlet trace, and is smooth near $\Sigma$ because the contact cap is separated from that boundary. Its interface conormal is consequently well defined and smooth.

Set

$$
q_\mu=-d_\Sigma w_\mu,
\qquad z_\mu=P_Zs_\mu,
\qquad
\langle z_\mu,a\rangle=\ell_\mu a\quad(a\in Z).
\tag{9}
$$

The exact Green identity gives the new contact row

$$
\boxed{
\ell_\mu\mathcal P_i(b,a)
=\langle q_\mu,b\rangle+\langle z_\mu,a\rangle.
}
\tag{10}
$$

Indeed, $(H_3-E)w_\mu=s_\mu-z_\mu$ and $\gamma_\Sigma w_\mu=0$. Pairing with $P_i^{\rm reg}b+a$ gives the boundary term $-\langle d_\Sigma w_\mu,b\rangle$. The remaining volume pairing is $\langle w_\mu,Cb\rangle=0$, while the $Z$ projection contributes exactly $\ell_\mu a$. This proves (10) even when $Cb\ne0$; a pole compatibility equation has not been silently imposed.

Formula (10) gives each finite matching entry by one actual adjoint interior solve and one positive high-boundary solve. More explicitly, define

$$
v_\mu=G^{-1}Qq_\mu,\qquad
\widetilde q_\mu=P_L(q_\mu-H_bQv_\mu),\qquad
\widetilde z_\mu=z_\mu-CQv_\mu.
\tag{11}
$$

For $x=(b_L,a)$ in the finite matching coordinate space,

$$
\boxed{
\ell_\mu\mathcal P_i\mathcal L_Hx
=\langle\widetilde q_\mu,b_L\rangle
+\langle\widetilde z_\mu,a\rangle.
}
\tag{12}
$$

In particular its pole column is

$$
\ell_\mu\mathcal P_i\mathcal L_H(0,a)
=\ell_\mu a
-\langle q_\mu,G^{-1}QC^*a\rangle.
\tag{13}
$$

The first term is the contact Cauchy row of the actual interior pole field. The second is its exact high-boundary feedback. Omitting either term changes the matrix entry. Equations (10)--(13) require no inverse of the full matching matrix $M$, and remain defined at a possible global eigenvalue.

## Full contact pullback

Let $\Gamma_c^{\rm full}$ take the complete value and scaled conormal on the cap, with a smooth cutoff equal to one on a smaller open cap. Use any fixed positive Cauchy Hilbert norm for this pair. In particular, both normal signs, all retained polarizations and the full complementary field are included. Define the actual finite-column maps

$$
B_H=\Gamma_c^{\rm full}\mathcal P_i\mathcal L_H,
\qquad
B=\Gamma_c^{\rm full}\mathcal P_i\mathcal L,
\qquad
C_c=\Gamma_c^{\rm full}\mathcal P_i(G^{-1}QR^*,0).
\tag{14}
$$

Local elliptic Poisson estimates make these maps bounded at each fixed matching chart. Equation (5) gives

$$
\boxed{B=B_H+iC_cT.}
\tag{15}
$$

If $c_c$ is the norm of the interior contact trace of $\mathcal P_i(q,0)$ relative to the high $G$-form norm, then

$$
\|(B-B_H)x\|
\le c_c\langle Tx,KTx\rangle^{1/2}
\le c_c\sqrt{\|K\|}\,\|Tx\|.
\tag{16}
$$

This correction is controlled by radiation, not by an unknown core norm.

There is one unconditional positivity statement. Put $B_0=B_H|_{\mathcal K}$. Since $\widehat H\mathcal L_Hy=0$ for $y\in\mathcal K$, its interior field solves the homogeneous physical equation. If $B_0y=0$, both Cauchy traces vanish on an open cap. Interior Cauchy uniqueness makes this field zero throughout the connected interior. Its boundary and pole coordinates vanish, and $\Pi\mathcal L_H=I$ then gives $y=0$. Hence

$$
\boxed{G_0=B_0^*B_0>0\quad\hbox{on }\mathcal K.}
\tag{17}
$$

The number $\gamma_c=\lambda_{\min}(G_0)>0$ is an actual finite Gram eigenvalue, not a supplied uniform high-energy bound. This proves full contact Cauchy coverage on the conservative kernel; it says nothing yet about its prepared-polarization component.

For comparison with $\ker A$, let $P_0$ project onto $\ker S$ and put $D_S=S^\dagger T^*K$. From (5), every $x\in\ker A$ obeys

$$
x=P_0x-D_STx,
\qquad
Bx=B_HP_0x+E_cTx,
\qquad E_c=iC_c-B_HD_S.
\tag{18}
$$

In particular $\ker A\cap\ker T=\ker S\cap\ker T$. Equations (17)--(18) also give the quantified full-contact estimate

$$
\|x\|\le\gamma_c^{-1/2}\|Bx\|
+\left(\|D_S\|+\gamma_c^{-1/2}\|E_c\|\right)\|Tx\|,
\qquad x\in\ker A.
\tag{19}
$$

The spectral gap implicit in $S^\dagger$ and the contact Gram eigenvalue still require evaluation. There is no assertion that $\ker A=\ker S$.

## Prepared reach

Choose a finite set of the fixed smooth shape profiles from [the contact family](stationary-contact-source-family.md). Take their exactly corrected local physical solutions, including the $O(h^{3/2})$ change in the complete incoming pair proved in [the local correction](local-stationary-schur-correction.md). Their finite incoming Cauchy Gram is positive. Normalize it to obtain an isometry

$$
\iota:\mathscr U\longrightarrow\mathcal H_c,
\qquad P_c=\iota\iota^*.
\tag{20}
$$

This finite Gram change is recorded when expressing the known local passage coefficient. It does not replace the complete Cauchy pair by a bare positive occupation. In particular the correction's small opposite-sign and complementary components remain in $\iota$.

The next actual finite matrices are

$$
C_0=\iota^*B_0,\qquad
R_0=C_0^*C_0,\qquad
H_0=B_0^*(I-P_c)B_0=G_0-R_0\ge0.
\tag{21}
$$

Each row of $C_0$ is calculated by (8)--(12), with the two test rows of the normalized prepared column. Thus (21) is a concrete adjoint-Poisson assembly prescription. The full boundary and pole components of a basis of $\ker S$ are required. No arbitrary surjectivity onto local data is used.

There are three different questions:

* $\operatorname{supp}R_0$ selects matching directions with a nonzero prepared component.
* $\operatorname{supp}(C_0C_0^*)$ is the range of the projected prepared coefficients.
* An actual contact trace lies entirely in the prepared family exactly when its matching coordinate lies in $\ker H_0$.

For the last question, let $Z_0$ be an isometric basis map of $\ker H_0\subset\mathcal K$ and set $C_{\rm ex}=C_0Z_0$. The projection onto exactly reachable prepared data is

$$
\boxed{
P_{\rm ex}=C_{\rm ex}(C_{\rm ex}^*C_{\rm ex})^\dagger C_{\rm ex}^*.
}
\tag{22}
$$

Thus a specified prepared coefficient $a$ is exactly reached by conservative core data if and only if $(I-P_{\rm ex})a=0$. Positivity of $R_0$ alone is insufficient. The omitted Gram $H_0$ includes the other input polarizations, the opposite normal sign and every unselected part of the complete Cauchy pair.

Finiteness itself rules out an unrestricted reachability claim: if more prepared profiles are chosen than $\dim\ker S$, then $C_0$ cannot be onto their coefficient space. Smooth odd shape profiles form an infinite-dimensional space, whereas this actual matching chart has finitely many columns. No dimension argument determines whether the particular profile used in the local theorem lies in (22).

## Interference matrix

On the finite span of the actual conservative interior fields and the corrected local prepared solutions, incoming Cauchy uniqueness defines the local selected outgoing observation $O_c$. This is a finite-dimensional compatible-solution map. No bounded evolution on arbitrary elliptic Cauchy pairs is presumed.

Write the proved local prepared observation, in the normalization (20), as

$$
O_c\iota=h^{4/3}D_h,
\qquad \sigma_{\min}(D_h)\ge d>0
\tag{23}
$$

for small $h$. The $O(h^{11/8})$ remainder is included in $D_h$, and the finite incoming Gram normalization changes $d$ by its recorded condition number. The complete conservative observation is exactly

$$
\boxed{
O_cB_0=h^{4/3}D_hC_0+Z_c,
\qquad Z_c=O_c(I-P_c)B_0.
}
\tag{24}
$$

Its next finite Gram is

$$
\boxed{
G_{\rm obs}=
\bigl(h^{4/3}D_hC_0+Z_c\bigr)^*
\bigl(h^{4/3}D_hC_0+Z_c\bigr).
}
\tag{25}
$$

The cross terms in (25) are required. A positive prepared-family Gram does not exclude cancellation by $Z_c$. A sufficient, directly testable finite certificate is

$$
R_0\ge\beta^2I_{\mathcal K},\qquad
Z_c^*Z_c\le\tau^2h^{8/3}R_0,
\qquad \tau<d.
\tag{26}
$$

It would imply

$$
\|O_cB_0y\|\ge h^{4/3}(d-\tau)\beta\|y\|.
\tag{27}
$$

An angle bound $H_0\le\zeta^2R_0$ supplies only
$\tau\le h^{-4/3}\|O_c(I-P_c)\|\zeta$; it need not control interference at the small selected scale. The actual entries of $R_0,H_0,Z_c$ have not been evaluated here.

For an independently established bright-family observation $O_c\iota=h^{2/3}D_h$ in its positive sector, the same algebra uses $h^{2/3}$ in (23)--(27), $h^{4/3}$ in the squared remainder certificate (26), and $h^{-2/3}$ in the angle conversion. The larger local signal does not eliminate the omitted-input or global transmission terms.

Even (27) would be a local contact observation, not outgoing radiation. The exact forced global matching and compact-source cancellations are recorded in [stationary contact global transmission](stationary-contact-global-transmission.md). A local outgoing coefficient cannot be equated with $Tx$: the other cap, the lateral Cauchy data and the full global conormal condition remain. The remaining calculation has two distinct finite parts: the reach/interference Gram (21), (25), and the transmission of that actual compatible contact response into the global radiation rows. Neither part follows from freely prescribing the local family.
