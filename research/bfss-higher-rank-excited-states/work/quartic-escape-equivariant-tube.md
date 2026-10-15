# Quartic escape equivariant tube

Date: 2026-10-16. Batch: 045. Status: the actual rank-two Cartan escape has an explicit isotropy group, and the existing high-angular polynomial has a nonzero transverse jet of exactly degree four along its cone orbit. This gives nonzero full-dimensional tube packets in ordinary type $(10,10,10,0)$, canonical conjugation sign minus, and either inherited half-return sector. An explicit anisotropic packet has finite $L^2$ tail and nonzero outgoing radial flux. Membership in the maximal operator domain still requires the separate transverse and transport residual estimates; no deficiency index is inferred here.

The unit [ENTRY](../ENTRY.md) was reread in full. Inputs are the actual normal representation and polynomial in [high-angular compact core](high-angular-compact-core.md), the full scalar escape in [quartic domain conjugation and escape](quartic-domain-conjugation-and-escape.md), and the complete Clifford-valued normal expression in [weighted quartic core operator](weighted-quartic-core-operator.md). All 45 normal coordinates and the full fermion module are retained.

## Escape isotropy

Write the unused spatial space as $U\oplus U^\perp$, with $U=\operatorname{span}(u_1,u_2)$ and $\dim U^\perp=4$. The actual escape direction is

$$
b_e(u_1)=E_1/\sqrt2,\qquad
b_e(u_2)=E_2/\sqrt2,\qquad
b_e|_{U^\perp}=0,
\tag{1}
$$

with all $s,c,a$ coordinates zero. Here $E_1,E_2$ are trace-orthonormal real diagonal traceless $3\times3$ matrices. Let $D=\operatorname{span}(E_1,E_2)\subset V_2$, and let $D^\perp$ be the three-dimensional space of real off-diagonal symmetric matrices. The effective connected body group acts as

$$
K_{\mathrm{eff}}=\operatorname{SO}(3)\times\operatorname{SO}(6),
\qquad
b\longmapsto\rho_2(g)bR^{-1}.
\tag{2}
$$

The normalizer of $D$ in $\operatorname{SO}(3)$ is the group $\mathcal O$ of determinant-one signed permutation matrices, of order 24. Indeed, a rotation preserving the entire diagonal traceless algebra must permute its three common coordinate eigenlines. Its action $W_g$ on $D$ factors through the permutation group $S_3$; the kernel is the four diagonal sign rotations.

Consequently the exact effective stabilizer of $e$ is

$$
\boxed{
H_e=\{(g,W_g\oplus S):
g\in\mathcal O,\ S\in O(4),\ \det S=\det W_g\}.
}
\tag{3}
$$

The restriction $R|_U=W_g$ follows from the injective isometry $b_e:U\to D$, and $R$ cannot mix $U$ with its kernel $U^\perp$. The determinant condition in (3) is exactly $R\in\operatorname{SO}(6)$. The physical stabilizer is the preimage of (3) in the inherited Spin-group quotient, with the already fixed central actions on source and fermion fibers. No new scalar lift character is introduced.

The identity component is $\operatorname{SO}(4)$ at the effective level. Since $\dim K_{\mathrm{eff}}=18$, the orbit $K e$ has dimension 12. Its positive cone

$$
\mathcal C=\{r\omega:r>0,\ \omega\in K e\}
\tag{4}
$$

has dimension 13, so its full normal space in $E$ has dimension 32.

The $b$-part of this normal space has dimension 17. More explicitly, $D\otimes U^\perp$ gives eight rotation tangents; $D\otimes U$ splits into one radial, one rotation, and two normal directions; $D^\perp\otimes U$ has three active-rotation tangents and three normal directions; and $D^\perp\otimes U^\perp$ contributes twelve normal directions. Under $H_e^0$ this gives

$$
N_e\mathcal C\simeq20\mathbf1\oplus3\mathbb R^4.
\tag{5}
$$

The twenty fixed directions comprise the other fifteen coordinates $s,c,a$ and the five fixed $b$-normal directions. The finite components of (3) still act nontrivially and are retained below.

## Sharp jet of the constructed polynomial

Let $P_+(y)$ denote the Hom-valued degree-twelve polynomial coefficient underlying the high-angular profile, before its radial bump is inserted. Its source support is the $K$ type $W_+=\mathbf1\boxtimes V_{(10,10,10)}$. The scalar factor in its highest column is

$$
p(b)=\left[\det\bigl((b(z_i),b(z_j))_2\bigr)_{i,j=1}^3\right]^2.
\tag{6}
$$

Every rotation of (6) vanishes to order at least four at every rank-two $b$. To see this directly, write its determinant as the bilinear squared norm of $\Lambda^3b(z_1\wedge z_2\wedge z_3)$. At rank two, this exterior image vanishes; its perturbation is $O(z)$, its bilinear squared norm is $O(z^2)$, and the outer square in (6) is $O(z^4)$. This applies to every polynomial column of the complete $K$ orbit, not only to one highest vector.

The order four is attained in a genuine normal direction. Use the isotropic frame

$$
\zeta_1=(u_1+iu_3)/\sqrt2,\qquad
\zeta_2=(u_2-iu_4)/\sqrt2,\qquad
\zeta_3=(u_5+iu_6)/\sqrt2.
\tag{7}
$$

The minus sign in $\zeta_2$ compensates the orientation of the basis permutation, so this frame belongs to the same connected $\operatorname{SO}(6)$ orbit as the original positive isotropic frame. Choose a real trace-unit $W\in D^\perp$, and perturb only

$$
\delta b(u_5)=\sqrt2\,tW.
\tag{8}
$$

This lies in $D^\perp\otimes U^\perp\subset N_e\mathcal C$. On $b=rb_e+\delta b$, the three images in (7) are $rE_1/2$, $rE_2/2$, and $tW$. Their Gram matrix is diagonal, so the corresponding actual polynomial column satisfies exactly

$$
\boxed{p(rb_e+\delta b)=\frac{r^8t^4}{256}.}
\tag{9}
$$

The accompanying rotated fermion highest vector is nonzero. Thus the complete Hom-valued coefficient has the expansion

$$
P_+(r\omega+z)
=r^8J_{4,+}(\omega,z)+O(r^7|z|^5),
\qquad J_{4,+}\ne0,
\tag{10}
$$

uniformly for $|z|/r$ small on compact normal directions. The jet is homogeneous of degree four in $z$, depends only on the $b$-normal component, and is an actual $H_e$-equivariant tensor. Its covariance follows by differentiating the already constructed polynomial intertwiner. The explicit calculation (9) supplies its nonvanishing.

Degree four is the minimal transverse degree of this existing polynomial-raising construction. It is not a claim that every possible full-fermion coefficient in the entire $\Lambda$ sector must have the same vanishing order.

## Conjugation and half-return

Canonical conjugation sends $e$ to $-e$, which is in the same $K$ orbit through the unused spatial rotation $-I_6$. The coordinate half-return sends the two nonzero columns of (1) to $(E_1,-E_2)/\sqrt2$. This is also in the same orbit: use the proper unused rotation $\operatorname{diag}(1,-1,-1,1,1,1)$. Hence both involutions preserve the cone (4) and its normal bundle.

Let $\mathscr B$ be the inherited full half-return operation, including both fermion and source lifts. Put

$$
P_\chi=\frac{P_++\chi\mathscr B P_+}{\sqrt2},
\qquad
J_{4,\chi}=\frac{J_{4,+}+\chi\mathscr B J_{4,+}}{\sqrt2},
\qquad \chi=\pm1.
\tag{11}
$$

The two terms have orthogonal source supports $W_+$ and $W_-=\mathbf1\boxtimes V_{(10,10,-10)}$. In particular the nonzero column in (9), tested on $W_+$, cannot be canceled by the second term. Therefore $J_{4,\chi}\ne0$ for both signs. Each jet has the exact inherited covariance, total canonical-conjugation sign minus, and half-return character $\chi$. This includes the finite isotropy components and the compensating lifts; no generic-stabilizer assumption or denominator from a small group projection is used.

## Anisotropic tube seed

Split the full cone normal space as

$$
N_\omega\mathcal C=N_{25,\omega}\oplus V_3,
\qquad
N_{25,\omega}=N_{b,\omega}\oplus V_2^{(s)}\oplus V_1^{(a)},
\tag{12}
$$

with dimensions $17+5+3=25$ and $7$, respectively. This splitting is preserved by the actual isotropy, canonical conjugation, and half-return. It accommodates the proposed $r^{-1/2}$ scale in the 25 quadratic normal directions while leaving the Hessian-flat $c$ block at fixed compact scale.

Choose a nonzero real radial bump $\rho(|c|^2)$ and define the normal-profile section

$$
\psi_\chi(\omega,w,c)
=c_\chi\,J_{4,\chi}(\omega,w_b)
\exp(-|w|^2/2)\rho(|c|^2),
\qquad
w\in N_{25,\omega},\quad c\in V_3.
\tag{13}
$$

Its norm over $K e$, $w$, and $c$ is positive and finite; choose the constant $c_\chi$ to make it one. Equation (9) proves positivity directly. It is Schwartz in the scaled variables and compact in $c$. All exact signs and source covariance survive the invariant scalar factors. The polynomial is differentiated as part of the full profile; it is not replaced by a value on the escape ray.

The full Clifford fiber remains the target of (13). No instantaneous fermion eigenspace is selected. For example the complete ray Clifford term $r\mathcal F(\omega)$ has the radial unitary transport

$$
U_F(r,\omega)
=\exp\bigl[-i\sqrt{21}\,\mathcal F(\omega)\log r\bigr].
\tag{14}
$$

It respects the same covariance and involutions, by the actual covariance of $\mathcal F$. Any subsequently derived equivariant metaplectic and Clifford transport of the full transverse profile likewise retains these conditions. Establishing that transport's residual estimate is separate from the nonzero seed construction here.

## Outgoing flux normalization

In a sufficiently narrow cone tube use the unique normal coordinates

$$
y=r\omega+r^{-1/2}w+c,
\qquad r>R_0.
\tag{15}
$$

The Euclidean normal volume is

$$
dy=r^{12}j(r,\omega,z)\,dr\,d\omega\,dz
=r^{-1/2}j(r,\omega,z)\,dr\,d\omega\,dw\,dc,
\tag{16}
$$

where $z=r^{-1/2}w+c$ and $j=1+O(|z|/r)$. A fixed invariant tube cutoff is one on the support of the compact $c$ bump for large $r$ and removes only Gaussian-small $w$ tails. The scalar phase and ray velocity are

$$
S(r)=\frac{2r^3}{3\sqrt{21}},
\qquad
G\nabla r=\frac12\nabla r,
\qquad
v_r=\frac12S'(r)=\frac{r^2}{\sqrt{21}}.
\tag{17}
$$

Here $\nabla r=\omega$ in the cone normal coordinates: the normal displacement is orthogonal to both the ray and its group orbit. Thus the radial kinetic coefficient in (17) is the actual full $G$, even though other normal kinetic directions have different signs.

An explicit outgoing tail is

$$
\boxed{
\Phi_\chi(y)
=21^{1/4}r^{-3/4}j(r,\omega,z)^{-1/2}
e^{iS(r)}\psi_\chi(\omega,w,c),
}
\tag{18}
$$

with a smooth lower radial cutoff and the invariant tube cutoff just described. Its slice norm and outward Green current satisfy

$$
\int_{r=R}|\Phi_\chi|^2\,d\sigma_r
=\sqrt{21}\,R^{-2}+o(R^{-2}),
\qquad
\int_{r=R}\operatorname{Im}
\langle\Phi_\chi,G\nabla\Phi_\chi\rangle\cdot\nabla r\,d\sigma_r
\longrightarrow1.
\tag{19}
$$

The profile has degree four in $w_b$, so its radial scaling derivative at fixed unscaled normal coordinate is a real scalar multiple of the same polynomial-Gaussian profile. The half-density factor and cutoffs are real as well. They contribute no leading imaginary radial current; (17) gives (19). Multiplication by the full finite-dimensional transport (14) changes the radial current only by a relative $O(R^{-3})$ term. The $R^{-2}$ slice norm proves an $L^2$ tail.

If the unscaled polynomial $P_\chi(r\omega+z)$ is used instead, its leading term at $z_b=r^{-1/2}w_b$ is $r^6J_{4,\chi}(\omega,w_b)$. That factor must be removed to obtain the normalized profile in (18); the amplitude $r^{-3/4}$ is the physical amplitude after this fixed-degree transverse normalization. There is no unexplained loss from the rank-two zero.

The packet (18) supplies a concrete nonzero equivariant outgoing boundary profile in the required sector. Its finite norm and current alone do not prove $(\mathcal K_4-\lambda)\Phi_\chi\in L^2$. In particular the transverse quadratic evolution, the flat-block coupling, and lower-order transport residuals must still be controlled before using it as an element of the maximal domain or a deficiency witness.
