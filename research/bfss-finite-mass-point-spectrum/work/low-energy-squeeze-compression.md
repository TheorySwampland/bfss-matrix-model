# Low-energy physical squeeze compression

Batch 77 continuation: the [normal-current threshold theorem](normal-curvature-threshold-error.md) removes the additive normal budget and controls the complete physical error below the charge scale. Its rank-two corollary and the [actual source transfer](source-compatible-curvature-transfer.md) yield a [rank-three point gap](point-rank-three-gap.md). The all-form ground/high-energy obstruction below remains valid.

The actual bounded Gaussian correction to physical dilation is smaller than a general bounded observable on the reduced low-energy spectral interval. Its two fast legs are exactly a retained ground line and a normal squeeze line. Combining that structure with the accepted reduced Hardy inequality gives an explicit compression rate and removes its commutator from the possible leading charge-scale obstruction.

The result does not give the same rate for the full quadratic multiplier. The complete normal-normal and removed-band current estimates still contain a precise inverse-radius contribution, and the proper child coefficients are forced form vectors. These two remaining issues are recorded below. This seventy-sixth-batch continuation is a new derivation, pending independent review.

## Result

Fix the physical rank $n$ and a sufficiently large fixed floor $R$. Let

$$
P_n^+(E)=\mathbf1_{(0,E]}(h_n),\qquad
C_{n,R}=A_{{\rm K},n,R}-A_{0,n}
\tag{1}
$$

be the actual bounded correction in [the physical squeeze observable](physical-squeeze-current.md#actual-gated-physical-squeeze-observable). Use the positive reduced Hardy coefficient $a_n$ from [the reduced Hardy theorem](reduced-hardy-form.md), with the ground-space premise at that theorem's stated scope. Then, as $E\downarrow0$,

$$
\boxed{
\|P_n^+(E)C_{n,R}P_n^+(E)\|
\le C_{n,R}^* E^{1/3},
\qquad
\|P_n^+(E)\mathfrak c_{C_{n,R},\alpha}P_n^+(E)\|
\le 2C_{n,R}^*E^{5/6}.
}
\tag{2}
$$

The constant $C_{n,R}^*$ is a scalar, distinguished from the operator in (1), and need not be uniform in rank. The second object in (2) is the bounded compression of the weak charge commutator. No invariance of the charge domain under $C_{n,R}$ is assumed.

At the same fixed floor, the retained physical curvature core obeys

$$
\boxed{
\|P_n^+(E)a_{0,R}M_{n,\alpha}a_{0,R}P_n^+(E)\|
\le C_n a_n^{-1}R^4 E.
}
\tag{3}
$$

Thus the reduced retained core and the bounded squeeze commutator are both $o(\sqrt E)$ at fixed rank and floor. This strengthens two pieces of the [qualitative curvature compression](low-energy-curvature-compression.md); it does not change the status of its remaining terms.

## Exact normal leg

In an original chart, retain its actual section $J_j\eta=\chi_j^{\rm f}\eta$, normal projection $Z_j=I-J_jJ_j^*$, band factor $\sigma_j$, original fast gate $\zeta_j$ and root scalar $a_j$. The auxiliary collar is on its plateau on these actual supports. Put

$$
s_j=A_{t_j}J_j,\qquad
v_j=U_j\zeta_ja_ju,\qquad
\eta_j=\sigma_jJ_j^*v_j,\qquad
w_j=\sigma_jZ_jv_j.
\tag{4}
$$

The Gaussian identity gives $J_j^*s_j=0$ and $\|s_j\|\le C_n$. The complete physical correction is the patched version of $-3(J_js_j^*+s_jJ_j^*)/2$. Consequently its diagonal form is exactly

$$
\boxed{\langle u,C_{n,R}u\rangle
=-3\operatorname{Re}\sum_j\langle s_j\eta_j,w_j\rangle.}
\tag{5}
$$

All gate and band factors occur in (4). There is no retained-retained term in (5), and no replacement of the root map by independent channels.

For a large auxiliary radius $S\ge C_nR$, take a real smooth pair $\theta_0(B/S)^2+\theta_1(B/S)^2=1$, with $\theta_0$ supported in $B\le2S$ and $\theta_1$ supported in $B\ge S$. Here $B=B_j$ is the actual slow radius of the matching chart. These scalar factors commute with its fiber operators $J_j,s_j,Z_j,\sigma_j$ and $\zeta_j$. Inserting the square partition into (5) therefore splits its form into the two radius pieces exactly, without a commutator error.

The inner piece has both fast endpoints in the original tube $|t_j|\le2$, so $r^2=B_j^2+|t_j|^2\le C S^2$. The common root norm budget and boundedness of the fiber correction imply

$$
|\langle u,C_{n,R}u\rangle_{\rm inner}|
\le C_n\|\mathbf1_{\{r\le CS\}}u\|^2.
\tag{6}
$$

The reduced Hardy inequality, for a unit vector $u\in\operatorname{Ran}P_n^+(E)$, gives

$$
\|\langle r\rangle^{-1}u\|^2\le a_n^{-1}E,
\qquad
|\langle u,C_{n,R}u\rangle_{\rm inner}|
\le C_n a_n^{-1}S^2E.
\tag{7}
$$

## Actual exterior budget

The outer coefficient in (5) is the original $\theta_1(B_j/S)\eta_j$, with matching normal coefficient $\theta_1(B_j/S)w_j$. The normal fast-gap estimate and the accepted all-form tube budget yield

$$
\sum_j\|\theta_1w_j\|^2
\le C_nS^{-1}\bigl(q_n[u]+S^{-1}\|u\|^2\bigr),
\qquad
\sum_j\|\theta_1\eta_j\|^2\le\|u\|^2.
\tag{8}
$$

For precision, this uses the same local estimates as [the actual normal budget](gated-chart-current.md#actual-normal-budget), with the scalar factor $\theta_1(B_j/S)$ inserted before applying them. On its support the original radial factor is already on its exterior plateau. The extra scalar derivative costs $C_nS^{-2}\|u\|^2$ in the summed IMS budget: on the fixed fast tube, $|\nabla_X B_j|\le C_n$, so $|\nabla_X\theta_1(B_j/S)|\le C_n/S$, and the matching root factors retain their square-sum bound. The radius derivative bound follows directly from differentiating the block projection: its derivative costs $C/g_j$, its insertion beside a slow matrix costs at most $C B_j/g_j$, and the actual ordered cone has $B_j/g_j\le C_n$. The original root derivative has the same inverse-radius budget there. The measured original fast-gate loss remains at most $C_nS^{-1}\|u\|^2$. Thus the summed local fast budget is $C_n(q_n[u]+S^{-1}\|u\|^2)$. Its fast-gap moment is $\sum_j\int B_j|\theta_1w_j|^2\le C_n$ times this budget, and $B_j\ge S$ proves (8). No new projection or modified fast vacuum is introduced.

Applying row Cauchy--Schwarz to the outer part of (5) now gives

$$
|\langle u,C_{n,R}u\rangle_{\rm outer}|
\le C_n\left(S^{-1/2}\sqrt E+S^{-1}\right)
\tag{9}
$$

for every unit $u\in\operatorname{Ran}P_n^+(E)$. Combine (7) and (9):

$$
\|P_n^+(E)C_{n,R}P_n^+(E)\|
\le C_n\left(a_n^{-1}S^2E+S^{-1/2}\sqrt E+S^{-1}\right).
\tag{10}
$$

For sufficiently small $E$, take $S=E^{-1/3}$; it exceeds the required fixed floor. Equation (10) proves the first part of (2). Since $Q_\alpha$ preserves $\operatorname{Ran}P_n^+(E)$ and has norm at most $\sqrt E$ there, the weak compressed commutator is a commutator of two bounded compressed operators. Hence

$$
\|P_n^+(E)\mathfrak c_{C_{n,R},\alpha}P_n^+(E)\|
\le2\sqrt E\,\|P_n^+(E)C_{n,R}P_n^+(E)\|,
\tag{11}
$$

proving the second assertion. Finally $\|M_{n,\alpha}(X)\|\le C_nr^2$ and $\operatorname{supp}a_{0,R}\subset\{r\le C_nR\}$. Combining these with (7) at $S=C_nR$ proves (3).

## Remaining inverse-radius estimate

The new squeeze estimate does not remove the complete normal-normal or removed-band terms of the physical current. Their accepted estimates contain

$$
C_nR^{-1/2}\sqrt{\mathfrak F_R\,\|u\|^2},
\qquad
\mathfrak F_R\le C_n\bigl(q_n[u]+R^{-1}\|u\|^2\bigr).
\tag{12}
$$

In the normal-normal calculation, the slow multiplier pairing is bounded through $R^{-1/2}\sqrt{VW}$, where $W$ is the fast-gap moment and $V$ the normal slow potential budget. The established bounds are $W\le C_n\mathfrak F_R$ and $K+V\le C_n(\mathfrak F_R+\|u\|^2)$. Their second summand produces (12). The removed common band has the corresponding cross term. These are terms in the complete physical current, unlike an isolated auxiliary connection Euler defect.

At the level of the available floor estimates, (12) costs

$$
C_n\bigl(R^{-1/2}\sqrt E+R^{-1}\bigr).
\tag{13}
$$

Taking $R$ to depend on energy does not close this estimate together with (3). For $R=E^{-b}$, the core estimate is $O(E^{1-4b})$, which is $o(\sqrt E)$ only if $b<1/8$, whereas the $R^{-1}$ term in (13) would require $b>1/2$. This incompatibility is a limitation of these proved estimates, not evidence that the actual remainder has that size.

Keeping local radius weights instead of replacing them by the floor exposes the critical issue: the cross term can have the size of an inverse-radius expectation. The reduced Hardy inequality gives only

$$
\langle u,\langle r\rangle^{-1}u\rangle
\le a_n^{-1/2}\sqrt{q_n[u]}\,\|u\|.
\tag{14}
$$

Nine-dimensional free-center scaling does not improve (14) to little-oh uniformly on a full low-energy interval. If a normalized Schwartz function $g$ on $\mathbb R^9$ has Fourier support in $|k|\le1$, the free-center states $u_\delta(z)=\delta^{9/2}g(\delta z)$ have energy at most $\delta^2/2$ and

$$
\langle u_\delta,\langle z\rangle^{-1}u_\delta\rangle
=\delta\int_{\mathbb R^9}|y|^{-1}|g(y)|^2\,dy+o(\delta).
\tag{15}
$$

The integral is finite and positive. This is a statement about the actual free-center kinematics, not a construction of a BFSS spectral vector or a proof of a nonzero BFSS current coefficient. Additional cancellation in the actual normal terms could still remove the obstruction in (12).

## Forced-child limitation

For actual positive point vectors the [wavelength escape result](stopped-wavelength-escape.md) improves the inverse-radius norm to $o(\sqrt E)$ at fixed rank. That improvement can make an established inverse-radius pairing negligible on that actual point vector. An extracted ordinary child coefficient is not a point vector of its child Hamiltonian, so the same conclusion cannot be propagated to it merely from its low mean energy.

There is also a spectral-to-form rate issue even if a stronger child spectral compression were separately proved. The high/low split used for qualitative compression has a cross term proportional to $\sqrt{d(1+\epsilon^{-1})}$ for a normalized child row of mean energy $d$. Dividing by $\sqrt d$ leaves a non-small coefficient. Thus the qualitative argument does not promote an assumed child $o(\sqrt E)$ spectral compression to a row-stable $o(\sqrt d)$ form estimate. A controlled physical child spectral allocation or an additional half-energy form estimate would be needed.

In fact a uniform $o(\sqrt d)$ form bound on all normalized small-mean-energy child vectors is false for the actual BFSS multiplier. Let $m\ge2$ and let $\Omega_m$ be its normalized stipulated zero state. Its accepted finite fourth moment makes $M_{m,\alpha}\Omega_m\in L^2$. This vector is nonzero: $M_{m,\alpha}(X)^2=V_B(X)I$, while the zero set of the nontrivial potential polynomial $V_B$ has Lebesgue measure zero. The global ground Ward identity makes it orthogonal to the zero eigenspace. Consequently there is a fixed physical energy interval $[a,b]\subset(0,\infty)$ such that

$$
g=\mathbf1_{[a,b]}(h_m)M_{m,\alpha}\Omega_m\ne0,
\qquad v=g/\|g\|,
\qquad d_v=q_m[v]\in[a,b].
\tag{16}
$$

The actual physical vectors $u_t=(\Omega_m+t v)/\sqrt{1+t^2}$ satisfy

$$
\begin{aligned}
q_m[u_t]&=\frac{t^2d_v}{1+t^2},\\
M_{m,\alpha}[u_t,u_t]
&=\frac{2t\|g\|+t^2M_{m,\alpha}[v,v]}{1+t^2},\\
\lim_{t\downarrow0}
\frac{|M_{m,\alpha}[u_t,u_t]|}{q_m[u_t]^{1/2}}
&=\frac{2\|g\|}{\sqrt{d_v}}>0.
\end{aligned}
\tag{17}
$$

This construction uses an actual BFSS ground state, multiplier and spectral projection. It does not furnish a counterexample on $\operatorname{Ran}\mathbf1_{[0,E]}(h_m)$: its small component $tv$ remains in the fixed interval $[a,b]$ as the mean energy tends to zero. It establishes exactly why low mean energy of a forced ordinary child is insufficient for the desired strict rate. An actual source estimate that suppresses such fixed positive-energy tails more strongly could avoid (17), but that suppression must be proved for the original coefficient.

The concrete completed advance here is (2), including its exact normal-leg derivation and all original gates. The retained core estimate (3) removes a second local issue. The remaining work is a sharper actual estimate or cancellation for (12), followed by a rate-preserving treatment of the ordinary forced children. No positive-point exclusion or rank-uniform threshold rate is claimed.
