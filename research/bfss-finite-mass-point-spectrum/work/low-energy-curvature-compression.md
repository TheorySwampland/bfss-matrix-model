# Low-energy physical curvature compression

**Batch 80 update.** The [full rank-three threshold theorem](rank-three-curvature-threshold.md) improves rank-three compression, including the entire zero eigenspace and continuous spectrum, to $o(\sqrt E)$. Its actual paired squeeze/connection proof also gives a qualitative positive point gap at rank four. No useful rank-uniform constant is added.

Batch 77 continuation: the [complete physical refinement error](normal-curvature-threshold-error.md) is $O(E^{3/4})$, giving the full rank-two strict compression rate. The [rank-three point gap](point-rank-three-gap.md) follows by actual forced-child transfer; higher-rank continuous compression remains open.

At every fixed rank, the weak quadratic part of a physical charge has operator-norm compression tending to zero on the entire energy interval approaching zero. The interval includes the zero eigenspace, of arbitrary dimension. The proof retains the actual common-frame coefficient, its norm contraction, every proper physical child and every term of the one-refinement current. Local compactness is used only for the retained core.

This gives a new fixed-rank threshold statement. It supplies neither a rank-uniform estimate nor a rate smaller than the charge scale $\sqrt E$. An explicit common-square Dirac model below satisfies the analytic ingredients of this argument and has compression asymptotic to a nonzero multiple of $\sqrt E$; it is a boundary to the argument, not a BFSS counterexample. The new seventy-sixth-batch derivation is pending independent review.

## Result

Let $h_n\ge0$ be the physical relative Hamiltonian, let $Q_\alpha^2=h_n$, and let $M_{n,\alpha}$ be its signed weak quadratic form from [the physical virial domain](physical-virial-domain.md). Put

$$
P_n(E)=\mathbf1_{[0,E]}(h_n),\qquad P_n(0)=\mathbf1_{\{0\}}(h_n),\qquad
\omega_n(E)=\max_{1\le\alpha\le16}
\|P_n(E)M_{n,\alpha}P_n(E)\|.
\tag{1}
$$

Each compression in (1) is the bounded operator representing the compressed weak form. Then

$$
\boxed{\lim_{E\downarrow0}\omega_n(E)=0\qquad\text{for every fixed }n.}
\tag{2}
$$

The same conclusion holds for a real unit-spinor charge by finite-dimensional linearity. No ground-state uniqueness, finite-dimensional zero eigenspace, ground-state moment, child point-spectrum equation or asymptotic completeness is assumed.

The fixed-rank graph-form bound needed below follows already from the original weak-form theorem. The [polynomial curvature bound](physical-polynomial-curvature-form.md) improves its constants but is not needed for the qualitative limit. Its signed interpretation remains essential; no absolute-value multiplication estimate is used.

## Small-energy form modulus

Fix a rank $m$ at which (2) holds and choose $C_m<\infty$ so that

$$
|M_{m,\alpha}[v,w]|
\le C_m\bigl(q_m[v]+\|v\|^2\bigr)^{1/2}
\bigl(q_m[w]+\|w\|^2\bigr)^{1/2}.
\tag{3}
$$

This is valid after tensoring with any spectator space. It is also valid with a self-adjoint unitary grading on a separate spectator factor; that grading commutes with the child Hamiltonian and form, and splitting its two eigenspaces preserves the bound.

For later use consider a complete row $(\eta_j)_j$ of canonical binary slow coefficients. Each row has two proper physical children, a free relative center and any unchanged spectators. Write $q_{s,j}$ for its complete canonical energy and $M_{s,j,\alpha}$ for the graded sum of the two child multipliers. Suppose

$$
\sum_j\|\eta_j\|^2\le1,\qquad
\sum_jq_{s,j}[\eta_j]\le d.
\tag{4}
$$

Set $C_{<n}=\max_{m<n}C_m$ and $\omega_{<n}(\epsilon)=\max_{m<n}\omega_m(\epsilon)$, with both zero at rank one. For each child factor, split its coefficient by that child's actual spectral projection $\mathbf1_{[0,\epsilon]}(h_m)$ and its complement. This is an estimate on the original coefficient, not a substitution of a projected coefficient into the physical current.

There are two child occurrences per row. The sum of their low-component graph norms squared is at most $2+d$. Their high-component graph norms squared sum to at most $d(1+\epsilon^{-1})$, because each high child has energy at least $\epsilon$, and the sum of all child energies is bounded by the complete slow energy in (4). The low-low forms therefore cost at most $2\omega_{<n}(\epsilon)$, and (3) followed by row Cauchy--Schwarz gives

$$
\begin{aligned}
\left|\sum_jM_{s,j,\alpha}[\eta_j,\eta_j]\right|
\le{}&2\omega_{<n}(\epsilon)
 +2C_{<n}\sqrt{(2+d)d(1+\epsilon^{-1})}\\
&+C_{<n}d(1+\epsilon^{-1}),
\qquad 0<\epsilon\le1.
\end{aligned}
\tag{5}
$$

Let $\nu_{<n}(d)$ be the infimum of the right side over $\epsilon\in(0,1]$, and set $\nu_1(d)=0$. Taking, for example, $\epsilon=\sqrt d$ when $0<d\le1$ proves

$$
\boxed{\nu_{<n}(d)\longrightarrow0\quad(d\downarrow0),\qquad
\left|\sum_jM_{s,j,\alpha}[\eta_j,\eta_j]\right|
\le\nu_{<n}(d).}
\tag{6}
$$

The row sum in (5) retains its actual common norm budget. No factor counting charts, spectator states or child degeneracies is introduced.

## Actual one-refinement estimate

Fix $n$ and use the original physical root decomposition at a scalar floor $R\ge R_n^*$, with no spectator at this induction step. All constants below may depend on this fixed $n$ and the fixed scalar profiles. Write $a_{0,R}u$ for its retained core and $\eta_{j,R}$ for its actual common-band exterior coefficients. The [complete one-refinement current](gated-chart-current.md#complete-one-refinement-identity) is

$$
-3M_{n,\alpha}[u,u]+\mathfrak c_{C_{n,R,\alpha}}[u,u]
=-3M_{n,\alpha}[a_{0,R}u,a_{0,R}u]
-3\sum_jM_{s,j,\alpha}[\eta_{j,R},\eta_{j,R}]
+\mathcal E_{n,R,\alpha}[u],
\tag{7}
$$

where $\|C_{n,R,\alpha}\|\le C_n$ uniformly in $R$ and

$$
|\mathfrak c_{C_{n,R,\alpha}}[u,u]|
\le C_n q_n[u]^{1/2}\|u\|.
\tag{8}
$$

The weak-domain theorem extends (7) from the compact physical core to the full energy form domain. Every exterior child in (7) is an ordinary physical child. The free relative center has no quadratic multiplier.

The actual analysis map is a contraction:

$$
\|a_{0,R}u\|^2+\sum_j\|\eta_{j,R}\|^2\le\|u\|^2.
\tag{9}
$$

The [common-frame charge intertwiner](common-frame-connection.md), followed by its bounded geometric correction $D_\alpha^0-D_\alpha=K_\alpha$, gives the leading-one estimate

$$
\left(q_n[a_{0,R}u]+\sum_jq_{s,j}[\eta_{j,R}]\right)^{1/2}
\le(1+\kappa_{n,R})q_n[u]^{1/2}+\alpha_{n,R}\|u\|,
\quad
\kappa_{n,R}\le C_nR^{-3/2},\quad
\alpha_{n,R}\le C_nR^{-1}.
\tag{10}
$$

The estimate follows in the complete sixteen-charge row; it does not suppose that the corrected coefficient charges have the physical supersymmetry algebra. Dropping the nonnegative core energy in (10), every unit vector in $\operatorname{Ran}P_n(E)$ satisfies (4) with

$$
d_{n,R}(E)=\bigl((1+\kappa_{n,R})\sqrt E+\alpha_{n,R}\bigr)^2.
\tag{11}
$$

The complete current error also becomes small at this fixed rank. One may use the coarse all-form bound $C_nR^{-1/2}(q_n+\|\cdot\|^2)$. Keeping its low-energy dependence yields, for $0\le E\le1$,

$$
\boxed{\|P_n(E)\mathcal E_{n,R,\alpha}P_n(E)\|
\le C_n\bigl(R^{-1/2}\sqrt E+R^{-1}\bigr).}
\tag{12}
$$

Here the compressed object is the full error form in (7). To verify (12) from the accepted all-form budgets, their summed fast budget is $\mathfrak F\le C_n(E+R^{-1})$ on unit vectors in this spectral interval, and their coarser slow budget is bounded for $E\le1$. The retained-normal term is bounded by $C_n(R^{-2}\sqrt{\mathfrak F}+R^{-3/2}\sqrt{\mathfrak F})$. The complete normal-normal and removed-band terms are bounded by $C_nR^{-1/2}(\mathfrak F+\sqrt{\mathfrak F})$, which is at most the right side of (12). The original fast-tail term is $C_nR^{-1}(E+R^{-1})$. The full cutoff-current and scalar-patch terms cost $C_nR^{-1}$. These are all terms in the displayed current error; no removed band or original tail is omitted. Polarization of the uniform diagonal estimate gives (12).

## Compact retained core

Suppress $n,\alpha$ and write

$$
K_R=a_{0,R}Ma_{0,R}.
\tag{13}
$$

This is bounded multiplication with compact spatial support; it need not be compact as an operator on the full Hilbert space. Its graph sandwich is compact:

$$
B_R=(h+1)^{-1/2}K_R(h+1)^{-1/2}\quad\text{is compact}.
\tag{14}
$$

Indeed for a compactly supported scalar $\chi$, the map $\chi:D(q)\to H^1$ is bounded. On a slightly larger compact set the quadratic multiplier is bounded, and

$$
D(\chi u)=\chi Qu-\chi Mu+[D,\chi]u,
\qquad D^2=-\Delta/2.
\tag{15}
$$

The constant-symbol elliptic estimate controls the local $H^1$ norm by $\|u\|_q$. The compact embedding of this bounded-support $H^1$ space into $L^2$ gives compactness of $\chi(h+1)^{-1/2}$, hence (14). Restricting to the closed physical gauge-invariant subspace preserves compactness.

The bounded operators

$$
T_E=(h+1)^{1/2}P(E)
\tag{16}
$$

converge strongly to $P(0)$ as $E\downarrow0$ and are uniformly bounded for $E\le1$. Since $B_R$ is compact, multiplication on both sides upgrades that convergence to norm convergence. Thus

$$
\boxed{k_{n,R,\alpha}(E):=
\|P_n(E)K_RP_n(E)-P_n(0)K_RP_n(0)\|
\longrightarrow0\quad(E\downarrow0).}
\tag{17}
$$

The localized ground block in (17) is generally nonzero and must be retained. Replacing it by zero would be an incorrect use of the global ground-state Ward identity.

## Ground cancellation and induction

The physical virial-domain theorem gives

$$
P_n(0)M_{n,\alpha}P_n(0)=0.
\tag{18}
$$

For every zero vector, $Q_\alpha u=0$, so its diagonal weak multiplier is zero; polarization gives (18) on the entire zero eigenspace. This uses no rank or moment bound on that space.

Apply (7) to a unit zero vector. Its bounded correction commutator vanishes exactly. Equations (6), (9)--(12) imply

$$
\|P_n(0)K_RP_n(0)\|
\le\nu_{<n}(d_{n,R}(0))+C_nR^{-1}.
\tag{19}
$$

In particular the localized ground block is controlled by the actual exterior child forms, rather than dropped. Next apply (7) to an arbitrary unit vector in $\operatorname{Ran}P_n(E)$ and use (17), (19), the common contraction and the child modulus. Taking the maximum over the sixteen charges gives the two-scale inequality

$$
\boxed{
\begin{aligned}
\omega_n(E)\le{}&k_{n,R}(E)
+\nu_{<n}(d_{n,R}(E))+\nu_{<n}(d_{n,R}(0))\\
&+C_n\sqrt E+C_n\bigl(R^{-1/2}\sqrt E+R^{-1}\bigr),
\qquad k_{n,R}(E)=\max_\alpha k_{n,R,\alpha}(E).
\end{aligned}}
\tag{20}
$$

The harmless constants absorb the factor three in (7) and both ground and interval errors.

Rank one has no multiplier, so (2) is immediate there. Suppose it holds at all proper children. For any fixed small $\epsilon>0$, use the right side of (5) to bound the two child terms in (20), then let $E\downarrow0$ with $R$ fixed. Equation (17) eliminates the core difference. Let $R\to\infty$ next; (10) gives $d_{n,R}(0)\to0$, so all terms in (5) except $2\omega_{<n}(\epsilon)$ disappear. Finally let $\epsilon\downarrow0$ and use the child induction. This proves (2).

This explicit order of limits avoids any continuity assumption on the infimum defining $\nu_{<n}$. It also shows why a small norm of the discarded frame alone would not suffice: the proof needs the leading-one energy allocation (10), the full current error (12), and the common row budget (9).

## Form consequence

The result extends from spectral intervals to arbitrary vectors of small mean energy. At each fixed rank, for every $\eta>0$ there is a finite $L_n(\eta)$ such that

$$
\boxed{|M_{n,\alpha}[u,u]|
\le\eta\|u\|^2+L_n(\eta)q_n[u],
\qquad u\in D(q_n).}
\tag{20a}
$$

To prove this, choose $0<\epsilon\le1$ so that $\omega_n(\epsilon)\le\eta/2$. The same low/high spectral split as in (5), now for a single vector, gives

$$
\begin{aligned}
|M_{n,\alpha}[u,u]|
\le{}&\omega_n(\epsilon)\|u\|^2
+2C_n\sqrt{(1+\epsilon)(1+\epsilon^{-1})}\,\|u\|q_n[u]^{1/2}\\
&+C_n(1+\epsilon^{-1})q_n[u].
\end{aligned}
\tag{20b}
$$

Young's inequality proves (20a), for example with $L_n(\eta)=C_n(1+\epsilon^{-1})+2C_n^2(1+\epsilon)(1+\epsilon^{-1})/\eta$. Consequently the signed multiplier tends to zero uniformly on normalized form vectors whose mean physical energy tends to zero. This statement applies to forced coefficients as form vectors; it does not require them to be eigenvectors. The unknown threshold $\epsilon=\epsilon_n(\eta)$ prevents (20a) from becoming a useful quantitative rank estimate by itself.

## Rate boundary

Equation (20) contains the local compactness modulus $k_{n,R}(E)$ and the lower-rank spectral modulus. Neither accepted input assigns a power of $E$ to them. In particular (2) cannot be substituted for $o(\sqrt E)$ in a charge current.

There is an exact abstract obstruction to inferring that strict rate from the analytic assumptions just used. It preserves a common-square sixteen-charge algebra, ordinary dilation, a zero ground compression, local compactness, a bounded exterior correction, an exact exterior current and leading-one energy allocation. It is one-dimensional and has a different multiplication potential, so it is not an actual BFSS channel.

On $L^2(\mathbb R)\otimes\mathbb C^{256}$ let $p=-i\partial_x$ and let the Hermitian matrices $\Gamma_\alpha$ obey $\{\Gamma_\alpha,\Gamma_\beta\}=2\delta_{\alpha\beta}I$. For $c>0$ put

$$
V(x)=\frac{c}{\sqrt{1+x^2}},\qquad q=p+V,
\qquad Q_\alpha=\Gamma_\alpha q,\qquad H=q^2,
\qquad A=\frac12(xp+px).
\tag{21}
$$

If $\Phi'=V$ and $U=e^{-i\Phi}$, then $q=UpU^*$. Thus $H$ has no zero eigenvector, $\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}H$, and localized energy resolvents are compact. On the compact smooth core,

$$
i[Q_\alpha,A]=Q_\alpha-3\mathcal M_\alpha,
\qquad
\mathcal M_\alpha=\Gamma_\alpha m(x),\qquad
m(x)=\frac{V+xV'}3=\frac{c}{3(1+x^2)^{3/2}}.
\tag{22}
$$

The bounded form $\mathcal M_\alpha$ is infinitesimally form bounded. It is named separately because the BFSS identification of curvature with a homogeneous quadratic multiplication term is not part of this example.

Choose a real smooth partition $a_{0,R}^2+a_{1,R}^2=1$, with $a_{0,R}=1$ on $|x|\le R$, supported in $|x|\le2R$, and $\sum_j|a'_{j,R}|^2\le C/R^2$. Define

$$
C_R(x)=3\int_{-\infty}^x a_{1,R}(t)^2m(t)\,dt.
\tag{23}
$$

It is bounded by $3\|m\|_{L^1}=2c$, uniformly in $R$, and in fact its norm is $O(R^{-2})$. The exact exterior current is

$$
-3\mathcal M_\alpha+i[Q_\alpha,C_R]
=-3a_{0,R}\mathcal M_\alpha a_{0,R}.
\tag{24}
$$

There is no child curvature and no error. For the exterior coefficient $\eta_R=a_{1,R}U^*u$,

$$
\begin{aligned}
\|a_{0,R}u\|^2+\|\eta_R\|^2&=\|u\|^2,\\
\|q a_{0,R}u\|^2+\|p\eta_R\|^2
&=\|qu\|^2+\sum_{j=0}^1\|a'_{j,R}u\|^2.
\end{aligned}
\tag{25}
$$

This gives (10) with $\kappa_R=0$ and $\alpha_R=O(R^{-1})$.

Nevertheless the threshold compression is exactly of charge order. Put $\delta=\sqrt E$. Since $U$ commutes with $m$, the compression has the same norm as $\mathbf1_{[-\delta,\delta]}(p)m\mathbf1_{[-\delta,\delta]}(p)$. With $\widehat m(k)=\int e^{-ikx}m(x)\,dx$, Fourier restriction and the unitary rescaling $k=\delta s$ identify its quotient by $\delta$ with the operator on $L^2([-1,1])$ having kernel

$$
\frac1{2\pi}\widehat m(\delta(s-t)).
\tag{26}
$$

Because $m\in L^1$, these kernels converge uniformly, hence in Hilbert--Schmidt norm, to the constant $\int m/(2\pi)=c/(3\pi)$. Its rank-one operator has norm $2c/(3\pi)$. Therefore

$$
\boxed{
\|\mathbf1_{[0,E]}(H)\mathcal M_\alpha\mathbf1_{[0,E]}(H)\|
=\left(\frac{2c}{3\pi}+o(1)\right)\sqrt E.
}
\tag{27}
$$

Thus the analytic recursion and compactness inputs alone cannot force $o(\sqrt E)$. Additional information using the actual BFSS quadratic potential, its nine-dimensional centers or a threshold resolvent estimate is needed for that stronger conclusion. No actual BFSS counterchannel at order $\sqrt E$ has been established here.

## Consequence and remaining gap

The theorem now controls the full zero-energy endpoint in operator norm at each fixed rank, including continuous low-energy states and arbitrary mixtures with the ground space. For an actual positive point energy $e\le E$, the physical eigenspace Ward compression gives $P_{\{e\}}M_{n,\alpha}P_{\{e\}}=Q_\alpha P_{\{e\}}/3$, so

$$
\omega_n(E)\ge\frac{\sqrt e}{3}
\quad\text{whenever a positive eigenvalue }e\le E\text{ exists}.
\tag{28}
$$

The qualitative limit (2) is consistent with (28). It excludes no sequence of positive eigenvalues by itself, and its constants and moduli have no proved uniform control as $n$ increases. In particular it does not decide finite-mass accumulation in the original question.

There is nevertheless an absolute low-window consequence for the physical Ward leakage. Fix $n$ and let $\psi_j$ be normalized actual point vectors with $h_n\psi_j=E_j\psi_j$ and $E_j\downarrow0$. Whenever the strong multiplier is available, put $R_{j,\alpha}=M_{n,\alpha}\psi_j-Q_\alpha\psi_j/3$; without that domain premise the following compressed expression is still well defined by the weak form. For every fixed $c>0$,

$$
\boxed{
\|P_n(cE_j)R_{j,\alpha}\|
\le\omega_n(\max\{1,c\}E_j)+\frac{\sqrt{E_j}}3
\longrightarrow0.
}
\tag{29}
$$

Indeed both the input and the compressed output lie within the larger interval in (29), while $\|Q_\alpha\psi_j\|=\sqrt{E_j}$. If $c<1$, the charge term is removed exactly by the projection. The same inequality holds in operator norm on an orthonormally represented finite charge multiplet, and hence in its normalized column-average norm. Thus this is absolute vanishing of the physical leakage in a shrinking low-energy window, without division by the total leakage norm. It does not identify the physical leakage with the canonical connection source, and it has no proved uniformity as the rank varies.

The exact unit entry was read in full; the forum is closed and there is no partner unit. The proof uses only the cited own-unit current, common-frame and weak-form results, plus the local compactness derivation displayed here. The one-dimensional model is a separate analytic test of the inference, not external evidence about BFSS. The next meaningful improvement would be an actual quantitative threshold estimate for the local compactness modulus and the recursive child modulus, with the required rank control.
