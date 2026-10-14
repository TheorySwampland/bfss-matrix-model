# Stationary contact Clifford angular symbol

Date: 2026-10-14. Batch: 041. Status: exact full-Clifford value and angular algebra for the first candidate fixed-energy contact symbol. The finite-fiber calculation has been checked independently. Identification with the complete actual Poisson passage, with its remainder and endpoint reconstruction, is a separate step. The unit [ENTRY](../ENTRY.md) was read in full; no unchanged certificate was rerun.

The energy-envelope term treated in [the preceding cancellation](energy-envelope-contact-cancellation.md) is not an intrinsic transverse stationary coefficient. At the next candidate order, the quadratic internal Yukawa contribution and the first angular derivative contribute together. The angular term overlaps the Yukawa term, but does not cancel it. This note calculates their complete overlap on the selected highest-weight column and gives its invariant extension.

## Convention

Use equal short lengths \(a=b>0\), long length \(2a\), and

$$
\lambda=\frac4{a^3},\qquad
\alpha=\frac3{2a},\qquad
\chi=\frac32,\qquad
\kappa=\alpha\nu^2,\qquad \nu>0.
\tag{1}
$$

Here \(\lambda\) is the scalar Gram of the splitting map, not the ordinary angular representation. The physical ordinary type remains \(\Lambda=(6,6,6,0)\), with physical conjugation sign \(-1\), the full Cartan Clifford module and the same angular/Weyl lift as in [the fixed-type shell](fixed-type-shell-calculation.md).

Let \(H=\operatorname{Spin}(7)\) fix the long axis and the real bend \(u\). Choose a unit complex highest-weight vector \(z\) in the transverse \(7\), so \(z\cdot z=0\), \(z^*z=1\), and \(z\perp u\). The contact source is

$$
C_0=z_{U_+}\otimes z_{U_-}\otimes c,\qquad
c=z_{\mathrm{col},+}\otimes z_{\mathrm{rel},+}\otimes z_{\mathrm{col},-}\otimes z_{\mathrm{rel},-}.
\tag{2}
$$

This is the unit highest-weight vector of the unique source \(H\)-type \(\sigma=(6,0,0)\), of dimension \(714\). Each of the four Cartan factors is the complete \(16\)-dimensional half-Clifford module; (2) selects its vector component only for this witness. Operators below act on all factors. The Cartan Clifford generators in each orientation are

$$
\eta_{\mathrm{col},A}=\eta_{1,A}+\eta_{2,A},\qquad
\eta_{\mathrm{rel},A}=\frac{\eta_{1,A}-\eta_{2,A}}{\sqrt3}.
\tag{3}
$$

They are orthonormal Clifford families, since \(\{\eta_{1,A},\eta_{2,B}\}=-\delta_{AB}\).

## Collective factor

The exact Ward identity for the [decorated splitting tensor](decorated-crossing-kernel.md) identifies

$$
W_\pm=U_{\mathrm{coll},\pm}\widehat\otimes U_{\mathrm{rel},\pm},
\qquad
K_{\pm,v}x=\sqrt\lambda\,x\otimes v_{\mathrm{rel},\pm}.
\tag{4}
$$

This holds simultaneously for every bend vector \(v\), with consistent orientation phases. One way to see the simultaneous statement is that \(K_v\) intertwines the irreducible collective Clifford action for every \(v\); its remaining factor is a Spin(8)-equivariant vector map into the relative module. The actual Gram fixes its scale to \(\sqrt\lambda\). In particular \(K_v^*K_w=\lambda(v^*w)I\).

The normalized dark embedding and the double-pair derivative are

$$
\begin{aligned}
J_u C&=\frac1{\sqrt{2\lambda}}
\bigl((K_{+,u}\otimes I)C,-(I\otimes K_{-,u})C\bigr),\\
L_{D,v}(A,B)&=(I\otimes K_{-,v})A+(K_{+,v}\otimes I)B.
\end{aligned}
\tag{5}
$$

Thus, on the two fast source factors of (2),

$$
L_{D,z}J_u
=\sqrt{\frac\lambda2}
\bigl(|u_+z_-\rangle-|z_+u_-\rangle\bigr).
\tag{6}
$$

The two collective fast factors \(z_{\mathrm{coll},+}\otimes z_{\mathrm{coll},-}\) are implicit in (6) and in subsequent relative-factor formulas. The full splitting has both bosonic and fermionic short-root components in the original root basis; (4) does not discard these components.

## Quadratic value

The internal short-root Yukawa operator in one orientation is

$$
Y_W=\frac{i}{2\sqrt a}
\sum_A\bigl(Q_A\eta_{\mathrm{col},A}+\sqrt3 R_A\eta_{\mathrm{rel},A}\bigr).
\tag{7}
$$

Here \(Q_A,R_A\) are the collective and relative fast Clifford generators. The long-root operator annihilates \(z_U\otimes z_{\mathrm{col}}\otimes z_{\mathrm{rel}}\). In the split factor define

$$
\xi=z_{\mathrm{coll}}\otimes u_{\mathrm{rel}}
\otimes z_{\mathrm{col}}\otimes z_{\mathrm{rel}},\qquad
\zeta=z_{\mathrm{coll}}\otimes z_{\mathrm{rel}}
\otimes z_{\mathrm{col}}\otimes u_{\mathrm{rel},C} .
\tag{8}
$$

Both are unit vectors. The collective term in (7) annihilates \(\xi\) and commutes with the relative term. For two vector components, the full Clifford contraction has square

$$
\left(i\sum_A R_A\eta_{\mathrm{rel},A}\right)^2
=8(I-\mathsf P)+8|\delta\rangle\langle\delta|.
\tag{9}
$$

Here \(\delta=\sum_{j=1}^8e_j\otimes e_j\) is unnormalized. Equivalently, (9) has eigenvalues \(0,16,64\) on symmetric traceless, antisymmetric and trace tensors. Since \(u\perp z\), it gives

$$
Y_W^2\xi=\frac6a(\xi-\zeta).
\tag{10}
$$

Define the actual contact defect and the quadratic value map by

$$
\beta=L_{D,u}Y_TJ_uC_0,\qquad
Q C_0=
Y_D L_{D,u}Y_TJ_uC_0
-\frac12L_{D,u}Y_T^2J_uC_0.
\tag{11}
$$

On this column the spectator long-root Yukawa operators vanish, and the two orientation Yukawa operators commute. Consequently

$$
\begin{aligned}
\beta&=\sqrt{\frac\lambda2}
\left(Y_+\xi_+\otimes\xi_-
-\xi_+\otimes Y_-\xi_-\right),\\
Y_D\beta&=L_{D,u}Y_T^2J_uC_0,\\
Q C_0&=\frac{3\sqrt\lambda}{a}\,e_2
=\frac6{a^{5/2}}\,e_2,
\qquad
\|Q C_0\|^2=\frac{36}{a^5}.
\end{aligned}
\tag{12}
$$

For an explicit common tensor order, let \(c_{\mathrm{col},\pm}\) and \(c_{\mathrm{rel},\pm}\) be the four vectors obtained from \(c\) by replacing the indicated \(z\) by \(u\). They are orthonormal. The unit vector in (12) is

$$
e_2=\frac1{\sqrt2}
\left(
|u_+z_-\rangle\otimes c_{\mathrm{rel},-}
-|z_+u_-\rangle\otimes c_{\mathrm{rel},+}
\right).
\tag{13}
$$

This quadratic contribution has even Cartan parity. In the collective/relative Cartan half-module convention it remains in four vector components, with one vector \(z\) replaced by \(u\); its projection onto two fermionic Cartan half-modules is zero. Its nonzero value therefore cannot be protected from angular cancellation merely by a boson/fermion selection argument.

## Angular contribution

Write the covariant coefficient as

$$
C(\omega)=\frac1{\sqrt{714}}
U_P(k)i_CI_0^*D_\Lambda(k)^{-1},
\qquad
T(\omega)=J_\omega C(\omega),\qquad \omega=ku.
\tag{14}
$$

The normalization in (14) is the Hilbert–Schmidt convention of the fixed-type shell. For the moment calculate on the unit column \(C_0\), without its common factor \(1/\sqrt{714}\). Define

$$
A(u)=\sum_{i\perp u}L_{D,i}\nabla_{S,i}T(u).
\tag{15}
$$

Take \(M_{iu}u=e_i\), so \(M_{iu}z=-z_i u\). The derivative of \(J_\omega\) contributes zero after summation, because \(L_{D,i}J_i=0\). Moreover,

$$
I_0^*dD_\Lambda(M_{iu})I_0=0.
\tag{16}
$$

Indeed \((6,0,0)\) is absent from
\((6,0,0)\otimes(1,0,0)
=(7,0,0)\oplus(6,1,0)\oplus(5,0,0)\).
Thus the right ordinary-generator term vanishes on the selected source \(H\)-subspace. Differentiation on this column is the sum of six replacements \(z\mapsto u\).

The four Cartan replacements give exactly

$$
\boxed{
A_C=
-\sqrt{\frac\lambda2}
\bigl(|u_+z_-\rangle-|z_+u_-\rangle\bigr)
\otimes c_\Sigma,\qquad
c_\Sigma=c_{\mathrm{col},+}+c_{\mathrm{rel},+}+c_{\mathrm{col},-}+c_{\mathrm{rel},-}.
}
\tag{17}
$$

The remaining two replacements affect a collective fast factor and retain Cartan type \((4,0,0)\). They are orthogonal to (17). Equations (13) and (17) give the exact overlap

$$
\boxed{
\|A_C\|^2=4\lambda,\qquad
\langle e_2,A_C\rangle=-\sqrt\lambda,\qquad
\|A_C+\sqrt\lambda e_2\|^2=3\lambda.
}
\tag{18}
$$

Only the two relative-Cartan replacements match (13). Norm equality between \(A_C\) and a multiple of \(Q C_0\) would not imply proportionality.

There is a second useful unit row,

$$
e_{\mathrm{col}}=\frac1{\sqrt2}
\left(
|u_+z_-\rangle\otimes c_{\mathrm{col},-}
-|z_+u_-\rangle\otimes c_{\mathrm{col},+}
\right).
\tag{18a}
$$

It satisfies

$$
\langle e_{\mathrm{col}},e_2\rangle=0,\qquad
\langle e_{\mathrm{col}},A_C\rangle=-\sqrt\lambda,\qquad
\langle e_{\mathrm{col}},Q C_0\rangle=0.
\tag{18b}
$$

Thus \(Q C_0+cA_C\ne0\) for every scalar \(c\): if \(c\ne0\), (18b) detects it; if \(c=0\), (12) does. This does not remove the need to calculate the physical relative coefficient, but rules out complete cancellation between these two terms alone.

For the relative coefficient supplied by the cubic contact moments, the combined vector is

$$
\mathcal R_C=A_C+\frac1\alpha Q C_0
=A_C+2\sqrt\lambda\,e_2.
\tag{19}
$$

Therefore

$$
\boxed{
\langle e_2,\mathcal R_C\rangle=\sqrt\lambda,\qquad
\|\mathcal R_C\|^2=4\lambda=\frac{16}{a^3}.
}
\tag{20}
$$

Equivalently,

$$
\langle e_2,Q C_0+\alpha A_C\rangle
=\frac{3\sqrt\lambda}{2a},\qquad
\|Q C_0+\alpha A_C\|^2=\frac{36}{a^5}.
\tag{21}
$$

The angular correction removes half of the value along \(e_2\) and adds an orthogonal component. It leaves a nonzero combined norm.

## Invariant detector

Each term of (17) has one Cartan \(H\)-singlet \(u\) and three highest vectors \(z\). Its Cartan \(H\)-type is therefore \((3,0,0)\), as is (13). Let \(P_{C,3}\) project onto the full Cartan \((3,0,0)\) isotypic component. This is an invariant selector; an exterior degree defined by a chosen highest vector would not be an invariant selector.

On the unique source \(\sigma=(6,0,0)\), the map obtained by compressing the angular derivative to the right \(\sigma\) index and adding \(Q/\alpha\) is an \(H\)-intertwiner. Its Cartan projection has highest value (19), so Schur's lemma and (20) yield

$$
\boxed{
\mathcal R_C^*\mathcal R_C
=4\lambda I_\sigma.
}
\tag{22}
$$

The normalization \(1/\sqrt{714}\) in (14) changes the norm of each individual unit ordinary column by that factor. The summed Hilbert–Schmidt norm of (22) with (14) is still \(4\lambda\). No shrinking full-group projection factor is used.

A value map with no Cartan Clifford factor leaves the original Cartan \((4,0,0)\) component. A value map with one Cartan Clifford factor has odd Cartan parity. Both are killed by \(P_{C,3}\) on (2). Thus (22) also isolates the combined term from such competing value terms. It does not exclude an uncomputed term with two Cartan Clifford factors; that exclusion must come from the actual stationary operator calculation.

## Cubic coefficient

The source-normalized ray calculation fixes the sign and scale in (19). In physical time let

$$
C_{DT}(t)=tL+\frac{t^3}{6}C_3+\cdots,\qquad
L=\sqrt\chi\,\nu L_{D,u},\qquad
\delta(t)=\kappa t^2+O(t^4).
\tag{23}
$$

For \(q(t)=U_D(t)^*C_{DT}(t)U_T(t)\), the dark condition \(LJ_u=0\) gives

$$
\begin{aligned}
q''(0)J_u&=-2iLY_TJ_u,\\
q'''(0)J_u&=
C_3J_u+6Y_DLY_TJ_u-3LY_T^2J_u-3iL G_T'(0)J_u.
\end{aligned}
\tag{24}
$$

In particular the quadratic-in-Cartan term in the coefficient of \(t^3\) is \(\sqrt\chi\,\nu Q\). The two required complete cubic moments are

$$
\begin{aligned}
I_0&=\int_{\mathbb R}e^{i\kappa t^3/(3h)}\,dt
=c_0h^{1/3}\kappa^{-1/3},
\qquad c_0=3^{-1/6}\Gamma(1/3),\\
\int_{\mathbb R}t^3e^{i\kappa t^3/(3h)}\,dt
&=\frac{ih}{\kappa}I_0 .
\end{aligned}
\tag{25}
$$

These are oscillatory integrals. In a finite-window dressed calculation the accompanying boundary terms must be matched to the endpoint maps. The value term obtained from \(-i\int e^{i\kappa t^3/(3h)}q(t)\,dt\) is

$$
c_0\sqrt\chi\,\nu\kappa^{-4/3}h^{4/3}Q.
\tag{26}
$$

For the actual Cartesian normal variable, use the unitary semiclassical Fourier transform and write \(\widehat F(p)=f(r)T(\omega)\), \(r=|p|\), \(\omega=p/r\). The exact source identity is

$$
L_{D,p}F=0,\qquad
\widehat{L_{D,q}F}(p)=ih\,\frac{f(r)}rA(\omega).
\tag{27}
$$

Freeze its smooth radial symbol at \(r=\nu\). The first angular action in the same convention then has coefficient

$$
c_0\sqrt\chi\,\nu^{-1}\kappa^{-1/3}h^{4/3}A.
\tag{28}
$$

The signs in (26) and (28) agree. Combining them and applying \(P_{C,3}\) gives the candidate stationary symbol

$$
\boxed{
\mathsf S^{(4/3)}_{E,C}
=c_0\sqrt\chi\,\nu^{-1}\kappa^{-1/3}\mathcal R_C,
\qquad
(\mathsf S^{(4/3)}_{E,C})^*
\mathsf S^{(4/3)}_{E,C}
=\frac{4\lambda\chi c_0^2}{\nu^2\kappa^{2/3}}I_\sigma .
}
\tag{29}
$$

Equation (29) is the Gram of the calculated symbol. It is not a bound for an exact finite-\(h\) stationary scattering operator before that symbol is matched to the actual Poisson construction.

The angular coefficient also follows directly in a fixed-energy Cartesian solution, without differentiating an energy envelope. For the constant-coefficient scalar contact operator \(-h^2\Delta_q/2+V_0\), at \(E-V_0=\nu^2/2\), set

$$
u_T(q)=\int_{S^7}e^{i\nu\omega\cdot q/h}T(\omega)\,d\omega .
\tag{30}
$$

Sphere integration by parts and \(L_{D,\omega}T(\omega)=0\) give the exact identity

$$
\boxed{
L_{D,q}u_T(q)=
\frac{ih}{\nu}
\int_{S^7}e^{i\nu\omega\cdot q/h}A(\omega)\,d\omega .
}
\tag{31}
$$

The divergence term is \(-7L_{D,\omega}T\), hence zero. The same angular correction appears in the normal WKB expansion; it is not an additional independent angular contribution to add to (31). Combining (31) with the normalized positive-root principal vertex fixes factor \(1\) and the positive Born sign in (28).
The Herglotz integral (30) solves this constant-coefficient normal operator, not the quadratic channel potential or the full tangential shape operator.

## Stationary matching

The ordinary \(h^2\) interoccupation Hamiltonian value term has at most one Cartan Clifford factor from a triangle to a double pair. A term with two Cartan root-Yukawa factors has even external fast degree, while these occupations have opposite parity of total fast excitation number. Direct Gauss terms with two Cartan factors likewise have even fast degree; a Cartan–Cartan gauge commutator vanishes. The allowed odd-fast-degree virtual cubic/root-Yukawa terms have one Cartan factor. Consequently their values cannot enter the detector in (22).

At the central phase point the actual positive normal root has scalar principal value \(\nu I\). Its first normalized internal coefficient is \(-Y_j/\nu\), and its off-diagonal linear position coefficient is \(-\sqrt\chi\,q\cdot L/\nu\). Passing from normal distance to physical time gives (23). The positive-root order-\(h^2\) product \(p_1^2\) has zero \(D,T\) entry at contact because the order-\(h\) interoccupation vertex vanishes there. Derivatives of that vertex carry zero or one Cartan factor. The first source flux correction is \(O(h)Y_T\); applied to a generic \(h^{2/3}\) bright coefficient it begins at \(h^{5/3}\).

These local facts support (29), but two distinctions remain necessary. The full positive-root calculation must retain the tangential operator products, shape force, angular transport and flux half-density. The normal WKB or Bessel correction represented by (31) cannot be discarded by replacing the PDE by a prescribed ray. The actual incoming and outgoing endpoint maps must also be reconstructed in the original source gauge. An identity for the complete matched Poisson coefficient, with a remainder smaller than \(h^{4/3}\) on a specified transverse source family, is not proved in this note.

The exact new result is (22): the full-Clifford quadratic value term and its required covariant angular contribution have a nonzero combined Gram on the selected \(714\)-dimensional contact type. The statement is local to this symbol and detector. It gives neither a higher-pair observation after subsequent transport nor a global radiation or BFSS spectral conclusion.
