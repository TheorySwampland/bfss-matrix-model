# Binary source coupling propagation

Date: 2026-10-22. Batch: 076. Status: an exact, quantitatively conditioned two-row frame for the actual decorated triangle fiber, using the original dark inclusion and the admissible double-short coupling. It identifies what pointwise extraction and differential coupling data would propagate a zero to the complete triangle coefficient. The original Gaussian annihilator supplies neither datum in that form. The note keeps the complete differential remainder, the physical angular restriction and the growing-energy occupation requirement. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The actual coefficient inputs are [decorated crossing kernel](decorated-crossing-kernel.md), [regular band subprincipal form](regular-band-subprincipal.md), [extremal angular selection](extremal-angular-selection.md) and the higher-coupling results cited below. The original source is [source family point coupling](binary-source-family-point-coupling.md). No coefficient certificate was rerun, and no new source or physical Hamiltonian is introduced.

## Original extraction

Keep the exact fixed source map $\mathcal L_h$ and annular cutoff $\zeta$ from the preceding batch. For the original normalized radial-speed family $S_h(\nu)$,

$$
\langle\psi,S_h(\nu)v\rangle=0
\quad(\nu\in U,\ v\in V_\Lambda)
\quad\Longleftrightarrow\quad
X_h\psi:=\zeta\mathcal L_h^*\psi=0,
\qquad
(\Lambda,C)=((6,6,6,0),-1).
\tag{1}
$$

The map $\mathcal L_h$ includes the fixed tangential Gaussian and odd Hermite profile, angular insertion, actual diagonal propagation, endpoint rotation, finite normal form, exact filters and physical reconstruction. Its adjoint first pulls the physical state through those fixed operators and then pairs with the fixed tangential and angular profile. The remaining variable in (1) is the radial normal momentum.

Thus (1) is not pointwise vanishing of a complete fast occupation or of its dark coefficient over the slow shape variables. For example, before the fixed reconstruction, it has the form of a radial coefficient obtained by integrating the pulled-back field against the same tangential profile and angular embedding at each radius. Varying the radial shell center does not independently vary that tangential test. This distinction concerns the actual ordered source map; no Gaussian-density assertion on the full physical eigenspace is used.

The original reconstruction uses the left filter $\chi(H_\Omega)$ of the actual tubular Dirichlet operator. It does not act as the scalar $\chi(E)$ on the restriction of a full-space eigenvector. Equation (14) of [source adjoint reduction](binary-source-adjoint-reduction.md) retains the localized term $\chi(E)\eta E^*\psi$, a divided-difference collar source and a nonlocal boundary tail in $\chi(H_\Omega)E^*\psi$. Therefore $\chi(E)=0$ alone does not annihilate the original extracted component; those additional terms must remain.

## Actual triangle row

At a regular collinear contact let the positive short lengths be $a,b$, put $s=a+b$, and use the complete graded one-quantum factors

$$
U_+,U_-\simeq\mathbb C^{16},
\qquad
W_+=U_{12}\widehat\otimes U_{23},
\qquad
W_-=U_{21}\widehat\otimes U_{32}.
\tag{2}
$$

The full triangle and double-short fibers, with the entire Cartan factor understood, are

$$
\mathcal T=(W_+\widehat\otimes U_-)
\oplus(U_+\widehat\otimes W_-),
\qquad
\mathcal D=W_+\widehat\otimes W_-.
\tag{3}
$$

The actual first-bend splitting maps satisfy

$$
K_\pm^*K_\pm=\lambda_K I,
\qquad
\lambda_K=\frac{s^3}{2a^3b^3},
\tag{4}
$$

including their boson–fermion blocks and the eliminated gauge-spin contribution. The complete derivative into $D=(2,2,0)$ is

$$
L_D(A,B)
=(I\widehat\otimes K_-)A
+(K_+\widehat\otimes I)B.
\tag{5}
$$

Use the normalized dark and bright intersection columns

$$
J_\mp c
=\frac1{\sqrt{2\lambda_K}}
\bigl((K_+\widehat\otimes I)c,\
\mp(I\widehat\otimes K_-)c\bigr).
\tag{6}
$$

Here $J_-$ denotes the minus combination and $J_+$ the plus combination. Both are isometries, their ranges are orthogonal, and

$$
\operatorname{Ran}J_-=\ker L_D.
\tag{7}
$$

Put $\Pi_0=J_-J_-^*$, $\Pi_2=J_+J_+^*$ and $\Pi_1=I-\Pi_0-\Pi_2$. The two tensor ranges in (5) intersect precisely in $\operatorname{Ran}K_+\widehat\otimes\operatorname{Ran}K_-$. Their orthogonal decomposition gives the exact Gram

$$
\boxed{L_D^*L_D=\lambda_K\Pi_1+2\lambda_K\Pi_2.}
\tag{8}
$$

This uses every triangle decoration and arbitrary Cartan entanglement. Before the Cartan factor, $\Pi_0$ and $\Pi_2$ each have rank $256$, while the complete triangle has dimension $8192$.

## Conditional finite-fiber propagation

Define the weighted observation column

$$
\mathcal O_Tv
=\binom{J_-^*v}{\lambda_K^{-1/2}L_Dv}.
\tag{9}
$$

Equations (7)–(8) prove

$$
\boxed{
\mathcal O_T^*\mathcal O_T=I+\Pi_2,\qquad
\|v\|^2\le
\|J_-^*v\|^2+\lambda_K^{-1}\|L_Dv\|^2
\le2\|v\|^2.
}
\tag{10}
$$

In particular, its explicit bounded left inverse is

$$
\mathcal O_T^\dagger
=(I+\Pi_2)^{-1}
\bigl[J_-,\,\lambda_K^{-1/2}L_D^*\bigr].
\tag{11}
$$

This is a full-rank frame for the complete triangle fiber. It gives a precise positive implication:

$$
J_-^*v=0,\qquad L_Dv=0
\quad\Longrightarrow\quad v=0.
\tag{12}
$$

The first equation alone has the large bright kernel $\operatorname{Ran}L_D^*$. Equivalently,

$$
\mathcal T=\operatorname{Ran}J_-\ \mathbin{\perp}\ \operatorname{Ran}L_D^*.
\tag{13}
$$

On the original planar contact phase fiber, the extremal branching calculation identifies the relevant $\sigma=(6,0,0)$ dark multiplicity with the original $J_-i_\sigma I_\sigma^*$ angular source row. The full ordinary multiplet and its prescribed Hilbert–Schmidt normalization remain present. This identifies the dark row appearing in the source; it does not undo the tangential integration in (1).

There is another actual coefficient check on the dark part. If $Y_T$ is the complete collinear Cartan–root Yukawa multiplier, then the established identity gives

$$
\boxed{
\|L_DY_TJ_-c\|^2=\beta_K^2\|c\|^2,
\qquad
\beta_K^2
=\frac{2s^2(a^2+ab+b^2)}{a^4b^4}>0.
}
\tag{14}
$$

Thus the dark kernel of $L_D$ is not invariant under this actual internal multiplier. For arbitrary triangle coefficients the corresponding coercive pair is

$$
\|v\|^2\le
\left(\lambda_K^{-1}
+\frac{4\|Y_T\|^2}{\beta_K^2}\right)\|L_Dv\|^2
+\frac2{\beta_K^2}\|L_DY_Tv\|^2.
\tag{15}
$$

These are coefficient frames. They become a physical observation estimate only if the complete equation or an allowed measurement supplies their two rows. In particular, the centered contact term proportional to $t^2L_DY_T$ is a derivative of the cubic oscillatory phase and has zero stationary contribution before the full endpoint matching. A nonzero row in (14) is not automatically a nonzero integrated passage.

At equal spacing,

$$
\lambda_K=4a^{-3},\qquad
\beta_K^2=24a^{-4}.
\tag{16}
$$

The weights in (10) and (15) therefore retain their explicit length dependence. They are uniform on a fixed compact set of positive lengths, not uniformly as the contact scale grows or a root separation collapses.

## Complete differential row

The actual regular coefficient is not only the finite Yukawa multiplier. In a smooth finite-band frame it has

$$
H_h=H_{0,h}+hH_{1,h}+h^2R_{M,h},
\qquad
H_1(b,\xi)
=\mathcal B^M(b)\cdot\xi
+\Sigma^M_{ij}(b)\xi_i\xi_j+W_1^M(b),
\tag{17}
$$

where $W_1^M=P_M(V_3+V_F(t))P_M$, $\mathcal B^M$ is the full Berry matrix, and $\Sigma^M$ is the actual shape tensor. The coefficient-level remainder is bounded in the required second-order semiclassical graph for fixed $M$. The actual infinite complementary block is not omitted when applying this expansion to a physical field.

For an exact local homogeneous field $u$, use its actual coefficient $u_T$ in the triangle and keep every other component. Along a chosen middle-bend coordinate $z$, define the complete residual row by

$$
\mathcal R_D[u]
:=\Pi_D(H_h-E)u-hzL_Du_T.
\tag{18}
$$

It includes the diagonal $D$ differential operator, higher powers of the bend, Berry and momentum terms, higher-order coefficients, all other retained occupations, the unrestricted complement, and any physical localization source. The leading three-root interoccupation coefficient is the actual $hzL_D$; no derivative term has been relabeled as zero.

Since the full equation vanishes,

$$
hzL_Du_T=-\mathcal R_D[u].
\tag{19}
$$

On a local region with $|z|\ge z_*>0$, (10) gives the residual-inclusive estimate

$$
\boxed{
\|u_T\|^2
\le\|J_-^*u_T\|^2
+\frac1{h^2z_*^2\lambda_*}\|\mathcal R_D[u]\|^2,
\qquad \lambda_*=\inf\lambda_K>0,
}
\tag{20}
$$

in the corresponding local coefficient norm. At the contact itself, differentiating the full identity in a smooth physical frame instead yields

$$
hL_Du_T|_{z=0}
=-\partial_z\mathcal R_D[u]|_{z=0}.
\tag{21}
$$

The latter derivative contains the unobserved Cauchy derivatives and the differentiated complementary row. Equations (19)–(21) are exact bookkeeping for the whole field; they do not establish that their right sides vanish or are small.

Consequently two distinct steps are missing before (12) can be applied to the original point annihilator:

* The radial, fixed-envelope identity $X_h\psi=0$ must imply the pointwise dark coefficient $J_-^*u_T=0$ on a suitable region, with the original filters and dressing retained.
* The complete $D$ equation must supply $L_Du_T=0$, or a controlled row in (20)–(21), after its other components and derivative data are retained.

The eigenvalue equation alone gives the sum (19), not a separate zero of its leading coupling term. This is the differential reason that the positive finite frame does not yet propagate (1) to $u_T=0$.

## Other coupling and the physical sector

The actual coefficient algebra provides both additional breaking and precise limitations. The [joint short kernel](joint-short-clifford-kernel.md) contains a $294$-dimensional $\operatorname{Sym}^4_0(8_S)$ surviving all-aspect merging and the two collinear short-root Cartan contractions. It is not a kernel of the complete BFSS Hamiltonian.

The [higher-coupling calculation](short-sector-higher-coupling.md) gives actual noncollinear derivatives $Y'_{T,u}$, including the Gauss-spin correction. With all eight bend directions $u$ and all eight merging directions $w$, its unrestricted fiber Gram is

$$
\sum_{u,w}(K_w^*Y'_{T,u})^*(K_w^*Y'_{T,u})
=12I+4D^*D\ge12I
\tag{22}
$$

at unit spacing, and scales as $a^{-6}$ at equal spacing $a$. One fixed bend still has a nonzero harmonic six-spinor kernel. The aggregate bound uses independently available rows, not a single prescribed Gaussian passage.

Moreover the target of (22) is the two-quantum long-pair occupation. The exact sector identity is

$$
\Pi_{002}P_\Lambda\frac{1-C}{2}=0,
\qquad \Lambda=(6,6,6,0).
\tag{23}
$$

Thus the unrestricted tensor Gram (22) cannot be used as an elliptic physical long-pair observation of the original source sector. The uncontracted derivative rows carry geometric tensor indices; completing them into an actual symmetry-preserving differential observation also completes their angular and derivative terms. The full observation with target (23) vanishes on this sector. Keeping an isolated tensor word while dropping those terms would change the physical map.

The allowed higher-pair destination is $P_{004}$. Its actual two-transfer tensor has a nonzero selected row on the prepared contact coefficient, and the complete stationary contact calculation gives the nonzero scalar $40\sqrt6-48$ in its stated large-speed expansion. Those results establish an allowed prepared source-to-detector coupling. A selected row into that target is not a lower singular-value bound on the entire $D$ fiber, nor on the complete point eigenspace.

The $D220$ frame (10) is therefore the relevant positive local bridge here: its target is admissible and its domain is explicitly the complete triangle fiber. It still requires the two differential/extraction steps following (21).

## Full occupation and energy dependence

Finite oscillator closure cannot be assumed in those steps. Along a regular homothetic ray the actual oscillator connection contains

$$
\mathcal A_r=\frac1{4r}\sum_j(a_j^2-a_j^{\dagger2}),
\tag{24}
$$

so repeated differentiation of an occupation projection creates arbitrarily high bosonic levels. The exact hierarchy for a pointwise occupation zero includes those derivatives, as recorded in [differential closure obstruction](higher-pair-differential-closure-obstruction.md). Condition (1) is weaker than even that pointwise hypothesis.

The actual regular-tube complement estimate requires

$$
M\ge A_0(1+\Lambda),\qquad
h\sqrt{M+1}\le\eta_0
\tag{25}
$$

for an energy ceiling $\Lambda$. It controls the full complementary inverse and its reconstructed tail; it does not allow a fixed low-occupation fiber to stand for an arbitrarily growing physical window. In a fixed regular frame the quadratic Berry generator, linear shape tensor and cubic/linear potential coefficients imply the elementary finite-band symbol budget

$$
\|H_1(b,\xi)\|
\le C_B\left[
(M+1)|\xi|
+(M+1)^{1/2}|\xi|^2
+(M+1)^{3/2}
\right].
\tag{26}
$$

The remainder and differentiated observation constants must likewise be retained as functions of the actual occupation ceiling, geometry and momentum support. No uniform lower-rank or observability constant follows by keeping only the fixed matrices in (10).

There is concrete physical sector evidence against deleting the threshold tower. The admitted child type

$$
\mu=(15/2,13/2,13/2,1/2)
\tag{27}
$$

couples with the outer $128$ and orbital degree zero to the original $(\Lambda,C=-1)$ parent sector. Its complete child fibers of occupation $N\le4$ vanish by Spin(9)/Spin(8) interlacing, while the actual child sector is nonzero and has positive discrete levels. This is the explicit channel described in the differential-closure note. It is invisible to that low-occupation observation for the decoupled binary operator. At finite separation the full BFSS interaction can generate virtual observed components, so this fact is not an invisible eigenstate of the full operator. It nevertheless requires every proposed closure to retain the actual higher-child channels and their constants.

The new conclusion is the full-rank physical coefficient frame (10), its explicit left inverse (11), and the complete residual estimate (20)–(21). They specify an admissible conditional propagation mechanism behind the original dark source. The companion [source range capture](binary-source-range-capture.md) gives a separate conditional global finite-matrix closure using the same source. Neither its positive margin nor the two local closure steps here have been established. The original Gaussian contact source, the complete stationary cut source and the completed binary Cook detector remain distinct throughout.
