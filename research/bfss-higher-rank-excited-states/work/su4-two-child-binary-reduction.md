# SU(4) two-child binary reduction

Date: 2026-10-14. Batch: 041. Status: a new actual local common-form and fixed-vacuum Schur reduction for the SU(4) $2+2$ channel, retaining two unrestricted children. The [entry](../ENTRY.md) was read in full. The calculation below identifies the external two-child terms explicitly; it is not an assertion of rank induction. Global SU(4) deformation assembly and other cluster faces remain separate. The full tensor-model spectrum is treated independently in [two-child distorted spectrum](two-child-distorted-spectrum.md).

## Result

Let the two complete traceless SU(2) child tuples be $B^{(1)}$ and $B^{(2)}$, and let $C$ be their relative center with $R=|C|$. Fix a small relative cone and a fixed external fast width:

\[
R>R_0,\qquad |B^{(1)}|+|B^{(2)}|<\epsilon R,
\qquad |Y|<K_f.
\tag{1}
\]

There is no fixed child position, energy, occupation, or angular cutoff. On the actual local physical Dirichlet form domain, use the coordinate pullback

\[
\Psi_s(C,B^{(1)},B^{(2)},Y)
=\bigl(e^sC,\Phi_s^{(2)}B^{(1)},\Phi_s^{(2)}B^{(2)},e^{-s/2}Y\bigr).
\tag{2}
\]

Both child maps are the already constructed global SU(2) balanced map. The actual local form obeys

\[
\boxed{|q_s-q_0|\le C|s|(q_0+C\|\cdot\|^2)}
\tag{3}
\]

on one completed physical form domain, uniformly over (1). Its positive comparison form is

\[
q_{\rm ref}=q_2^{(1),\rm ung}+q_2^{(2),\rm ung}+t_C+q_{\rm ext},
\tag{4}
\]

where both children retain their full gauge-angular action on arbitrary fast spectators, and $q_{\rm ext}$ retains the exact external Gauss metric.

On a compatible annulus $R_*<R<2R_*$, the fixed real covariant fast projection preserves this domain. For fixed sufficiently small $\theta$ and bounded $z$, its actual complementary compression has a bounded energy-dual inverse and Hilbert-space inverse $O(R_*^{-1})$. The retained Schur form is

\[
\boxed{
S_{i\theta}(z)
=H_2^{(1)}(i\theta)+H_2^{(2)}(i\theta)
 +e^{-2i\theta}T_C-z+V_{R_*,\theta}(z),
\quad
\|V_{R_*,\theta}(z)\|_{\mathcal V_K\to\mathcal V_K^*}
\le C R_*^{-\beta_\theta},
}
\tag{5}
\]

with some $\beta_\theta>0$. The two retained children are physical SU(2) factors. Equal block exchange imposes the usual graded exchange and center reversal on their tensor product; the fast line contributes no additional character. Equation (5) is a local form reduction and by itself asserts neither the spectrum nor invertibility of a Dirichlet child cone.

## Intrinsic two-block coordinate

Use Hermitian matrices and the real bracket $-i[A,B]$. On a labeled chart write

\[
b_i=\begin{pmatrix}
c_iI_2/2+B_i^{(1)}&0\\
0&-c_iI_2/2+B_i^{(2)}
\end{pmatrix},
\qquad
Y_i=\begin{pmatrix}0&Z_i\\Z_i^\dagger&0\end{pmatrix},
\qquad e=c/|c|,\quad Z_e=0.
\tag{6}
\]

The trace metric makes the displayed center coordinate orthogonal to both children. The external real color space is $\mathfrak n=M_2(\mathbb C)$ with metric $2\operatorname{Re}\operatorname{tr}(Z^\dagger W)$; it has dimension eight. There are 64 real transverse external bosons.

An intrinsic chart is obtained from a rank-two Hermitian projector $P$ maximizing

\[
\sum_i\operatorname{tr}(PX_i)^2.
\tag{7}
\]

At the scalar $2+2$ tuple the two maximizers are the two block projectors. The Grassmannian Hessian in external mixing directions has size $-cR^2$. Compactness away from these two maxima and this nondegeneracy persist under a sufficiently small normalized perturbation $B^{(1)}/R,B^{(2)}/R,Y/R$. Thus the unordered pair of blocks is unique and smooth. Choosing its order gives a local double cover. The stationarity equation for (7) is exactly the external transverse condition $\sum_i c_iZ_i=0$.

Under (2), both child block traces remain zero and $c$ scales by $e^s$. The transverse condition is preserved. On a slightly larger fixed relative cone the maximizing pair remains the same pair for small real $s$. Consequently (2) is an actual equivariant local coordinate map. Applying the same child prescription to both blocks makes it compatible with the interchange of their labels. The complex parameter continuation is made in these real source coordinates; no spatial cutoff is evaluated at a complex argument.

## External left and right action

The real skew external adjoint maps are

\[
K_iZ=-i\bigl(c_iZ+B_i^{(1)}Z-ZB_i^{(2)}\bigr).
\tag{8}
\]

Put

\[
F_{ij}^{(a)}=-i[B_i^{(a)},B_j^{(a)}],\qquad
\kappa_a^2=\sum_{i<j}\|F_{ij}^{(a)}\|_{\rm HS}^2,
\qquad \kappa=\kappa_1+\kappa_2.
\tag{9}
\]

Left and right multiplication commute. Their own commutators give the explicit two-child identity

\[
\boxed{[K_i,K_j]Z=-i\bigl(F_{ij}^{(1)}Z-ZF_{ij}^{(2)}\bigr).}
\tag{10}
\]

There is no mixed child curvature. More quantitatively, the child curvatures are traceless and hence

\[
\operatorname{Tr}_{\mathbb R}[K_i,K_j]^*[K_i,K_j]
=4\left(\|F_{ij}^{(1)}\|_{\rm HS}^2+
\|F_{ij}^{(2)}\|_{\rm HS}^2\right).
\tag{11}
\]

The possible trace cross term is a multiple of $\operatorname{tr}F_{ij}^{(1)}\operatorname{tr}F_{ij}^{(2)}=0$. In particular,

\[
\|K_e^{-1}\|\le C/R,\qquad
\|K_i\|\le CR,\qquad
\|[K_i,K_j]\|\le C\kappa.
\tag{12}
\]

Mixed expressions involving $B^{(1)}$ and $B^{(2)}$ do occur in the quadratic oscillator coefficients below. They remain inside the complete coefficients and are not estimated as a separate perturbation of a scalar vacuum.

## Exact external charge form

At $Y=0$, the longitudinal Gauss substitution is

\[
P_a=p_{Y_a}\ (a\ne e),\qquad
P_e=-K_e^{-1}\sum_{a\ne e}K_ap_{Y_a}.
\tag{13}
\]

With $\mathsf Kw=[w,b_e]$ and $\mathsf Dw=\Pi_{e^\perp}[w,b]$, the resulting exact frozen fast kinetic metric is

\[
T_G=\tfrac12p_Y^TGp_Y,
\qquad
G=I+\mathsf D\mathsf K^{-1}\mathsf K^{-*}\mathsf D^*.
\tag{14}
\]

Here $G-I=O((|B^{(1)}|+|B^{(2)}|)^2/R^2)$, including its cross terms. The frozen charge, for a real spinor $v$, is

\[
E_v=\sum_i\theta_f(\gamma^iv)\cdot P_i
-\sum_{i<j}\theta_f(\gamma^{ij}v)\cdot(K_iY_j-K_jY_i).
\tag{15}
\]

Spinor averaging cancels the scalar mixed momentum-position expression and gives the nonnegative full fast form

\[
H_{\rm ext}=\frac1{16}\sum_\alpha E_\alpha^2
=T_G+\tfrac12\|J_bY\|^2+\widetilde M(b)\ge0,
\qquad (J_bY)_{ij}=K_iY_j-K_jY_i.
\tag{16}
\]

This positivity holds on the full fast Clifford and oscillator space before central-torus neutrality. It does not assert that noncommuting child tuples have an exact common fast kernel.

The Clifford contraction expressing $\widetilde M-V_{F,f}$ contains only finite linear combinations of $K_e^{-1}[K_i,K_j]$ with fixed gamma matrices. In the convention of the [binary external calculation](nested-binary-balanced-form.md#exact-external-quadratic-form), it is

\[
\frac i{16}\theta_f^T\!\left[
\sum_{a\ne e}K_e^{-1}[K_e,K_a]\otimes\gamma^a
+\sum_{\substack{a<b\\a,b\ne e}}
K_e^{-1}[K_a,K_b]\otimes\gamma^e\gamma^a\gamma^b
\right]\theta_f.
\tag{17}
\]

Only the skew part inside the Clifford bilinear contributes. Equations (10) and (12), without an assumption on either child representation, imply

\[
\|\widetilde M-V_{F,f}\|\le C\kappa/R,
\qquad
T_Y+R^2|Y|^2\le C(H_{\rm ext}+R).
\tag{18}
\]

The second inequality follows from the uniform cross-block gap in (12) and $\|\widetilde M\|\le CR$.

## Four-root cancellation and actual curvature

When both children commute, diagonalize them independently. Their four external root separations are

\[
\lambda_{ab}=c+\beta_a^{(1)}-\beta_b^{(2)},\qquad a,b\in\{1,2\}.
\tag{19}
\]

For any one root write $a_\lambda=\lambda_e$, $u_\lambda=\lambda_\perp$, and $\omega_\lambda=|\lambda|$. The exact Gauss and potential matrices in its transverse $e$-slice are

\[
G_\lambda=I+\frac{u_\lambda u_\lambda^T}{a_\lambda^2},\qquad
A_\lambda=\omega_\lambda^2I-u_\lambda u_\lambda^T,
\qquad G_\lambda A_\lambda=\omega_\lambda^2I.
\tag{20}
\]

Each root has sixteen real transverse bosons. Its bosonic ground energy $8\omega_\lambda$ cancels the fermionic ground energy $-8\omega_\lambda$, and its slice Gaussian is proportional to

\[
\exp\left[-\tfrac12\omega_\lambda
Y_\lambda^TG_\lambda^{-1}Y_\lambda\right].
\tag{21}
\]

Thus both large commuting children are included in the exact external cancellation. The four-root product is an even neutral line. Replacing (20) by a scalar-center Gaussian would again create an artificial cost of order $(|B^{(1)}|+|B^{(2)}|)^2/R$.

The actual polynomial potential has the exact decomposition

\[
V_4(b+Y)=V_{B^{(1)}}+V_{B^{(2)}}
+\tfrac12\|J_bY\|^2+\mathcal C_B(Y)+V_Y,
\tag{22}
\]

where

\[
\begin{aligned}
\mathcal C_B(Y)=\sum_{i<j}\bigl\{&
\operatorname{tr}F_{ij}^{(1)}[-i(Z_iZ_j^\dagger-Z_jZ_i^\dagger)]\\
&+\operatorname{tr}F_{ij}^{(2)}[-i(Z_i^\dagger Z_j-Z_j^\dagger Z_i)]\bigr\}.
\end{aligned}
\tag{23}
\]

In particular $|\mathcal C_B(Y)|\le C\kappa|Y|^2$ and there is no $F^{(1)}F^{(2)}$ term. The actual Yukawa multiplier is the sum of the two child multipliers, $V_{F,f}(b)$, and the bounded-on-this-tube $V_F(Y)$. These identities explicitly account for all new two-child appearances in the potential and fermion form.

## Full child and finite-fast-coordinate estimate

Each child has the nonnegative ungauged form

\[
q_2^{(a),\rm ung}=T_{B^{(a)}}+V_{B^{(a)}}+V_{F,2}^{(a)}\ge0.
\tag{24}
\]

Its [ungauged balanced-form theorem](su2-ungauged-balanced-form.md) is uniform over arbitrary spectator Hilbert spaces. Apply that theorem to each child with the other child, center, and external variables as spectator. On the complete physical space the residual group is $S(U(2)\times U(2))$: neither child is individually assumed to be a singlet before fast contraction. Their unbounded color-angular derivatives remain in (24).

Since $R$ commutes with both children, their nonnegativity gives

\[
\begin{aligned}
\int R^{-1}\sum_a(T_{B^{(a)}}+V_{B^{(a)}})
&\le R_0^{-1}\sum_a q_2^{(a),\rm ung}
 +C\epsilon\|u\|^2,\\
\int R^{-1}\kappa|u|^2
&\le CR_0^{-1}\sum_a q_2^{(a),\rm ung}[u]
 +C(\epsilon+R_0^{-1})\|u\|^2.
\end{aligned}
\tag{25}
\]

Here $|V_{F,2}^{(a)}|\le C|B^{(a)}|$ and $\kappa_a\le C(V_{B^{(a)}}+1)$. The child part of the cone boundary causes no difficulty: first use compact core vectors, then zero extension in each child at fixed spectator coordinates. No false unweighted coercivity of its separate bosonic terms is used.

Equations (18), (23), and (25) bound the curvature by

\[
|\mathcal C_B[u]|
\le C\epsilon^2q_{\rm ext}[u]
 +C\int R^{-1}\kappa|u|^2.
\tag{26}
\]

The finite-$Y$ kinetic calculation uses the two-block symmetric-pair identities $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$ and $[\mathfrak k_0,\mathfrak n]\subset\mathfrak n$. With the full slow horizontal momentum $p_h$ containing both children, the exact orbit-slice inverse has

\[
\xi_\ell=\mathsf H^{-*}(S-\mathcal A^*p_h-\mathsf D^*p_Y),
\qquad
\xi_s=p_h-C_\ell^*\xi_\ell,
\qquad
\mathsf H=\mathsf K-C_\ell\mathcal A.
\tag{27}
\]

The off-block Gauss multiplier $S$ is finite fermionic spin. It does not replace either residual child orbital generator. With $a=|Y|$, $b=|B^{(1)}|+|B^{(2)}|$, one has $\|\mathsf H^{-1}-\mathsf K^{-1}\|\le Ca^2/R^3$. Expanding the full positive kinetic squares relative to $|p_h|^2+p_Y^TGp_Y$ yields

\[
\begin{array}{c|c}
\text{coefficient}&\text{bound}\\ \hline
\text{slow--slow}&Ca^2/R^2\\
\text{slow--fast}&Cab/R^2\\
\text{fast--fast}&Ca^2b^2/R^4\\
\text{slow spin}&Ca/R^2\\
\text{fast spin}&Cb/R^2\\
\text{spin square and density}&C_{K_f}/R^2.
\end{array}
\tag{28}
\]

The density is $j=|\det_{\mathbb R}\mathsf H|$, with

\[
j\big|_{Y=0}
=\left|\det_{\mathbb C}
\bigl(c_e+L_{B_e^{(1)}}-R_{B_e^{(2)}}\bigr)\right|^2.
\tag{29}
\]

Its external degree is eight, and its logarithmic derivatives have the same inverse-radius orders as (28). The child cross terms in $\mathsf D$ and $G$ have already been retained. All other mixed child derivative coefficients are included in the slow--slow or slow--fast rows; the symmetric-pair inverse (27) creates no new term of order one.

Use (25) for the slow kinetic factors and (18) for the fast ones. Since $a\le K_f$ and $b\le\epsilon R$, the actual physical form satisfies

\[
\boxed{
|q_0-q_{\rm ref}|
\le\left(C\epsilon^2+C_{K_f}/R_0\right)q_{\rm ref}
 +C\|\cdot\|^2.
}
\tag{30}
\]

Fix $\epsilon$ first, then $R_0$, so that the relative coefficient is below $1/2$. The sum of the two nonnegative child forms, $t_C$, and the full nonnegative fast form now gives the actual shifted physical form norm uniformly throughout (1).

## Recursive common-form estimate

Write $\lambda=e^s$, $\mu=e^{-s/2}$, and

\[
\Phi_s^{(2)}B^{(a)}=\lambda B^{(a)}+\delta_s^{(a)},
\qquad
\|\delta_s^{(a)}\|_\infty+
\|D\delta_s^{(a)}\|_\infty\le C|s|.
\tag{31}
\]

Under uniform scaling of $c,B^{(1)},B^{(2)}$, the ratios in the Gauss substitution and $G$ remain invariant. Both terms of every frozen charge scale by $\lambda^{1/2}$ under $Y\mapsto\mu Y$. Therefore the entire differential fast form scales exactly as $H_{\rm ext}\mapsto\lambda H_{\rm ext}$.

Both bounded recursive corrections enter the external coefficient through
$L_{\delta_s^{(1)}}-R_{\delta_s^{(2)}}$. The derivative bounds

\[
\partial_{B^{(a)}}G=O(R^{-1}),\qquad
\partial_{B^{(a)}}(J_b^*J_b)=O(R),\qquad
\partial_{B^{(a)}}\widetilde M=O(1)
\tag{32}
\]

hold on a fixed larger relative cone, also for small complex $s$. With (18), they give on every fast occupation

\[
|q_{\rm ext}^{\,s}-e^sq_{\rm ext}|
\le C|s|(R_0^{-1}q_{\rm ext}+\|\cdot\|^2).
\tag{33}
\]

The two curvature increments are controlled by
$\|F(\lambda B^{(a)}+\delta_s^{(a)})-\lambda^2F(B^{(a)})\|
\le C|s||B^{(a)}|+C|s|^2$.
Their sum paired with $F(\mu Y)$ has a bounded scalar cost plus a small relative fast cost, exactly by (18) and $|B^{(1)}|+|B^{(2)}|<\epsilon R$. The homogeneous part is controlled by (26), and (17) controls the fermion discrepancy. The anchored differences of the kinetic coefficients in (28) acquire a factor $|s|$; the two child Jacobian gradients are bounded and multiply those decaying coefficients.

Consequently, on the actual physical compact core,

\[
\begin{aligned}
q_s-q_0={}&\sum_{a=1}^2
\bigl(q_2^{(a),\rm ung}(s)-q_2^{(a),\rm ung}\bigr)
+(e^{-2s}-1)t_C+(e^s-1)q_{\rm ext}+\mathcal R_s,\\
|\mathcal R_s|\le{}&C|s|
\left[(\epsilon^2+C_{K_f}/R_0)q_{\rm ref}+C\|\cdot\|^2\right].
\end{aligned}
\tag{34}
\]

Apply the spectator-uniform child common-form bound to both summands and use (30). This proves (3). Completing the physical core in the reference norm, polarizing, and taking $s$ small gives a common closed sectorial form with holomorphic parameter. For real $s$ it is the exact unitary pullback between the tube and its image, including the full physical density. The product of child pullbacks introduces no derivative in the other child coordinate. No gap or spectral calculation for the two-child sum is used in this construction.

## Product-minors estimate

A new elementary estimate replaces the single-child rank-one argument. Identify each normalized SU(2) child with a real $9$-by-$3$ matrix $W_a$. Its commutator norm is a fixed multiple of $\|\Lambda^2W_a\|$. Let a Banach-valued $C^2$ map $F(W_1,W_2)$ vanish whenever both matrices have rank at most one. Suppose its joint Hessian is bounded by $M$ on the fixed ball.

Write the leading singular-value truncation as $W_a=A_a+N_a$, with $\operatorname{rank}A_a\le1$. At the pair $(A_1,A_2)$, $F=0$. Since rank-one matrices span each matrix space and $F(tL,A_2)=0$ for every rank-one $L$,

\[
D_1F(0,A_2)=0,\qquad D_2F(A_1,0)=0.
\tag{35}
\]

The Hessian bound then gives
$\|D_1F(A_1,A_2)\|\le M|A_1|$ and
$\|D_2F(A_1,A_2)\|\le M|A_2|$.
Joint Taylor expansion yields

\[
\begin{aligned}
\|F(W_1,W_2)\|
&\le M\sum_a|A_a||N_a|
 +\tfrac M2(|N_1|+|N_2|)^2\\
&\le CM\sum_a\|\Lambda^2W_a\|.
\end{aligned}
\tag{36}
\]

The last inequality uses $|N_a|\le\sqrt2|A_a|$ and
$|A_a||N_a|\le\|\Lambda^2W_a\|$.
The mixed Taylor remainder is absorbed by $|N_1|^2+|N_2|^2$. No derivative is required to vanish with the other child noncommuting. This proves a uniform bound by the **sum of child commutators**, without division by either child gap.

## Covariant fast line and retained cancellation

The accepted [neutral fast-line lemma](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) is formulated for general scalar block configurations. Applied here, it gives the one-charge rank-one projections $P_v$ on the central-torus-neutral fast space and their prescribed finite parameter/oscillator derivatives. At a pair of commuting children their common kernel is the four-root vacuum of (20)--(21).

Average $P_v$ over the unit spinor sphere and take the rank-one spectral projection near one, then normalize its projection of the scalar-center section by positive overlap. This gives $P_{\rm cov}$ and its even section $\Omega$. The product-minors estimate (36), applied in the required oscillator smoothing norm to $P_v-P_{v'}$, gives the physical fast-charge defect

\[
\|E_\alpha\Omega\|_f\le CR^{-3/2}\kappa.
\tag{37}
\]

The covariant section is not assumed to lie in the common kernel away from the product commuting locus. All constructions are equivariant under the two block groups, spatial rotations, and block interchange.

The leading retained charge coefficient also vanishes on this entire locus. This follows by applying the actual slice calculation to the four root planes, as follows.

* The positive-overlap section is the parallel product of the four root vacua. Its Berry coefficient vanishes along both commuting child loci. Each independent child U(1) stabilizer has no invariant covector on that child's normal rank-one direction, so the Berry coefficient vanishes there too. At a zero child, the full child SU(2) stabilizer gives the same conclusion.
* The expectation of the quadratic fast bracket is zero in each real root plane; independent root planes have zero cross covariance. All fast-fermion-odd terms have zero diagonal.
* A diagonal slow color in either child or the relative U(1) gives the same rootwise real orbit-spin/logarithmic-density cancellation. An off-diagonal child color mixes rows or columns of the four-root array, hence has zero diagonal-root trace. The imaginary color trace also vanishes in each root plane.
* The intrinsic moving transverse frame gives divergence $-2\lambda_{ab,\perp}\cdot\partial e/\lambda_{ab,e}$ for each root. Its Gaussian expectation cancels the corresponding term in the derivative of $\log j_0=2\sum_{a,b}\log|\lambda_{ab,e}|$.

These are the individual terms in the [complete diagonal coefficient](covariant-channel-diagonal-form.md); all are accounted for on the four-root product. Apply (36) to that smooth finite-dimensional coefficient. With an even fixed-width fast cutoff and normalization included in $Jf=\Omega f$, the resulting actual charge blocks satisfy

\[
\begin{aligned}
\Delta_\alpha&=J^*Q_\alpha J-S_\alpha,
\qquad B_\alpha=(1-JJ^*)Q_\alpha J,\\
\|\Delta_\alpha f\|
&\le CR^{-3}(\|\kappa f\|+\|\nabla_{B^{(1)},B^{(2)},C}f\|)
 +CR^{-5/2}\|f\|,\\
\|B_\alpha f\|
&\le CR^{-3/2}(\|\kappa f\|+\|\nabla_{B^{(1)},B^{(2)},C}f\|)
 +CR^{-1}\|f\|.
\end{aligned}
\tag{38}
\]

Here $S_\alpha$ is the complete two-child-plus-center charge. The two child charges and the center charge anticommute across their independent graded Clifford factors, so their averaged square is exactly the sum of the two child Hamiltonians and center kinetic energy.

## Physical coefficient and equal-block exchange

The fast section is exactly equivariant and carries no residual block character. Contracting a physical slice vector against it therefore leaves a coefficient in the physical Hilbert space of **each** SU(2) child. On the ordered cover, the retained model is

\[
K_s=H_2^{(1),\rm phys}(s)+H_2^{(2),\rm phys}(s)+e^{-2s}T_C,
\qquad
\mathcal V_K=D\bigl((K_0+1)^{1/2}\bigr)
\tag{39}
\]

restricted as a form to the chosen slow cone or annulus when needed.

The compatible-phase proof in the accepted fast-line source fixes the scalar section under block permutations without a scalar character: the natural exterior action preserves its reference vacuum, and reordering even root factors has no sign. The positive-overlap covariant construction inherits this exactly. The unordered physical chart thus imposes the induced ordinary graded exchange

\[
(B^{(1)},B^{(2)},C)\longmapsto(B^{(2)},B^{(1)},-C)
\tag{40}
\]

on the slow factors, including the natural transformation of the center Clifford module. There is no new adjustable fast-vacuum sign. The two identical child maps, all cutoffs, and the retained model commute with this action. Every estimate below restricts to its fixed subspace without changing its constant.

This identification applies only after fast contraction. On the full fast complement, both ungauged child forms in (4) remain necessary.

## Fixed-projection domain and complementary inverse

Take the fast cutoff to have support strictly inside $|Y|<K_f$. Finite oscillator moments make its discarded tail and every derivative used here smaller than any prescribed power of $R^{-1}$. The normalized even section satisfies
$\|\partial_{B^{(a)}}P\|+\|\nabla_C^{\rm hor}P\|\le C/R$, where $P=JJ^*$.
For each child charge, $[S_{2,\alpha}^{(a)},P]$ contains only these first derivatives: the child Clifford and potential coefficients commute with the even external section. Hence the averaged child charge identity bounds each $q_2^{(a),\rm ung}[Pu]$ by its original child form plus $CR_0^{-2}\|u\|^2$.

Equation (37) gives

\[
q_{\rm ext}[Pu]\le C\int R^{-3}\kappa^2|u|^2+O(R_0^{-m})\|u\|^2
\le CR_0^{-3}\sum_aq_2^{(a),\rm ung}[u]
 +C\epsilon R_0^{-2}\|u\|^2.
\tag{41}
\]

Here $\kappa^2\le2(\kappa_1^2+\kappa_2^2)$, and the weighted bosonic potential estimate follows exactly as in (25), now with weight $R^{-3}$. Therefore $J:\mathcal V_K\to\mathcal V$, $J^*:\mathcal V\to\mathcal V_K$, and $P,Q=1-P$ preserve the actual completed physical form domain. Slow Dirichlet traces are preserved because the maps act fiberwise, and the section has no fast boundary trace.

The scalar-center four-root oscillator has a unique vacuum and excitation gap $cR$. Its uncancelled bosonic terms are controlled by that nonnegative oscillator plus $CR$. On the small relative cone, the full $H_{\rm ext}$ differs from it by a relative $O(\epsilon)$ form plus $O(\epsilon R)$, and $P-P_0=O(\epsilon)$ up to the remote cutoff tail. Thus on the fixed complement,

\[
q_{\rm ref}[w]\ge c\|R^{1/2}w\|^2,
\qquad Qw=w.
\tag{42}
\]

Use (30), then the anchored estimate (3), and take $|s|$ small. For $z$ in a fixed compact set and $R_0$ sufficiently large, the actual restricted complex form satisfies

\[
\operatorname{Re}(q_s[w]-z\|w\|^2)
\ge c q_{\rm ref}[w]\ge cR_0\|w\|^2.
\tag{43}
\]

Its Lax--Milgram inverse is uniformly bounded $\mathcal V_Q^*\to\mathcal V_Q$, with $\mathcal V_Q=Q\mathcal V$ in the reference energy norm. Its Hilbert-space realization has norm $O(R_0^{-1})$, and on an annulus $R\asymp R_*$ that norm is $O(R_*^{-1})$. This proves an actual complex complementary estimate directly; no real gap is continued by analyticity alone.

## Actual retained Schur estimate

On an outer annulus, the sum of the two child Yukawa norms is bounded by $CR_*$. Thus

\[
\|\nabla f\|^2+\|\kappa f\|^2
\le C\bigl(K_0[f]+R_*\|f\|^2\bigr).
\tag{44}
\]

Combining (38) with the exact charge form identity yields

\[
\begin{aligned}
|q_0[Jf,Jg]-K_0[f,g]|
&\le CR_*^{-2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K},\\
|q_0[w,Jf]|+|q_0[Jf,w]|
&\le CR_*^{-1}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K}.
\end{aligned}
\tag{45}
\]

For the mixed bound, transfer finite fast derivatives onto the covariant bra in $B_\alpha^*w$. The remaining slow derivatives include both complete children and are bounded by the complementary energy: the actual potential controls both child quartics, and its Yukawa shift $CR_*\|w\|^2$ is absorbed by (42)--(43). One obtains $\|B_\alpha^*w\|\le CR_*^{-3/2}\|w\|_{\mathcal V_Q}$. Together with (38), this is the actual mixed Hamiltonian **form** estimate. It does not confuse a mixed charge with a mixed Hamiltonian.

For real $t$, let $U_t$ be the exact local pullback (2), and $V_t$ the two-child-plus-center pullback. The transported inclusion is $J_t=U_tJV_t^{-1}$. Homogeneity of the covariant fast section removes the uniform $e^t$ slow and $e^{-t/2}$ fast scaling; its remaining arguments shift by $e^{-t}\delta_t^{(1)}$ and $e^{-t}\delta_t^{(2)}$. Their normalized changes are $O(R_*^{-1})$. The finite oscillator and first-derivative estimates give

\[
\|J_t-J\|_{\mathcal V_K\to\mathcal V}
\le CR_*^{-1/2},\qquad
\|J_t^*-J^*\|_{\mathcal V\to\mathcal V_K}
\le CR_*^{-1}.
\tag{46}
\]

The full fast energy causes the half-power in the first estimate. Both child charge product rules retain derivatives of the section; their coefficients are $O(R_*^{-1})$, even though the derivative of each bounded recursive correction need not decay. Real pullbacks are applied between the original tube and its image inside uniform collars, without asserting that a Dirichlet boundary is fixed by dilation.

Transporting (45) and then using (46) gives $O(R_*^{-1/2})$ retained and both mixed errors on a real parameter interval for the **fixed** $J,Q$ splitting. The actual common-form theorem (3) and the two child common-form theorems give uniformly bounded holomorphic form maps on a disk:

\[
E(s)=q_s[J\cdot,J\cdot]-K_s,
\qquad M(s)=q_s[Q\cdot,J\cdot],
\qquad N(s)=q_s[J\cdot,Q\cdot].
\tag{47}
\]

Keep $M$ and $N$ separate at complex $s$. The same scalar-pairing two-constants argument as in [deformed binary Schur reduction](deformed-binary-schur.md#holomorphic-transfer-of-decay) now gives, on a half disk of radius $a$,

\[
\|E(i\theta)\|+\|M(i\theta)\|+\|N(i\theta)\|
\le CR_*^{-\beta_\theta},
\qquad
\beta_\theta=\frac12\left(1-\frac4\pi\arctan\frac{|\theta|}{a}\right)>0.
\tag{48}
\]

This analytically transfers bounded coefficient decay. The complementary inverse is supplied separately by (43). With that energy-dual inverse $\mathcal R_Q(s,z)$, the exact actual Schur form is

\[
S_s(z)=K_s-z+E(s)-N(s)\mathcal R_Q(s,z)M(s).
\tag{49}
\]

The last term is $O(R_*^{-2\beta_\theta})$ and the retained error is $O(R_*^{-\beta_\theta})$, proving (5). For Hilbert-space sources, form reconstruction gives the operator-domain solution of the local sectorial realization by its representation theorem. No extra differential-domain assumption is used.

## New issue and remaining scope

The genuinely new continuous algebra is the simultaneous left and right external action. Equation (10) shows why it produces no mixed child curvature; equations (14) and (20) show where its mixed oscillator terms must stay. The new quantitative cancellation step is the product-minors lemma (36). The new discrete geometry is equal-block exchange, whose fast line is untwisted but whose ordinary graded slow action must be retained.

The local form, projection domain, complementary inverse, and Schur error are uniform in both unbounded children and all their angular and spectator representations. They use neither a tensor-sum spectral theorem nor a child bound-state classification. Inverting the full retained tensor model belongs to the separate [two-child spectrum calculation](two-child-distorted-spectrum.md).

No global SU(4) coordinate deformation has been assembled here. Its $3+1$, $2+2$, $2+1+1$, and regular overlaps still require a compatible covering, actual gauge alignment, and physical commutator estimates. Even after such gluing, the local reduction by itself would not settle higher-rank positive point spectrum.
