# Quartic escape maximal domain

Date: 2026-10-16. Batch: 045. Status: a full-dimensional outgoing normal profile belongs to the actual maximal domain and has nonzero boundary pairing at infinity. Arbitrarily many independent profiles have a definite outgoing pairing. Together with the sector-preserving conjugation, this gives infinite deficiency indices for the complete inherited normal sector. The construction includes all 45 coordinates, the seven flat spin-three variables, the full linear Clifford matrix, and the specified equivariance. It chooses no self-adjoint extension of the quartic operator. The deduction awaits independent review.

The unit [ENTRY.md](../ENTRY.md) was read in full. Inputs are the [weighted quartic operator](weighted-quartic-core-operator.md), the accepted [pure perpendicular quartic](nonlinear-mixed-polarization.md#full-perpendicular-configuration-quartic), the [mixed coefficients](perpendicular-positive-channel.md#mixed-coefficient), the actual [high-angular profile](high-angular-compact-core.md), its [explicit equivariant tube jet](quartic-escape-equivariant-tube.md), and the [domain conjugation](quartic-domain-conjugation-and-escape.md). The exact transverse calculation and maximal-domain construction are given below.

## Result

Let $S$ be the minimal closure of the complete expression

$$
K=\frac12D^TGD+V_4(y)I+F(y),
\qquad
G=\operatorname{diag}\left(I_5,-\mu I_7,-\frac{3\mu}{2}I_3,
\frac12I_{30}\right),
\tag{1}
$$

on the inherited compact smooth Hom-valued domain for $\Lambda=(10,10,10,0)$, canonical-conjugation sign minus, and either half-return character. Here $F(y)=\mathcal F_1(s)+\mathcal F_r(b)$ acts on the full Clifford module. The same construction applies to any other inherited sector admitting nonzero compact smooth data in the tube used below.

There is an infinite-dimensional space of smooth vectors $u\in D(S^*)$ for which

$$
\|\mathbf1_{r>R}u\|+\|\mathbf1_{r>R}Ku\|
\le C_uR^{-1/2},
\tag{2}
$$

and the sesquilinear boundary form, with inner products conjugate-linear in their first argument, is

$$
\boxed{
\langle u_v,S^*u_w\rangle-\langle S^*u_v,u_w\rangle
=-\frac{i}{\sqrt{21}}\langle v,w\rangle.
}
\tag{3}
$$

The labels $v,w$ are their initial transverse sections. In particular these vectors do not belong to $D(S)$, and

$$
\boxed{n_+(S)=n_-(S)=\infty.}
\tag{4}
$$

The statement concerns the complete inherited sector. A selected occupation/carrier quotient requires its own invariance or boundary-pairing argument and is not automatically covered by (4).

## Minimum orbit and Hessian

Use trace-orthonormal diagonal color matrices

$$
E_1=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},
\qquad E_2=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6}.
$$

Let $e$ have $b_4=E_1/\sqrt2$, $b_5=E_2/\sqrt2$, and all other normal components zero. The accepted formula is

$$
V_4(b)=\eta\operatorname{Tr}C_0(b)^2-
\frac{|b|^4}{21}+\frac27\sum_{\alpha<\beta}
\|[b_\alpha,b_\beta]\|_F^2,
\qquad \eta=\frac32\kappa-\frac47>0.
\tag{5}
$$

Thus $e$ is a unit minimum of the perpendicular restriction, $V_4(e)=-1/21$. All unit minima of this restriction have commuting columns and $C_0=0$. After color diagonalization their $2\times6$ Cartan coefficient matrix has Gram matrix $I_2/2$. Consequently this minimum set is a compact smooth orbit

$$
\mathcal M=K\cdot e,
\qquad K=\operatorname{Spin}(3)_{\rm diag}\times\operatorname{Spin}(6),
\qquad \dim\mathcal M=3+\dim V_2(\mathbb R^6)=12,
\tag{6}
$$

with finite identifications from the color normalizer. The continuous stabilizer is the Spin(4) rotating the four unused perpendicular directions. The cone over $\mathcal M$ is embedded away from its vertex.

The coordinate Hessian $H=D^2V_4(e)$ has the following complete spectrum. All mixed blocks vanish.

| Block | Component | Dimension | Hessian eigenvalue $h$ |
| --- | --- | ---: | ---: |
| $b$ | Radial | 1 | $-4/7$ |
| $b$ | Orbit tangent | 12 | $-4/21$ |
| $b$ | Occupied diagonal shape | 2 | $2\kappa-20/21$ |
| $b$ | Occupied off-diagonal shape | 3 | $\kappa$ |
| $b$ | Unused off-diagonal color | 12 | $8/21$ |
| $s$ | Diagonal shear | 2 | $2/3+\kappa$ |
| $s$ | Off-diagonal shear | 3 | $2/3+\kappa/2$ |
| $c$ | Entire spin-three block | 7 | $0$ |
| $a$ | Entire spin-one block | 3 | $-16\mu/25$ |

Here is an explicit polynomial derivation of the perpendicular rows. For a variation $X=(X_\alpha)$, set

$$
T(X)=\left(\sum_\alpha\{e_\alpha,X_\alpha\}\right)_0,
\qquad d(X)=\sum_\alpha\operatorname{Tr}(e_\alpha X_\alpha),
$$

$$
C_{\alpha\beta}(X)=[e_\alpha,X_\beta]+[X_\alpha,e_\beta].
$$

The exact quadratic coefficient of $V_4(e+X)$ is

$$
q_b(X)=\eta\|T(X)\|^2-\frac2{21}\|X\|^2
-\frac4{21}d(X)^2
+\frac27\sum_{\alpha<\beta}\|C_{\alpha\beta}(X)\|_F^2.
\tag{7}
$$

In the occupied diagonal sector write $X_4=A_{11}E_1+A_{21}E_2$ and $X_5=A_{12}E_1+A_{22}E_2$. In the order $(A_{11},A_{21},A_{12},A_{22})$, the Hessian matrix from (7) is

$$
\begin{pmatrix}
\kappa-16/21&0&0&4/21-\kappa\\
0&\kappa-4/7&\kappa-8/21&0\\
0&\kappa-8/21&\kappa-4/7&0\\
4/21-\kappa&0&0&\kappa-16/21
\end{pmatrix}.
\tag{8}
$$

Its trace, antisymmetric, and symmetric trace-free parts give the first three perpendicular entries. For the three off-diagonal color basis elements, the occupied two-column matrices are

$$
\begin{pmatrix}a_0&d_0\\d_0&b_0\end{pmatrix},
\qquad
\begin{pmatrix}a_0&-d_0\\-d_0&b_0\end{pmatrix},
\qquad \operatorname{diag}(-4/21,\kappa),
$$

$$
a_0=\frac{3\kappa}{4}-\frac1{21},\quad
b_0=\frac\kappa4-\frac17,\quad
d_0=\frac{\sqrt3}{4}\left(\kappa+\frac4{21}\right).
\tag{9}
$$

Each has eigenvalues $-4/21,\kappa$. Every unused spatial column has diagonal-color Hessian $-4I_2/21$ and off-diagonal-color Hessian $8I_3/21$. Cross entries between these blocks vanish in (7).

Adding $4I/21$ to the restriction of $H_b$ to $e^\perp$ gives the constrained sphere Hessian. Its kernel is exactly the 12 orbit directions; its other eigenvalues are $2\kappa-16/21$, $\kappa+4/21$, and $4/7$. This verifies the claimed normal bundle and excludes additional zero shape modes.

The remaining rows follow directly from the accepted mixed terms

$$
V_{c^2b^2}=\frac{36\mu}{5}\operatorname{Tr}(C_0(b)Q_c),
\qquad V_{a^2b^2}=-\frac{8\mu}{25}|b|^2|a|^2,
\tag{10}
$$

and the shear formula in the same note. At $e$, $C_0=0$, $\sum e_\alpha^2=I/3$, and
$\sum(\operatorname{Tr}Se_\alpha)^2=\operatorname{Tr}S_{\rm diag}^2/2$, with $\|s\|^2=2\operatorname{Tr}S^2$. Substitution gives precisely the displayed shear rows. The accepted canonical-conjugation and time-reflection exclusions remove the mixed Hessian blocks.

## Tube scale

Separate the radius $r$, the orbit coordinate $\omega\in\mathcal M$, the 25 massive normal coordinates

$$
x=(z_b,s,a)\in\mathbb R^{17}\oplus\mathbb R^5\oplus\mathbb R^3,
$$

and the seven spin-three coordinates $c$. Locally the perpendicular coordinate is $b=r\omega+z_b$, where $z_b$ is normal to the cone. Rotated normal frames define the same coordinates globally as an associated vector bundle over $\mathcal M$.

The full scalar escape has $r'=r^2/\sqrt{21}$. For a transverse scalar mode with kinetic coefficient $g$ and Hessian eigenvalue $h$, the variational exponent at $r=\sqrt{21}/(T-t)$ satisfies

$$
p(p-1)+21gh=0.
\tag{11}
$$

The radial roots are $-2,3$, the orbit roots are $-1,2$, and the $c$ roots are $0,1$. The orbit growth is incorporated in the cone geometry, not put into a transverse Gaussian. All other 25 modes satisfy

$$
gh>\frac1{84}.
\tag{12}
$$

Indeed the accepted $\kappa>4/7$ gives $gh>2/21$ for the smallest perpendicular shape block, and $\mu\ge\langle q^4\rangle=1/3$ gives $gh=24\mu^2/25\ge8/75$ in the negative-kinetic spin-one block. The other entries are larger. Thus these roots have real part $1/2$.

Use the actual scales

$$
x=r^{-1/2}w,\qquad c\text{ unscaled},\qquad \tau=\log r.
\tag{13}
$$

The tube Jacobian is $r^{12}j(z_b/r,\omega)$, with $j$ smooth, positive, and $j(0,\omega)=1$ in an invariant normalization. Conjugate by its exact square root and then by the unitary 25-coordinate dilation. Denote the resulting unitary tube map by $\mathcal T$. It maps the product measure $dr\,d\omega\,dw\,dc$ to the physical normal measure. Its amplitude factor is

$$
r^{-6}j^{-1/2}r^{25/4}.
\tag{14}
$$

An additional radial factor $r^{-1}$ will give the physical coordinate amplitude $r^{-3/4}j^{-1/2}$ and the square-integrability measure $r^{-2}dr$.

## Required forced transport

There is one positive-order remainder that cannot be omitted. From (10),

$$
C_0(r\omega+r^{-1/2}z_b)
=r^{1/2}T_\omega(z_b)+r^{-1}C_0(z_b).
$$

Thus the cubic term with two unscaled $c$ factors is

$$
r^{1/2}L_\omega(c)\cdot w,
\qquad
L_\omega(c)\cdot w
=\frac{36\mu}{5}\operatorname{Tr}[T_\omega(w_b)Q_c].
\tag{15}
$$

Its force lies in the five occupied perpendicular shape directions. The map $T_\omega$ vanishes on the radial and orbit directions, because $C_0$ vanishes on the entire minimum cone; it also vanishes on unused-column variations. Odd total perpendicular degree is forbidden by the central $-I\in\operatorname{SO}(6)$. Hence there is no $r c^3$, $r s c^2$, or $r a c^2$ term. Formula (15) is the only cubic with one massive coordinate and two unscaled coordinates.

If (15) were left as an error, its squared residual would be proportional to $\int^\infty r^{-1}dr$. A quadratic Gaussian without this forcing therefore does not suffice.

Put

$$
A_w=\frac12(w\cdot D_w+D_w\cdot w),
\qquad
H_{\rm quad}=\frac12D_w^TG_fD_w+\frac12w^TH_fw,
$$

$$
B_0(\omega)=\sqrt{21}\,[H_{\rm quad}(\omega)+F(\omega)]
+\frac12A_w.
\tag{16}
$$

Here $G_f,H_f$ are the full 25-mode matrices, including the negative spin-one kinetic block, and $F(\omega)=\mathcal F_r(\omega)$ acts on the full Clifford fiber. Solve exactly

$$
\boxed{
i\partial_\tau v
=\left[B_0(\omega)+\sqrt{21}\,e^{-\tau/2}
L_\omega(c)\cdot w\right]v.
}
\tag{17}
$$

This auxiliary transport has a concrete unitary solution. In a simultaneous scalar-mode basis, its unforced quadratic mode is

$$
\frac{\sqrt{21}}2(gD^2+hw^2)+\frac12A
=\frac{\sqrt{21}g}{2}
\left(D+\frac{w}{2\sqrt{21}g}\right)^2
+\frac{\sqrt{21}}2
\left(h-\frac1{84g}\right)w^2.
\tag{18}
$$

Condition (12) makes this a fixed chirp and dilation of a positive or negative harmonic oscillator, with frequency $\sqrt{21gh-1/4}$. Its classical linear flow is bounded for all $\tau$, and its metaplectic flow has uniformly bounded Schwartz seminorms. The sum has both signs; no positivity of the complete quadratic operator is claimed. The finite matrix factor $\exp[-i\sqrt{21}F(\omega)\tau]$ is unitary and commutes with the scalar quadratic and forcing terms.

The forcing is linear in $w$ and integrable in $\tau$. The exact solution is the unforced metaplectic propagator followed by a Weyl displacement and a scalar phase. The displacement solves a linear equation with the bounded unforced flow and forcing $e^{-\tau/2}L_\omega(c)$, so it and all its $c$ derivatives are bounded on every fixed compact $c$ set. The phase derivative is a pairing of that bounded displacement with the integrable forcing and is integrable as well. Therefore smooth initial sections, Schwartz in $w$ and compactly supported in $c$, satisfy

$$
\sup_{\tau\ge\tau_0}
\|w^\alpha D_w^\beta\partial_c^\gamma
\partial_\tau^\ell v(\tau)\|<\infty
\tag{19}
$$

for every fixed set of indices. Their $c$ support is unchanged, and their product-space norm and inner products are constant. The angular derivative bounds needed below follow in invariant normal frames from the same estimates and the fixed finite equivariance matrices.

## Equivariant initial section

The transport in (17) is defined intrinsically by the coefficients of the actual invariant operator. It therefore preserves stabilizer covariance, the canonical-conjugation sign, and the half-return character. In particular, the latter maps the minimum orbit to itself and preserves its radius. All normal-frame transition maps preserve (16)–(17).

Nonzero initial sections in the required high-angular sector are explicit. The [equivariant tube calculation](quartic-escape-equivariant-tube.md#sharp-jet-of-the-constructed-polynomial) gives a nonzero fourth transverse jet $J_{4,\chi}(\omega,w_b)$ of the actual degree-twelve Hom-valued polynomial. Its nonvanishing follows from the exact polynomial column $p(re+t\sqrt2\,W\otimes u_5)=r^8t^4/256$, where $W$ is trace-unit off-diagonal color. The two half-return summands have orthogonal source-type supports, so neither sign cancels this jet. Thus one may take

$$
v(\tau_0,\omega,w,c)
=C\,J_{4,\chi}(\omega,w_b)e^{-|w|^2/2}\rho(|c|^2),
\qquad \rho\in C_c^\infty(\mathbb R),
$$

with a nonzero invariant bump and normalization $C$. This section is Schwartz in $w$, compact in $c$, and retains all finite isotropy components and physical lifts. In particular the rank-two zero of the unscaled polynomial causes no loss of the normalized transverse section.

There are infinitely many independent such sections with $c$ in one fixed compact set: multiply one nonzero initial section by independent smooth functions of $|c|^2$ supported in a small region where that section is nonzero, then orthonormalize finite families. These multipliers preserve every specified symmetry. No projection followed by an uncontrolled normalization is used.

## Maximal-domain estimate

Choose a smooth lower radial cutoff $\chi_0$ that vanishes near $r=0$ and equals one for sufficiently large $r$. Choose also a tube cutoff equal to one on a smaller tube. After scaling, its transition occurs at $|w|\asymp r^{3/2}$. Define

$$
u=\mathcal T\left[
\chi_0(r)\chi_{\rm tube}(r,w)
e^{i\varphi(r)}r^{-1}v(\log r,w,c,\omega)
\right],
\qquad
\varphi(r)=\frac{2r^3}{3\sqrt{21}}.
\tag{20}
$$

Extend it by zero outside the tube. The cutoffs make this a globally smooth normal section. Its $L^2$ tail is $O(R^{-1/2})$ by (19) and the measure $r^{-2}dr$.

The radial coefficient of the kinetic operator is $1/4$. After the exact tube half-density conjugation and (13), its radial derivative is

$$
D_r+\frac{A_w}{2r}.
\tag{21}
$$

The eikonal terms cancel because $\varphi'^2/4=r^4/21$. The scalar imaginary transport cancels because $\varphi'=2r^2/\sqrt{21}$ and the radial amplitude is $r^{-1}$. The remaining leading operator acting on $v$ is

$$
r\left[H_{\rm quad}+F(\omega)+\frac{A_w}{2\sqrt{21}}
-\frac{i}{\sqrt{21}}\partial_\tau\right]
+r^{1/2}L_\omega(c)\cdot w,
\tag{22}
$$

which vanishes exactly by (17).

Every remaining term is bounded on the uniformly controlled sections (19), after the common factor $r^{-1}$ has been removed:

* The $c$ kinetic term and pure $c$ quartic are order one. Compact $c$ support and (19) control their complete action, not only their expectations.
* After (15), every cubic Taylor monomial is at most order one: $rx^2c=O(1)$ and $rx^3=O(r^{-1/2})$. There is no $rc^3$ term. All fourth-degree remainders are bounded on these scales.
* The remaining Clifford matrix is $F_1(s)+F_r(z_b)=O(r^{-1/2})$ in the relevant weighted seminorms. No fermion component has been discarded.
* The lower radial terms in (21) cost $O(r^{-2})$, by (19).
* Tube metric terms are controlled after exact Jacobian conjugation. The normal block is Euclidean, while the remaining angular derivatives occur with coefficients $O(r^{-2})$ and covariant derivatives that are finite sums of angular derivatives and normal rotation fields. Their normal coefficients are smooth in $z_b/r$. All such fields are bounded by (19) and the fixed equivariance. The scalar Jacobian correction is $O(r^{-2})$. These estimates include the moving frames of the $s,a,c$ blocks; their rotation fields have bounded action on the same seminorms.

These geometric statements follow directly by differentiating $b=r\omega+z_b$: the radial vector is orthogonal to both the orbit tangent and the cone normal, so $g_{rr}=1$ and $g_{r\omega}=g_{rz_b}=0$ exactly. Use horizontal angular derivatives $\partial_\omega-\Gamma_\omega z_b\cdot\partial_{z_b}$ to separate the normal-frame connection. In these derivatives the inverse angular metric is $r^{-2}$ times a smooth uniformly bounded matrix for $|z_b|/r$ small. The remaining radial and normal divergence terms are $J^{-1}\partial_rJ\partial_r$ and $J^{-1}\partial_{z_b}J\partial_{z_b}$, where $J=r^{12}j$. Their first derivatives cancel exactly under $J^{1/2}$ conjugation, and the resulting scalar corrections are $O(r^{-2})$. In particular no $r^{-1}\partial_{z_b}$ term survives to become $O(r^{-1/2})$ under (13). Rotating the other blocks adds only their normal rotation fields to the same horizontal derivatives. No elliptic estimate for the full indefinite operator is used.

The tube-cutoff errors are smaller than any power of $r$ in norm, since their support has $|w|\asymp r^{3/2}$ and (19) supplies arbitrarily high moments and derivatives. The lower-cutoff errors are smooth and compactly supported. Consequently, for a constant depending on the initial section,

$$
\|\mathbf1_{r>R}Ku\|^2
\le C\int_R^\infty r^{-2}dr=\frac CR.
\tag{23}
$$

This proves (2). Both $u$ and its distributional image $Ku$ are in the inherited $L^2$ sector, so testing against the compact smooth domain gives $u\in D(S^*)$ with $S^*u=Ku$.

## Infinity pairing

Integrate Green's identity over a large truncated tube. The cutoffs give no finite lateral boundary, and the lower radial cutoff gives no inner contribution. The outward radial coefficient is $1/4$, so the upper boundary form is

$$
-\frac14\int_{r=R}
\left(\overline{u_v}\,\partial_ru_w
-\partial_r\overline{u_v}\,u_w\right)d\sigma.
\tag{24}
$$

The exact half-density and normal scaling convert the slice inner product into the product-space inner product. The leading phase derivative contributes

$$
-\frac i2\,\varphi'(R)R^{-2}
\langle v(\log R),w(\log R)\rangle
=-\frac i{\sqrt{21}}\langle v(\tau_0),w(\tau_0)\rangle.
\tag{25}
$$

The amplitude derivative, normal dilation, and transport derivative contribute $O(R^{-3})$ by (19); tube-cutoff errors vanish faster. Real Jacobian derivatives cancel in the skew pairing. Since $u$ and $Ku$ are square integrable, the volume pairings converge, and (24)–(25) prove (3). In particular

$$
\operatorname{Im}\langle u,Ku\rangle
=-\frac1{2\sqrt{21}}\|v(\tau_0)\|^2<0
\tag{26}
$$

for nonzero initial data. This is an actual infinity flux in the maximal domain, not a scalar-ray wavefunction.

Finally, for every finite $N$, choose $N$ orthonormal initial sections. Their images have the strictly negative definite Hermitian boundary form $(1/i)$ times (3), so their classes modulo $D(S)$ are independent and require at least $N$ negative deficiency directions in the von Neumann boundary decomposition. Hence $n_-(S)=\infty$. The established sector-preserving antiunitary exchanges the two deficiency spaces, proving (4).

## Scope

The actual minimal normal operator is therefore not essentially self-adjoint in the complete inherited sector, and its nonreal ranges are not dense. Its maximal outgoing and incoming flux spaces cannot be supplied by compactly supported normal profiles in graph norm. The construction does not identify a physical BFSS boundary condition for the limiting normal problem, select a self-adjoint extension, or determine a BFSS eigenvalue or resonance. Those conclusions still require the physical resolvent or matching information beyond this normal-domain calculation.
