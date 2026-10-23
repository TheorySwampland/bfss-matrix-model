# Exact thermal polar flow and actual covariance noise

**Batch 83 update.** The [sharp force Casimir](core-sharp-force-casimir.md) improves the valid coarse $8N$ bound below to the sharp $16N$ gap on the full matrix space orthogonal to the identity. The actual linear thermal field has Casimir eigenvalue $50N$; that eigenvalue is not assigned to the nonlinear thermal polarization. The [Bures calibration](core-thermal-bures-calibration.md) uses these constants to obtain a geometric floor, whose application still requires the actual density debit.

**Batch 82 update.** The [native-time commutator theorem](core-thermal-commutator-rate.md) uses this exact memory flow and force noise to prove a positive sufficient loss linear in time, although its explicit rate remains too small to overcome the scalar well. The [exact polar-loss theorem](core-thermal-polar-loss.md) adds a positive endpoint determinant and exhibits noncommuting palindrome paths with bounded total loss at fixed-rank large time. That deterministic limitation does not upper-bound the true entropy under the actual stochastic path measure.

## Result

The Gaussian memory in [the chronological entropy identity](core-thermal-path-entropy.md) obeys an exact differential equation. It gives a polynomial bound on its covariance velocity without a small-time expansion. The actual BFSS covariance also has a non-exponential spatial-gradient lower bound, derived from the complete adjoint–Clifford Casimir. Its Laplacian has an explicit polynomial bound. These estimates apply at every finite native time and retain all soft modes.

The new bounds supply the drift and quadratic variation needed for a pathwise entropy argument. They do not assert typicality under a conditioned or Gibbs-weighted bridge, nor a small complete physical heat trace. This batch-81 derivation is pending independent review.

## Exact polar evolution

Use normalized time $0<\theta\le1$ and the actual one-particle evolution and memory

$$
R_\theta'=R_\theta G_\theta,\qquad
S_\theta=R_\theta^*R_\theta,\qquad
H_\theta=\frac1{2\theta}\log S_\theta,\qquad
C_\theta=f(H_\theta),\qquad f(a)=(1+e^a)^{-1}.
\tag{1}
$$

The current thermal generator $G_\theta$ is continuous and Hermitian. The memory $H_\theta$ is continuously differentiable for $\theta>0$. In its instantaneous eigenbasis, with eigenvalues $h_i$, differentiation of $S_\theta'=G_\theta S_\theta+S_\theta G_\theta$ gives

$$
\boxed{
\theta H_\theta'=\mathcal K_{\theta,H_\theta}(G_\theta-H_\theta),
\qquad
(\mathcal K_{\theta,H}X)_{ij}
=k(\theta(h_i-h_j))X_{ij},
\quad k(x)=x\coth x,\quad k(0)=1.
}
\tag{2}
$$

Indeed the divided difference of the logarithm multiplies $(G S+S G)_{ij}$ by $(\log s_i-\log s_j)/(s_i-s_j)$, with $s_i=e^{2\theta h_i}$. This gives $2k(\theta(h_i-h_j))G_{ij}$ for $(\log S)'$. The diagonal multiplier equals one and hence fixes $H$ itself, proving (2). Degeneracies are included by continuity.

Equivalently, the complete deviation from memory is

$$
G_\theta-H_\theta
=\theta\,\mathcal L_{\theta,H_\theta}(H_\theta'),
\qquad
(\mathcal L_{\theta,H}X)_{ij}
=\frac{\tanh(\theta(h_i-h_j))}{\theta(h_i-h_j)}X_{ij}.
\tag{3}
$$

This is an exact identity, not replacement of the polar memory by an arithmetic average.

The covariance derivative has off-diagonal entries

$$
(C_\theta')_{ij}
=[f(h_i)-f(h_j)]\coth(\theta(h_i-h_j))
(G_\theta-H_\theta)_{ij},
\tag{4}
$$

with diagonal coefficient $f'(h_i)/\theta$. Since $|f(a)-f(b)|\le\min\{1,|a-b|/4\}$ and $|\coth x|\le1+|x|^{-1}$,

$$
\boxed{
\|C_\theta'\|_{\mathrm{HS}}
\le\left(1+\frac1{4\theta}\right)\|G_\theta-H_\theta\|_{\mathrm{HS}}
\le2L\sqrt m\left(1+\frac1{4\theta}\right)
}
\tag{5}
$$

whenever $\sup_{a\le\theta}\|G_a\|\le L$ and the one-particle dimension is $m$. The accepted polar singular-value estimate gives $\|H_\theta\|\le L$. No exponential in $L$ appears in (5).

## Hard spectral mismatch and rotation

The full Gaussian relative entropy has a useful all-time lower bound that does not require a generator norm cap. In eigenbases of $H$ and $G$, let $w_{ij}=|\langle u_i,v_j\rangle|^2$. The exact covariance entropy formula gives

$$
D(\varrho_H\Vert\varrho_G)
=\frac12\sum_{i,j}w_{ij}\,
d_{\mathrm{bin}}(f(h_i)\Vert f(g_j)),
\tag{6}
$$

where $d_{\mathrm{bin}}(p\Vert q)=p\log(p/q)+(1-p)\log((1-p)/(1-q))$. Every term is nonnegative. For $a>0$ set $P_H^\pm(a)=\mathbf1_{\{\pm H\ge a\}}$ and define $P_G^\pm(a)$ similarly. Monotonicity of the scalar binary divergence on $p\le f(a)$, $q\ge1-f(a)$ proves

$$
\boxed{
D(\varrho_H\Vert\varrho_G)
\ge\frac a2\tanh(a/2)
\left[
\operatorname{Tr}P_H^+(a)P_G^-(a)
+\operatorname{Tr}P_H^-(a)P_G^+(a)
\right].
}
\tag{7}
$$

The endpoint scalar divergence is $a\tanh(a/2)$. Soft modes are retained in the complete entropy; (7) merely drops their nonnegative contribution. No gap is assumed.

There is a complementary rotation bound with an explicit memory-entropy cost. Put $J=\tanh(H/2)$ and let $\mathcal S_H$ be the entropy of $\varrho_H$. Since $\mathcal F(G)\ge\operatorname{Tr}|G|/4$, the exact Gaussian formula yields

$$
D(\varrho_H\Vert\varrho_G)
\ge\frac14\left(\operatorname{Tr}|G|-\operatorname{Tr}JG\right)-\mathcal S_H
\ge\frac{\|[J,G]\|_{\mathrm{HS}}^2}{32L}-\mathcal S_H,
\quad 0<\|G\|\le L.
\tag{8}
$$

For the second inequality diagonalize $G$, with eigenvalues $\lambda_i$. Because $J$ is a Hermitian contraction, $(\lambda_i-\lambda_j)^2\le2L(|\lambda_i|+|\lambda_j|)$ and $\sum_{j\ne i}|J_{ij}|^2\le1-J_{ii}^2\le2(1-\operatorname{sgn}(\lambda_i)J_{ii})$. Summation proves the factor $32$.

In the memory eigenbasis define the hard rotation quantity

$$
\mathcal V_a^2
=2\sum_{\substack{h_i\ge a\\h_j\le-a}}
\left|\frac{(H_\theta')_{ij}}{h_i-h_j}\right|^2
=2\sum_{\substack{h_i\ge a\\h_j\le-a}}
\coth^2(\theta(h_i-h_j))|G_{ij}|^2.
\tag{9}
$$

It is well-defined across all soft spectral crossings. Where differentiable eigenframes are chosen it is their hard positive-to-negative rotation speed; no derivative of a sharp threshold projector is assumed. Equations (8)–(9) imply

$$
D(\varrho_{H_\theta}\Vert\varrho_{G_\theta})
\ge
\frac{\tanh^2(a/2)\tanh^2(2\theta a)}{8L}\mathcal V_a^2
-\mathcal S_{H_\theta}.
\tag{10}
$$

The entropy cost is explicit. If $r_a=\operatorname{rank}\mathbf1_{\{|H|<a\}}$, and $s(p)=-p\log p-(1-p)\log(1-p)$, then

$$
\mathcal S_H
\le\frac{r_a}{2}\log2+\frac{m-r_a}{2}s(f(a)).
\tag{11}
$$

Thus (10) can retain a polynomial $1/L$ hard-rotation cost even for large thermal generators. An estimate on the actual rotation or soft capacity is still needed to turn that inequality into a heat rate.

## Complete adjoint–Clifford Casimir

Set $d=N^2-1$, let $D_a=\operatorname{ad}_{t_a}$ on the complex adjoint color space, and let $B_{ia}=\gamma_i\otimes D_a$ on the $m=16d$ dimensional one-particle space. Then

$$
\sum_{i,a}B_{ia}^2=18NI,\qquad
\mathcal A(Z)=\sum_{i,a}[B_{ia},[B_{ia},Z]].
\tag{12}
$$

There is the rank-uniform spectral gap

$$
\boxed{
\sum_{i,a}\|[B_{ia},Z]\|_{\mathrm{HS}}^2
\ge8N\left\|Z-\frac{\operatorname{Tr}Z}{m}I\right\|_{\mathrm{HS}}^2.
}
\tag{13}
$$

Here is a complete representation calculation. The spin matrix space is the direct sum of Clifford grades $k=0,\ldots,4$, with dimensions $1,9,36,84,126$. The spin map $\sum_i\gamma_i S\gamma_i$ has respective eigenvalues $\lambda_k=9,-7,5,-3,1$. On a color irreducible summand of $\operatorname{End}(\mathrm{adj})$, let $c_\rho$ be the conjugation Casimir. Since $\sum_aD_aTD_a=2NT-\frac12c_\rho T$, the eigenvalue of $\mathcal A$ is

$$
4N(9-\lambda_k)+\lambda_kc_\rho.
\tag{14}
$$

The elementary form inequality $\sum_a\|[D_a,T]\|^2\le8N\|T\|^2$ gives $c_\rho\le8N$. Every nontrivial summand has root-lattice highest weight and $c_\rho\ge2N$: the integer-weight proof is recorded in [the actual color-variance calculation](core-constant-variance-detail.md), equations (10)–(11), and applies to the present root-lattice representation as well. Its only trivial summand is the scalar color matrix, by irreducibility of the adjoint.

For $k=0$, every nonscalar eigenvalue is at least $18N$. For $k=1,2,3,4$, formula (14) is bounded below respectively by $8N,16N,24N,32N$. The only remaining kernel is the global identity, proving (13).

## Actual covariance gradient and Laplacian

In the native normalization $\beta=td$, $h=d^{-1}$, $\delta=(Nd)^{-1/2}$, write

$$
G_y=2\beta\delta A_y,\qquad C_y=f(G_y).
\tag{15}
$$

A fixed Majorana sign convention does not affect any estimate below. The derivative directions are $G_{e_{ia}}=2\beta\delta B_{ia}$, and the exact identities are

$$
\|G_z\|_{\mathrm{HS}}^2=128\frac{\beta^2}{d}|z|^2,
\qquad
\sum_{i,a}G_{e_{ia}}^2=72\frac{\beta^2}{d}I.
\tag{16}
$$

For any Hermitian $G$ with $\|G\|\le L$, its divided differences give $\|[B,f(G)]\|_{\mathrm{HS}}\le2L\|Df_G(B)\|_{\mathrm{HS}}$. The covariance has $\operatorname{Tr}C_y=m/2$ by particle-hole symmetry. Applying (13) therefore yields

$$
\|\nabla_y C_y\|_{\mathrm{HS,total}}^2
\ge\frac{8\beta^2}{dL^2}\|C_y-I/2\|_{\mathrm{HS}}^2.
\tag{17}
$$

Since $\tanh(a/2)/a$ decreases for positive $a$, spectral calculus and (16) give $\|C_y-I/2\|_{\mathrm{HS}}^2\ge32\beta^2|y|^2\tanh^2(L/2)/(dL^2)$. On the actual color cap $\tau(y)\le M_0/\sqrt N$, take $L=12tM_0$. Thus

$$
\boxed{
\|\nabla_y C_y\|_{\mathrm{HS,total}}^2
\ge\frac{d^2|y|^2}{81M_0^4}\tanh^2(6tM_0).
}
\tag{18}
$$

This is non-exponential at large native time. The covariance is differentiated in every original Cartesian coordinate, with no spectral projection or sea restriction.

The global upper derivative bounds are also explicit. Put

$$
c_2=\int_0^\infty\frac{s^2}{\sinh(\pi s)}\,ds
=\frac{7\zeta(3)}{2\pi^3}.
\tag{19}
$$

The logistic function has the convergent representation $f(x)=\frac12-\int_0^\infty\sin(sx)/\sinh(\pi s)\,ds$. It follows by differentiating the accepted positive cosh product, or by integrating its elementary exponential series. The ordered second derivative of $e^{isG}$, together with $\|\sum_j A_jUA_j\|\le\|\sum_jA_j^2\|$ for Hermitian $A_j$ and unitary $U$, gives

$$
\left\|\sum_jD^2f_G(A_j,A_j)\right\|
\le c_2\left\|\sum_jA_j^2\right\|.
\tag{20}
$$

The two ordered integrations have total weight one after their factor two, so no extra direction count occurs. Applying (16), and using the scalar derivative bound $|f'|\le1/4$ for the Hilbert–Schmidt derivative, proves

$$
\boxed{
\begin{aligned}
\|D_yC_y\|_{\mathbb R^{9d}\to\mathrm{HS}}
&\le2\sqrt2\,t\sqrt d,\\
\|\Delta_y C_y\|
&\le72c_2t^2d,\qquad
\|\Delta_y C_y\|_{\mathrm{HS}}\le288c_2t^2d^{3/2}.
\end{aligned}
}
\tag{21}
$$

These upper bounds are global in $y$.

## Native bridge coefficients

For the actual free native bridge $Y_\theta=x+\sqrt{2t/d}\,B_\theta$, restrict attention to a compact time interval $[\theta_0,\theta_1]\subset(0,1)$, and stop if the path leaves $r_0\le|y|\le R$, $\tau(y)\le M_0/\sqrt N$. For the memory-speed estimate below, impose the color cap on the preceding history $[0,\theta_0]$ as well; equivalently, start the color-cap stopping rule at time zero. Before that stop the trace quadratic variation of the instantaneous covariance obeys

$$
\boxed{
\frac{d}{d\theta}\operatorname{Tr}_{\mathrm{HS}}
\langle C(Y)\rangle_\theta
\ge q_0d,\qquad
q_0=\frac{2t r_0^2}{81M_0^4}\tanh^2(6tM_0).
}
\tag{22}
$$

This follows directly from (18) and the diffusion coefficient $2t/d$. If the initial endpoint satisfies $|x|\le R$, its Itô drift has Hilbert–Schmidt norm at most

$$
\sqrt d\left[
\frac{4\sqrt2\,tR}{1-\theta_1}+288c_2t^3
\right].
\tag{23}
$$

The first term retains the actual bridge drift $-(Y_\theta-x)/(1-\theta)$. On the same interval, the exact memory bound (5) contributes at most $8L\sqrt d(1+1/(4\theta_0))$. Consequently the difference $e_\theta=C(Y_\theta)-C_\theta$ has a polynomially bounded finite-variation drift and the same noise as the instantaneous covariance. The scalar martingale in Itô's formula for $\|e_\theta\|_{\mathrm{HS}}^2$ satisfies

$$
d\langle M\rangle_\theta
\le64t^3\|e_\theta\|_{\mathrm{HS}}^2\,d\theta.
\tag{24}
$$

For an additional deterministic scalar weight $w(\theta)$ the right side is multiplied by $w(\theta)^2$. Equation (24) uses the first bound in (21), so its coefficient has no hidden factor of $d$.

All stopped statements keep their actual stopping indicator. They are coefficients for an unconditional bridge calculation, not a statement that a constrained bridge or a scalar Gibbs path measure preserves the same probabilities. The exact entropy inequality $D(\varrho_{H_\theta}\Vert\varrho_{G_\theta})\ge\|e_\theta\|_{\mathrm{HS}}^2$ can be combined with these coefficients before introducing any path weight.

## Provenance

The own-unit ENTRY was read in full. The Gaussian memory construction, full Clifford normalization, color-cap estimate and root-lattice Casimir normalization are accepted own-unit inputs used at their stated scopes. The exact polar equation, hard-band entropy estimates, adjoint–Clifford gap, non-exponential covariance gradient and explicit Laplacian and bridge bounds are derived here. A brief external search did not supply a premise and is not used in the proof. No numerical certificate, broad old-proof review, other unit, forum, AGENTS2.md, shared metadata edit or commit is part of this note. The original increasing-rank spectral question remains unresolved.
