# Lowest fast band in the quadratic-radius slice

## Result

In the actual small-curvature regime, the average of the sixteen frozen fast charge squares has a unique even Gaussian lowest line, with trivial character under every color stabilizer and a gap independent of block dimension. This does not require the sixteen fast charges to have a common zero mode. The bottom energy is nonnegative and need not be set to zero in the gap estimate.

Use the exact quadratic-radius slice and frozen charge from [Physical slice for the quadratic color radius](core-quadratic-slice.md). Write the two block tuples as $A_i$ and $B_i$, with ranks $n$ and $k$. Assume

$$
\operatorname{Tr}S_A+\operatorname{Tr}S_B\le\rho^2,
\qquad S_A=\sum_iA_i^2,\quad S_B=\sum_iB_i^2,
\qquad
(S_A)_{\rm left}-(S_B)_{\rm right}\ge\gamma I>0.
\tag{1}
$$

All commutators in the following curvature size are ordinary matrix commutators; multiplication by $-i$ does not change their norms:

$$
\kappa_A=\sum_{i<j}\|[A_i,A_j]\|_{\rm HS},\qquad
\kappa_B=\sum_{i<j}\|[B_i,B_j]\|_{\rm HS},\qquad
\kappa=\kappa_A+\kappa_B.
\tag{2}
$$

The explicit sufficient condition is

$$
\boxed{\qquad \kappa\le\frac{\gamma^2}{2\rho^2}.\qquad}
\tag{3}
$$

Let $E_{v_\beta}(b)$ be the exact frozen fast charges in coupling-one convention, with $(v_\beta)_{\beta=1}^{16}$ an orthonormal real spin basis, and put

$$
\mathcal H_f(b)=\frac1{16}\sum_{\beta=1}^{16}E_{v_\beta}(b)^2.
\tag{4}
$$

Then $\mathcal H_f$ has a unique normalized lowest line with projector $P_f(b)$ and bottom energy $e_f(b)\ge0$. On the complete fast Hilbert space,

$$
\boxed{\qquad
\mathcal H_f(b)\ge e_f(b)I+
\frac{5\gamma}{16\sqrt3\,\rho}(I-P_f(b))
\ge\frac{5\gamma}{16\sqrt3\,\rho}(I-P_f(b)).
\qquad}
\tag{5}
$$

The line is even and neutral for the relative central torus. More strongly, every element of the color stabilizer of $b$ acts trivially on it. The projector is smooth and block-gauge covariant. Smooth equivariant normalized sections exist locally near each block-group orbit; the projected coefficient consequently has ordinary local block Gauss covariance. A global trivialization of the Berry line is not asserted.

With kinetic and curvature coefficients $h$ and $s$, the canonical dilation gives $\mathcal H_f^{h,s}=hs\,\mathcal H_f$ up to unitary equivalence at fixed $b$. Thus the square gap in (5) is multiplied by $hs$.

This is a forty-ninth-batch direct derivation, pending independent review. The signature argument below was developed with a research helper. The result is frozen-fiber analysis; the actual moving-coordinate remainder and projection connection still have to be controlled on the physical packet.

## Exact fermion matrix

Work on the oriented complex rectangular space $\mathscr C=\operatorname{Hom}(\mathbb C^k,\mathbb C^n)$, of complex dimension $d=nk$. Its realification is the off-block color space, of real dimension $m=2d$. Define the Hermitian operators

$$
\Delta_iw=A_iw-wB_i,\qquad L_iw=A_iw+wB_i,
\qquad T=\sum_iL_i\Delta_i=(S_A)_{\rm left}-(S_B)_{\rm right}.
\tag{6}
$$

The real bracket operator is $K_i=-i\Delta_i$. Set

$$
D=\sum_i\gamma^i\otimes\Delta_i,\qquad
\Lambda=\sum_i\gamma^i\otimes L_i,\qquad
C=D^2-I_{16}\otimes\sum_i\Delta_i^2
=\sum_{i<j}\gamma^{ij}\otimes[\Delta_i,\Delta_j].
\tag{7}
$$

Both $D$ and $\Lambda$ are Hermitian. Each factor in a summand of $C$ is skew-Hermitian, so $C$ is Hermitian as well. The curvature bound uses the original block commutators and has no rectangular dimension factor:

$$
\|C\|\le\kappa.
\tag{8}
$$

Let $E_b:\mathbb R^{8m}\to\ker L_b$ be an orthonormal slice frame and write $z=E_bt$. The exact frozen momentum lift from the preceding note is $\pi=\mathcal R_b^*p$, where

$$
\mathcal R_b^*E_b^*
=I-L_b^*\mathcal A_0^{-*}V_b^*.
\tag{9}
$$

In complex rectangular notation, the $(\ell,j)$ block of this oblique projection is

$$
\mathsf P_{\ell j}=\delta_{\ell j}I-L_\ell T^{-1}\Delta_j.
\tag{10}
$$

For each spinor $v_\beta$, write the real fermion coefficient map in the frozen charge as

$$
E_{v_\beta}=\theta_f\cdot(A_\beta p+B_\beta t),
\qquad
A_\beta=\sum_\ell(\gamma^\ell v_\beta)\otimes\mathcal R_{b,\ell}^*,
\qquad
B_\beta=-\sum_{i,j}(\gamma^{ij}v_\beta)\otimes K_iE_{b,j}.
\tag{11}
$$

The matrices in (11) are real matrices before the oriented complex identification. A direct spin trace gives

$$
\frac1{16}\sum_\beta A_\beta B_\beta^t
=-\frac1{16}\sum_{\ell,i,j}
\gamma^\ell\gamma^{ij}\otimes\mathsf P_{\ell j}K_i.
\tag{12}
$$

The $\delta_{\ell j}$ term is $\frac12\sum_i\gamma^iK_i=-iD/2$. For the other term, use $K_i=-i\Delta_i$ and

$$
\sum_{i,j}\gamma^{ij}\Delta_j\Delta_i
=-\sum_{i<j}\gamma^{ij}[\Delta_i,\Delta_j].
\tag{13}
$$

It equals $i\Lambda T^{-1}C/16$. Subtracting the transpose, which becomes the complex adjoint under realification, therefore gives the exact fermion skew matrix

$$
\frac1{16}\sum_\beta
(A_\beta B_\beta^t-B_\beta A_\beta^t)
=-iD_{\rm eff},
\qquad
\boxed{\quad
D_{\rm eff}=D-\frac1{16}
(\Lambda T^{-1}C+CT^{-1}\Lambda).
\quad}
\tag{14}
$$

Identity operators on spin space accompanying $T^{-1}$ are suppressed. Formula (14) includes the oblique momentum lift of the quadratic slice. Replacing that lift by an orthogonal-slice model would change the displayed curvature correction.

## Fermion gap

Let $\lambda=\min\operatorname{spec}S_A$ and $\mu=\max\operatorname{spec}S_B$. Then $\lambda-\mu\ge\gamma$, $\lambda+\mu\le\rho^2$, and $\gamma\le\rho^2$. In particular (3) implies $\kappa\le\gamma/2$.

On $\mathbb C^{16}\otimes\mathscr C$, write $D=D_A-D_B$, where $D_A$ is left multiplication by the block Dirac matrix $\sum_i\gamma^i\otimes A_i$ and $D_B$ is the corresponding right action. The two Dirac matrices need not commute. Their squares nevertheless give

$$
\sigma_{\min}(D_A)\ge\sqrt{\lambda-\kappa_A},
\qquad
\|D_B\|\le\sqrt{\mu+\kappa_B}.
\tag{15}
$$

The triangle inequality consequently yields

$$
\begin{aligned}
\sigma_{\min}(D)
&\ge\sqrt{\lambda-\kappa_A}-\sqrt{\mu+\kappa_B}\\
&\ge\frac{\gamma-\kappa}
{\sqrt{\lambda-\kappa_A}+\sqrt{\mu+\kappa_B}}
\ge\frac{\gamma}{2\sqrt3\,\rho}.
\end{aligned}
\tag{16}
$$

Similarly,

$$
\|\Lambda\|\le
\sqrt{\|S_A\|+\kappa_A}+\sqrt{\|S_B\|+\kappa_B}
\le\sqrt{2(\rho^2+\kappa)}\le\sqrt3\,\rho.
\tag{17}
$$

Equations (8), (14), and (17) imply

$$
\|D_{\rm eff}-D\|
\le\frac{\sqrt3\,\rho\kappa}{8\gamma}
\le\frac{\sqrt3\,\gamma}{16\rho}.
\tag{18}
$$

Thus the whole straight interpolation from $D$ to $D_{\rm eff}$ stays invertible, and

$$
\boxed{\qquad
\sigma_{\min}(D_{\rm eff})\ge
\frac{5\gamma}{16\sqrt3\,\rho}.
\qquad}
\tag{19}
$$

This estimate is independent of $n$, $k$, and the ranks of the internal matrix algebras.

## Signature cancellation

The following finite-dimensional fact prevents a hidden central charge. It uses Hilbert–Schmidt curvature and only requires $\kappa\le\gamma/2$.

First homotope $D_A-D_B$ to $D_A$ through $D_A-uD_B$, $0\le u\le1$. Equation (15) gives a nonzero lower singular-value bound throughout the path, since $\lambda-\kappa_A>\mu+\kappa_B$. Hence

$$
\operatorname{sig}D=k\,\operatorname{sig}\mathcal D_A,
\qquad \mathcal D_A=\sum_i\gamma^i\otimes A_i.
\tag{20}
$$

Put

$$
\mathcal D_A^2=I\otimes S_A+C_A,
\qquad
C_A=\sum_{i<j}\gamma^{ij}\otimes[A_i,A_j].
\tag{21}
$$

Clifford trace orthogonality gives

$$
\|C_A\|\le\kappa_A,
\qquad
\|C_A\|_{\rm HS}^2
=16\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2
\le16\kappa_A^2.
\tag{22}
$$

For $u\ge0$, let $R=(S_A+u^2)^{-1}\otimes I_{16}$, with tensor ordering understood, and $T_u=(\mathcal D_A^2+u^2)^{-1}$. The finite resolvent expansion is exact:

$$
T_u=\sum_{j=0}^3(-RC_A)^jR+(RC_A)^4T_u.
\tag{23}
$$

In $\operatorname{Tr}(\mathcal D_A T_u)$, every term with $j\le3$ has zero spin trace: it contains an odd product of at most seven Clifford generators, whereas a nonzero odd trace in the irreducible nine-dimensional Clifford representation requires degree nine. Noncommuting color factors and the resolvents do not affect this spin trace.

Because $\kappa_A\le\gamma/2\le\lambda/2$,

$$
\|\mathcal D_AR\|^2
=\|R\mathcal D_A^2R\|
\le\frac{1+\kappa_A/\lambda}{\lambda+u^2},
\qquad
\|T_u\|\le\frac2{\lambda+u^2}.
\tag{24}
$$

Use two Hilbert–Schmidt factors and two operator-norm factors for the four copies of $C_A$ in the remaining trace. Equations (22)–(24), the sign-resolvent formula, and

$$
\int_0^\infty(\lambda+u^2)^{-9/2}\,du
=\frac{16}{35}\lambda^{-4}
\tag{25}
$$

give

$$
\begin{aligned}
|\operatorname{sig}\mathcal D_A|
&=\left|\frac2\pi\int_0^\infty
\operatorname{Tr}(\mathcal D_AT_u)\,du\right|\\
&\le\frac{1024\sqrt{3/2}}{35\pi}
\frac{\kappa_A^4}{\lambda^4}
\le\frac{64\sqrt{3/2}}{35\pi}<1.
\end{aligned}
\tag{26}
$$

The signature is an integer, so it is zero. Equations (20) and (18) therefore prove

$$
\boxed{\qquad
\operatorname{sig}D=\operatorname{sig}D_{\rm eff}=0.
\qquad}
\tag{27}
$$

In particular, each sign eigenspace of $D_{\rm eff}$ has complex dimension $8nk$. No factor depending on either block rank entered the argument.

## Boson gap

The frozen canonical variables satisfy $z=E_bt$, $V_b^*\pi=0$, and $E_b^*\pi=p$. Hence $|\pi|\ge|p|$. Define

$$
M_{ij}=K_iz_j-K_jz_i.
\tag{28}
$$

The quadratic-slice constraint is $\sum_iL_iz_i=0$. In complex notation the exact curl identity reads

$$
Tz_j=\sum_iL_i(\Delta_iz_j-\Delta_jz_i)
+\sum_i[L_i,\Delta_j]z_i.
\tag{29}
$$

The row bound $\|\sum_iL_i^2\|\le2\rho^2$ controls the first term by $2\rho(\sum_{i<j}|M_{ij}|^2)^{1/2}$. For the second term, its matrix of block operator norms has row and column sums at most $\kappa$, since

$$
[L_i,\Delta_j]
=[A_i,A_j]_{\rm left}+[B_i,B_j]_{\rm right}.
\tag{30}
$$

The operator-valued Schur estimate therefore gives

$$
(\gamma-\kappa)|z|
\le2\rho\left(\sum_{i<j}|M_{ij}|^2\right)^{1/2}.
\tag{31}
$$

Under (3),

$$
|\pi|^2\ge|p|^2,
\qquad
\sum_{i<j}|M_{ij}|^2
\ge\frac{\gamma^2}{16\rho^2}|t|^2.
\tag{32}
$$

Write these two quadratic forms as $p^tGp$ and $t^tHt$. Their constant positive matrices satisfy $G\ge I$ and $H\ge\gamma^2I/(16\rho^2)$. The bosonic oscillator frequencies are the eigenvalues of

$$
\Omega=(G^{1/2}HG^{1/2})^{1/2},
\qquad
\boxed{\quad\Omega\ge\frac{\gamma}{4\rho}I.\quad}
\tag{33}
$$

The ground Gaussian is unique. Its exponent matrix is $G^{-1/2}\Omega G^{-1/2}$.

## Lowest line and energy

The exact average of the frozen squares is

$$
\mathcal H_f
=\frac12(p^tGp+t^tHt)
-\frac i2\theta_f^t\,\operatorname{Real}(-iD_{\rm eff})\,\theta_f,
\tag{34}
$$

where $\operatorname{Real}$ means the real skew matrix corresponding to the indicated anti-Hermitian complex operator. In the oriented complex fermion polarization, the second term is

$$
\frac12\operatorname{Tr}_{\mathbb C}D_{\rm eff}
-d\Gamma(D_{\rm eff}).
\tag{35}
$$

Thus the fermion ground fills the positive eigenspace of $D_{\rm eff}$. It is unique because (19) excludes zero modes. The exact ground energy is

$$
\boxed{\qquad
e_f=\frac12\left(
\operatorname{Tr}_{\mathbb R}\Omega
-\operatorname{Tr}_{\mathbb C}|D_{\rm eff}|
\right)\ge0.
\qquad}
\tag{36}
$$

The inequality follows directly from the definition (4) as a sum of charge squares; no cancellation between the two traces is assumed. The bosonic and fermionic excitation gaps are bounded by (33) and (19). Their tensor product gives precisely (5).

The occupied fermion number is $8nk$, which is even. The normal-ordered central gauge charge is, up to the orientation sign, this number minus $8nk$. It therefore vanishes. The positive ground Gaussian is centrally invariant, proving even parity and central neutrality of the whole line.

## Full stabilizer character

The same signature argument applies separately to every irreducible pair in the finite-dimensional matrix algebras generated by the blocks. Write

$$
P\mathbb C^N=\bigoplus_\alpha M_\alpha\otimes U_\alpha,
\qquad
Q\mathbb C^N=\bigoplus_\beta N_\beta\otimes V_\beta,
\tag{37}
$$

with $A_i=\bigoplus_\alpha I_{M_\alpha}\otimes a_i^\alpha$ and $B_i=\bigoplus_\beta I_{N_\beta}\otimes b_i^\beta$. Each irreducible pair inherits the same gap lower bound, a radius no greater than $\rho$, and curvature no greater than $\kappa$. Hence its positive $D_{\rm eff}$ eigenspace has dimension $8\dim U_\alpha\dim V_\beta$.

As a representation of the full color stabilizer, including any determinant-one restriction, the positive eigenspace is therefore isomorphic to eight copies of $\mathscr C$. Its determinant character is $(\det\mathscr C)^8$. The Clifford Fock representation has the compensating vacuum factor $(\det\mathscr C)^{-8}$, so the occupied determinant line has trivial stabilizer character. The bosonic ground Gaussian is invariant as well.

Covariance and uniqueness make the rank-one projector globally block-gauge covariant. At any fixed background, start with a normalized ground vector, average a local smooth section over its compact stabilizer, and shrink the neighborhood so the averaged section remains nonzero. Extend it around the orbit by covariance and normalize. This constructs a local smooth block-equivariant frame. If a physical slice state is projected as $P_fu=\chi_f\eta$, this local frame gives the ordinary slow block Gauss constraint for $\eta$.

Local equivariant frames may still differ by gauge-invariant phases on their overlap. This argument does not remove the Berry connection or prove that its global line bundle is trivial.

## Relation to the physical packet

For the actual quadratic-radius split, $T$ differs from $S_P(y){}_{\rm left}-S_Q(y){}_{\rm right}$ by $O(|z|^2)$, and the block commutators differ from the diagonal parts of the actual commutators by $O(|z|^2)$. The transverse observation in [quadratic block extraction](core-quadratic-block.md) supplies precisely these two small errors. On a compact radius set, its condition $\gamma^2\gg\sqrt{v(y)}$ therefore places the resulting frozen background in (3), after fixed constants and a smaller gap are used.

The present result supplies the correct averaged physical fast band, its explicit dimension-independent frozen gap, and its local ordinary block-gauge character. Applying it to the actual state still requires the exact density, full fermionic Gauss term, moving fast-frame connection, and nonlinear remainders displayed in [the physical slice calculation](core-quadratic-slice.md). Those terms remain part of the actual physical charge beyond the frozen oscillator; the present theorem does not estimate them.

## Derivation calculation

During the new fermion-matrix derivation, a [small numerical calculation](core-quadratic-band-check.py) compared the direct average of all sixteen coefficient matrices with (14), using real $16\times16$ gamma matrices and a two-dimensional block against a scalar block. The [original output](core-quadratic-band-check.txt) is archived without rerunning it. The three fixed examples gave formula errors below $1.5\times10^{-15}$. Their ground shifts are consistent with (36), including a positive shift on a noncommuting perturbation. This calculation checks the new matrix identity on those examples; it neither proves the theorem nor tests a spectrum of the full BFSS operator.

## Actual capture continuation

The [fiftieth-batch actual quadratic capture](core-quadratic-capture.md) controls the physical packet at fixed peeled rank, radius and gap. Its capture projector uses a curvature-corrected selected-charge zero line and the exact graph Spin lift of the horizontal slow-momentum coefficient. That result does not capture onto the averaged lowest band of the present note or replace the physical projector by the old unrotated frozen projector. Canonical block coefficient energy and transfer at the original mass scale remain open.
