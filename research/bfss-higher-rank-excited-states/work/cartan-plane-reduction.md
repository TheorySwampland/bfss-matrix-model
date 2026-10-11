# Cartan-plane reduction

Date: 2026-10-12. Status: new analytic deductions, pending independent review. The unit [ENTRY.md](../ENTRY.md) and [STATUS.md](../STATUS.md) were read in full. This note extends the [paired four-color obstruction](four-color-obstruction.md) to a family with coordinate rank as large as eight, then records exact mixed SU(3) trace identities and the limitations of a Gauss-law reduction. The subsequent [full classical obstruction](full-classical-obstruction.md) establishes the energy bound for all coordinate ranks. The complementary reduction here does not establish a quantum point-spectrum result.

## Result

Decompose the SU(3) color space into four pairwise trace-orthogonal Cartan planes. Match each color plane with one of four orthogonal two-dimensional spatial planes. Suppose that both coordinate and momentum matrices in a spatial plane take values in its matched color Cartan plane, and that the ninth spatial coordinate and momentum vanish. No relation between the coordinate and momentum arrays inside a block is assumed.

Every such phase point satisfies Gauss law. It can be replaced by a paired orthogonal four-color phase point with the same full angular spectrum, no larger kinetic energy, and no larger potential energy. Consequently, for ordered angular singular values $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$,

$$
H_{\mathrm{cl}}\ge F(\lambda_2,\lambda_3,\lambda_4).
\tag{1}
$$

The family includes coordinate rank eight and arbitrary anisotropy within each matched block. The reduction uses minimization, rather than inferring the paired ansatz from Gauss law or stationarity. General mixing between the four color planes remains outside its scope.

The mixed identities below provide a separate limitation: Gauss law permits the color skew matrix $X^TP-P^TX$ to have arbitrary four skew singular values. Therefore an argument using only that skew spectrum cannot justify a general reduction to paired configurations.

## Cartan decomposition

Let $\omega=e^{2\pi i/3}$, let $Z=\operatorname{diag}(1,\omega,\omega^2)$, and let $U$ be the cyclic shift matrix. For each member $W$ of

$$
\{Z,U,UZ,UZ^2\},
$$

define

$$
E_{W,1}=\frac{W+W^\dagger}{\sqrt6},
\qquad
E_{W,2}=\frac{W-W^\dagger}{i\sqrt6}.
\tag{2}
$$

These are eight trace-orthonormal traceless Hermitian matrices. To check this, $\operatorname{Tr}W=\operatorname{Tr}W^2=0$, while Weyl matrices belonging to distinct displayed lines are orthogonal both to each other and to each other's adjoints. Each adjacent pair in (2) commutes, since both matrices are polynomials in the same unitary matrix. Their spans $\mathfrak c_\alpha$, $1\le\alpha\le4$, are therefore four pairwise orthogonal Cartan subalgebras of the real Hermitian SU(3) color space.

Fix spatial planes $I_\alpha=\{2\alpha-1,2\alpha\}$. Consider arbitrary phase points satisfying

$$
X_i,P_i\in\mathfrak c_\alpha\quad(i\in I_\alpha),
\qquad X_9=P_9=0.
\tag{3}
$$

Every summand $[X_i,P_i]$ vanishes. Color orthogonality makes every angular entry between distinct spatial blocks vanish. Thus $L=XP^T-PX^T$ is a direct sum of four $2\times2$ skew blocks, with signed entries $\ell_\alpha$ and singular values $|\ell_\alpha|$.

## Kinetic reduction

Let

$$
r_\alpha=\sum_{i\in I_\alpha}\operatorname{Tr}X_i^2.
$$

Within one spatial block, its angular entry is the scalar product of the momentum pair with a quarter-turn of the coordinate pair. Cauchy--Schwarz gives

$$
\ell_\alpha^2
\le r_\alpha\sum_{i\in I_\alpha}\operatorname{Tr}P_i^2,
\qquad
T_\alpha\ge\frac{\ell_\alpha^2}{2r_\alpha}.
\tag{4}
$$

Equality is attained by replacing the momentum pair with

$$
(P_{2\alpha-1},P_{2\alpha})
=\frac{\ell_\alpha}{r_\alpha}
(-X_{2\alpha},X_{2\alpha-1}),
\tag{5}
$$

with the sign convention for $\ell_\alpha$ chosen consistently with $L$. This replacement preserves the angular block and Gauss law and cannot increase kinetic energy. The potential does not depend on momentum. If $r_\alpha=0$, then $\ell_\alpha=0$, and the momentum in that block may be set to zero.

After (5), kinetic energy depends on each coordinate block only through $r_\alpha$:

$$
T=\sum_\alpha\frac{\ell_\alpha^2}{2r_\alpha}.
\tag{6}
$$

## Covariance reduction

Choose an orthonormal basis $(E_{\alpha,1},E_{\alpha,2})$ of each $\mathfrak c_\alpha$. Write the two coordinate matrices in block $\alpha$ as the rows of a real coefficient matrix $Y_\alpha\in\mathbb R^{2\times2}$. Their color covariance is

$$
C_\alpha=Y_\alpha^TY_\alpha\succeq0,
\qquad \operatorname{tr}C_\alpha=r_\alpha.
$$

There is no potential contribution within a Cartan block. The interaction between two different blocks is

$$
V_{\alpha\beta}
=\frac12\sum_{a,b,c,d=1}^2
(C_\alpha)_{ac}(C_\beta)_{bd}
\left\langle i[E_{\alpha,a},E_{\beta,b}],
i[E_{\alpha,c},E_{\beta,d}]\right\rangle_{\mathrm{HS}}.
\tag{7}
$$

Thus $V=\sum_{\alpha<\beta}V_{\alpha\beta}$ is linear in each $C_\alpha$ when the other three covariances are fixed. The set

$$
\{C_\alpha\succeq0:\operatorname{tr}C_\alpha=r_\alpha\}
$$

is compact and convex, and its extreme points for $r_\alpha>0$ are $r_\alpha v_\alpha v_\alpha^T$, $\|v_\alpha\|=1$. A linear functional attains a minimum at an extreme point. Replace $C_1$ by such a rank-one minimizer, then $C_2$, $C_3$, and $C_4$ in turn. Every step keeps all radii fixed and cannot increase the potential. Previously reduced covariances retain rank one when subsequent blocks change.

At the end, each coordinate block has rank one. A spatial rotation inside each block puts the phase point in the form

$$
X_{2\alpha-1}=\sqrt{r_\alpha}B_\alpha,
\quad X_{2\alpha}=0,
\quad P_{2\alpha-1}=0,
\quad P_{2\alpha}=\frac{\ell_\alpha}{\sqrt{r_\alpha}}B_\alpha,
\tag{8}
$$

where $B_\alpha\in\mathfrak c_\alpha$ is normalized. Distinct $B_\alpha$ are trace-orthogonal. Equation (8) is a paired orthogonal four-color configuration, with the original full angular spectrum and kinetic energy (6). The [sharp four-color theorem](four-color-obstruction.md) proves (1).

This is an energy comparison for every phase point in (3), not merely for its relative equilibria. In particular, replacing a full-rank-eight coordinate array is allowed: no coordinate rank assumption entered the extreme-point argument. The essential restriction is the matched Cartan/spatial block structure.

## Mixed trace identity

Use $X,P\in\mathbb R^{9\times8}$ for the real coordinate arrays in a trace-orthonormal Hermitian color basis. Define

$$
M=X^TP,\qquad R=\operatorname{Sym}M,\qquad h=\operatorname{tr}M,
$$

$$
W=\sum_iX_iP_i,
\quad W_H=\frac{W+W^\dagger}{2},
\quad W_A=\frac{W-W^\dagger}{2},
$$

$$
J=\sum_i\{X_i,P_i\}_0=2W_H-\frac{2h}{3}I,
\qquad G=\sum_i[X_i,P_i]=2W_A.
$$

Here $\{A,B\}_0=AB+BA-\frac23\operatorname{Tr}(AB)I$. Let

$$
\mathcal B=\sum_{i<j}
\left\langle i[X_i,X_j],i[P_i,P_j]\right\rangle_{\mathrm{HS}}.
$$

The exact identity is

$$
\boxed{
2\mathcal B
=\frac32\|J\|_{\mathrm{HS}}^2
+\frac12\|G\|_{\mathrm{HS}}^2
-2\|R\|_F^2+h^2.
}
\tag{9}
$$

For a derivation, fully polarize the traceless $3\times3$ identity $\operatorname{Tr}A^4=\frac12(\operatorname{Tr}A^2)^2$:

$$
2\operatorname{Re}\operatorname{Tr}(ABCD+ACBD+ABDC)
=\operatorname{Tr}(AB)\operatorname{Tr}(CD)
+\operatorname{Tr}(AC)\operatorname{Tr}(BD)
+\operatorname{Tr}(AD)\operatorname{Tr}(BC).
$$

Substitute $(A,B,C,D)=(X_i,P_i,X_j,P_j)$ and sum. If

$$
c_0=\operatorname{Re}\sum_{i,j}\operatorname{Tr}(X_iX_jP_iP_j),
$$

the resulting relation is

$$
c_0=\frac12\bigl(h^2+\|M\|_F^2+\operatorname{tr}M^2\bigr)
-2\|W_H\|_{\mathrm{HS}}^2.
$$

Direct expansion gives $\mathcal B=\|W\|_{\mathrm{HS}}^2-c_0$. Finally use

$$
\|W_H\|_{\mathrm{HS}}^2=\frac{h^2}{3}+\frac{\|J\|_{\mathrm{HS}}^2}{4},
\qquad
\|W_A\|_{\mathrm{HS}}^2=\frac{\|G\|_{\mathrm{HS}}^2}{4}
$$

to obtain (9).

Gauss law sets $G=0$, but the remaining mixed contraction has no fixed sign. For trace-orthonormal noncommuting $A,B$, take $(X_1,X_2)=(A,B)$ and $(P_1,P_2)=(B,A)$. Then $G=0$ while $\mathcal B=-\|[A,B]\|_{\mathrm{HS}}^2<0$. Conversely, $P=X$ gives $\mathcal B=2V(X)\ge0$. Equation (9) therefore does not become a positivity bound after imposing Gauss law.

The angular identity is

$$
\sum_{\alpha=1}^4\lambda_\alpha^2
=\operatorname{tr}\bigl((X^TX)(P^TP)\bigr)-\operatorname{tr}M^2.
\tag{10}
$$

Its first term is generally different from $\|M\|_F^2$. In particular, one must not replace its right side by $2\|\operatorname{skew}M\|_F^2$.

## Gauss kernel

Normalize the structure tensors by

$$
[t_a,t_b]=if_{abc}t_c,
\qquad
\{t_a,t_b\}=\frac23\delta_{ab}I+d_{abc}t_c.
$$

The SU(3) contraction formula is

$$
f_{abe}f_{cde}
=\frac43(\delta_{ac}\delta_{bd}-\delta_{ad}\delta_{bc})
+d_{ace}d_{bde}-d_{ade}d_{bce}.
\tag{11}
$$

Put $C=M-M^T$, and let $(D_e)_{ab}=d_{abe}$. Contracting (11) against $C_{cd}$ shows that Gauss law is equivalent to

$$
\sum_eD_eCD_e=-\frac43C.
\tag{12}
$$

Indeed, the operator $f^Tf$ on skew matrices is $\frac83I+2\sum_eD_e(\cdot)D_e$, and its kernel is exactly the Gauss kernel. This retains the twenty-dimensional nonadjoint part of $\Lambda^2\mathbb R^8$; it does not force $C=0$.

More strongly, let $(e_\alpha,f_\alpha)$ be the four orthonormal commuting pairs from (2). For arbitrary real $c_\alpha$, the skew operator

$$
C=\sum_{\alpha=1}^4c_\alpha
(e_\alpha f_\alpha^T-f_\alpha e_\alpha^T)
\tag{13}
$$

lies in the Gauss kernel and has skew singular values $|c_\alpha|$. It is realized by taking the first eight rows of the coordinate array to be the identity, the ninth row zero, and the momentum array to have first eight rows $C/2$. Thus (12) permits every four-tuple of skew singular values, including full rank eight. Its useful information is the orientation relative to the coordinate covariance and the Jordan tensor, not a spectral restriction on $C$ alone.

## Composition identity

For any two traceless Hermitian $3\times3$ matrices,

$$
3\|\{A,B\}_0\|_{\mathrm{HS}}^2
+\|[A,B]\|_{\mathrm{HS}}^2
=2\|A\|_{\mathrm{HS}}^2\|B\|_{\mathrm{HS}}^2,
\qquad
\langle\{A,B\}_0,i[A,B]\rangle_{\mathrm{HS}}=0.
\tag{14}
$$

For example, set $u=\operatorname{Tr}A^2B^2$, $v=\operatorname{Tr}ABAB$, and $s=\operatorname{Tr}AB$. Two-variable quartic polarization gives $4u+2v=\|A\|^2\|B\|^2+2s^2$. Substituting $\|[A,B]\|^2=2(u-v)$ and $\|\{A,B\}_0\|^2=2(u+v)-4s^2/3$ proves the first formula; cyclicity proves the second.

Consequently the bilinear product

$$
A*B=\sqrt{\frac32}\{A,B\}_0+\frac{i}{\sqrt2}[A,B]
$$

satisfies $\|A*B\|=\|A\|\|B\|$. This gives a formulation retaining both Jordan and commutator information. No inequality selecting the lower three angular singular values has been derived from it here.

The established reduction uses the affine dependence of potential on a commuting block covariance. The subsequent [full classical obstruction](full-classical-obstruction.md) supplies the energy comparison for general configurations, including coordinate ranks five through eight, by a different argument. Equations (9), (10), and (12) remain useful limits on a Gauss-law approach: simply discarding the Gauss-kernel skew part does not preserve the required angular information.
