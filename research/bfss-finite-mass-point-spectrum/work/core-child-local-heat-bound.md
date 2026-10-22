# Returned child local heat bound

The actual supersymmetric child heat kernel has an explicit diagonal operator-norm bound that can be combined with the returned support and Yukawa selection. It applies at the original inverse-mass time to every returned child, including a small sibling. The resulting complete two-child and center trace bound is finite when no unthermalized infinite spectator remains. It keeps the full source covariance until a valid positive comparison and does not assume a product state.

The bound exposes a remaining positive cost of order $N^2\log L$. The known Yukawa decrement, of order $N^2/L^2$ on the largest child, is smaller at the mass-safe collar. An exact thermal-tail formula and a supersymmetric oscillator example also show why small rank in the uniform Fock measure need not mean small mass in the actual heat kernel.

This is a batch-77 forward result. The unit entry was reread in full. The accepted starting point is [the returned Yukawa capacity](core-child-yukawa-capacity.md), with exact source covariance (Y32), support and Fock moments. The complementary [conditional-entropy result](core-child-conditional-entropy.md) gives an actual-source constraint without a sharp-projection norm loss. No forum, partner unit, other research unit, or `AGENTS2.md` was accessed.

## Actual diagonal kernel

Use one child's own normalization

$$
d=k^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad
H=-h^2\Delta+V(y)+Y(y)\ge0,\qquad V\ge0.
\tag{H1}
$$

The full Clifford fiber has dimension $2^{8d}$. Its skew frequencies satisfy $\sum_{j=1}^{8d}\nu_j^2=16k|y|^2$. Hence

$$
\|Y(y)\|\le(kd)^{-1/2}\sqrt{8d}\sqrt{16k}\,|y|
=C_Y|y|,\qquad C_Y=8\sqrt2.
\tag{H2}
$$

Let $K_t(y,y')$ be the complete ambient matrix heat kernel. For $0<t\le\gamma$ and $0<q<1$,

$$
\boxed{\quad
0\le K_\gamma(y,y)\le K_t(y,y),\qquad
\|K_\gamma(y,y)\|\le
\frac{\exp\left(C_Yt|y|+C_Y^2h^2t^3/(4q)\right)}
{[4\pi h^2t(1-q)]^{n/2}}.
\quad}
\tag{H3}
$$

The operator-norm estimate is for the actual supersymmetric heat, not a scalar heat with its unbounded negative potential declared harmless.

For a proof, first restrict to a bounded Cartesian ball with the genuine Dirichlet form. The restricted form is nonnegative because it is a restriction of $H\ge0$. Functional calculus therefore gives $e^{-\gamma H_D}\le e^{-tH_D}$; approximate delta tests give the diagonal matrix inequality. On the bounded domain, the matrix Feynman–Kac formula follows from the Trotter product with the time-ordered finite-dimensional potential evolution. Taking its pathwise norm, dropping only the nonnegative scalar $V$, and then dropping the killed-path indicator gives

$$
\|K_t^D(y,y)\|\le
(4\pi h^2t)^{-n/2}
\mathbb E_t^{y,y}\exp\left(C_Y\int_0^t|X_s|\,ds\right).
\tag{H4}
$$

The bounded-potential bundle formula is also given in [Güneysu, Theorem 1.2](https://d-nb.info/1016118392/34). The bounded-domain reduction here avoids applying a global lower-bounded-potential hypothesis directly to the BFSS matrix potential.

Write $X_s=y+Z_s$ for the Brownian bridge with generator $h^2\Delta$. Each coordinate of $Z_s$ has variance

$$
\sigma_s^2=2h^2s(1-s/t)\le h^2t/2.
\tag{H5}
$$

Convexity in the time average, followed by Young's inequality and the Gaussian squared-norm moment, gives

$$
\begin{aligned}
\mathbb E\exp\left(C_Y\int_0^t|Z_s|\,ds\right)
&\le\frac1t\int_0^t\mathbb E e^{C_Yt|Z_s|}\,ds\\
&\le e^{C_Y^2h^2t^3/(4q)}
\frac1t\int_0^t\mathbb E e^{q|Z_s|^2/(h^2t)}\,ds\\
&\le e^{C_Y^2h^2t^3/(4q)}(1-q)^{-n/2}.
\end{aligned}
\tag{H6}
$$

This majorant is integrable for every fixed $t$. Dirichlet exhaustion converges to the accepted global form semigroup. The same path majorant permits passage to the kernel by dominated convergence, and the diagonal matrix comparison passes to the limit. This proves (H3). The norm estimate has discarded the quartic geometry; its later cost is consequently explicit rather than hidden.

## Time choice at the original mass scale

Choose any fixed $a>0$ and take

$$
q=\tfrac12,\qquad
t_y=\frac{ad}{1+|y|},\qquad
A_a=C_Ya+\frac{C_Y^2a^3}{2}.
\tag{H7}
$$

When $t_y\le\gamma$, equation (H3) yields

$$
\boxed{\qquad
\|K_\gamma(y,y)\|\le
\left[\frac{d(1+|y|)}{2\pi a}\right]^{n/2}e^{A_ad}.
\qquad}
\tag{H8}
$$

Here the short comparison time may depend on the endpoint: it is used only in the pointwise diagonal monotonicity of the same fixed heat kernel. It is not a variable-time source frame.

At the original mass time $\beta=b\mathfrak m_N^{-1}$, exact rank inheritance gives

$$
\gamma_k=\beta s_{N,k}
=b\,d_kN k^{1/3},\qquad
s_{N,k}=\frac{d_k}{d_N}(k/N)^{1/3},\qquad
\mathfrak m_N=d_N^{-1}N^{-4/3}.
\tag{H9}
$$

Thus $t_y\le\gamma_k$ for every child $k\ge2$ and every endpoint once $a\le bN2^{1/3}$. The original time is retained in the source comparison. Only the subsequent upper bound on its diagonal kernel uses a shorter time through positivity.

## Selected local child trace

Let $R_k=L/\lambda_{N,k}$ be the actual own-coordinate radius and define

$$
\mathcal B_k(R)=
2^{8d_k}e^{A_ad_k}
\left[\frac{eR^2(1+R)}{9a}\right]^{9d_k/2}.
\tag{H10}
$$

The Euclidean ball volume and $\Gamma(n/2+1)\ge(n/(2e))^{n/2}$ imply

$$
\int_{|y|\le R_k}
\operatorname{tr}_{\mathcal F_k}K_{\gamma_k}(y,y)\,dy
\le\mathcal B_k(R_k).
\tag{H11}
$$

On a selected child retain the scalar inner cutoff $\chi$ and the actual support mask, including its operator-radius cut. The bounded projection is $P=\mathbf1_{\{Y_k\le-\theta B_k\}}$, $0<\theta<1$. The accepted Fock moment bound gives, on this observed support,

$$
\operatorname{rank}P(y)\le2^{8d_k}e^{-\Delta_k},\qquad
\Delta_k=
\frac{\theta^2 k\lambda_{N,k}^2N\rho_-^2}{16M^2L^2}.
\tag{H12}
$$

Combining it with the actual positive diagonal kernel gives

$$
\operatorname{tr}(P(y)K_{\gamma_k}(y,y))
\le\operatorname{rank}P(y)\,\|K_{\gamma_k}(y,y)\|.
\tag{H13}
$$

It follows that the selected local trace, with its true mask, is bounded by $e^{-\Delta_k}\mathcal B_k(R_k)$. The mask is enlarged to the radius-$R_k$ ball only **after** the factor $e^{-\Delta_k}$ has been applied on its valid support. No operator-radius estimate outside the original mask is asserted.

## Complete two-child capacity

On one returned good label the complete canonical product is

$$
H_{\rm prod}=s_{N,m}H_m+s_{N,n}H_n-h_N^2\Delta_r,
\qquad m+n=N.
\tag{H14}
$$

Its ambient heat factorizes as an operator. Its source covariance need not factorize. Let $F=\chi P W$, where $W$ is the actual correlated scalar support mask, and select the larger child, denoted $m$. Retain $W^2$ inside the joint diagonal integral first. If its support is contained in

$$
|y_m|\le R_m,\qquad |y_n|\le R_n,\qquad r\in\Omega_r,
\tag{H15}
$$

the subsequent scalar enlargement to this product enclosure yields

$$
\boxed{\quad
\operatorname{Tr}(F e^{-\beta H_{\rm prod}}F^*)
\le
2^8|\Omega_r|(4\pi\beta h_N^2)^{-9/2}
e^{-\Delta_m}\mathcal B_m(R_m)\mathcal B_n(R_n).
\quad}
\tag{H16}
$$

The factor $2^8$ is the relative-center Clifford dimension. The actual center shell permits $|\Omega_r|\le|B_9|(2X)^9$. No component gauge singlet hypothesis is needed: the physical trace is bounded by the ambient one. Every additional thermally controlled canonical factor can be kept in the same joint integral. A finite spectator contributes at most its dimension; an infinite unthermalized spectator prevents a finite bound from the ambient identity comparison alone.

For the full source covariance the already established positive comparison is

$$
\mathcal C_{\beta,\theta}
=F e^{-\beta H_{\rm ret}/2}C_{\rm ret}e^{-\beta H_{\rm ret}/2}F^*
\le F e^{-\beta H_{\rm ret}}F^*.
\tag{H17}
$$

Equation (H16) bounds a good diagonal trace contribution of the right side. All cross-label blocks remain in the left side and in its retained-rank count. Trace additivity may sum the good contributions after (H17), but that does not justify replacing the actual covariance by independent child covariances. The fallback contribution remains its own native capacity and has no new bound in this note. For a continuous analysis-label measure, the actual measure and any source weights must likewise remain; an uncontrolled total label measure cannot be assigned a finite counting factor.

At the original mass time, the center factor is at most a fixed constant times $X^9N^3$. For two children, the exact dilations obey

$$
\sum_{k\in\{m,n\}}d_k\log(1/\lambda_{N,k})\le CN^2.
\tag{H18}
$$

Indeed $\log(1/\lambda_{N,k})=(5/6)\log(N/k)+O(1)$ uniformly for $k\ge2$, and $\sum k^2\log(N/k)\le CN^2$. With $D_z=9(d_m+d_n)$ and $L\ge1$, (H10) and (H16) therefore have the logarithmic upper bound

$$
\boxed{\qquad
\frac32D_z\log L+O(N^2)+9\log X+3\log N
-c\frac{N^2}{L^2}.
\qquad}
\tag{H19}
$$

For $L=N^{1/6+\eta}$, the first term is $(1/4+3\eta/2)D_z\log N$, while the negative term is $-cN^{5/3-2\eta}$. Thus the explicit finite upper bound remains exponentially large. Keeping the stronger radius-dependent rank decrement improves order-$N^2$ terms near the outer support, but does not remove this $N^2\log L$ cost. The conditional-entropy benchmark reaches the same unresolved bosonic scale by a different argument.

## Actual thermal tail

At a fixed endpoint, let $K=K_\gamma(y,y)\ge0$. Functional calculus gives for every $s\ge0$

$$
P_{\{Y\le-\theta B\}}\le e^{-s(Y+\theta B)},
\qquad
\boxed{\quad
\operatorname{tr}(PK)
\le\inf_{s\ge0}e^{-s\theta B}
\operatorname{tr}(e^{-sY}K).
\quad}
\tag{H20}
$$

This is the correct Chernoff expression in the actual heat-weighted fiber. The earlier rank calculation instead uses the uniform Fock trace. If $K\ne0$, normalize $\rho_K=K/\operatorname{tr}K$. The logarithm of the normalized right side of (H20) is convex in $s$. Its right derivative at zero is

$$
-\theta B-\operatorname{tr}(\rho_KY).
\tag{H21}
$$

If $\operatorname{tr}(\rho_KY)\le-\theta B$, that derivative is nonnegative, so the infimum in (H20), divided by $\operatorname{tr}K$, is exactly one. The selected sector can already carry the typical thermal polarization. An ambient Fock Chernoff estimate does not bound the tilted actual heat in (H20).

## Exact cancellation example

Consider the supersymmetric oscillator product

$$
H_{\rm osc}=\sum_{j=1}^q
\left[-h^2\partial_{x_j}^2+
\frac{\mu_j^2}{h^2}x_j^2+\mu_j\sigma_j\right],
\qquad \mu_j>0,\qquad \sigma_j\in\{-1,1\}.
\tag{H22}
$$

It is nonnegative, and the bosonic zero-point energy is canceled by the all-negative fermion state. For $0<a_0<1$, set $P=\mathbf1_{\{Y\le-a_0\sum_j\mu_j\}}$. The all-negative state lies in $P$. Since the bosonic heat is identical in every fermion sector,

$$
\frac{\operatorname{tr}(P K_\beta(x,x))}
{\operatorname{tr}K_\beta(x,x)}
\ge\prod_j(1+e^{-2\beta\mu_j})^{-1}
\ge1-\sum_j e^{-2\beta\mu_j}.
\tag{H23}
$$

The same ratio bound holds for the full trace. For equal frequencies, its uniform Fock rank fraction satisfies

$$
\frac{\operatorname{rank}P}{2^q}\le e^{-a_0^2q/2}.
\tag{H24}
$$

Thus exponentially small ambient rank can coexist with almost total long-time heat mass. This is an exact example in the supersymmetric cancellation comparison class. It is not a proved lower bound for the full interacting BFSS heat on the returned core; transferring a frozen normal calculation there would require an additional interaction estimate.

## Remaining task

The new actual-kernel estimate controls every ordinary child and the complete center factor at the required inherited time. It produces a finite explicit good-branch bound and identifies its positive $N^2\log L$ cost. It also isolates the stronger object needed for a thermal improvement: the tilted actual heat in (H20), or an integrated estimate that retains the quartic and near-commuting geometry discarded in (H4).

The full correlated fallback capacity and the combined negative-rate estimate remain open. The pointwise Fock saving cannot by itself be counted a second time against a heat kernel that is already polarized into the same negative-Yukawa sector. Physics Atlas #70 remains unresolved.
