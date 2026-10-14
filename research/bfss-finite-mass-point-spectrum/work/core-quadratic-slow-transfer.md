# Canonical slow transfer in the quadratic slice

## Result

The captured quadratic-slice coefficient admits a global equivariant vacuum phase on each active selected-spinor channel. In this phase its full canonical slow form is bounded by the actual physical input form plus an $O(N^{-2})$ error. The proof uses the actual selected fermion matrix, including its Gauss-dependent scalar shift. It retains the graph Spin rotation, exact density and complete Gauss connection through the accepted actual-charge decomposition.

Use the notation and fixed-rank geometric hypotheses of [actual quadratic capture](core-quadratic-capture.md):

$$
h=(N^2-1)^{-1},\qquad
s=\sqrt{(N^2-1)/N},\qquad
\lambda=hs,\qquad m=2k\ell=O_K(N),
\tag{1}
$$

with $k\le K$, bounded Hilbert–Schmidt radius, a fixed positive quadratic gap, sufficiently small internal curvature and transverse support $|z|\le C s^{-3/2}$. Fix an active spinor $v=v_g$, where $\gamma^n v=v$ and $n=R(g)e_9$. Its scalar frame label $g$ remains fixed during every slow derivative.

Let $u=\mathcal U_v\psi$ be the actual half-density and graph-Spin transform, and let $E'_v$ be the modified frozen fast charge. There is a globally defined, normalized, even, block-equivariant section $\Omega'_v(b)$ of $\ker E'_v(b)$ on a buffered active channel. Define

$$
\eta_v(b)=\langle\Omega'_v(b),u(b)\rangle_{t,f},
\qquad w_v=(1-P'_v)u.
\tag{2}
$$

Then $\eta_v$ belongs to the ordinary physical canonical slow form domain and

$$
\boxed{
q_{\rm slow}^{h,s}(\eta_v)
\le C\left(q_{\rm phys}(\psi)+N^{-2}\|\psi\|^2\right).
}
\tag{3}
$$

The form on the left is the sum of the two physical internal block forms and the free relative-center form, with the inherited parent parameters $h,s$ and the exact Hilbert–Schmidt coordinate metric. It is the full canonical slow Hamiltonian form, not merely one selected square on a nonphysical coefficient. Together with the accepted capture estimate,

$$
\boxed{
\|\eta_v\|^2
\ge(1-CN^{-1/2})\|\psi\|^2
-C\lambda^{-1}q_{\rm phys}(\psi).
}
\tag{4}
$$

For an actual scalar observation row, these two inequalities sum over its retained channels and integrate over the exact scalar spinor frame. The summed physical form on the right retains the actual observation-row bound, including its scalar IMS cost. On a fixed-$a$ quadratic observation all constants are uniform for sufficiently large $N$.

The error $N^{-2}\asymp h$ is much smaller than the previously available order-one ordinary kinetic scale, but is larger than the original mass scale $h^{5/3}\asymp N^{-10/3}$. Equation (3) uses inherited parent normalization and does not assert a child mass-window bound after rescaling each block by its own rank. This is a fifty-first-batch direct derivation, pending independent review.

## Accepted actual charge input

The preceding capture result supplies the exact decomposition

$$
\widetilde Q_v:=\mathcal U_vQ_v\mathcal U_v^{-1}
=E'_v+S_{0,v}+R_v,
\tag{5}
$$

and

$$
\|R_vu\|^2
\le CN^{-2}\left(q_{\rm phys}(\psi)+\|\psi\|^2\right).
\tag{6}
$$

The unitary $\mathcal U_v$ includes the coarea density

$$
j=\frac{|\det_{\mathbb R}\mathcal A_y|}
{\sqrt{\det_{\mathbb R}(LL^*)}}
\tag{7}
$$

and the canonical Spin lift of the exact graph map

$$
T_v=-C_fL^*\mathcal A_0^{-*}Z^*C_s^*.
\tag{8}
$$

The full fermionic Gauss generator, the half-density derivative and the derivative of this Spin lift are included in (5)–(6). No further replacement of their actual multiplier by a scalar or a fast-sector generator is made here.

Write $e_a$ for an orthonormal slow nine-tuple basis and $c_a=\theta_s(C_se_a)$. The slow operator in (5) has the exact leading form

$$
S_{0,v}
=-ih\sum_a c_a\nabla_a^F
+s\theta_s\cdot B_{s0}(b),
\qquad
\nabla_a^F=\partial_{b_a}+Y_a.
\tag{9}
$$

Here $Y_a$ is the skew-adjoint fast-Hilbert-space generator obtained from the moving boson frame and the linear shear in the accepted normal form. More explicitly, if $\Gamma_a=E_b^*\partial_aE_b$ and $J_{E_bt}e_a=J_at$, then

$$
Y_a=((J_a-\Gamma_a)t)\cdot\partial_t
+\frac12\operatorname{tr}J_a,
\tag{10}
$$

where the half-divergence makes $Y_a$ skew-adjoint. The coefficient of $\partial_b$ in (9) is exactly the ordinary slow Clifford map $C_s$. This is the consequence of the graph rotation needed for coefficient transfer.

## Actual selected root matrix

The fermion phase requires the occupied space of the actual selected charge. Its square need not equal the average of sixteen frozen squares.

At a commuting background consider one root pair, with $r=a-b\ne0$ and $l=a+b$. The quadratic slice is $l\cdot z=0$ and the horizontal momentum obeys $r\cdot\pi=0$. Pass to the horizontal position

$$
w=z-r\frac{r\cdot z}{|r|^2}\in r^\perp.
\tag{11}
$$

This is an invertible canonical position change: $l\cdot r>0$ and $\pi\cdot dz=\pi\cdot dw$. Hence it does not change the fermion skew matrix $\mathscr L_vJ_{\rm can}\mathscr L_v^t$.

Rotate $r=R e_9$. Let $J$ be multiplication by $-i$ on the real root color plane. The actual selected coefficient has matrices

$$
A_a=\gamma^av\otimes I,
\qquad
B_a=R\gamma^{a9}v\otimes J,
\qquad 1\le a\le8.
\tag{12}
$$

Put $n_9=v^t\gamma^9v$. The Clifford identity

$$
\sum_{a=1}^8
\left[\gamma^av(\gamma^a\gamma^9v)^t
+\gamma^a\gamma^9v(\gamma^av)^t\right]
=n_9I-\gamma^9
\tag{13}
$$

gives

$$
\boxed{
\mathscr L_vJ_{\rm can}\mathscr L_v^t
=R(\gamma^9-n_9I)\otimes J.
}
\tag{14}
$$

One direct proof of (13) uses the real symmetric Clifford expansion of $vv^t$. Its only degrees are $0,1,4$, with degree-zero and degree-one parts $(I+\sum_i n_i\gamma^i)/16$. Thus $\{vv^t,\gamma^9\}$ has these contributions $(\gamma^9+n_9I)/8$, together with degree-five products containing $\gamma^9$ and four transverse indices. Conjugation and summation by the eight transverse gamma matrices gives $-8\gamma^9$ on the first term, $8n_9I$ on the scalar term and zero on every such degree-five term. This is precisely (13).

In complex color notation the Hermitian matrix in (14) is

$$
D_v(r)=\gamma\cdot r-(n\cdot r)I.
\tag{15}
$$

The second term is the selected-charge Gauss shift. Whenever $|n\cdot r|<|r|$, it changes the eigenvalues but not their signs or eigenspaces. The occupied Slater space is therefore the corresponding-sign eigenspace of $\gamma\cdot r$. In the centered Fock convention with positive $D_v$ modes occupied, this is the positive eigenspace; using the opposite convention reverses both reference and occupied signs below.

The bosonic selected square also contains the corresponding angular-momentum term. Its centered radial Gaussian

$$
\exp\left[-\frac{sR}{2h}|w|^2\right]
\tag{16}
$$

is annihilated by that angular momentum. Its zero-point energy cancels the fermion minimum because the absolute eigenvalue sum of (15) is $8(R-n\cdot r)+8(R+n\cdot r)=16R$. Thus this Gaussian with the indicated Slater vacuum is the actual selected zero vector. When $|n\cdot r|<R$, selected-symbol invertibility makes it unique. At parallel $n,r$, (14) instead has zero modes; uniqueness is not asserted there.

## Uniform Slater graph

Let the active augmented-symbol lower bound be $a_v(b)\ge c_0>0$. At a commuting root, choose a unit spatial $w$ perpendicular to $r$ and $l$, and use

$$
z=w,\qquad \pi=-(n\cdot r)Jw.
\tag{17}
$$

Both constraints vanish. The exact selected Clifford norm then gives

$$
|\mathcal C_v(\pi,z)|
=|r|\sin\angle(n,r),\qquad |(\pi,z)|\ge1.
\tag{18}
$$

Consequently $a_v\le |r|\sin\angle(n,r)$. The radius bound therefore supplies a fixed $\delta>0$ such that

$$
\sin\angle(n,r)\ge\delta
\tag{19}
$$

on every commuting root of a buffered active channel. The existence of a transverse $w$ uses only the nine spatial dimensions, irrespective of the color ranks.

Let $F_0$ be the matching-sign eigenspace of $\gamma^n$ tensored with the complex rectangular color space $\mathscr C=\operatorname{Hom}(\mathbb C^\ell,\mathbb C^k)$, and let $F_1=F_0^\perp$. At a commuting background the overlap of the occupied projector $\Pi$ with $F_0$ has squared singular values

$$
\frac{1+n\cdot r/|r|}{2}
\ge\frac{1-\sqrt{1-\delta^2}}2>0.
\tag{20}
$$

This holds for either consistent choice of occupied sign.

It also holds, with a smaller fixed constant, for the actual corrected selected symbol. Indeed the accepted bounded-trace compactness theorem uniformly approximates the background by a commuting tuple when $\kappa$ is sufficiently small. The augmented-symbol lower bound persists under this approximation. The intrinsic matrix $\mathscr L'_vJ_{\rm can}\mathscr L_v'^t$ is operator-norm continuous with a rank-independent modulus: write it using the kernel projector of $L$, the horizontal momentum map and the corrected linear curvature map, without choosing a boson frame. Its spectral gap remains fixed. The sign projector is therefore operator-norm continuous, uniformly in $N$. The extra potential term $-T_vB_{s0}$ is $O(\kappa)$ and preserves the conclusion after decreasing the curvature threshold.

The actual fast coefficient maps commute with the ordinary complex structure of rectangular color. This includes the correction $T_v(z)B_{s0}$: $Z(z)^*$ applied to a fixed block-diagonal tuple is a fixed sum of left and right multipliers of the rectangular variable $z$. Thus the actual fermionic polar matrix and its occupied projector $\Pi(b)$ are complex linear. Equation (20) makes the occupied space a graph

$$
\operatorname{ran}\Pi(b)=\operatorname{graph}X(b),
\qquad X:F_0\longrightarrow F_1,
\qquad \|X\|\le C,
\tag{21}
$$

throughout the buffered active domain. For instance,

$$
X=\Pi_1\Pi\Pi_0(\Pi_0\Pi\Pi_0)^{-1}|_{F_0}.
\tag{22}
$$

Only a pointwise commuting approximation is used to prove the uniform lower bound. No continuous choice of a commuting approximation or its eigenbasis is required.

## Global equivariant phase

Fix an orthonormal reference basis $(e_j)$ of $F_0$. Define the fermion vacuum by the normalized Slater graph

$$
\Omega_F(X)
=\det(I+X^*X)^{-1/2}
\bigwedge_j(e_j+Xe_j).
\tag{23}
$$

The formula fixes its phase globally on the graph domain. Derivative estimates use the bounded one-particle graph $X$, not the reciprocal of the full many-fermion overlap in (23), which may be exponentially small.

The reference wedge fills eight copies of $\mathscr C$. Its determinant character is $(\det\mathscr C)^8$, while the centered Fock vacuum contributes $(\det\mathscr C)^{-8}$. Hence the reference vector is invariant under the entire block color group. Both $F_0$ and $F_1$ are color invariant, and (22) is covariant. It follows that (23) is an ordinary block-equivariant vector, with no phase cocycle under the block group. For the continuous spinor frame, one may choose the reference spin basis by applying the fixed label $g$ to a basis at $v_0$; no slow derivative acts on $g$.

The bosonic ground state is a centered Gaussian. Write $x=\sqrt{s/h}\,t$ and use its phase with positive value at the origin:

$$
\Omega_B(b,x)
=\left(\frac{\det M_R}{\pi^{8m}}\right)^{1/4}
\exp\left[-\frac12x^t(M_R+iM_I)x\right],
\qquad cI\le M_R\le CI.
\tag{24}
$$

The standard normalization factor for the $t$ dilation is understood. Both $M_R$ and $M_I$ are real symmetric and uniformly bounded. The positive value at zero is unchanged by an orthogonal change of boson frame, so this phase is intrinsic on the fast bundle. Block covariance of the unique positive-at-zero Gaussian is exact. Consequently

$$
\Omega'_v=\Omega_B\otimes\Omega_F
\tag{25}
$$

is a globally defined normalized even equivariant vacuum on the active channel. This is stronger than the local-section statement needed for the preceding norm-capture theorem.

## Vacuum derivative budget

The actual selected phase matrix has the intrinsic derivative bounds

$$
\|\nabla_\beta\mathscr L'_v\|_{\rm op}\le C|\beta|,
\qquad
\sum_a\|\nabla_a\mathscr L'_v\|_{\rm HS}^2\le CNm.
\tag{26}
$$

The second estimate follows by tracing the accepted coefficient-column bound over its $O(m)$ phase variables. Explicitly, each differentiated coefficient is a rectangular Lie or Jordan tensor with bounded maps on its three indices; the squared tensor norm is $O(mN)$. Derivatives of inverse rows use $dA^{-1}=-A^{-1}(dA)A^{-1}$ and preserve this bound. The curvature correction in $E'_v$ has the same structure. Moving-frame tangential derivatives cancel against the intrinsic connection.

All finite-matrix functional calculus used to obtain the bosonic Gaussian matrix and fermionic sign projector preserves (26). For the fermions, this follows directly by differentiating a resolvent contour around the occupied spectral interval. For the bosons, the positive quadratic matrix $G=\mathscr L_v'^t\mathscr L'_v$ is uniformly elliptic. The positive-frequency subspace of $J_{\rm can}G$ is obtained from a resolvent contour after conjugation by $G^{1/2}$; its graph gives $M$. Ellipticity bounds the graph inverse uniformly. The resolvent derivative and graph inverse formulas give the same dimension-independent bounds in operator and Hilbert–Schmidt norm. In particular,

$$
\|d_\beta M\|_{\rm op}+\|d_\beta X\|_{\rm op}\le C|\beta|,
\qquad
\sum_a\bigl(\|d_aM\|_{\rm HS}^2+\|d_aX\|_{\rm HS}^2\bigr)
\le CNm.
\tag{27}
$$

The fast linear generators in (10) obey the corresponding intrinsic estimates

$$
\|J_\beta\|\le C|\beta|,
\qquad
\sum_a\|J_a\|_{\rm HS}^2\le CNm.
\tag{28}
$$

For clarity, the scalar Berry contribution must be controlled as a whole covector. If $U_X=(I,X)(I+X^*X)^{-1/2}$, the Slater derivative identities are

$$
\|d\Omega_F\|^2
=\operatorname{Tr}\bigl[dU_X^*(I-U_XU_X^*)dU_X\bigr]
+|\operatorname{Tr}(U_X^*dU_X)|^2,
\tag{29}
$$

$$
A_F(\beta)=\frac12\operatorname{Tr}
\left[(I+X^*X)^{-1}
\bigl(X^*d_\beta X-d_\beta X^*X\bigr)\right].
\tag{30}
$$

The first term in (29), summed over $a$, is at most $CNm$. Equation (27) bounds $|A_F(\beta)|\le Cm|\beta|$, hence the squared norm of the entire covector is at most $Cm^2$. It is not estimated by multiplying a per-coordinate trace bound by the number of slow coordinates.

For the positive-at-zero Gaussian phase, the corresponding formulas are

$$
\|(1-P_B)d\Omega_B\|^2
=\frac18\left\|M_R^{-1/2}(dM)M_R^{-1/2}\right\|_{\rm HS}^2,
\qquad
A_B=-\frac i4\operatorname{Tr}(M_R^{-1}dM_I).
\tag{31}
$$

These follow by differentiating (24) and taking the centered quadratic moment of its Gaussian probability density. They give the same $CNm$ centered-column bound and $Cm^2$ Berry-covector bound. The linear generator $Y_\beta$ is another centered quadratic Gaussian expression plus its mean: its variance is at most $C\|J_\beta\|_{\rm HS}^2$, and its mean has absolute value at most $Cm|\beta|$. Equations (27)–(31) are unaffected by the fixed $h,s$ dilation.

Combining them proves the full covariant vacuum budget

$$
\boxed{
\sum_a\|\nabla_a^F\Omega'_v\|^2
\le C(Nm+m^2)\le C_KN^2.
}
\tag{32}
$$

Define

$$
A_a=\langle\Omega'_v,\nabla_a^F\Omega'_v\rangle\in i\mathbb R,
\qquad
K_a=(1-P'_v)\nabla_a^F\Omega'_v.
\tag{33}
$$

The proof gives $|A|^2\le Cm^2$ and $\sum_a\|K_a\|^2\le CNm$. A vanishing Berry connection is neither needed nor claimed.

## Exact coefficient identity

Let the ordinary selected slow charge be

$$
D_{s,v}
=-ih\sum_a c_a\partial_{b_a}
+s\theta_s\cdot B_{s0}(b),
\qquad
D_{s,v}^A=D_{s,v}-ih\sum_a c_aA_a.
\tag{34}
$$

Integration by parts in the fast variable, using the skew-adjointness of $Y_a$, gives

$$
\langle\Omega'_v,\nabla_a^F u\rangle
=\partial_a\eta_v+A_a\eta_v-\langle K_a,w_v\rangle.
\tag{35}
$$

Since $E'_v\Omega'_v=0$, equations (5) and (9) imply the exact weak identity

$$
\boxed{
D_{s,v}^A\eta_v
=\langle\Omega'_v,\widetilde Q_vu\rangle
-\langle\Omega'_v,R_vu\rangle
-ih\sum_a c_a\langle K_a,w_v\rangle.
}
\tag{36}
$$

There is no derivative of the discarded vector $w_v$ in this formula. In particular, the argument does not infer an energy bound merely from $L^2$ capture or apply the physical form to a projected vector without controlling its commutator.

The contraction in the last term has the row estimate

$$
\left\|w\longmapsto\sum_a c_a\langle K_a,w\rangle\right\|^2
\le\sum_a\|K_a\|^2\le CNm.
\tag{37}
$$

To prove it, expand the $K_a$ in an orthonormal fast Hilbert basis. The normalization used here is $\{\theta(e_a),\theta(e_b)\}=\delta_{ab}I$, consistently with the real-vector identity $\theta(x)^2=|x|^2I/2$ in the capture note. For a complex coefficient vector $z$, $\{\theta(z)^*,\theta(z)\}=|z|^2I$, so $\|\theta(z)\|^2\le|z|^2$. For each fast basis vector the remaining coefficient is one such complex linear slow Clifford vector. Sum its squared norm over that fast basis. This produces exactly the right side of (37), with no slow-coordinate factor. The vacuum and its derivatives are even, so the graded slow Clifford action agrees with the ordinary slow action in this contraction.

Removing the Berry multiplier by (33), applying (6), and using $h^2N^2=O(N^{-2})$ yields

$$
\|D_{s,v}\eta_v\|^2
\le C\left(q_{\rm phys}(\psi)+N^{-2}\|\psi\|^2\right).
\tag{38}
$$

The complement response itself is smaller. The accepted capture bound gives

$$
h^2\left\|\sum_a c_a\langle K_a,w_v\rangle\right\|^2
\le C\left(N^{-1/2}q_{\rm phys}(\psi)
+N^{-5/2}\|\psi\|^2\right).
\tag{39}
$$

Thus the $N^{-2}$ floor in (38) comes from the current complete remainder bound and the direct Berry estimate, rather than from uncontrolled derivatives of the discarded vector.

## Physical canonical form

The phase constructed in (23)–(25) is equivariant under the entire residual block group. The exact density is invariant, and the graph Spin lift is covariant. Hence the actual residual Gauss constraint on $u$ gives

$$
\eta_v(kbk^{-1})=U_s(k)\eta_v(b)
\tag{40}
$$

with its ordinary slow fermion representation. The fast group action cancels in the contraction after the invariant fast integration. There is no auxiliary label representation or projective phase left in (40).

The canonical slow supersymmetry identity now applies. Its gauge term is zero on (40), so for every fixed real unit $v$,

$$
\boxed{
\|D_{s,v}\eta_v\|^2
=q_{\rm slow}^{h,s}(\eta_v)
=\frac1{16}\sum_{\beta=1}^{16}
\|D_{s,v_\beta}\eta_v\|^2.
}
\tag{41}
$$

The two blocks and the relative center give the canonical decomposition of this nonnegative form. Thus one selected charge suffices after physical Gauss has been established for the coefficient. No assertion of a common modified fast kernel for all sixteen charges is involved in (41). Equations (38) and (41) prove (3).

The calculations first hold for smooth physical vectors supported inside the buffered channel. The coefficient identity (36), its bounded rows and (38) show that the extraction map is bounded from the actual physical form norm into the ordinary canonical slow graph norm. It therefore extends by closure. The buffer between the support of the scalar active-spinor multiplier and the domain of the Slater graph allows zero extension of the coefficient in the slow coordinate; no hard boundary derivative is added. This proves the stated form-domain assertion as well as the weak identity. The norm identity $\|\eta_v\|^2=\|u\|^2-\|w_v\|^2$ and accepted capture prove (4).

## Actual row and remaining scale

Let $\psi_{\alpha,g}$ be an actual scalar quadratic observation row refined by the accepted exact spinor frame. Write

$$
M_{\rm row}=\sum_\alpha\int\|\psi_{\alpha,g}\|^2\,dg,
\qquad
Q_{\rm row}=\sum_\alpha\int q_{\rm phys}(\psi_{\alpha,g})\,dg.
\tag{42}
$$

The constants above are uniform in every retained label at fixed $a$, so

$$
\sum_\alpha\int q_{\rm slow}^{h,s}(\eta_{\alpha,g})\,dg
\le C_a\bigl(Q_{\rm row}+N^{-2}M_{\rm row}\bigr),
\tag{43}
$$

$$
\sum_\alpha\int\|\eta_{\alpha,g}\|^2\,dg
\ge(1-C_aN^{-1/2})M_{\rm row}
-C_a\lambda^{-1}Q_{\rm row}.
\tag{44}
$$

All scalar-frame derivatives belong to $Q_{\rm row}$; the new vacuum derivative calculation holds $g$ fixed. In particular, it does not substitute a pointwise varying spinor $v(b)$ without differentiating it. When the input is a spectral projection image, the spectral part of $Q_{\rm row}$ keeps the operator norm of the whole actual observation row, as in the accepted scalar-image estimates.

Equations (43)–(44) give retained ordinary physical coefficients with canonical energy tending to zero whenever the actual row energy does. They do not yet place those coefficients in the original finite-mass window. The remaining task at that scale is to improve or structurally cancel the complete $N^{-2}$ remainder and Berry contribution, including their coupling to the graph Spin rotation. The physical extraction map in this note still uses the modified selected vacuum and the actual graph rotation; it does not replace the accepted capture projector by the old unrotated averaged or selected projector.

## Fifty-second-batch continuation

The [complete projected-connection calculation](core-quadratic-projected-connection.md) proves commuting-locus cancellation of the coupled Berry, full Gauss/density, shear, graph Spin and quadratic-curvature coefficient. An explicit Pauli family has nonzero linear-curvature coefficient $4\ell e/R^2+O_R(\ell e^3)$ along a residual Gauss orbit. It rules out stronger unweighted coefficient estimates, while leaving physical Gauss and finite-rank potential absorption available. The actual differential and complementary returns remain, so the canonical $N^{-2}$ error here is unchanged. Separately, [actual shrinking capture](core-quadratic-shrinking-capture.md) extends norm capture to $a\gg h^{3/688}$ without asserting a uniform canonical slow-transfer bound.
