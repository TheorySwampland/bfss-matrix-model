# Rank-three critical threshold

## Result

The accepted actual threshold-current argument extends to its critical position weight. Fix a positive child point level $\nu\in\sigma_{\mathrm{pp}}(H_2)$, let $P$ be the true finite parent point projection in a fixed positive buffer, and put $\Pi=1-P$. There are $a,C>0$ such that

$$
\boxed{
\sup_{\substack{|\operatorname{Re}z-\nu|<a\\0<|\operatorname{Im}z|<a}}
\|\mathcal R^{-1}(H_3-z)^{-1}\Pi\mathcal R^{-1}\|
\le C,
\qquad \mathcal R=\langle r\rangle.
}
\tag{1}
$$

Consequently the local observed propagation cost is exactly quadratic in radius:

$$
\boxed{
\int_{\mathbb R}
\|\chi_Le^{-itH_3}\Pi\varphi(H_3)f\|^2\,dt
\le C_\varphi L^2\|f\|^2,
\qquad L\ge1,
}
\tag{2}
$$

where $\varphi$ is supported in the small energy window and $\chi_L$ is uniformly bounded and supported where $\mathcal R\lesssim L$. A finite spectral partition gives (1)--(2) on any fixed compact positive energy interval after removing its true finite parent point space, using the accepted nonthreshold estimates on the complementary pieces.

This note proves only the new critical endpoint and records its quantitative content. The physical current, extraction, source, and null-sequence mechanisms of [Rank-three threshold current](rank-three-threshold-current.md) are accepted inputs and are not independently re-audited. The only new free estimate needed is the critical massive threshold bound proved below. The existing argument then has strict positive margins at $s=1$.

Norm continuity at the critical weight is not asserted; it already fails for the free scalar threshold family. For weights $s>1$, closing the actual outgoing class of inhomogeneous clusters remains unresolved. The endpoint estimate supplies the exact local propagation exponent, but does not supply an inverse power of rank in its constant.

## Free critical estimate

Write the center charge and Hamiltonian in a normalization which displays the kinetic coefficient:

$$
D_c=v\alpha\cdot p_c,
\qquad \{\alpha_j,\alpha_k\}=2\delta_{jk},
\qquad K_c=D_c^2=v^2p_c^2,
\qquad w(c)=\langle c\rangle^{-1}.
\tag{3}
$$

The canonical convention $K_c=-\Delta_c/2$ has $v=1/\sqrt2$. In nine dimensions,

$$
\boxed{
\sup_{\zeta\in\mathbb C\setminus[0,\infty)}
\|w(K_c-\zeta)^{-1}w\|
\le C_9v^{-2}.
}
\tag{4}
$$

Here $C_9$ is a finite uniform constant; it is not assigned the sharp zero-energy value computed later. As a primary reference, [Mizutani, Zhang and Zheng, Theorem 1.1, equation (1.4)](https://arxiv.org/pdf/1903.05040) gives the homogeneous estimate with $V=0$ and $\alpha=1$. Multiplying on both sides by the bounded function $|c|/\langle c\rangle$ gives (4). Only this free specialization is used.

There is also a direct proof from the already accepted fixed nonzero-energy free LAP. For $v=1$, the singular sandwich

$$
|c|^{-1}(-\Delta_c-\zeta)^{-1}|c|^{-1}
\tag{5}
$$

is exactly invariant in operator norm under simultaneous spatial and spectral scaling. It is therefore enough to bound it for $|\zeta|=1$, in either half-plane. Split both variables into a fixed inner ball and its complement. With both variables in the inner ball, the nine-dimensional free Green kernel is bounded in absolute value by $C|c-c'|^{-7}$, uniformly in this spectral set. Hardy's inequality controls the sandwich of this positive zero Green kernel by $|c|^{-1}$ on each side. With both variables outside, the accepted fixed nonzero-energy LAP with exponent one applies. For an inner output and outer input, that LAP gives a local $L^2$ bound; local elliptic regularity gives a local $H^1$ bound, and Hardy controls multiplication of the localized output by $|c|^{-1}$. The other cross block follows by adjointness. Parameters away from the positive real axis use the ordinary resolvent bound in the same decomposition. Scaling proves (5), and the bounded multiplier above proves (4). Finally $K_c=v^2(-\Delta_c)$ gives the factor $v^{-2}$ exactly.

Let $M_\nu$ be the finite child charge matrix, so $M_\nu^2=\nu$ and $M_\nu D_c+D_cM_\nu=0$. Put $D_\nu=M_\nu+D_c$. The derivative numerator is controlled without increasing the source weight. For $u=(K_c-\zeta)^{-1}wf$, weighted scalar IMS gives

$$
v^2\|\nabla(wu)\|^2
=\operatorname{Re}\zeta\,\|wu\|^2
+\operatorname{Re}\langle w^2u,wf\rangle
+v^2\|\nabla w\,u\|^2.
\tag{6}
$$

Since $|\nabla w|\le w$, (4) and the product rule imply

$$
\|wD_c(K_c-\zeta)^{-1}w\|
\le C_9\left(v^{-1}+v^{-2}|\zeta|^{1/2}\right).
\tag{7}
$$

Using

$$
(D_\nu-q)^{-1}
=(D_\nu+q)(K_c-(q^2-\nu))^{-1}
\tag{8}
$$

therefore gives the required endpoint:

$$
\boxed{
\|w(D_\nu-q)^{-1}w\|
\le C_9\left[
v^{-1}+v^{-2}\left(\sqrt\nu+|q|+|q^2-\nu|^{1/2}\right)
\right].
}
\tag{9}
$$

This is uniform near $q=\pm\sqrt\nu$. In particular, for $|q-\sqrt\nu|\le\epsilon$, its right side is at most $C_9[v^{-1}+v^{-2}(\sqrt\nu+\epsilon)]$ after an absolute enlargement of the constant. No norm limit at the endpoint is used.

## Actual endpoint transfer

The actual projected equation in [Rank-three threshold resolvent](rank-three-threshold-resolvent.md) is

$$
(D_\nu-q)v_\nu=b_\nu g+h_\nu[u],
\qquad (Q-q)u=g,
\qquad Q^2=H_3.
\tag{10}
$$

At $s=1$, its established forced source estimate reads

$$
\|\langle c\rangle^{3/2}h_\nu[u]\|
\le \mathfrak m_\nu\bigl(\|\mathcal R^{-1}u\|+\|g\|\bigr),
\qquad
\|\langle c\rangle b_\nu g\|
\le \mathfrak m_\nu'\|\mathcal Rg\|.
\tag{11}
$$

It includes the full scalar synthesis, internal continuous child components, original root contributions, and the actual core. In particular, its exterior part obeys

$$
\|\mathbf1_{\langle c\rangle\ge L}\langle c\rangle h_\nu[u]\|
\le \mathfrak m_\nu L^{-1/2}
\bigl(\|\mathcal R^{-1}u\|+\|g\|\bigr).
\tag{12}
$$

The free endpoint (9), followed by the same finite-child-tail and physical local elliptic argument on bounded center radius, proves that for every $\eta>0$,

$$
\|v_\nu\|_{L^2_{-1}(c)}
\le\eta\|\mathcal R^{-1}u\|
+C_\eta\left(\|\mathcal Rg\|+\|\chi_{L_\eta}u\|\right).
\tag{13}
$$

The strict gain in (12) is one half power. Thus the point-coefficient compact-core estimate remains valid at the critical input weight, even though its free inverse is not norm-continuous in that weight.

The accepted physical current estimate applies with initial weight $a=1$. In its notation the two required margins are

$$
\frac52-2a-\max(1-2\sigma,0)>0,
\qquad \sigma+1-a>0.
\tag{14}
$$

For the compact-core estimate take $a=\sigma=1$. The margins are $1/2$ and $1$, respectively; the saturated field is bounded uniformly in its saturation radius. The commutator expectation is bounded by $C\|\mathcal Rg\|\|\mathcal R^{-1}u\|$, including its imaginary spectral term. Inserting (13) and absorbing the tail gives

$$
\|\mathcal R^{-1}u\|
\le C\left(\|\mathcal Rg\|+\|\chi_Lu\|\right).
\tag{15}
$$

To remove the compact core, use the accepted normalized null-resolvent-sequence argument with the following fixed exponents:

| Step | Full physical weight available | Point coefficient weight supplied by the zero Green equation | Next current weight |
| --- | --- | --- | --- |
| Initial local limit | $L^2_{-1}$ | $L^2_{-1/2}$ | $\sigma_1=3/4$ |
| First improvement | $L^2_{-3/4}$ | $L^2_{-1/4}$ | $\sigma_2=3/8$ |
| Homogeneous cutoff step | $L^2_{-3/8}$ | $L^2_{1/8}\subset L^2$ | $\sigma=0$ |

For the first two improvements the original sequence retains $a=1$. The leading margins in (14) are $1/2$ and $1/4$, respectively. Each field is kept bounded by fixing its saturation radius before taking the null-sequence limit. For the last step set $a=3/8$ and $\sigma=0$; the leading margin is $3/4$. The homogeneous charge-cutoff virial error is $O(T^{2a-1})=O(T^{-1/4})$, and both required weighted cutoff-source norms tend to zero. Letting the saturation radius tend to infinity then gives an actual $L^2$ parent point vector.

Orthogonality to the removed parent eigenspace passes to the initial weighted limit: the parent point vectors have the already established moments of every order below $5/2$, in particular the first moment. The final $L^2$ vector is therefore zero, contradicting the compact-core normalization. This proves the reduced charge endpoint near both $\sqrt\nu$ and $-\sqrt\nu$. The exact identity

$$
(H_3-z)^{-1}\Pi
=\frac{1}{2q}\left[(Q-q)^{-1}-(Q+q)^{-1}\right]\Pi,
\qquad q^2=z,
\tag{16}
$$

proves (1). All parameters here remain in a fixed positive neighborhood of $\nu$; (16) is not used to assert a bound uniform as $\nu\downarrow0$.

The critical Kato smoothing estimate obtained from (1) is

$$
\int_{\mathbb R}
\|\mathcal R^{-1}e^{-itH_3}\Pi\varphi(H_3)f\|^2\,dt
\le C_\varphi\|f\|^2.
\tag{17}
$$

Since $\|\chi_L\mathcal R\|\le C L$, this is exactly (2), without an $L^\eta$ loss. This consequence requires uniform resolvent boundedness, not norm-continuous boundary values.

## Quantitative scale

At the exact free scalar threshold the constant is explicit. Hardy's inequality in dimension nine gives

$$
\boxed{
\|wK_c^{-1}w\|=\frac{4}{49v^2}.
}
\tag{18}
$$

The upper bound follows from Hardy and $w\le|c|^{-1}$. The lower bound follows by dilating Hardy near-extremizers to infinity, where $w/|c|^{-1}\to1$. This is the sharp **zero Green norm**, not a claimed sharp value for the uniform off-real supremum in (4).

For comparison let $m=\sqrt\nu$ and $\Pi_+=(1+M_\nu/m)/2$. The threshold inverse in the next two equations denotes the weighted zero Green inverse $(D_\nu+m)K_c^{-1}$, not an ordinary $L^2$ resolvent at a spectral point. Since $\Pi_+D_c\Pi_+=0$,

$$
\Pi_+w(D_\nu-m)^{-1}w\Pi_+
=\frac{2m}{v^2}\,w(-\Delta_c)^{-1}w\Pi_+.
\tag{19}
$$

Thus the free charge norm has the bounds

$$
\frac{8m}{49v^2}
\le\|w(D_\nu-m)^{-1}w\|
\le\frac{8m}{49v^2}+\frac{2}{7v}.
\tag{20}
$$

The last term follows from the dual Hardy estimate and the Riesz transform for the derivative numerator. In canonical normalization, the scalar zero norm is $8/49$, and the charge lower bound is $16\sqrt\nu/49$. The mass factor in the charge estimate is genuine, but the scalar Hamiltonian threshold cost in (18) is independent of $\nu$.

The power $L^2/v^2$ in the free local time cost is sharp. Choose a nonzero center packet $f$ whose Fourier transform is supported in a small fixed ball, and let $f_L(c)=L^{-9/2}f(c/L)$. For the Hamiltonian $\nu+v^2p_c^2$, scaling time by $L^2/v^2$ gives

$$
\int_{|t|\le t_0L^2/v^2}
\|\chi(c/L)e^{-it(\nu+v^2p_c^2)}f_L\|^2\,dt
=\frac{L^2}{v^2}
\int_{|\tau|\le t_0}
\|\chi e^{-i\tau p_c^2}f\|^2\,d\tau.
\tag{21}
$$

The last integral is strictly positive for an appropriate fixed $\chi,f,t_0$. For large $L$, the packet lies in any fixed energy cutoff equal to one near $\nu$. Thus a uniform estimate through the threshold cannot replace the power $L^2$ by a smaller power even in the free model. A packet with fixed nonzero excess center energy $e$ instead has group velocity $2v\sqrt e$; the slow threshold packet is why a bound uniform in $e\downarrow0$ has the quadratic scale.

In the trace-metric normalization of a binary split into blocks of sizes $k$ and $N-k$, let $y$ be their unnormalized relative separation. Its reduced mass is

$$
\mu=\frac{k(N-k)}{N},
\qquad c=\sqrt\mu\,y,
\qquad K_y=-\frac{1}{2\mu}\Delta_y.
\tag{22}
$$

Indeed the center-of-mass constraint gives $c_A=(N-k)y/N$ and $c_B=-ky/N$, and $k|dc_A|^2+(N-k)|dc_B|^2=\mu|dy|^2$. Accordingly the free cost for an observation radius $L$ in $y$ is proportional to $\mu L^2$. In normalized $c$ it is proportional to $L^2$. This is a coordinate conversion, not a rank loss hidden in the canonical kinetic operator. Every binary center has dimension nine, so its Hardy constant does not acquire the dimension factor of a complete-breakup center space.

The physical estimate has further constants which the present argument does not bound in rank. They include the child complementary coercivity constant, the fixed child escape observable and its graph norms, the point moments and projected row constants in (11), the frame radius and geometric comparison constants, and the stability constant obtained by ruling out a normalized compact-core sequence. The last step is qualitative even after all exterior constants have been specified.

For example, let $c_0$ be the mass coefficient in the accepted current inequality, $C_{\mathrm{row}}$ its $L^{-1/2}$ exterior error coefficient, $C_{\mathrm{obs}}$ its point-observation coefficient, and $K_\nu$ the finite free bound in (9). Before handling the fixed core, one can choose the exterior radius to satisfy

$$
L\ge L_0,
\qquad
C_{\mathrm{row}}L^{-1/2}\le\frac{c_0}{4},
\qquad
4C_{\mathrm{obs}}K_\nu^2\mathfrak m_\nu^2L^{-1}
\le\frac{c_0}{4}.
\tag{23}
$$

These are explicit exterior absorption requirements. They expose the dependence on the child coercivity and point row, rather than making the final compact-core inverse quantitative. A bound of the form $N^{-1}$ relevant to the original accumulation question therefore needs additional rank control or a different mechanism. Improving $L^{2+\eta}$ to $L^2$ removes a real loss in the propagation input, but does not supply that missing rank factor.

## Boundary scope

Critical weighted norm continuity cannot be inferred even for the free threshold family. Let

$$
B(z)=w(K_c-z)^{-1}w,
\qquad B(0)=wK_c^{-1}w.
\tag{24}
$$

For $k\downarrow0$, use the unitary dilation $(U_kf)(c)=k^{9/2}f(kc)$ and take $z=ik^2$. Then

$$
U_k^{-1}B(ik^2)U_k
=w_k(K_c-i)^{-1}w_k,
\qquad
w_k(c)=(k^2+|c|^2)^{-1/2}.
\tag{25}
$$

The same formula with $K_c^{-1}$ holds for $B(0)$. Choose a nonzero $f$ supported in a fixed annulus and put $g=|c|^{-1}f$. Since $w_kf\to g$ in $L^2$,

$$
\liminf_{k\downarrow0}\|B(ik^2)-B(0)\|
\ge\frac{\operatorname{Im}\langle g,(K_c-i)^{-1}g\rangle}{\|f\|^2}
>0.
\tag{26}
$$

The zero operator in this difference is self-adjoint, and the displayed imaginary part is strictly positive by the free spectral theorem. Thus (4) gives boundedness without critical norm convergence. A norm limit at zero, if it existed, would have to be the zero Green operator by its local distributional equation. This observation concerns the free model and is not used as an unproved statement about the exact physical endpoint family.

For weights $s>1$, the accepted stronger-weight compactness argument still gives precompactness of the physical sandwiched family, but not uniqueness of its inhomogeneous clusters. The actual projected point equation has enough source decay to pass its free outgoing identity to each cluster. The remaining issue is the continuous-child and regular-channel interface. At the critical physical bound, a genuine cone cutoff produces

$$
(D_i-q)(\theta_i u_i)
=\theta_i h_i+[D_i,\theta_i]u_i,
\qquad [D_i,\theta_i]=O(\mathcal R^{-1}).
\tag{27}
$$

The last source is only unweighted $L^2$ when $u_i\in L^2_{-1}$. The current-matching identity cancels its leading **summed quadratic current**, but has not converted each channel equation into a global source with the critical input weight one. The point projection avoids this difficulty by the child's rapid tail; the internally continuous child sector does not. Thus the endpoint result does not yet supply the linear outgoing-condition transfer needed to compare two inhomogeneous boundary clusters. A coupled parametrix or a global radiation transfer controlling precisely (27) would close that additional step.

The new completed result is therefore (1)--(2), with the free scale and the remaining physical constants explicitly separated. No boundary-continuity theorem or uniform rank estimate is claimed.
