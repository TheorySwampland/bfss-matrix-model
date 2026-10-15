# Binary outgoing free core trace

Date: 2026-10-16. Batch: 050. Status: an exact free outgoing Dirichlet conormal estimate for the captured binary source class, including its first output-energy graph at positive height, together with the exact remaining physical Feshbach return term. The planar kernel is evaluated exactly. The spherical estimate uses the exact child evolution and an exact Dirichlet Poisson correction, with a fixed height loss independent of the number of integrations by parts. No bound for the full physical completed defect or its matching response is asserted. The unit [ENTRY](../ENTRY.md) was reread in full.

## Source and geometry

Keep the exact nonnegative child operator and free binary Hamiltonian

$$
K_h=A_h-\frac{h^2}{2}\Delta_y,
\qquad y\in\mathbb R^9,
\qquad z=E+i\eta,
\qquad 0<\eta\le1.
\tag{1}
$$

The child spectral measure need not be discrete. Consider one summand of the existing captured source,

$$
f_s=\beta(p_y)q_s(y)v_s,
\qquad
v_s=\chi(A_h)\theta_s(B)g_s,
\qquad
\operatorname{supp}\chi\subset[0,\Lambda],
\qquad p_y=-ih\nabla_y.
\tag{2}
$$

The seed $g_s$ is arbitrary in the joint child, outer and Clifford Hilbert space. Its variables may be correlated. The child position prefilter is bounded, and all operators in (2) retain their stated order. The child factors commute with the outer factors, so the source may be written as displayed without commuting $\theta_s(B)$ through $\chi(A_h)$. A fixed finite sum of (2) is bounded by its existing sum of seed norms. No derivative of $g_s$ or of $q_sg_s$ will be used.

Fix a unit vector $n$ for the captured boost patch. For a spherical inner cut $\Sigma_{R_0}=\{|y|=R_0\}$ assume

$$
\begin{gathered}
R_0\ge1,\qquad d\ge1,\qquad
n\cdot x\ge R_0+d\quad(x\in\operatorname{supp}q_s),\\
n\cdot p\ge v_0>0\quad(p\in\operatorname{supp}\beta),\qquad
\|q_s\|_\infty\le C,\qquad
|\operatorname{supp}q_s|\le C R_s^9.
\end{gathered}
\tag{3}
$$

The momentum support and its required finite smooth seminorms are fixed. The usual sufficiently small outgoing boost patch has (3) whenever its position support is separated from the chosen inner cut by this margin. A stationary cut that lies outside an early captured birth does not satisfy (3); the following estimate is not applied to such a birth. In the useful uniform geometry, $d\ge cR_s$ and $R_0\le CR_s$.

Use the physical Green conormal

$$
N_e=\frac{h^2}{2}\partial_{n_e},
\tag{4}
$$

where the outward normal of the exterior points toward the core. The momentum conormal is $p_{n_e}=2N_e/(ih)$ and therefore has an additional factor $2/h$ in norm. These are not identified with a unit-current amplitude.

## Exact planar kernel

First take a planar inner cap $r=R_0$ with exterior $r>R_0$. Partially Fourier transform the transverse outer variable and use the exact child spectral theorem. On a fiber put

$$
b=\lambda+\frac12|\xi|^2,
\qquad
k_b(z)=\sqrt{2(z-b)},
\qquad \operatorname{Re}k_b\ge0,\quad\operatorname{Im}k_b>0.
\tag{5}
$$

The exact outgoing Dirichlet kernel for $-h^2\partial_r^2/2+b-z$ is

$$
G_D(z;r,s)=\frac{i}{hk_b}
\left[e^{ik_b|r-s|/h}-e^{ik_b(r+s-2R_0)/h}\right].
\tag{6}
$$

The two derivatives add at the inner boundary. With the normal pointing from the core into the exterior, its Green row is

$$
\left.\frac{h^2}{2}\partial_rG_D(z;r,s)\right|_{r=R_0}
=e^{ik_b(s-R_0)/h}.
\tag{7}
$$

The physical exterior conormal (4) has the opposite sign. Denote the row in (7) by $C_z$. Compose it with the actual ordering $\beta(p_r,\xi)q_s$. The $s$ integration can be performed before any estimate:

$$
\begin{aligned}
\int_{R_0}^\infty
e^{ik_b(s-R_0)/h}e^{i(s-x)p/h}\,ds
&=\frac{ih}{k_b+p}e^{i(R_0-x)p/h},\\
\mathcal K_{b,\xi}(z;x)
&=\frac{i}{2\pi}
\int e^{i(R_0-x)p/h}
\frac{\beta(p,\xi)}{k_b(z)+p}\,dp,\\
(C_z\beta q_sg)_{b,\xi}
&=\int_{R_0+d}^\infty
\mathcal K_{b,\xi}(z;x)\,\widehat{q_sg}_{b,\xi}(x)\,dx.
\end{aligned}
\tag{8}
$$

The hat in the last line denotes transverse Fourier transformation and the child spectral representation after applying the position prefilter. Thus the formula also permits a position cutoff depending on the transverse variable; it is not commuted through that Fourier transform. This retains the entire tail of the momentum-filtered source at the inner boundary. In particular, the finite filter is not replaced by a compactly supported source after filtering. The relevant phase sum is $k_b+p$, and

$$
|k_b+p|\ge p\ge v_0.
\tag{9}
$$

This holds for every exact child spectral value, including open, threshold and closed fibers. There is no inverse child spacing or inverse difference of normal roots. The opposite combination $k_b-p$ would have a stationary set; it is not the phase of the core-facing outgoing row in (7).

Integrate (8) by parts only in $p$. For every integer $j\ge1$, the resulting kernel is bounded by $C_jh^j(x-R_0)^{-j}$, uniformly in $b$ and $\xi$. Integrating its square over $x\ge R_0+d$ gives the operator bounds

$$
\boxed{
\begin{aligned}
\|C_z\beta q_s\|&\le C_jh^j d^{1/2-j},\\
\|h\partial_E C_z\beta q_s\|
&\le C_jh^{j+1}\eta^{-1/2}d^{1/2-j}.
\end{aligned}}
\tag{10}
$$

Indeed $\partial_Ek_b=k_b^{-1}$ and $|k_b|\ge\sqrt{2\eta}$; all further $p$ derivatives still fall on the fixed cutoff and $(k_b+p)^{-1}$. The estimates are from the joint source Hilbert space to the boundary child/transverse Hilbert space. Partial Fourier transformation and the child spectral theorem take a supremum of the fiber bounds, with no channel-count factor.

If the actual source rectangle and the observed energy interval satisfy $E-b\ge\delta_v>0$, replace $\eta^{-1/2}$ in (10) by a fixed constant. A sufficiently large boost relative to the fixed child and transverse ceilings gives this margin on a suitable observed energy interval. It is not required for the first line of (10), and the second line already includes all threshold and closed fibers. For a source independent of the output energy, integration over a fixed bounded interval also gives

$$
\|h\partial_E C_{E+i\eta}\beta q_s\|_{\mathcal H\to L^2_E\mathcal H_\partial}
\le C_j h^{j+1}d^{1/2-j}
\sqrt{1+\log(1/\eta)}.
\tag{11}
$$

Here one uses $|k_b|^{-2}=\tfrac12((E-b)^2+\eta^2)^{-1/2}$ and then the spectral theorem. Formula (11) is not an estimate for an arbitrarily output-energy-dependent input; its own derivative must be retained in that case.

## Exact spherical row

The planar kernel is not substituted for the spherical Dirichlet operator. For completeness, the latter has an exact scalar radial row after radial half-density transformation. On a child spectral value $\lambda$ and angular degree $\ell$, put $n_\ell=\ell+3$, $k=\sqrt{2(z-\lambda)}$, and let $u_{n_\ell}$ be the phase-normalized outgoing Riccati--Hankel function used in [the uniform free radial calculation](uniform-free-radial-derivative.md). Its exact Dirichlet Green row is

$$
\left.\frac{h^2}{2}\partial_rG_{D,\lambda,\ell}(z;r,s)\right|_{r=R_0}
=\frac{u_{n_\ell}(ks/h)}{u_{n_\ell}(kR_0/h)}.
\tag{12}
$$

The radial density and exterior-normal sign are restored when returning to the physical boundary. Since the value trace of the Green kernel is zero, differentiating the radial half-density introduces no additional value term at this boundary. Formula (12) retains the reflected Dirichlet part. It does not justify summing estimates with uncontrolled constants depending on $\ell$. The following proof avoids such a sum altogether.

## Free propagation to the inner cut

Let $R_0^{\mathrm{free}}(z)=(K_h-z)^{-1}$ on the whole outer space. For positive height,

$$
R_0^{\mathrm{free}}(z)
=\frac ih\int_0^\infty
e^{itz/h}e^{-itA_h/h}e^{-itp_y^2/(2h)}\,dt.
\tag{13}
$$

Keep $e^{-itA_h/h}$ as the exact child unitary, including the complete child spectral measure. The outer kernel after $\beta q_s$ has phase

$$
\Phi_t(y,x,p)=(y-x)\cdot p-\frac t2|p|^2.
\tag{14}
$$

For every $y\in\Sigma_{R_0}$, (3) implies

$$
\partial_{p_n}\Phi_t
=n\cdot(y-x-tp)\le-d-v_0t.
\tag{15}
$$

Thus there is no forward free trajectory from the captured source to the inner cut. Integrate by parts in $p_n$ using $h/(i\partial_{p_n}\Phi_t)$ times $\partial_{p_n}$. Differentiating this denominator introduces $t/(d+v_0t)^2$, bounded by $C(d+t)^{-1}$. Each integration therefore gains $h/(d+t)$; it does not introduce a height denominator. No derivative reaches the input seed or its position prefilter.

For an integer $a\ge0$, use the boundary semiclassical Sobolev norm $H_h^a$, with derivatives $h\nabla_\Sigma$. These derivatives multiply the kernel by bounded powers of the compact momentum, with bounded curvature terms since $R_0\ge1$. A Hilbert--Schmidt estimate in the outer variables, retaining the child unitary in operator norm, gives for every finite integer $j$

$$
\|\gamma e^{-itK_h/h}\beta q_s\|_{\mathcal H\to H_h^a(\Sigma_{R_0};\mathcal H_A)}
\le C_{j,a}h^{j-9}R_0^4R_s^{9/2}(d+t)^{-j}.
\tag{16}
$$

The factor $h^{-9}$ is the outer Fourier prefactor; $R_0^4$ and $R_s^{9/2}$ are the square roots of the boundary area and source volume. The same coarse bound holds after the physical conormal (4). In fact this derivative gives an extra factor $h$ on the compact momentum support, but that improvement is unnecessary below. The kernel estimate is an operator estimate for child-valued, correlated data, rather than a scalar amplitude estimate for product states.

Applying $(h\partial_E)^a$ for $a=0,1$ to (13) inserts $(it)^a$. Consequently, for $j>a+1$ and every fixed boundary Sobolev order $m$,

$$
\boxed{
\begin{aligned}
\|(h\partial_E)^a\gamma R_0^{\mathrm{free}}(z)\beta q_s\|_{\mathcal H\to H_h^m}
&\le C_{j,m,a}h^{j-10}R_0^4R_s^{9/2}d^{a+1-j},\\
\|(h\partial_E)^a N_eR_0^{\mathrm{free}}(z)\beta q_s\|_{\mathcal H\to H_h^m}
&\le C_{j,m,a}h^{j-10}R_0^4R_s^{9/2}d^{a+1-j}.
\end{aligned}}
\tag{17}
$$

The factor $h^{-1}$ is the resolvent integral. These estimates are uniform for $\eta>0$ and have the same bounds in their localized limit at $\eta=0$. In particular the first energy derivative is justified by an integrable time majorant. No threshold has been removed, and no derivative of a child eigenvector, child eigenvalue label or root is used.

## Exact Dirichlet correction

Let $R_D(z)$ be the free binary Dirichlet resolvent on $\{|y|>R_0\}$, and let $P_D(z)$ and $\Lambda_D(z)=N_eP_D(z)$ be its exact Poisson and Dirichlet-to-Neumann maps. Set $u_0=R_0^{\mathrm{free}}(z)\beta q_sv_s$. The restriction of $u_0$ to the exterior solves the required equation there, even though $\beta q_sv_s$ also has a small interior tail. Uniqueness at positive height gives the exact identities

$$
\begin{aligned}
R_D(z)(\beta q_sv_s)|_{\mathrm{ext}}
&=u_0|_{\mathrm{ext}}-P_D(z)\gamma u_0,\\
N_eR_D(z)(\beta q_s)|_{\mathrm{ext}}
&=N_eR_0^{\mathrm{free}}(z)\beta q_s
-\Lambda_D(z)\gamma R_0^{\mathrm{free}}(z)\beta q_s.
\end{aligned}
\tag{18}
$$

No interior tail is discarded in this formula. The correction imposes the genuine spherical Dirichlet boundary condition and includes all angular modes.

Here are sufficient quantitative bounds for that correction. Put

$$
\mathfrak L=1+\Lambda+|z|.
\tag{19}
$$

On the exact child window $A_h\le\Lambda$, take a fixed unit-width boundary extension $\mathsf E:H^{3/2}(\Sigma_{R_0})\to H^2$ supported in an exterior collar. Spheres with $R_0\ge1$ have uniform bounded geometry for this extension and the local elliptic estimate. For zero Dirichlet data, ordinary elliptic regularity and $\|R_D(z)\|\le\eta^{-1}$ give

$$
\begin{aligned}
\|R_D(z)F\|_{H^2(\mathrm{collar})}
&\le Ch^{-2}\mathfrak L(1+\eta^{-1})\|F\|,\\
\|N_eR_D(z)F\|_{H^{1/2}(\Sigma_{R_0})}
&\le C\mathfrak L(1+\eta^{-1})\|F\|.
\end{aligned}
\tag{20}
$$

The $h^2$ in the physical conormal cancels the ordinary $H^2$ estimate's $h^{-2}$. This estimate is first applied in each child spectral fiber, with constants uniform for $0\le\lambda\le\Lambda$, and then integrated. It neither counts channels nor assumes a spectral gap within the child window.

Use $P_D=\mathsf E-R_D(K_h-z)\mathsf E$ and $\partial_zP_D=R_DP_D$. Since $\|(K_h-z)\mathsf E b\|\le C\mathfrak L\|b\|_{H^{3/2}}$, (20) proves

$$
\boxed{
\begin{aligned}
\|\Lambda_D(z)\|_{H^{3/2}\to H^{1/2}}
&\le C\mathfrak L^2(1+\eta^{-1}),\\
\|\partial_z\Lambda_D(z)\|_{H^{3/2}\to H^{1/2}}
&\le C\mathfrak L^2(1+\eta^{-2}).
\end{aligned}}
\tag{21}
$$

For example, $\|P_Db\|\le C(1+\mathfrak L\eta^{-1})\|b\|_{H^{3/2}}$, so the second line follows by applying the second line of (20) to $P_Db$. All closed and threshold fibers in this window remain. No bound for a real-axis inverse is inferred from (21).

Differentiate the second identity in (18). Its three terms are $h\partial_E N_eR_0^{\mathrm{free}}$, $-h\Lambda_D'\gamma R_0^{\mathrm{free}}$, and $-\Lambda_Dh\partial_E\gamma R_0^{\mathrm{free}}$, each composed with the same frozen source. Taking $m=2$ in (17), use the safe conversion $\|b\|_{H^{3/2}}\le Ch^{-2}\|b\|_{H_h^2}$. For $a=0,1$ this gives the deliberately coarse common bound

$$
\boxed{
\|(h\partial_E)^aN_eR_D(z)(\beta q_s)|_{\mathrm{ext}}\|
\le C_j\mathfrak L^2h^{j-12}
R_0^4R_s^{9/2}d^{2-j}(1+\eta^{-2}),
\qquad j>2.
}
\tag{22}
$$

The target in (22) may be taken as $L^2$ on the boundary with the child window and finite Clifford factor. For the momentum conormal multiply its right side by $2/h$. Source dependence on the output energy adds the corresponding input derivative term; the bounds above do not suppress it.

## Finite height and scope

If $d\ge cR_s$ and $R_0\le CR_s$, then (22) is bounded by

$$
C_j\mathfrak L^2h^{j-12}(1+\eta^{-2})R_s^{21/2-j}.
\tag{23}
$$

For fixed $\mathfrak L$ and any fixed $M,N,P$, at $\eta\ge h^M$ one may take a finite integer

$$
j\ge\max\{N+12+2M,\ P+11\}
\tag{24}
$$

to obtain $Ch^NR_s^{-P}$ for both the physical conormal and its $h\partial_E$ graph. Replace $12$ by $13$ for the momentum conormal. A polynomially growing $\mathfrak L$ contributes its displayed additional fixed power. The two height powers in (22) are independent of $j$: integration by parts never differentiates a resolvent denominator involving $\eta$.

On a selected strict open output leg with normal root bounded away from zero, conversion to the chosen unit-current convention uses bounded root factors and the explicit conormal normalization. For instance a scalar outgoing wave $k^{-1/2}e^{ikr/h}a$ has $N_ru=(ih/2)k^{1/2}a$ at the reference section, and its Green optical flux is $h|a|^2/2$. Thus this conversion includes the expected factor $1/h$ from the physical Green row; it is not hidden in (22). No unit-current normalization is applied at a threshold or to a closed leg.

The proved estimate applies to the actual captured source ordering (2) whenever (3) holds, and to its fixed finite sums with their seed seminorm. It retains the exact child and the complete free Dirichlet response. The completed physical defect in [terminal channel completion](binary-terminal-channel-completion.md) additionally contains physical high-output and collar terms and the nonlocal term $(F_4-W_h)b_4$. This note does not identify all those terms with (2), and does not bound their full physical matching response. In particular it does not yet prove the wave-operator graph target in [radial graph matching](binary-radial-graph-matching.md).

## Actual physical return

The exact physical exterior reduction from [global exterior Feshbach](global-exterior-feshbach.md) retains an energy-independent physical projection, a genuinely gapped complementary inverse, and a nonlocal interaction. In the scaled variables write these as

$$
\begin{aligned}
R_Q(z)&=(L_Q-z)^{-1},&
\mathcal T_z&=\mathcal I-R_Q(z)b,\\
S_z(q)&=\mathcal I^*q-b^*R_Q(z)Qq,&
G_z&=(K_\Lambda-z+V_z)^{-1}.
\end{aligned}
\tag{25}
$$

The gap, onset radius and window constants in (25) are those of that actual exterior after dilation. They are not assigned uniform values by changing notation. The physical inverse and its inner conormal are exactly

$$
\begin{aligned}
\mathscr R_e(z)q
&=\mathcal T_zG_zS_z(q)+R_Q(z)Qq,\\
N_e\mathscr R_e(z)q
&=N_e\mathcal T_zG_zS_z(q)+N_eR_Q(z)Qq.
\end{aligned}
\tag{26}
$$

This includes the independently forced high component, the retained closed channels, and both parts of the reconstruction. Its value trace is zero by the physical Dirichlet convention, so the conormal in (26) is the actual row which drives the interior matching problem.

Let $G_{0,z}$ be the complete free exterior inverse with the same retained channel window and inner boundary. The exact resolvent identity gives

$$
\boxed{
\begin{aligned}
N_e\mathscr R_e(z)q
={}&N_e\mathcal T_zG_{0,z}S_z(q)\\
&-N_e\mathcal T_zG_{0,z}V_zG_zS_z(q)
+N_eR_Q(z)Qq .
\end{aligned}}
\tag{27}
$$

The middle term is not replaced by a free residual or dropped. It includes every repeated retained interaction through $G_z$. The source $S_z(q)$ is generally noncompact after complementary elimination; its exact tail remains in (27).

External common-form differentiation and
$[p_r^{\rm cov},R_Q]=-R_Q[p_r^{\rm cov},L_Q]R_Q$
control the finite phase-locality operations on the individual factors
$\mathcal I,b,R_Q,V_z$ and on their first energy derivatives. The complementary derivative is $R_Q'=R_Q^2$ and uses the actual positive complementary margin, not the small imaginary height. These operations preserve a slightly enlarged outgoing momentum plateau up to finite-order separated-collar errors, with their actual window and gap budgets. The complementary off-annulus estimate also controls the last term of (27) for a source separated from the inner cut. These factor estimates do not imply that the unknown full field $G_zS_z(q)$ is in that outgoing class. Applying the free estimate to the middle term of (27) therefore requires a further propagation argument.

For clarity, the boost-to-radial condition is also quantitative. In a cone of aperture $\theta_0$, a boost $vn$ and fluctuation momentum width $a$ give positive canonical radial momentum when
$v\cos\theta_0-a>2p_0$. Passing to the covariant radial derivative additionally requires its connection correction to obey $hC_P(h)/R<p_0/4$. This verifies the retained outgoing plateau; it does not assert outward Hamilton velocity for every unfiltered high-fast component. Those components stay in $R_Q$ and the reconstruction in (25). A Cartesian boost patch is restored through the same complete ordinary-type packet family used in the preparation.

Differentiating (27) keeps the energy derivatives of the source, both reconstruction factors, and $G_z$. Since the retained block of the exact physical Dirichlet resolvent is $G_z$, at positive height it has the actual bounds

$$
\|G_z\|\le\eta^{-1},
\qquad
\|\partial_zG_z\|\le\eta^{-2}
\tag{28}
$$

in its retained Hilbert space. These bounds give a finite-height polynomial budget once all graph and conormal factors are included. They do not make the middle term of (27) arbitrarily small in $h$ solely from (22). For an energy-dependent actual source, its own derivative is added exactly as in the two-energy formula of [radial graph matching](binary-radial-graph-matching.md).

## Interaction budget

There is an important distinction between two available smallness statements. The actual moving binary blocks in [Hamiltonian intertwining](binary-hamiltonian-intertwining.md#uniform-form-input) obey

$$
\begin{aligned}
\|(K+1)^{-1/2}\mathsf E(K+1)^{-1/2}\|
&\le Ch^2R^{-2},\\
\|\mathsf D^{-1/2}\mathsf C(K+1)^{-1/2}\|
&\le ChR^{-1},
\qquad \mathsf D\ge cR.
\end{aligned}
\tag{29}
$$

An instantaneous Schur complement of these blocks below their fixed complementary margin consequently has the same $h^2R^{-2}$ form grade. But their generator has removed the central drift and kinetic energy. At the early interface the untransformed energy is $v^2/2+O(1)$ while the fast gap is of order $v$. The displayed estimate is not by itself a global stationary bound for the $V_z$ in (25). Passing to a late radius much larger than $v^2$ resolves this particular energy-gap issue, but still requires the complete stationary projection, binary-cone boundaries and dilation budgets to be identified.

The established global stationary statement is the weighted map and contraction of [distorted exterior matching](distorted-exterior-matching.md):

$$
V_z:X_q\longrightarrow Y_{q+5/2},
\qquad
\|G_{0,z}V_z\|\le C_hR_0^{-1/2}<1
\tag{30}
$$

on a sufficiently distant actual exterior. Its growing-window constants are tracked in [growing energy exterior height](growing-energy-exterior-height.md). Equation (30) sums all repeated interactions, but its displayed small parameter is not an asserted $Ch/R_0$.

There is a second limitation even if a suitable global $h^2$ interaction grade is obtained. The complete free retained inverse cannot be assigned an $h^{-1}$ bound uniformly through its child thresholds. At an actual retained threshold $E=\lambda_j(h)$, the scalar radial block with fixed angular order is $h^2H_{\nu,R_0}$, where $H_{\nu,R_0}$ is the unscaled zero-energy radial operator. Therefore

$$
\boxed{
G_{0,h}(\lambda_j(h)+i\eta)
=h^{-2}G_{\nu,R_0}(i\eta/h^2)
}
\tag{31}
$$

on that block. In the admissible weighted spaces the limiting zero-energy inverse is nonzero. For $\eta/h^2\to0$, the $h^{-2}$ cost remains. Thus, across the complete retained window, even an $h^2$ interaction does not automatically leave an extra power of $h$ in the Born norm. The $h^{-1}$ propagating estimate belongs to a strict open momentum band. The captured source starts in such an outgoing band, but the full interaction in (27) still includes the other retained channels.

This is a limitation on the proposed norm argument for the actual complete-channel inverse, not a claim that the middle term is large for the prepared source. Establishing its stronger outgoing bound would require the actual momentum-band propagation and elliptic response to be kept together. No additional exterior reconstruction order or finite Born truncation is introduced here.

The free phase-sum argument also cannot yet be applied repeatedly to an exact distorted Poisson field merely by calling it outgoing. The available exterior theorem supplies weighted inverse and energy-derivative bounds, together with finite coefficient and form-commutator regularity. It does not supply a nonlocal Jost or Volterra amplitude with uniformly bounded ordinary radial derivatives after removing the outgoing free phases. Direct elliptic control of the field instead costs a factor $h^{-1}$ per ordinary radial derivative, cancelling the gain from radial integration by parts. An actual amplitude or microlocal propagation estimate would be needed to use the positive root sum on the full distorted field; the asymptotic outgoing condition alone is not that estimate.

For the same completed comparison, (22)--(24) now supply a rigorous free core-facing estimate at every fixed polynomial height for the separated captured births. Equations (25)--(31) specify the physical return term and the quantitative issue that remains before applying that estimate to all of $\mathcal F_h^\sharp$ or to the full initial comparison error. Early births inside the chosen global interface, high-output and collar sources, and the terminal $W_hb_4$ term remain part of that task.
