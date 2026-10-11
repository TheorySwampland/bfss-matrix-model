# Covariant fast-line moment

Date: 2026-10-12. Status: a new SU(3) projection estimate and weighted channel reduction, using the accepted fast-slice analysis and the previously derived positive-energy concentration bound. The deduction has not been independently reviewed. It does not prove a slow radial moment or absence of an embedded eigenvalue.

## Result

In a fixed sufficiently small conic neighborhood of the SU(3) scalar $2+1$ stratum, there is a smooth even rank-one fast projection $P_{\mathrm{cov}}(b)$ that is exactly Spin(9)- and color-equivariant. It preserves the canonical color-conjugation action as well. For every unit real supercharge spinor $v$,

$$
\boxed{\quad
\|P_{\mathrm{cov}}(b)-P_v(b)\|_{L^2_f\to\mathcal W^s_f}
\le C_s\left(\sum_{i<j}|[b_i,b_j]|^2\right)^{1/2},
\quad}
\tag{1}
$$

for each prescribed finite oscillator order $s$. Here $P_v$ is the exact one-charge kernel projection from the accepted source. The neighborhood and constants may depend on the finite range of orders. The projection $P_{\mathrm{cov}}$ itself need not annihilate any fast charge away from the commuting locus.

For an actual $L^2$ eigenfunction $H_3\psi=E\psi$, choose a smooth invariant dyadic partition and retain its $2+1$ component. Let $u_R$ denote each component in the unitary flat fast-slice representation at physical scale $R$. Then

$$
\boxed{\quad
\sum_{R\in 2^{\mathbb N}}R\|(1-P_{\mathrm{cov}})u_R\|^2<\infty.
\quad}
\tag{2}
$$

The discarded component therefore has finite first spatial moment, including the harmless tails introduced by a fast-fiber projection. Contraction with an equivariant unit section of $P_{\mathrm{cov}}$ preserves the full ordinary Spin(9) and color-conjugation labels exactly. Thus any failure of the first moment in this tube is confined to a single covariant fast line with the ordinary slow $2+1$ Clifford fiber. This statement does not yet transfer an exact normalized-charge superspin label or derive a decoupled slow eigen-equation.

The input is the accepted [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), especially `lem:fast-line`, together with [positive-energy-projection.md](positive-energy-projection.md), equations (1) and (7) and its intrinsic-slice construction. Equality of all individual fast lines on commuting internal tuples follows from the commuting converse in [common-fast-kernel.md](common-fast-kernel.md). The [inverse-radius weighted energy estimate](weighted-moment-regularity.md), equation (3), supplies the global integrability used below. Source authority remains that assigned in [input/README.md](../input/README.md).

## Elementary commutator estimate

Write the dimensionless block tuple as $b=c+w$, with $c$ scalar on each block and $w$ traceless on the double block. In an orthonormal SU(2) basis $T_a=\sigma_a/\sqrt2$, identify $w$ with a real $9$-by-$3$ matrix $W$ through $w_i=\sum_aW_{ia}T_a$. Since $[T_a,T_b]=\sqrt2\epsilon_{abc}T_c$ in the real bracket convention,

$$
\kappa(W)^2:=\sum_{i<j}|[w_i,w_j]|^2
=2\|\Lambda^2W\|_{\mathrm{HS}}^2.
\tag{3}
$$

Consequently the internal tuple commutes if and only if $\operatorname{rank}W\le1$.

The following elementary fact replaces analytic division by the ideal of minors. Let $F$ be a $C^2$ map from a ball of $9$-by-$3$ real matrices into any Banach space. Suppose $F(W)=0$ whenever $\operatorname{rank}W\le1$, and $\sup\|D^2F\|\le M$. Rank-one matrices span the ambient vector space. Differentiating $F(tA)=0$ at $t=0$ for every rank-one $A$ therefore gives $DF(0)=0$.

Let $\sigma_1\ge\sigma_2\ge\sigma_3\ge0$ be the singular values of $W$, and decompose its singular-value expansion as $W=Y+Z$, where $Y$ contains the first singular term. Thus

$$
|Y|=\sigma_1,\qquad |Z|=(\sigma_2^2+\sigma_3^2)^{1/2},
\qquad |Z|\le\sqrt2\,\sigma_1.
$$

The segments from $0$ to $Y$ and from $Y$ to $W$ remain in the same ball. Since $F(Y)=0$, Taylor's formula gives

$$
\begin{aligned}
\|F(W)\|
&\le\|DF(Y)\|\,|Z|+\frac M2|Z|^2\\
&\le M\left(1+\frac1{\sqrt2}\right)\sigma_1|Z|\\
&\le M\left(1+\frac1{\sqrt2}\right)\|\Lambda^2W\|_{\mathrm{HS}}.
\end{aligned}
\tag{4}
$$

The last inequality uses

$$
\|\Lambda^2W\|_{\mathrm{HS}}^2
=\sigma_1^2\sigma_2^2+\sigma_1^2\sigma_3^2+\sigma_2^2\sigma_3^2
\ge\sigma_1^2|Z|^2.
$$

Apply (4) to

$$
F(W)=P_v(c+w)-P_{v'}(c+w)
$$

with Banach target $\mathcal B(L^2_f,\mathcal W^s_f)$. The source supplies uniform parameter derivatives of the rank-one projections and their normalized sections with oscillator moments of every prescribed finite order. Thus this map is $C^2$ in the indicated norm. On a commuting tuple the two projections coincide because the common neutral fast vacuum lies in both rank-one kernels. Compactness of the scalar-center set and of the unit-spinor sphere makes the Hessian bound uniform in $c,v,v'$. It follows that

$$
\|P_v(b)-P_{v'}(b)\|_{L^2_f\to\mathcal W^s_f}
\le C_s\kappa(W).
\tag{5}
$$

Only $C^2$ regularity was needed. In particular the estimate remains uniform as the commuting rank-one tuple approaches the scalar point $W=0$, where the determinantal variety is singular.

## Covariant spectral average

Use the intrinsic $2+1$ slice already constructed in the projection note. Its singleton projector is selected by maximizing $\sum_i(\operatorname{tr}(p x_i))^2$, and the fast coordinates satisfy $\sum_i c_i z_i=0$. Write $e=c/|c|$. The fast Hilbert spaces form the intrinsic bundle

$$
\mathscr H_e=L^2(e^\perp\otimes\mathfrak n)\otimes\mathscr F_f,
$$

restricted to central-torus-neutral vectors. Local orthonormal frames suffice; a global frame of $e^\perp$ is not assumed.

Let $d\sigma$ be normalized surface measure on the real unit-spinor sphere $S^{15}$ and set

$$
A(b)=\int_{S^{15}}P_v^{e(b)}(b)\,d\sigma(v),
\qquad
P_{\mathrm{cov}}(b)=\mathbf1_{(1/2,\infty)}(A(b)).
\tag{6}
$$

The integral is a positive trace-class contraction with trace one. At a scalar tuple it equals the scalar projection $P_0(c)$. Shrink the tube so that $\|A-P_0\|<1/4$. The spectrum near one then consists of exactly one eigenvalue, and all remaining spectrum is below $1/4$. Thus (6) is a smooth even rank-one projection. The same construction agrees with the common fast projection at every commuting tuple in the tube.

Equation (5) gives $\|A-P_v\|_{L^2_f\to\mathcal W^s_f}\le C_s\kappa$. The resolvent identity on a fixed contour around the eigenvalue near one gives (1). For clarity, the resolvent of $P_v$ preserves $\mathcal W^s_f$ because $P_v$ has uniformly bounded oscillator moments; inserting $A-P_v$ between that resolvent and the $L^2_f$ resolvent of $A$ gives the same bound in the smoothing norm. The contour formula also gives the required finite parameter-derivative and oscillator bounds for $P_{\mathrm{cov}}$.

For $g\in\operatorname{Spin}(9)$, exact tensor covariance of the frozen charge implies

$$
U_gP_v^{e(b)}(b)U_g^{-1}
=P_{S(g)v}^{e(gb)}(gb),
$$

where $S(g)$ is the real spinor action. Surface measure on $S^{15}$ is invariant under $S(g)$, so both $A$ and $P_{\mathrm{cov}}$ transform exactly under $U_g$. Residual block-gauge covariance follows identically, without changing the spinor variable. The intrinsic slice, its positive density normalization, and all fast-frame transitions have the same covariance.

Let $\xi(c)$ be the equivariant scalar-center unit section from the accepted source. Then

$$
\chi_{\mathrm{cov}}(b)
=\frac{P_{\mathrm{cov}}(b)\xi(c(b))}
{\|P_{\mathrm{cov}}(b)\xi(c(b))\|}
\tag{7}
$$

is well defined on the smaller tube. It is even, smooth, and exactly equivariant, with no additional continuous character. The $2+1$ partition has no exchange of equal-sized blocks.

For outer color conjugation use the canonical natural exterior lift of $X\mapsto-X^t$, fixing the empty vector. The frozen charge and the intrinsic slice are covariant under this real color automorphism, hence so are (6). The [established scalar-vacuum convention](superspin-exterior-threshold.md#color-conjugation-convention) gives $C_f\xi(c)=\xi(-c)$ with sign $+1$. Equation (7) inherits that identity at noncommuting $b$. Therefore contraction against $\chi_{\mathrm{cov}}$, including the exact positive slice density, intertwines the original ordinary Spin(9) and color-conjugation actions with their usual slow-channel actions. This proves preservation of those joint labels without assigning a new fast-vacuum sign.

## Quartic comparison on the tube

The following comparison is confined to the small $2+1$ tube; it is not a global inequality for arbitrary block decompositions.

In physical coordinates write $X=B+Y$, with $B=Rb$ block diagonal, $Y=Rz=R^{-1/2}t$ off block, and $Y_e=0$. The normalized scalar-center gap stays bounded below, so the two spectral blocks of $B_e$ are separated by at least $cR$. Thus

$$
|[B_e,U]|\ge cR|U|\qquad(U\in\mathfrak n).
$$

For a spatial orthonormal frame with first direction $e$, one has the exact identity

$$
\Pi_{\mathfrak n}[X_e,X_r]=[B_e,Y_r].
$$

The positive commutator sum defining $V_4$ therefore gives

$$
V_4(X)\ge c_1R^2|Y|^2.
\tag{8}
$$

On the chosen tube $|Y|\le\delta_0R$, so

$$
|Y|^4\le\delta_0^2R^2|Y|^2\le C V_4(X).
\tag{9}
$$

Let $B_{\mathrm{int}}$ be the internal traceless double-block tuple. Scalar block centers commute, so $[B_i,B_j]=[B_{\mathrm{int},i},B_{\mathrm{int},j}]$. For this splitting $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$, and

$$
[B_i,B_j]=\Pi_{\mathfrak k_0}[X_i,X_j]-[Y_i,Y_j].
$$

Combining this identity with (9) gives the proved pointwise bound

$$
\boxed{\quad
\sum_{i<j}|[B_{\mathrm{int},i},B_{\mathrm{int},j}]|^2
\le C\bigl(V_4(X)+|Y|^4\bigr)
\le C'V_4(X)
\quad}
\tag{10}
$$

on the tube. This accounts for possible cancellation between the internal commutator and the quadratic fast bracket. It does not discard that bracket or infer (10) merely by projecting the full commutator.

## Dyadic moment transfer

Choose $R=2^j\ge1$ and real smooth multipliers $a_R$ supported in $R/2\le|X|\le2R$ and in the fixed invariant $2+1$ tube. They have bounded overlap, $|\nabla a_R|\le C/R$, and can be taken as the $2+1$ factors of an invariant squared partition of unity. Let $\Psi_R=a_R\psi$, and let $u_R$ be its unitary dimensionless flat-slice pullback. Write

$$
n_R=\|u_R\|=\|\Psi_R\|,
\qquad d_R^2=q_3[\Psi_R].
$$

The exact eigenfunction localization identity is

$$
q_3[a_R\psi]
=E\|a_R\psi\|^2+\frac12\int|\nabla a_R|^2|\psi|^2.
\tag{11}
$$

It implies $\sum_R(d_R^2+n_R^2)<\infty$, without a spatial moment hypothesis. Applying equation (7) of the positive-energy projection note, with constants uniform on the fixed tube, yields

$$
\sum_R R\|(1-P_v)u_R\|^2
\le C\sum_R(d_R^2+n_R^2)<\infty.
\tag{12}
$$

For the difference of projections, physical scaling gives

$$
\kappa(b)^2
=R^{-4}\sum_{i<j}|[B_{\mathrm{int},i},B_{\mathrm{int},j}]|^2.
$$

Use (1) pointwise in the slow base and then (10) on the support of the input vector. The unitary density conjugation preserves multiplication integrals, so

$$
\begin{aligned}
R\|(P_{\mathrm{cov}}-P_v)u_R\|^2
&\le CR^{-3}\int
\sum_{i<j}|[B_{\mathrm{int},i},B_{\mathrm{int},j}]|^2
|\Psi_R(X)|^2\,dX\\
&\le CR^{-3}\int V_4(X)|\Psi_R(X)|^2\,dX.
\end{aligned}
\tag{13}
$$

For $R\ge1$ on the annulus, $R^{-3}\le C(1+|X|^2)^{-1/2}$. The unconditional inverse-radius estimate therefore makes the sum of (13) finite. Combining (12) and (13) proves (2). No transverse exponential estimate is required for this step; its initial weighted estimate suffices.

The same proof applies to any physical charge-domain vector if (11) is replaced by the charge Leibniz rule and bounded overlap, which give $\sum_Rq_3[a_R\psi]\le C(q_3[\psi]+\|\psi\|^2)$. The inverse-radius estimate already holds on that domain. The eigenfunction version (11) makes the dependence on the actual eigen-equation explicit.

The fiber projection introduces fast tails outside the original support. These do not hide a radial moment loss. In the bundle the physical radius obeys

$$
\sqrt{1+R^2|b|^2+R^{-1}|t|^2}
\le C R+R^{-1/2}|t|
$$

on the slow support. The raw estimate from the projection note gives

$$
\|t u_R\|\le C(n_R+R^{-1/2}d_R).
$$

Also $\|tP_{\mathrm{cov}}u_R\|\le Cn_R$ by its uniform oscillator moment. Cauchy–Schwarz therefore bounds the sum of the $R^{-1/2}|t|$ weighted squared norms of $(1-P_{\mathrm{cov}})u_R$ by $C\sum_R(n_R^2+d_R^2)$. Together with (2), this proves the stated full first-moment bound in the intrinsic bundle. To lift back into the original physical tube, insert a smooth cutoff supported in a slightly larger tube. Its discarded projected tail lies at $|t|\gtrsim R^{3/2}$ and is smaller than any prescribed power of $R^{-1}$ by the same finite-order oscillator bounds. This cutoff correction also has finite first moment.

## Fast-charge defect and remaining issue

The smoothing version of (1) at order one gives an additional useful estimate. Since $E_v(b):\mathcal W^1_f\to L^2_f$ is uniformly bounded and $E_vP_v=0$,

$$
\|E_v(b)P_{\mathrm{cov}}(b)\|_{L^2_f\to L^2_f}
\le C\kappa(b).
\tag{14}
$$

The physical leading fast charge is $R^{1/2}E_v(b)$. Equations (13)–(14) show

$$
\sum_R\|R^{1/2}E_vP_{\mathrm{cov}}u_R\|^2<\infty.
\tag{15}
$$

This is an integrable charge defect, not an exact common kernel. The common-kernel obstruction shows that noncommuting internal blocks cannot have such a kernel. Nor does the construction remove the moving-slice connection, the radial derivative of the fast vacuum, or the coupling to the discarded component.

The new conclusion is a covariant fast-line reduction with a finite-first-moment complement and an $L^2$ leading fast-charge defect. It avoids the scalar projection error $O(|B_{\mathrm{int}}|/R)$, which need not have a summable first-moment cost. Obtaining a first moment for the retained slow coefficient still requires the actual coupled slow equation, control through further cluster faces, and nonthreshold or threshold decay analysis. Exact weighted transfer of normalized-charge superspin is a separate unresolved step.
