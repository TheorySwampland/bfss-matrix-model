# Binary on-shell tail derivative

Date: 2026-10-16. Batch: 048. Status: an exact energy-derivative identity for the actual free binary roots on a fixed strictly open window, its extension to all ordered retained insertions, a finite boost-derivative extension of the actual filtered source construction, and a captured-source time-graph commutator proved by exact momentum conjugation. The identity avoids division by a child-level spacing. Its application to the complete Cook comparison still requires identifying that comparison with the stated stationary radial amplitude; the alternative time-graph route still requires a wave-operator graph bound. No sharp-energy detector comparison or global radiation conclusion is asserted. The unit [ENTRY](../ENTRY.md) was reread in full.

The input is the exact child operator in [binary Hamiltonian intertwining](binary-hamiltonian-intertwining.md), the actual filtered source maps in [binary Sylvester locality](binary-sylvester-locality.md), and their [fifth-order extension](binary-fifth-order-comparison.md). The first-time-moment issue is stated in [sharp-energy capture](sharp-energy-capture-obstruction.md#cook-time-moment). The calculation below addresses a stationary on-shell cancellation, rather than treating every retained source as spectrally separated.

## Exact channel window

In one of the existing fixed outer-velocity patches, choose a longitudinal coordinate $r$ and transverse momentum $\eta$. On fixed left and right spectral windows use the exact operator

$$
B_h=A_h+\frac12|\eta|^2,
\qquad K_h=\frac12p_r^2+B_h.
\tag{1}
$$

The child operator $A_h$, its Clifford multiplicity and the ordinary-type coupling are retained. The transverse notation can be interpreted by partial Fourier transformation. The window projection is fixed while $E$ varies in a bounded interval $I$. Require a strict margin

$$
E-B_h\ge\delta I,
\qquad k_h(E)=\sqrt{2(E-B_h)}\ge\kappa I,
\qquad \kappa=\sqrt{2\delta}>0.
\tag{2}
$$

This can be imposed on the chosen captured child and outer-momentum rectangle by placing the rectangle strictly inside the propagating region. It is not a projection that discards the physical closed complement: its influence must remain in the reconstructed interaction below. A finite velocity-patch calculation is subsequently restored in the existing physical covariant convention; a single Cartesian patch need not itself preserve the ordinary type.

Both normal signs can be kept by using

$$
D_h(E)=\begin{pmatrix}k_h(E)&0\\0&-k_h(E)\end{pmatrix},
\qquad \partial_ED_h=D_h^{-1},
\qquad \|D_h^{-1}\|\le\kappa^{-1}.
\tag{3}
$$

The same discussion applies to different fixed left and right windows. No lower bound on a nonzero difference of child eigenvalues is assumed.

For example, on two spectral components with transverse energies included in $b_j,b_k$,

$$
k_j=\sqrt{2(E-b_j)},\qquad
\partial_E(k_j-k_k)=-\frac{k_j-k_k}{k_jk_k}.
\tag{4}
$$

At $b_j=b_k$, both the phase difference and its energy derivative vanish. For opposite normal signs the denominator acquires the corresponding sign; using $D_h$ in (3) handles it without a separate convention.

## Tail identity

Let $V_h(E,r)$ be a bounded operator on the fixed channel window for $r\ge R\ge1$, differentiable in $E,r$, and suppose, uniformly on $I$,

$$
\begin{aligned}
\|V_h(E,r)\|&\le C_0h^m r^{-2},\\
\|\partial_rV_h(E,r)\|&\le C_1h^m r^{-3},\\
\|\partial_EV_h(E,r)\|&\le C_Eh^m r^{-2},
\qquad m\ge2.
\end{aligned}
\tag{5}
$$

These are hypotheses on the complete stationary radial amplitude, not conclusions inferred from a time-decay norm alone. Put

$$
U_E(r)=e^{-irD_h(E)/h},\qquad
W_h(E,r)=D_h(E)^{-1}V_h(E,r)D_h(E)^{-1},
\tag{6}
$$

and define the absolutely convergent first retained insertion

$$
\mathcal T_h(E)=\frac1h\int_R^\infty
U_E(r)V_h(E,r)U_E(r)^*\,dr.
\tag{7}
$$

Then $\mathcal T_h$ is norm $C^1$, with the exact identity

$$
\boxed{
\begin{aligned}
\partial_E\mathcal T_h(E)
={}&\frac Rh U_E(R)W_h(E,R)U_E(R)^*\\
&+\frac1h\int_R^\infty U_E(r)
\left[\partial_EV_h(E,r)+\partial_r\bigl(rW_h(E,r)\bigr)\right]
U_E(r)^*\,dr.
\end{aligned}}
\tag{8}
$$

In particular,

$$
\boxed{
\|\partial_E\mathcal T_h(E)\|
\le \frac{h^{m-1}}R
\left[C_E+\kappa^{-2}(2C_0+C_1)\right].}
\tag{9}
$$

The proof uses the operator identity

$$
[D_h^{-1},V_h]=-D_h^{-1}[D_h,V_h]D_h^{-1}.
\tag{10}
$$

If $A_h(E,r)=U_E(r)V_h(E,r)U_E(r)^*$, differentiating its phases and using (10) gives

$$
\partial_EA_h
=U_E\left[\partial_EV_h+\partial_r(rW_h)\right]U_E^*
-\partial_r\left(rU_EW_hU_E^*\right).
\tag{11}
$$

Integration on a finite interval proves (8) with both endpoints. The upper endpoint tends to zero because $r\|W_h(r)\|=O(h^m/r)$. The remaining integrals converge uniformly by (5), which also justifies norm differentiability. There is no use of a scalar inverse of $k_j-k_k$.

On an exactly diagonal, energy-independent component the left side of (8) is zero. Its displayed boundary and radial-derivative terms cancel exactly. Thus (8) does not assign an artificial oscillatory gain to the same-channel term. A direct velocity calculation gives the same distinction: for a fixed $r^{-2}$ amplitude,

$$
\frac1h\int_0^\infty h^2B(R+vt)\,dt
=\frac hv\int_R^\infty B(r)\,dr.
\tag{12}
$$

Its $v$ derivative is bounded for $v\ge v_*>0$; differentiating the transported amplitude gives $tB'(R+vt)=O(t(R+vt)^{-3})$, which is integrable. No positive spectral gap in that same channel is involved.

## Ordered history

The identity survives time ordering. Let $Z_E(b,a)$ be the exact bounded evolution on $R\le a\le b$ defined by

$$
\partial_bZ_E(b,a)=-\frac ih A_h(E,b)Z_E(b,a),
\qquad Z_E(a,a)=I.
\tag{13}
$$

Self-adjointness of $V_h$ is unnecessary. The actual retained source maps need not be self-adjoint, and the norm estimate

$$
\|Z_E(b,a)\|\le
\exp\left(\frac1h\int_a^b\|V_h(E,r)\|\,dr\right)
\tag{14}
$$

is sufficient. Define

$$
\begin{aligned}
F_h(E,r)&=rU_E(r)W_h(E,r)U_E(r)^*,\\
Q_h(E,r)&=U_E(r)
\left[\partial_EV_h+\partial_r(rW_h)\right]U_E(r)^*.
\end{aligned}
\tag{15}
$$

Equation (11) says $\partial_EA_h=Q_h-\partial_rF_h$. Duhamel differentiation and one integration by parts now give

$$
\boxed{
\begin{aligned}
\partial_EZ_E(b,a)
={}&\frac ih\left[F_h(E,b)Z_E(b,a)-Z_E(b,a)F_h(E,a)\right]\\
&-\frac ih\int_a^b Z_E(b,r)
\left[Q_h(E,r)+\frac ih[A_h(E,r),F_h(E,r)]\right]
Z_E(r,a)\,dr.
\end{aligned}}
\tag{16}
$$

Indeed, differentiating $Z_E(b,r)F_h(E,r)Z_E(r,a)$ produces the extra commutator in (16). Dropping it would delete the boundaries between ordered insertions. Formula (16) retains every insertion represented by (13), including interference between them.

The limit $Z_E(\infty,R)$ exists in norm. Equations (5), (14) and (16) prove

$$
\boxed{
\|\partial_EZ_E(\infty,R)\|
\le C e^{C h^{m-1}/R}
\left(\frac{h^{m-1}}R+\frac{h^{2m-2}}{R^2}\right).}
\tag{17}
$$

The second term comes from $[A_h,F_h]=O(h^{2m}r^{-3})$. In particular a retained interaction of grade $h^2r^{-2}$ has an $O(h/R)$ derivative after all its ordered insertions are included. Neither a logarithmic first-time-moment bound nor a child-spacing inverse appears.

There is also a small-error version. Suppose $V_h,\widetilde V_h$ both satisfy (5) at grade $m=2$, and their difference, its radial derivative and its energy derivative satisfy (5) at a grade $m=N\ge2$. The same-root evolutions then obey

$$
\boxed{
\|Z_E(\infty,R)-\widetilde Z_E(\infty,R)\|
+\|\partial_E(Z_E(\infty,R)-\widetilde Z_E(\infty,R))\|
\le C e^{Ch/R}\frac{h^{N-1}}R.}
\tag{18}
$$

For the derivative, subtract (16). The direct differences of $F_h,Q_h$ have grade $h^N$; every remaining difference contains one Duhamel difference of the evolutions or one grade-$h^N$ factor in the commutator. Their radial integrals have orders $h^{N-1}/R$ and $h^N/R^2$. This proves (18). It is a bound for a difference, rather than subtraction of two unrelated $O(1)$ derivative estimates.

## Actual boost derivative

Here is a finite derivative extension for the actual inputs. Work uniformly over a compact interval of the already sufficiently large velocities, choosing all child and fluctuation-momentum plateaux with common positive margins. Use intrinsic physical coordinates at a fixed center $y$ before evaluating a moving line $y_0+vt$. Write the actual transported blocks as

$$
\widehat H^v=
\begin{pmatrix}K+\mathsf E^v&(\mathsf C^v)^*\\
\mathsf C^v&\mathsf D^v\end{pmatrix},
\qquad \mathsf D^v\ge cR_y,
\qquad N_v=\widehat H^v+c_*\ge1.
\tag{19}
$$

For each of the finitely many external derivatives used in the source recursion, the same contracted-form argument gives

$$
\begin{aligned}
\|(K+1)^{-1/2}\partial_v\partial_y^j\mathsf E^v(K+1)^{-1/2}\|
&\le C_jh^2R_y^{-2-j},\\
\|(\mathsf D^v)^{-1/2}\partial_v\partial_y^j\mathsf C^v(K+1)^{-1/2}\|
&\le C_jhR_y^{-1-j},\\
\|N_v^{-1/2}(\partial_v\widehat H^v)N_v^{-1/2}\|
&\le C.
\end{aligned}
\tag{20}
$$

To obtain (20), differentiate the complete intrinsic boost and connection, not the separate large terms of a frozen fast operator. The exact boosted kinetic square in [the Hamiltonian construction](binary-hamiltonian-intertwining.md#why-the-ordinary-gap-is-the-wrong-gap) is polynomial of degree at most two in $v$. A $v$ derivative replaces one center momentum or velocity in its contracted coefficients. It does not differentiate the child quartic potential or remove the child-commutator factor of a coefficient which vanishes on the commuting locus. The covariant inclusion $I_y$ at fixed center is independent of $v$. Its time connection is linear in $v\cdot\partial_y$; differentiating the complete intrinsic generator $H^v-ihv\cdot G_y$ retains the same Berry and mixed-residual cancellations. The complementary kinetic/quartic graph bounds the resulting form terms. This proves (20), with the same finite oscillator moments used for the external-center derivatives.

The filtered construction also preserves the grade under this derivative. Its reference operator is $K\oplus\mathsf D^v$. On the stated low-energy plateaux its reference inclusion is $I\phi_i(K)$, independent of $v$, and the reference low-output defect is zero for every $v$. Differentiating the common-form resolvent comparison therefore leaves one actual small block difference: it does not replace that difference by an $O(1)$ term. In particular the filtered inclusion and the low-output remainder retain their respective $O(h/R_y)$ bounds after one $v$ derivative. The actual clamped Sylvester contour has a fixed spectral margin; differentiation inserts the third bound of (20), with no small spectral denominator. Finite product differentiation of the source recursion then yields

$$
\boxed{
\|\partial_v r_i(y,v)\|\le Ch^2R_y^{-2},
\qquad
\|\partial_v\partial_y^j r_i(y,v)\|
\le C_jh^2R_y^{-2-j}.}
\tag{21}
$$

These are derivatives of the intrinsic, filtered retained maps on their fixed input and output windows. They are not bounds for differentiating a fully boosted physical vector: differentiating its scalar phase also produces a position divided by $h$. No $H\partial_vY$ Hilbert-norm estimate is asserted for a Sylvester output.

Along a moving center, the additional derivative is $t\partial_y r_i$. Since $t/R_y$ stays bounded in the captured cone, it has the same $h^2R_y^{-2}$ grade. Derivatives of the source-capture cutoffs have the same bounded ratio $t/R_y$. The assertion is a finite extension on the existing common margins, rather than an infinite iteration on successively shrinking energy windows.

## Actual radial coefficient

Equations (20)--(21) identify a concrete missing derivative input for the actual maps $r_i$. They do not identify those maps, as functions of physical time in moving boxes, with $V_h(E,r)$ in (5).

The relevant $V_h$ must be obtained from the actual stationary retained equation in its complete Cauchy convention, including the closed and high-fast response. For example, if that equation has already been put in the form

$$
\left(\tfrac12p_r^2+B_h-E+\mathcal U_h(E,r)\right)u=0,
\tag{22}
$$

with a local bounded operator-valued radial perturbation, its exact free current coordinates are

$$
c_\pm=\frac12\left(k_h^{1/2}u\pm k_h^{-1/2}p_ru\right),
\qquad
\operatorname{Re}\langle u,p_ru\rangle=\|c_+\|^2-\|c_-\|^2.
\tag{23}
$$

In these coordinates (13) uses the concrete matrix

$$
V_h(E,r)=
\begin{pmatrix}\mathcal B_h&\mathcal B_h\\-\mathcal B_h&-\mathcal B_h\end{pmatrix},
\qquad
\mathcal B_h=k_h^{-1/2}\mathcal U_h(E,r)k_h^{-1/2}.
\tag{24}
$$

Thus both signs and their couplings remain. The normalization derivatives are explicit:

$$
\partial_Ek_h^{-1/2}=-\tfrac12k_h^{-5/2},
\qquad
\|\partial_E\mathcal B_h\|
\le\kappa^{-1}\|\partial_E\mathcal U_h\|
+\kappa^{-3}\|\mathcal U_h\|.
\tag{25}
$$

They lose no power of $h$ or $r$ on (2). The positive-root sum used in a normal-root Sylvester equation is also bounded below by $2\kappa$; its differentiated scalar kernel has magnitude $1/[k_jk_k(k_j+k_k)]\le(2\kappa^3)^{-1}$. A root difference is not substituted for that sum.

The actual physical equation can additionally contain metric, mixed-conormal and differential or nonlocal Schur terms. Its complete normal reduction and its finite-order remainder must be carried through before using (24). In particular the available four-weight bound for a global exterior interaction does not, by itself, provide the radial coefficient or the radial derivative in (5). The required identification must establish the complete bounds

$$
\|V_h\|+r\|\partial_rV_h\|+\|\partial_EV_h\|
\le Ch^m r^{-2}
\tag{26}
$$

for the identified radial amplitude, or an integrable variant sufficient for (8) and (16). The energy derivative here includes evaluation at the actual longitudinal roots, differentiation of the boost/frame convention and the two Cauchy-row normalizations. Bounds (21) and (25) control specified pieces of that calculation. They are not a substitute for its operator-valued root substitution and locality remainder. Closed components are reconstructed in $\mathcal U_h$, not assigned zero.

## Gap and scope

There are two different phase issues. The actual high-output Sylvester step has a fixed margin $\lambda_H-\mu_K\ge d_i>0$ between its filtered supports. Its inverse and parameter derivatives are controlled by that actual margin, not by replacing it with the large complementary gap $cR_y$. In contrast, a retained Cook kernel has differences

$$
e_j-e_k+\frac{|p|^2-|p'|^2}{2}.
\tag{27}
$$

These vanish in a same channel and on common-total-energy pairs with different child levels. Unrestricted oscillatory integration by parts in time cannot divide by (27). Equations (8) and (16) instead differentiate both legs on the same energy shell and use only the invertible normal roots.

At a threshold $k_j=0$, the root and unit-current factors in (3), (23)--(25) are not bounded. Special diagonal phase cancellation does not control all off-diagonal or normalization terms there. A compact source-sandwiched response may nevertheless be differentiable through thresholds by the separate radial theorem; that assertion is different from this strictly open normalized-channel statement.

Finally, an energy derivative of a raw Cook spectral kernel in its output variable alone is not the simultaneous on-shell derivative used above. Identifying the small comparison error with a stationary radial expression, or controlling its mixed input/output energy regularity, remains necessary. The ordered identity preserves every history represented by its actual retained radial equation. It does not remove the core returns or the compact lower-ladder surfaces found in [reverse binary geometry](stationary-reverse-binary-geometry.md), nor does it prove those histories negligible in the incoming channel test.

## Retained source graph

There is a separate finite result for the actual captured source maps. On a fixed outer-momentum annulus separated from zero define

$$
T_K=\frac12\left(y\cdot\frac p{|p|^2}
+\frac p{|p|^2}\cdot y\right),
\qquad K=A_h+\frac12|p|^2.
\tag{28}
$$

For domain estimates use a smooth compactly supported vector function $b(p)$ equal to $p/|p|^2$ on a neighborhood of every input and output momentum plateau in the finite construction, and put $T_b=(y\cdot b+b\cdot y)/2$. On these plateaux $[T_b,K]=ih$. No statement about the singular multiplier at $p=0$ is needed.

The derivative (21) is not, by itself, a proof of a position commutator. Instead use exact momentum conjugation in the fixed laboratory variables. For a time-independent parameter $\theta$ let

$$
B_\theta=e^{i\theta\cdot y_{\rm phys}/h},
\qquad b_\theta=e^{i\theta\cdot y/h}.
\tag{29}
$$

The fiberwise physical inclusion satisfies $B_\theta I=I b_\theta$. Conjugate every operator of the actual construction, including both spectral filters, its drift and Kato connection, and its captured cutoffs. In particular,

$$
\begin{aligned}
H_\theta&=B_\theta^*HB_\theta,&
K_\theta&=b_\theta^*Kb_\theta=A_h+\tfrac12|p+\theta|^2,\\
J_\theta&=B_\theta^*Jb_\theta,&
r_{i,\theta}&=b_\theta^*r_i b_\theta .
\end{aligned}
\tag{30}
$$

Because $\theta$ is independent of time, the complete defect $HJ-JK-ih\dot J$ is conjugated exactly. Thus

$$
[y_\ell,r_i]
=ih\,\partial_{\theta_\ell}r_{i,\theta}\big|_{\theta=0}.
\tag{31}
$$

This identity concerns a momentum translation of the complete operator, rather than a change of the chosen central velocity.

The form bounds for the differentiated construction preserve the small grade. Indeed, the blocks

$$
\mathsf E_\theta=I^*H_\theta I-K_\theta,\qquad
\mathsf C_\theta=QH_\theta I,\qquad
\mathsf D_\theta=QH_\theta Q
\tag{32}
$$

are polynomials of degree at most two in $\theta$. For bounded $\theta$, $K_\theta+1$ and $K+1$ have equivalent forms. The complementary kinetic estimate and $\mathsf D\ge cR$ similarly give uniformly equivalent $\mathsf D_\theta$ and $\mathsf D$ forms. Scalar momentum conjugation preserves the fiber projection and the Dirichlet boundary condition. The original block bounds therefore hold in fixed equivalent form spaces uniformly on a small fixed $\theta$ ball. Polynomial finite differences extract one $\theta$ derivative with the same grades as the original small blocks.

Apply common-form resolvent differentiation to the actual compact filters and the fixed-gap clamped contour. At the reference $H_{0,\theta}=K_\theta\oplus\mathsf D_\theta$, the low-output defect is zero for every $\theta$, while its reference inclusion is $I\phi_i(K_\theta)$. The derivative of $\phi_i(K_\theta)$ must be kept: the cancellation follows by differentiating the complete reference identity. Freezing this right filter would invalidate the argument. Consequently a derivative of the actual-minus-reference expression still contains one small block difference. The finite product rule through the source recursion, and then through its captured cutoffs, gives

$$
\|\partial_{\theta_\ell}r_{i,\theta}^{\rm cap}\|_{\theta=0}
\le Ch^2R_t^{-2},
\qquad
\|[y_\ell,r_i^{\rm cap}]\|\le Ch^3R_t^{-2}.
\tag{33}
$$

All constants here refer to the fixed captured graphs and common finite plateaux. This is not a commutator bound for the unlocalized full-space maps.

The complete external-coordinate derivative from [Sylvester locality](binary-sylvester-locality.md#form-input), including the translated box and captured cutoffs, also gives

$$
\|[p_\ell,r_i^{\rm cap}]\|\le Ch^3R_t^{-3}.
\tag{34}
$$

For smooth $b$, Fourier functional calculus therefore bounds $[b_\ell(p),r_i^{\rm cap}]$ by $Ch^3R_t^{-3}$. The exact algebra

$$
\begin{aligned}
[T_b,r_i^{\rm cap}]
=\frac12\sum_\ell\bigl(
&y_\ell[b_\ell,r_i^{\rm cap}]
+[y_\ell,r_i^{\rm cap}]b_\ell\\
&+b_\ell[y_\ell,r_i^{\rm cap}]
+[b_\ell,r_i^{\rm cap}]y_\ell
\bigr)
\end{aligned}
\tag{35}
$$

then gives the captured bound

$$
\boxed{\|[T_b,r_i^{\rm cap}(t)]\|\le Ch^3R_t^{-2}.}
\tag{36}
$$

Here the spatial cutoffs have $|y|\le CR_t$. Their commutators obey $[p,\chi(y/R_t)]=O(h/R_t)$ and
$\|y[b(p),\chi(y/R_t)]\|+\|[b(p),\chi(y/R_t)]y\|\le Ch$; the latter follows from the rapidly decaying translation kernel of $b(p)$. Momentum-cutoff commutators satisfy $[y,\beta(p)]=ih\,\partial_p\beta$. Each cutoff term in (35) thus has the same stated grade. The bounded commutator extends from the common smooth core to the closed graph of $T_b$ and proves that the captured source maps preserve that graph.

For the following exact interaction-picture identity, put fixed outer momentum cutoffs at both ends of the captured map. This is a finite enlargement and rearrangement of the existing plateaux; its separated-collar remainder remains among the physical capture errors. Spatial weights of these momentum-filtered cutoffs remain bounded by $CR_t$. Both endpoint supports then lie where $p\cdot b(p)=1$. If

$$
\widetilde r_i(t)=e^{itK/h}r_i^{\rm cap}(t)e^{-itK/h},
\tag{37}
$$

the scalar time shifts cancel exactly:

$$
[T_b,\widetilde r_i(t)]
=e^{itK/h}[T_b,r_i^{\rm cap}(t)]e^{-itK/h}.
\tag{38}
$$

Thus the finite retained coefficient recursion, with $a_0=f$ and
$a_{i+1}(t)=-(i/h)\int_0^t\widetilde r_i(s)a_i(s)\,ds$, satisfies

$$
\boxed{
\|T_ba_i(t)\|
\le C_i h^i\|T_bf\|+C_i h^{i+1}\|f\|,
\qquad 0\le i\le4.}
\tag{39}
$$

This follows inductively from $\|\widetilde r_i\|\le Ch^2R_t^{-2}$, (36), and $\int_0^\infty R_t^{-2}dt<\infty$. It retains all four ordered source histories. It concerns the captured retained coefficient; the separately retained physical collar defects are not set to zero.

## Cook graph bridge

The companion [terminal channel completion](binary-terminal-channel-completion.md) now supplies the actual completed defect

$$
\|\mathcal F_h^\sharp(t)\|\le Ch^6R_t^{-3},
\qquad
\int_0^\infty(1+t)\|\mathcal F_h^\sharp(t)\|\,dt\le Ch^6.
\tag{40}
$$

Let $\Pi$ be a fixed smooth channel cutoff supported on the strict outer-momentum annulus and commuting with $K$. Let $e_h$ be the $\Pi$-localized pullback by the exact binary wave operator of that comparison error. Its exact Cook representation is

$$
e_h=\frac ih\int_0^\infty e^{itK/h}\Pi W_h^*
\mathcal F_h^\sharp(t)\,dt.
\tag{41}
$$

The isometry and intertwining of $W_h$ give $\|e_h\|\le Ch^5$. If the integrand belongs to the time-operator graph and is integrable there, then

$$
T_Ke_h=\frac ih\int_0^\infty e^{itK/h}
(T_K-t)\Pi W_h^*\mathcal F_h^\sharp(t)\,dt.
\tag{42}
$$

Equation (40) controls the term with $t$. It does not control
$T_K\Pi W_h^*\mathcal F_h^\sharp$. In particular (36)--(39) prove a graph estimate for the actual retained sources, not a graph mapping property of the localized $W_h^*$ on the complete physical defect. A sufficient remaining estimate is

$$
\int_0^\infty
\|T_K\Pi W_h^*\mathcal F_h^\sharp(t)\|\,dt\le Ch^6,
\tag{43}
$$

on the stated strict momentum window, with all physical defect terms retained. Neither the intrinsic velocity derivative nor wave-operator isometry implies (43). It is not proved here.

The consequence of (43), if established, is precise. In nine outer dimensions write $p=k\omega$ and retain the exact child spectral parameter $\lambda$. The change $E=\lambda+k^2/2$ has measure $d^9p=k^7\,dE\,d\omega$. Multiplication by $k^{7/2}$ gives the normalized direct-integral representation, in which

$$
T_K=ih\,\partial_E
\tag{44}
$$

at fixed $\lambda,\omega$, away from $k=0$. Equations (40)--(43) would yield
$\|e_h\|_{L^2_E}=O(h^5)$ and $\|\partial_Ee_h\|_{L^2_E}=O(h^4)$.
After a fixed smooth energy cutoff, the Hilbert-valued one-dimensional Sobolev inequality would then give

$$
\|e_h\|_{L^\infty_E}
\le C\|e_h\|_{L^2_E}^{1/2}
\bigl(\|e_h\|_{L^2_E}+\|\partial_Ee_h\|_{L^2_E}\bigr)^{1/2}
=O(h^{9/2})=o(h^{13/3}).
\tag{45}
$$

This last implication is conditional on (43) and concerns the actual coefficient error represented in (41). It does not by itself identify a local backward detector with the full incoming stationary row. The proved additional result is the captured retained-source commutator (36) and its finite-history graph bound (39).
