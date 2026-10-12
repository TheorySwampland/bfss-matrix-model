# Ordered line remainder row

## Result

Contraction with the exact fast Gaussian improves the selected-charge remainder from the whole-state radius decay $B^{-1/2}$ to a row with an order-zero coefficient of order $B^{-1}$ and a slow derivative coefficient of order $B^{-3/2}$. The exact diagonal, including its Berry term, vanishes on every commuting slow background. A quantitative commuting approximation then bounds that diagonal by internal curvature and gives stronger weighted integrability without a radius moment of the retained coefficient.

This statement uses one binary ordered cut in a fixed spatial axis. It applies to the first-root charts of [First block line projection](block-line-projection.md). It does not construct a simultaneous fast line for a multi-axis terminal tree.

Write $e$ for the slice axis, $g$ for its ordered spectral gap, $b$ for the block-diagonal tuple, and

$$
B=\|b\|_{\rm HS},
\qquad n=8\dim_{\mathbb R}\mathfrak n,
\qquad d_0=9\dim_{\mathbb R}\mathfrak k_0,
\qquad \rho=1+B/g.
\tag{1}
$$

Let $J(b)\eta=\chi(b)\eta$ be the even, neutral, gauge-equivariant fast section with the homogeneous phase constructed in [Ordered line connection](block-line-connection.md). The exact binary sliced charge is

$$
D_v=E_v+D^s_v+\mathcal R_v,
\qquad
\mathcal R_v=\mathcal B_2+\sum_{\mu\perp e}C_\mu p_{b_\mu}+\mathcal C_3.
\tag{2}
$$

The slow derivative index is $\mu=(r,q)$, with $r\ne e$ and $q$ an orthonormal block-diagonal color. The coefficients and conventions are precisely those in [the exact remainder](block-line-projection.md#charge-remainder). Then

$$
\boxed{
\|J^*\mathcal R_vu\|_s
\le a_0(b)\|u\|_f+a_1(b)\|\nabla_{b_\perp}u\|_f,
\quad
\begin{aligned}
a_0&=\frac{C(n\rho^2+N^{5/2})}{g},\\
a_1&=\frac{C\sqrt{Nn}\rho}{g^{3/2}}.
\end{aligned}
}
\tag{3}
$$

This is a fiber estimate for an arbitrary fast vector and its indicated slow derivatives. No projection, small fast occupation, or derivative of $\chi$ is assumed for that vector. On a first-root chart, $g\ge B/(16N^{3/2})$, so

$$
\boxed{
a_0\le CN^{13/2}/B,
\qquad a_1\le CN^{21/4}/B^{3/2}.
}
\tag{4}
$$

The diagonal derivative term vanishes exactly, even when it differentiates the section:

$$
J^*\sum_{\mu\perp e}C_\mu p_{b_\mu}J=0.
\tag{5}
$$

Put $A=-i\langle\chi,d\chi\rangle_f$ and retain the exact compressed charge,

$$
D_{{\rm eff},v}=J^*D_vJ=D^s_v+W_v,
\qquad
W_v=c_v(A)+V_v,
\qquad V_v=J^*(\mathcal B_2+\mathcal C_3)J.
\tag{6}
$$

Both $A$ and $V_v$ vanish on every commuting block tuple $b$, including non-scalar tuples within each child. For arbitrary $b$, define

$$
\delta_b^2=\sum_{i<j}\|[b_i,b_j]\|_{\rm HS}^2.
\tag{7}
$$

Then the following pointwise curvature bound holds with absolute constants:

$$
\boxed{
\|W_v(b)\|
\le\frac{CN^{3/2}\sqrt{\delta_b}}{g^2}
\left(n^{3/2}\rho^{10}
+N^{5/2}\sqrt n\rho^3+N^{5/2}\right).
}
\tag{8}
$$

In particular, on the first-root charts,

$$
\boxed{\ \|W_v(b)\|\le
CN^{45/2}\frac{\sqrt{\delta_b}}{B^2}.\ }
\tag{9}
$$

This proves a square-root curvature estimate. It does not assert the stronger linear estimate $\delta_b/B^3$. The exponents in (8)--(9) are deliberately conservative polynomial bounds.

## Exact coefficient

The quadratic term is

$$
\mathcal B_2
=-\sum_{i<j}\theta_s(\gamma^{ij}v)\mathbin{\cdot}[t_i,t_j].
\tag{10}
$$

With $w_A=-K_e^{-1}n_A$ and $K_i=\operatorname{ad}(b_i)|_{\mathfrak n}$, the derivative term is

$$
\sum_{\mu\perp e}C_\mu p_{b_\mu}
=-\sum_{A,r\ne e}\theta_f^A(\gamma^ev)
\langle[w_A,t_r],p_{b_r}\rangle.
\tag{11}
$$

Each $C_\mu$ is a real linear fast Clifford multiplier, odd in fast fermion parity and linear in $t$. Its background coefficient depends only on $b_e$. In particular, $\partial_{b_r^q}C_{r,q}=0$ for $r\ne e$, so this derivative term is formally symmetric as written; no hidden divergence term occurs in its adjoint.

The density and orbit spin combine into the Hermitian pure degree-three multiplier

$$
\mathcal C_3=\frac12\sum_A
\{\theta_f^A(\gamma^ev),G(w_A)\},
\qquad
G(w)=-\frac i2\theta^t\operatorname{ad}(w)\theta.
\tag{12}
$$

For a binary split, $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$. Thus $G(w_A)$ contains one fast and one slow fermion, and $\mathcal C_3$ contains two fast fermions and one slow fermion. The $t p_t$ remainder is absent. The established estimates are

$$
\|\mathcal B_2(t)\|\le C|t|^2,
\qquad
\|\mathcal C_3(b)\|\le CN^{5/2}/g,
\qquad
\sum_{\mu\perp e}C_\mu(t)^2
\le\frac{CN|t|^2}{g^2}I.
\tag{13}
$$

The last inequality follows from the trace-normalized adjoint Casimir and the Clifford relation, as in the proof of the whole-state remainder estimate. Internal curvature $[b_i,b_j]$ belongs entirely to $D^s_v$. It is not an omitted term in (2).

## Gaussian row

The proved fast moments give

$$
\||t|\chi\|\le C\sqrt n\rho/\sqrt g,
\qquad
\||t|^2\chi\|\le Cn\rho^2/g.
\tag{14}
$$

The adjoint column $(\mathcal B_2+\mathcal C_3)J$ therefore has norm at most $a_0$. For the derivative row, (13)--(14) imply

$$
\sum_{\mu\perp e}\|C_\mu\chi\|^2
\le\frac{CN}{g^2}\||t|\chi\|^2
\le\frac{CNn\rho^2}{g^3}.
\tag{15}
$$

Cauchy--Schwarz over the slow derivative index proves (3). In this direct row estimate all slow derivatives stay on $u$. Derivatives of the section are unnecessary.

The fast parity also proves (5): $\chi$ and every parameter derivative of $\chi$ are even, while $C_\mu$ is odd. Therefore both $\langle\chi,C_\mu\chi\rangle_f$ and $\langle\chi,C_\mu\partial_\mu\chi\rangle_f$ vanish. The sign of $c_v(A)$ in (6) is positive because $-i\langle\chi,\partial\chi\rangle_f=A$.

## Adjoint column

There is a useful form-dual version that explicitly differentiates a slow test vector. Put $u_\mu=(1-P)\partial_\mu\chi$ and $\nabla^A_\mu=p_{b_\mu}+A_\mu$. On a compact slow core,

$$
\mathcal R_vJ\eta
=(\mathcal B_2+\mathcal C_3)\chi\eta
+\sum_{\mu\perp e}C_\mu\chi\nabla^A_\mu\eta
-i\sum_{\mu\perp e}C_\mu u_\mu\eta.
\tag{16}
$$

Since $\mathcal R_v$ is symmetric, this is exactly the column adjoint to the row in (3). The last term uses only the phase-independent normal derivative of the line. The moment derivative estimate yields

$$
\||t|u_\mu\|
\le Cn\rho^4/g^{3/2}.
\tag{17}
$$

Applying the row inequality in (13) to the vector family $u_\mu$ gives

$$
\boxed{
\|\mathcal R_vJ\eta\|_f
\le a_1|\nabla^A_{b_\perp}\eta|
+(a_0+a_2)|\eta|,
\qquad
a_2=\frac{Cn\sqrt{Nd_0}\rho^4}{g^{5/2}}.
}
\tag{18}
$$

The static part in (16) has even fast parity, and its derivative and normal-connection parts have odd fast parity. In particular the latter cannot contribute to the diagonal multiplier in (6).

At a first-root scale $a_2\le CN^{53/4}B^{-5/2}$. The Berry term in $\nabla^A$ is controlled separately by $|A|\le CN^{14}/B$. If a test coefficient is supported in $B\ge R/2$, the canonical weighted kinetic estimate gives the conservative graph bound

$$
\|\mathcal R_vJ\eta\|
\le C N^{21/4}R^{-3/2}q_s(\eta)^{1/2}
+C\left(N^{13/2}R^{-1}
+N^{77/4}R^{-5/2}\right)\|\eta\|.
\tag{19}
$$

Here $q_s$ is the average of all sixteen slow charge squares. For an ordinary physical slow coefficient it also equals the square of any selected unit-spinor slow charge. The kinetic estimate drops the nonnegative slow quartic term and bounds the slow Yukawa term by $C_NB$; it does not assume a finite unweighted kinetic moment. On a general kinematic test vector, one selected slow charge alone is not substituted for $q_s$.

## Commuting cancellation

Suppose all $b_i$ commute. Simultaneously diagonalize them inside the two original blocks. The fast line is the product of the standard cross-root vacua, expressed in the exact $e$ slice. On each real two-dimensional root plane its position covariance is a symmetric spatial matrix times the color identity. Therefore

$$
\langle\chi,[t_i,t_j]\chi\rangle_f=0,
\qquad J^*\mathcal B_2J=0.
\tag{20}
$$

For clarity, the remaining spin contraction can be written directly. Let $q$ be a slow color and let $a=\gamma^ev$. Expanding the mixed gauge generator gives

$$
G(w)=i\sum_{q,B,\mu}
\theta_f^{B\mu}(K_qw)_B\theta_s^{q\mu}.
\tag{21}
$$

Consequently the coefficient of $\theta_s^{q\mu}$ in $J^*\mathcal C_3J$ is

$$
\frac i2\sum_{A,B,\nu}a_\nu(K_qw_A)_B
\langle\chi,[\theta_f^{A\nu},\theta_f^{B\mu}]\chi\rangle_f.
\tag{22}
$$

For commuting $b$, the skew fermion covariance is block diagonal over root planes, with color factor their orthogonal complex structure $J_\lambda$ and spin factor determined by $\lambda/|\lambda|$. Also $K_e=\lambda_eJ_\lambda$ on each plane. Thus contraction of $K_e^{-1}$ with the color factor of the covariance is a scalar multiple of the identity on that plane. Only diagonal root-plane blocks of the real skew matrix $K_q$ remain in (22), and each has trace zero. This proves

$$
J^*\mathcal C_3J=0.
\tag{23}
$$

No assumption that $q$ is a scalar center is used; an off-diagonal internal color only mixes distinct root planes and has no diagonal contribution to the trace.

The Berry cancellation also holds in every ambient slow direction, not only along the commuting locus. At a diagonal commuting background, the center homotopy defining $\chi$ stays diagonal. On that Cartan slice its transported section coincides with the standard product pair section, which has zero Berry form: the spin ground line has the rotation-equivariant flat phase and the slice Gaussian is normalized real and positive. Hence $A$ vanishes on Cartan directions. The maximal internal diagonal torus fixes the background and the section. Equivariance makes $A_b$ an invariant real covector under that torus, so it annihilates all nonzero-weight, off-Cartan directions. Therefore

$$
\boxed{\ A_b=0,\qquad V_v(b)=0,\qquad W_v(b)=0
\quad\text{whenever }[b_i,b_j]=0\text{ for all }i,j.\ }
\tag{24}
$$

This argument also covers repeated internal joint centers: a maximal diagonal torus still fixes the background, and the ordered cross-block gaps remain nonzero.

## Noncommuting example

The diagonal does not vanish identically. An exact $2+1$ example also displays a component that no Berry phase can cancel. Take

$$
b_9=R\operatorname{diag}(1/3,1/3,-2/3),
\qquad b_1=a\operatorname{diag}(\sigma_1,0),
\qquad b_2=a\operatorname{diag}(\sigma_2,0),
\qquad R>0,
\tag{24a}
$$

with all other $b_i=0$. Choose $\gamma^8v=v$ and a compatible transverse Spin(7) frame whose three-form is

$$
\varphi=123+145+167+246-257-347-356,
\qquad
-\langle\gamma^a\gamma^9v,\gamma^{ij}v\rangle
=\varphi_{aij}.
\tag{24b}
$$

Here a word such as $123$ denotes the corresponding oriented coordinate three-form. Put $h_3=\gamma^3\gamma^9v$ and $q_3=\operatorname{diag}(\sigma_3/\sqrt2,0)$, a unit slow color. The coefficient of $\theta_s^{q_3}(h_3)$ in $V_v$ is exactly

$$
\boxed{
\sqrt2\left[
\frac1R-\frac1{\sqrt{R^2+4a^2}}
+\frac{2a^2}{R(R^2+2a^2)}\right]
=\frac{4\sqrt2a^2}{R^3}+O(a^4/R^5).
}
\tag{24c}
$$

It is strictly positive for $a\ne0$. Since $h_3$ is perpendicular to every kinetic spinor $\gamma^iv$, the Berry multiplier $c_v(A)$ has zero component in this direction. Thus the same nonzero component occurs in $W_v$.

Here is a finite-matrix calculation of (24c). On the complex cross-block color space, $K_9=-iR$, $K_1=-ia\sigma_1$, and $K_2=-ia\sigma_2$. The seven-component potential matrix is $M=-i(RI+a\sigma_1J_1+a\sigma_2J_2)$, where $(J_i)_{aj}=\varphi_{aij}$. On spatial indices $U=(4,5,6,7)$, let $Z=J_1J_2$. Then

$$
J_1^2=J_2^2=-I,
\qquad J_1J_2=-J_2J_1,
\qquad Z_{47}=Z_{56}=-1.
\tag{24d}
$$

The Hermitian involution $T=i\sigma_3\otimes Z$ gives

$$
M^*M=(R^2+2a^2)I-2a^2T,
\qquad
C_U=\frac14\left[
(R^{-1}+\omega^{-1})I
+(R^{-1}-\omega^{-1})T\right],
\quad \omega=\sqrt{R^2+4a^2}.
\tag{24e}
$$

The kinetic matrix on $U$ is the identity, so $C_U$ is its position covariance. In particular $C_{47}=C_{56}=-(i\sigma_3/4)(R^{-1}-\omega^{-1})$. With $K_{q_3}=-i\sigma_3/\sqrt2$, both real color traces $\operatorname{Tr}_{\mathbb R}(K_{q_3}C_{47})$ and $\operatorname{Tr}_{\mathbb R}(K_{q_3}C_{56})$ equal $-(R^{-1}-\omega^{-1})/\sqrt2$. The coefficients $\varphi_{347}=\varphi_{356}=-1$ therefore give the quadratic contribution $\sqrt2(R^{-1}-\omega^{-1})$ in (24c).

For the remaining spatial indices $(1,2,3)$, write

$$
M=-i\mathsf N,
\qquad
\mathsf N=
\begin{pmatrix}
R&0&a\sigma_2\\
0&R&-a\sigma_1\\
-a\sigma_2&a\sigma_1&R
\end{pmatrix},
\qquad d=\sqrt{R^2+2a^2}.
\tag{24f}
$$

The exact missing momentum gives kinetic matrix $G=I+R^{-2}T_0^*T_0$, where $T_0=(a\sigma_1,a\sigma_2,0)$. The Gaussian precision $\mathsf W=\operatorname{diag}(R,R,d)$ obeys $\mathsf W G\mathsf W=\mathsf N^*\mathsf N$. Hence $C_{12}=0$, so there is no further quadratic contribution in direction $h_3$. Since $K_8=0$, the gauge-momentum identity cancels the scalar momentum-position cross terms, and this Gaussian is real.

Let $\Omega=-i\langle[\theta_f,\theta_f]\rangle$ be the pure fermion covariance. For a charge written as $\theta_f\cdot(\mathsf A p+\mathsf B t)$ and a real Gaussian of precision $\mathsf W$, its vacuum equation gives the Ward identity $\Omega\mathsf B=-\mathsf A\mathsf W$. The coefficient of $p$ in fast spin direction $f_9=\gamma^9v$ is $-T_0/R$. Thus

$$
\Omega_{f_9,h_3}
=\frac{T_0}{R}\mathsf W\,i\mathsf N^{-1}e_3
=\frac{2a^2}{d^2}\sigma_3,
\qquad
\mathsf N^{-1}e_3
=\frac1{d^2}(-a\sigma_2,a\sigma_1,R)^t.
\tag{24g}
$$

Using (22), the cubic contribution is

$$
\frac12\operatorname{Tr}_{\mathbb R}
\bigl(K_{q_3}K_9^{-1}\Omega_{f_9,h_3}\bigr)
=\frac{\sqrt2}{R}\frac{2a^2}{R^2+2a^2},
\tag{24h}
$$

which completes the calculation. The small-$a/R$ behavior is consistent with a possible linear-curvature improvement, but this example does not prove such an estimate on arbitrary backgrounds.

## Diagonal derivative

Keep a positive local lower gap $g$ fixed when differentiating. Since the phase cancels from a diagonal expectation, only $(1-P)\partial_h\chi$ is needed. The proved estimates imply

$$
\begin{aligned}
\|\partial_h(J^*\mathcal B_2J)\|
&\le\frac{Cn^{3/2}\rho^5}{g^2}|h|,\\
\|\partial_h(J^*\mathcal C_3J)\|
&\le\frac{CN^{5/2}(1+\sqrt n\rho^3)}{g^2}|h|.
\end{aligned}
\tag{25}
$$

For the first line use $\|(1-P)\partial_h\chi\|\le C\sqrt n\rho^3|h|/g$ and $\|\mathcal B_2\chi\|\le Cn\rho^2/g$. For the second, the same section bound handles the two differentiated sections, while differentiating $w_A=-K_e^{-1}n_A$ in (12) gives $\|\partial_h\mathcal C_3\|\le CN^{5/2}|h|/g^2$ by the same Casimir row-column estimate as for $\mathcal C_3$.

The Berry derivative is a real covector and satisfies $|\partial_hA|\le Cn^{3/2}\rho^{10}|h|/g^2$. Clifford multiplication does not introduce the number of slow directions. Combining these facts proves

$$
\boxed{
\|\partial_hW_v\|
\le\frac C{g^2}
\left(n^{3/2}\rho^{10}
+N^{5/2}\sqrt n\rho^3+N^{5/2}\right)|h|.
}
\tag{26}
$$

The corresponding undifferentiated bound is $\|W_v\|\le C(n\rho^7+N^{5/2})/g$. In particular (26) is at most $CN^{21}|h|/B^2$ on a first-root chart.

## Commuting approximation

The deterministic pinching estimates in [Spectral tree localization](tree-localization.md) supply the following finite-rank fact. Starting with any prescribed block partition and any Hermitian tuple $b$, there is a commuting tuple $c$ in the same original block algebra such that

$$
\boxed{
\|b-c\|_{\rm HS}\le CN^{3/2}\sqrt{\delta_b},
\qquad \|c\|_{\rm HS}\le\|b\|_{\rm HS}.
}
\tag{27}
$$

If $\delta_b=0$, take $c=b$. Otherwise run the nine deterministic spectral pinching stages inside the original blocks with the fixed scale $s_0=16\sqrt{\delta_b}$. The required pinching gate is exactly $\delta_b\le s_0^2/256$. The final leaf centers commute. The two orthogonal contributions to their distance from $b$ are the retained internal radii and the removed off-block tuple, bounded by

$$
\|b-c\|^2
\le9N^3s_0^2+36\delta_b^2/s_0^2
\le CN^3\delta_b.
\tag{28}
$$

Only the deterministic pinching and radius estimates are used here. No homogeneous cutoff, exterior-radius relation, or proper-partition conclusion is required. A terminal single leaf is allowed. Pinching and replacing a block by its scalar center are orthogonal contractions in the trace metric, proving the norm assertion in (27).

Let $\epsilon_0=CN^{3/2}\sqrt{\delta_b}$ be the bound in (27). If $\epsilon_0\le g/4$, the straight segment from $b$ to $c$ keeps the cross-block spectral gap at least $g/2$ and its norm at most $B$. Indeed each endpoint block eigenvalue changes by at most $\|b-c\|_{\rm HS}$, and a cross-block difference changes by at most twice that amount. By (24), $W_v(c)=0$. Integrating (26) along this ordered segment proves (8), with an absolute change of constant for $g/2$ and $2\rho$.

If $\epsilon_0>g/4$, the bound $\sqrt{\delta_b}\ge cg/N^{3/2}$ and the undifferentiated bound after (26) imply the same result. Thus (8) holds on the entire ordered background domain. Substituting $g\ge B/(16N^{3/2})$, $\rho\le CN^{3/2}$, and $n\le8N^2$ proves (9).

## Actual weighted row

For the actual first-root vectors, $t\le2$ and $r^2=B^2+t^2$ with $r\ge R\ge4$, so $B\ge R/2$ and $r\asymp B$. Slow derivatives in (3) are perpendicular to the slicing axis. They receive no half-density derivative and are controlled by the corresponding physical Cartesian gradients. The proved weighted physical estimate therefore gives

$$
\boxed{
\sum_\alpha\|J_\alpha^*\mathcal R_{v_\alpha}u_\alpha\|^2
\le C\left[
\frac{N^{13}M}{R^2}
+N^{21/2}\left\{\frac Q{R^3}
+\left(\frac{C_N}{R^2}+\frac1{R^5}\right)M\right\}
\right].
}
\tag{29}
$$

For the derivative term, multiply the weighted gradient estimate with weight $r^{-2}$ by the additional bound $r^{-1}\le R^{-1}$. This is an estimate on the actual state, without a new kinetic or radius moment. In particular the leading row norm is $O(N^{13/2}/R)$ at bounded total norm and the low-energy scale.

Keeping one power of $B$ instead gives

$$
\left(\sum_\alpha\|B J_\alpha^*\mathcal R_{v_\alpha}u_\alpha\|^2\right)^{1/2}
\le C\left[
N^{13/2}\sqrt M
+N^{21/4}\sqrt{Q/R+(C_N+R^{-3})M}
\right].
\tag{30}
$$

For a fast complement $w=(1-P)u$ with the proved finite quantities $\int B\|w\|_f^2$ and $\|\nabla_bw\|^2$, (4) directly yields a finite $B^{3/2}$-weighted row. Its combination with the normal slow-line derivative is recorded in [Block complement moment](block-complement-moment.md).

## Curvature source

The pointwise estimate (9) has a useful consequence for the actual retained coefficient $\eta=J^*u$. Since $\delta_b$ depends only on $b$, fiber contraction cannot increase its weighted expectation. Moreover,

$$
\delta_b\le\delta(X)+C|t|^2
\tag{31}
$$

by taking the block-diagonal component of the full commutator. The physical weighted estimate with weight $r^{-1}$ and the measured off-block moment therefore give

$$
\mathcal V_1
:=\sum_\alpha\int\frac{\delta_{b,\alpha}^2}{B}\|\eta_\alpha(b)\|^2\,db
\le C\left\{\frac Q R+C_NM+\frac M{R^3}
+\frac{\mathcal T_2}R\right\}.
\tag{32}
$$

Here $\mathcal T_2$ is the established second moment of the actual off-block coordinates; $|t|^4\le4|t|^2$ on their cutoff support. No commutator moment of a hypothetical Gaussian lift is substituted for the actual state.

Let $\widehat M=\sum_\alpha\|\eta_\alpha\|^2$. Cauchy--Schwarz gives

$$
\boxed{
\left(\sum_\alpha\|B^{7/4}W_{v_\alpha}\eta_\alpha\|^2\right)^{1/2}
\le CN^{45/2}\mathcal V_1^{1/4}\widehat M^{1/4}.
}
\tag{33}
$$

Indeed the squared left side is bounded by $CN^{45}\int\delta_bB^{-1/2}\|\eta\|^2$, and this integral is at most $\mathcal V_1^{1/2}\widehat M^{1/2}$. The $B^{3/2}$-weighted source is consequently finite as well, with an additional factor $CR^{-1/4}$ in (33). This conclusion does not presume a positive radius moment of $\eta$.

The row and curvature estimates remove the intrinsic remainder and diagonal-connection obstacles to a three-halves-weighted channel source. The scalar geometric localization commutator remains a separate source and is not covered by these estimates. No eigenstate retention or positive point-spectrum conclusion is asserted.
