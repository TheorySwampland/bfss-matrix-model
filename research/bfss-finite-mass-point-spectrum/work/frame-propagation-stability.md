# Frame propagation stability

## Result

The free weighted-charge theorem from [Root cone and internal propagation](root-threshold-propagation.md#free-paired-moment) has two rigorous stability mechanisms.

* A remainder smaller than $1/r$ at infinity preserves the first moment. The proof uses the same regularized free division operator on two weighted spaces and identifies its fixed point with the actual $L^2$ solution. No first moment is assumed in the absorption step.
* A pure tight-partition or unitary gauge connection preserves the estimate exactly, regardless of the size of its $1/r$ coefficient. Its cancellation occurs on the constrained frame range.

These mechanisms can be combined with a controlled discarded component. A conditional coupled-system theorem below identifies the precise operator rows needed to apply them after fast-band extraction. This is stronger than asking for an unspecified positive commutator: it names the required weighted mapping properties and gives the resulting moment estimate.

For the actual common BFSS band, the diagonal correction already has a stronger weighted source bound and need not be absorbed as a Coulomb term. The critical issues are the nonisometric fast extraction, the retained child interactions, and a comparison of their coupled coefficient operator with a free frame. The global quotient pencil does not by itself supply that comparison. This note does not establish the first moment for arbitrary BFSS eigenstates.

## Common free division operator

Let $r=|x|$, $x\in\mathbb R^d$, $d>4$, and

$$
D_0=-\frac i{\sqrt2}\Gamma\cdot\nabla,
\qquad \{\Gamma_j,\Gamma_k\}=2\delta_{jk}I.
\tag{1}
$$

For $0\le a\le1$, define

$$
X_a=L^2(r^{2a}dx),
\qquad Y_a=L^2(r^{2+2a}dx).
\tag{2}
$$

The proof of the accepted free theorem constructs one regularized Fourier division operator $B_q$, for each $q>0$, such that

$$
\boxed{
B_q:Y_a\longrightarrow X_a,
\qquad \|B_q\|_{Y_a\to X_a}\le C_{d,a},
\quad 0\le a\le1,
}
\tag{3}
$$

with constants independent of $q$ and Hilbert multiplicity. Only $a=0$ and $a=1/2$ will be used below. The endpoint bounds before interpolation in that proof are

$$
B_q:\dot H^1_\xi\to L^2_\xi,
\qquad B_q:\dot H^2_\xi\to\dot H^1_\xi.
\tag{4}
$$

Interpolation gives (3); Fourier transform identifies the homogeneous Sobolev norms with the position weights in (2). Rescaling the momentum sphere cancels the power of $q$ for every displayed exponent.

This operator is a **regularized division operator**, not an inverse of $D_0-q$ on arbitrary sources. The property needed here is the solution identity

$$
u\in L^2,
\quad(D_0-q)u=h,
\quad h\in Y_0
\quad\Longrightarrow\quad
u=B_qh.
\tag{5}
$$

To see why the weaker source space suffices, $h\in Y_0$ means $\widehat h\in\dot H^1$. Near the nonzero momentum sphere it is $H^1$, and its singular spectral component has an angular-$L^2$ trace in the normal variable. Existence of an $L^2$ quotient forces that trace to vanish. The fundamental theorem of calculus then identifies the regularized quotient with the actual quotient. Away from the sphere the multiplier is the ordinary inverse. This is the same identification used at exponent $3/2$ in the accepted proof, now at its $H^1$ endpoint.

## Two-space perturbation theorem

Write $C_0=C_{d,0}$ and $C_{1/2}=C_{d,1/2}$. Let a linear remainder $E$ obey both bounds

$$
\boxed{
\|rEu\|\le\kappa\|u\|,
\qquad
\|r^{3/2}Eu\|\le\kappa\|r^{1/2}u\|,
\qquad
\kappa\max(C_0,C_{1/2})<1.
}
\tag{6}
$$

The two realizations of $E$ are assumed consistent on $X_0\cap X_{1/2}$. It may be nonlocal; no symmetry is required for this regularity assertion. If

$$
u\in L^2,
\qquad (D_0+E-q)u=f,
\qquad f\in Y_0\cap Y_{1/2},
\tag{7}
$$

then

$$
\boxed{
u\in X_{1/2},
\qquad
\|r^{1/2}u\|
\le\frac{C_{1/2}}{1-C_{1/2}\kappa}
\|r^{3/2}f\|.
}
\tag{8}
$$

The proof avoids assuming the conclusion. Define Picard iterates

$$
v_0=0,
\qquad v_{n+1}=B_q(f-Ev_n).
\tag{9}
$$

Equations (3) and (6) make this a contraction in each of $X_0$ and $X_{1/2}$, hence in their intersection with the sum norm. It converges to a vector $v\in X_0\cap X_{1/2}$. The actual $u$ satisfies

$$
u=B_q(f-Eu)
\tag{10}
$$

by (5), since $f-Eu\in Y_0$. Uniqueness of the fixed point in $X_0$ gives $u=v$. Only after this identification do we apply the $X_{1/2}$ bound and absorb to obtain (8). There is no requirement that a Picard iterate solve the original differential equation for arbitrary input; the regularized division identity is used only for the actual solution.

The smallness in (6) involves **both** constants. A formal endpoint absorption with $C_{1/2}\kappa<1$ alone does not establish the initial membership in $X_{1/2}$ unless the endpoint constant has been enlarged to dominate $C_0$.

### Multiplication remainder

For a matrix multiplier $W$, the single condition

$$
\operatorname*{ess\,sup}_x r\|W(x)\|\le\kappa
\tag{11}
$$

implies both mapping bounds (6). Suppose $u\in L^2$ solves

$$
(D_0+W-q)u=f,
\qquad r^{3/2}f\in L^2,
\tag{12}
$$

with $Wu$ defined distributionally as a locally integrable function. If (11) is globally small as in (6), then (8) holds even when $f\notin Y_0$ near the origin.

For this last statement, first use one fixed smooth exterior cutoff $\chi_R$, zero on $r\le R$ and one on $r\ge2R$. The vector $v=\chi_Ru$ satisfies

$$
(D_0+W_R-q)v=g_R,
\quad
g_R=\chi_Rf+[D_0,\chi_R]u,
\quad
W_R=\mathbf1_{\{r\ge R\}}W.
\tag{13}
$$

The source belongs to both $Y_0$ and $Y_{1/2}$: the first term is supported away from the origin, and the commutator has compact annular support and bounded coefficient. Equations (6)–(10) show $v\in X_{1/2}$. The remaining part of $u$ has bounded radius and is already in $L^2$, so $u\in X_{1/2}$. Applying the accepted free endpoint theorem to the full equation and then absorbing proves (8).

More generally, it is enough that

$$
\limsup_{r\to\infty}r\|W(x)\|
<\frac1{\max(C_0,C_{1/2})}.
\tag{14}
$$

Choose $R$ once so the exterior multiplier is small. This gives the explicit exterior estimate

$$
\|r^{1/2}\chi_Ru\|
\le\frac{C_{1/2}}{1-C_{1/2}\kappa_R}
\left(
\|r^{3/2}\chi_Rf\|
+C R^{1/2}\|\mathbf1_{\{R\le r\le2R\}}u\|
\right),
\tag{15}
$$

where $\kappa_R=\operatorname*{ess\,sup}_{r\ge R}r\|W\|$ and the fixed cutoff derivative is included in $C$. Every term on the right is finite before a moment is known. No outer cutoff tends to infinity, and no unproved vanishing weighted tail is used.

In particular, **every $W=o(1/r)$ is covered**, including arbitrarily slow improvement beyond $1/r$. A polynomial gain $r^{-1-\delta}$ is sufficient but unnecessary. This theorem also applies after a unitary radial-weight-preserving gauge transformation, and to a finite or Hilbert direct sum provided the constants are uniform over its summands.

## Exact geometric frame

Consider free charges $D_a$ on one base Hilbert space and branchwise unitary gauge transformations $U_j(x)$. Let $\chi_j$ be real smooth partition functions with $\sum_j\chi_j^2=1$, and define

$$
(Iu)_j=\chi_jU_ju,
\qquad
\widehat D_a=\bigoplus_jU_jD_aU_j^*.
\tag{16}
$$

Then $I^*I=1$, and $I$ commutes with scalar radius weights. Define the normal partition column

$$
C_a=\widehat D_aI-ID_a,
\qquad (C_au)_j=U_j[D_a,\chi_j]u.
\tag{17}
$$

The partition identity gives

$$
I^*C_a=
\sum_j\chi_j[D_a,\chi_j]=0,
\qquad C_a^*I=0.
\tag{18}
$$

The symmetric connection and corrected charge are

$$
\mathcal A_a=C_aI^*+IC_a^*=
\mathcal A_a^*,
\qquad
M_a=\widehat D_a-\mathcal A_a.
\tag{19}
$$

On the natural common core,

$$
\boxed{
M_aI=ID_a,
\qquad I^*M_a=D_aI^*,
\qquad [M_a,II^*]=0.
}
\tag{20}
$$

On an exterior region, a connection satisfying $\|C_a(x)\|\le C_N/r$ is bounded. A smooth interior completion or a fixed compact cutoff gives the usual bounded-perturbation domain realization. Alternatively the operator on $\operatorname{ran}I$ can be defined directly by the unitary transport $ID_aI^*$, which already establishes the domain statement needed for (20).

For a constrained coefficient $\eta=Iu$ with

$$
(M_a-q)\eta=s,
\tag{21}
$$

one has $(D_a-q)u=I^*s$. The free moment estimate transfers with **the same constant**:

$$
\boxed{
\|r^{1/2}\eta\|
\le C_{d,1/2}\|r^{3/2}I^*s\|
\le C_{d,1/2}\|r^{3/2}s\|.
}
\tag{22}
$$

No smallness of $rC_a$ enters. In particular, increasing rank may make the partition connection large without weakening this exact cancellation. Treating $\mathcal A_a$ as an arbitrary Coulomb multiplier would lose the constrained-range identity that proves (22).

The same $I$ works for all sixteen charges. Their transported algebra is exact on $\operatorname{ran}I$. Right multiplication by any constant Clifford matrix commutes with $I$, $I^*$, and the connection. Thus a common charge multiplet gives a genuine pair for every fixed charge direction, with no cross-chart right-Clifford mismatch.

## Coupled comparison with a discarded component

The geometric theorem and the perturbation theorem combine without requiring an inverse Gram matrix. Let $I$ be a pointwise isometry commuting with radius weights, let $P=II^*$, and let $M_a$ be a symmetric reducing free-frame reference as in (20). Suppose an actual coefficient family satisfies

$$
(\mathcal M_a-qR_a)\eta=f_a,
\qquad R_a^*=R_a,
\qquad R_a^2=1,
\tag{23}
$$

where $R_a$ is constant right Clifford multiplication. Decompose

$$
\eta=Iu+z,
\qquad u=I^*\eta,
\qquad I^*z=0,
\qquad E_a=\mathcal M_a-M_a.
\tag{24}
$$

Assume the following concrete bounds for one fixed charge direction:

$$
\begin{aligned}
&r^{1/2}z\in L^2,\\
&r^{3/2}I^*E_az\in L^2,\\
&V_a:=I^*E_aI
\text{ satisfies the two small bounds (6)},\\
&r^{3/2}I^*f_a\in L^2,
\end{aligned}
\tag{25}
$$

with the extra $Y_0$ source condition if using the general nonlocal theorem, or the exterior version for multiplication remainders. The compressed equation is exactly

$$
(D_a+V_a-qR_a)u
=I^*f_a-I^*E_az.
\tag{26}
$$

There is no derivative of $z$ from the free reference because $I^*M_az=D_aI^*z=0$. Diagonalizing $R_a$ and applying (8) gives

$$
\boxed{
\|r^{1/2}\eta\|^2
\le
\left[
\frac{C_{1/2}}{1-C_{1/2}\kappa}
\bigl(
\|r^{3/2}I^*f_a\|
+\|r^{3/2}I^*E_az\|
\bigr)
\right]^2
+\|r^{1/2}z\|^2.
}
\tag{27}
$$

The orthogonal weighted decomposition in (24) justifies the sum of squares. Uniform source bounds over the common sixteen-charge multiplet allow any one direction to be used; an unnormalized multiplet is measured in its Hilbert--Schmidt norm throughout.

The theorem permits large off-diagonal interactions whose action on the actual discarded component has the stated weighted row bound. It requires smallness only of the retained nongeometric remainder $V_a$. The special case $V_a=0$ needs no perturbative smallness. If reconstruction of a physical vector $\psi$ obeys

$$
\|r^{1/2}(\psi-T^*\eta)\|\le\mathcal D_1,
\qquad
\|r^{1/2}T^*\eta\|
\le c_1(R)^{1/2}\|B^{1/2}\eta\|,
\tag{28}
$$

then (27), with the corresponding coefficient radius $B$, also gives the physical first moment. This is a conditional transfer theorem with explicit hypotheses. It does not identify the actual BFSS quotient range with the pointwise free frame $I$.

## Common-band reconstruction

The common fast band uses the same extraction for all charge directions. Its cutoff is $\sigma_j$, its normalized line is $J_j$, and the physical fast gate remains $\zeta_j$. With the root partition $\chi_j$, put

$$
(T_{\mathrm c}u)_j
=\sigma_jJ_j^*U_j\zeta_j\chi_ju,
\qquad
v_j=U_j\zeta_j\chi_ju,
\qquad
z_j=(1-\sigma_jP_j)v_j.
\tag{29}
$$

Its reconstruction error is

$$
\begin{aligned}
\delta&=(I-T_{\mathrm c}^*T_{\mathrm c})u=d_t+d_f,\\
d_t&=\sum_j\chi_j^2(1-\zeta_j^2)u,\\
d_f&=\sum_j\chi_j\zeta_jU_j^*
(1-\sigma_j^2P_j)v_j.
\end{aligned}
\tag{30}
$$

The factorization

$$
1-\sigma_j^2P_j
=(1+\sigma_jP_j)(1-\sigma_jP_j)
\tag{31}
$$

and the weighted synthesis argument give

$$
\boxed{
\|r^{1/2}\delta\|
\le\sqrt{\mathcal T_1}
+2c_1(R)^{1/2}
\left(\sum_j\|B^{1/2}z_j\|^2\right)^{1/2}.
}
\tag{32}
$$

The common-band estimate (34) in [Smooth common fast band](common-fast-band.md) bounds the last squared term by $CN^{9/2}\sum_jq_{E,j}[v_j]$. The first term is the already established removed-fast-tube moment. The outer $\zeta_j$ stays in synthesis, so no additional fast Gaussian radius moment is needed.

Consequently the same reconstruction source estimate used for a selected line is available with one common extraction:

$$
\|B^{3/2}L_a\delta\|
\le CN^2\|r^{1/2}\delta\|,
\qquad a=1,\ldots,16.
\tag{33}
$$

With the common multiplet, each $\Gamma_a$ is constant across chart labels. Since analysis, synthesis, and every geometric row act on the left, they commute with right multiplication by $\Gamma_a$. This removes the right-Clifford mismatch that was present when the selected charge varied between charts. It does not turn $T_{\mathrm c}$ into an isometry or establish a free comparison for the retained internal Hamiltonians.

## Actual term classification

The present estimates distinguish the following terms in the common-band equation.

| Term | Available control | Propagation use |
| --- | --- | --- |
| Intrinsic off-diagonal feedback and common-band transition | $B^{3/2}s\in L^2$ on the actual state | A genuine strong source |
| Common compressed diagonal $W_a\eta$ | $B^{7/4}W_a\eta\in L^2$ from common-band curvature | Move it to the strong source; no Coulomb absorption needed |
| Reconstruction error in the angular row | Equation (33) | A genuine strong source |
| Fixed radial-cutoff source | Compact radial support, norm bounded by $C\sqrt R$ times shell mass | Finite for every fixed $R$ |
| Pure scalar partition connection before fast compression | Exact identity (20) | Transfer the free estimate without any smallness |
| General assembled $K=LT^*$ after fast compression | $\|BK\|\lesssim N^2$ and $\|B^{3/2}K\eta\|\lesssim N^2\|B^{1/2}\eta\|$ | Critical; the displayed bounds alone do not imply (6) |
| Canonical child curvature charges | Retained full BFSS interaction | Not a short-range perturbation of a fully free charge |

The order of the problematic row is scale invariant. On $B\ge R$, its ordinary operator norm can be $O(N^2/R)$ while the propagation norm in (6) is still $O(N^2)$. Increasing $R$ does not make that latter coefficient small. Likewise a small graph-relative normal-column bound, which includes slow derivatives, does not automatically imply either weighted mapping bound in (6).

The diagonal row has a different status: the accepted actual-state estimate already makes it a source of the required weight, even though its worst pointwise bound is also $CN^{14}/B$. Replacing that stronger information by its pointwise Coulomb envelope would unnecessarily reintroduce an unknown moment.

The exact global frame reduction uses the metric of a minimal physical preimage, equivalently $G^{-1/2}$ on the coefficient range. A common extraction makes constant right Clifford operations compatible with that metric, but no uniformly bounded $G^{-1/2}$ or radial-weight-preserving pointwise free trivialization follows. The free-frame theorem (20) must not be applied to that nonlocal quotient metric without an additional comparison.

## Critical Coulomb obstruction

General order-$1/r$ terms cannot be treated as harmless geometry. There is an explicit smooth Hermitian counterexample to the desired moment, even for simultaneous sourced multiplet equations with zero source.

First consider one free Dirac charge and two independent copies of its Clifford module. Choose unit vectors $a_\pm$ with $\Gamma_1a_\pm=\pm a_\pm$, set $k=\sqrt2q$, and let

$$
z(x)=\frac1{\sqrt2}
\begin{pmatrix}e^{ikx_1}a_+\\e^{-ikx_1}a_-\end{pmatrix},
\qquad P(x)=z(x)z(x)^*.
\tag{34}
$$

Then $D_0z=qz$, $|z|=1$, and $z^*\Gamma_jz=0$ for every $j$. For $a>d/2$, put

$$
A(x)=(1+r^2)^{-a/2},
\qquad u=Az,
\qquad
W(x)=-\frac{ia}{\sqrt2(1+r^2)}[\Gamma\cdot x,P(x)].
\tag{35}
$$

The commutator is anti-Hermitian, so $W=W^*$. Its action exactly cancels the derivative of $A$:

$$
(D_0+W-q)u=0,
\qquad
\|W(x)\|=\frac{ar}{\sqrt2(1+r^2)}.
\tag{36}
$$

For

$$
\frac d2<a\le\frac{d+1}2,
\tag{37}
$$

one has $u\in L^2$ but $r^{1/2}u\notin L^2$. The potential is bounded and smooth, so the usual free Dirac domain and the equation are unproblematic. This is a genuine Coulomb-order obstruction, not a graph-dual source pathology.

There is also a simultaneous-charge version. Write free charges as $Q_\alpha=-ic_{\alpha j}\partial_j$, with fermion parity $\Pi c_{\alpha j}\Pi=-c_{\alpha j}$. Choose an isometric common plane-wave intertwiner $U$ satisfying

$$
kc_{\alpha1}U=qU\gamma_\alpha,
\qquad
\{\gamma_\alpha,\gamma_\beta\}=2\delta_{\alpha\beta}.
\tag{38}
$$

The free charge algebra at momentum $ke_1$ supplies such a Clifford module. In two independent left copies, define

$$
Z(x)=\frac1{\sqrt2}
\begin{pmatrix}e^{ikx_1}U\\e^{-ikx_1}\Pi U\end{pmatrix},
\qquad P=ZZ^*,
\qquad
W_\alpha=-\frac{ia}{1+r^2}[c_\alpha(x),P].
\tag{39}
$$

Now $Z^*Z=I$, $Z^*c_{\alpha j}Z=0$, and $Q_\alpha Z=qZ\gamma_\alpha$. Hence

$$
\boxed{
(Q_\alpha+W_\alpha)(AZ)
=q(AZ)\gamma_\alpha,
\qquad \alpha=1,\ldots,16,
}
\tag{40}
$$

with each $W_\alpha$ Hermitian of norm $ar/(\sqrt2(1+r^2))$. Every column has the same failure of the first moment under (37).

This last construction does **not** assert that the perturbed charges satisfy the full supersymmetry operator algebra on their whole domain. That algebra, and the particular BFSS normal-column defect, remain additional restrictions. It proves the narrower useful point: compatibility of sixteen equations on one common multiplet does not alone convert arbitrary large Coulomb remainders into a pure frame connection.

## Remaining physical comparison

The available theorems now separate three tasks that should not be conflated.

1. Scalar partition and exact gauge geometry can be removed by a constrained frame identity, not perturbative smallness.
2. A retained remainder satisfying (6), including every $o(1/r)$ multiplier, is compatible with a rigorous first-moment gain without circular moment assumptions.
3. The actual canonical child Hamiltonians and the nonisometric common-band range must still be placed into the coupled comparison (23)–(25), or supplied with a corresponding nonfree propagation theorem away from descendant thresholds.

The [common frame connection](common-frame-connection.md) now supplies ordinary self-adjoint global coefficient charges and the complete three-halves weighted source for an actual physical multiplet, with no retained-moment premise. Its bounded connection and Gram kernel have explicit radial commutator bounds. Those facts do not identify the retained coefficient dynamics with the pointwise free isometry in (23), prove smallness in both norms (6), or control proximity to all positive descendant thresholds. The [bounded compatibility comparison](compatible-form-comparison.md) transfers continuous spectral information while retaining these dynamics. Thus the next physical step is the coupled free or nonfree propagation comparison, and the finite-mass point-spectrum question remains open.
