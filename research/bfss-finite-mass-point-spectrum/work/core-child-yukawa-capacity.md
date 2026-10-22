# Returned child Yukawa capacity

Batch 77 continuation: [conditional entropy](core-child-conditional-entropy.md) retains the actual correlated source with only scalar inner loss, including at mass time. The [actual local heat bound](core-child-local-heat-bound.md) makes the remaining positive $O(N^2\log L)$ cost explicit; it exceeds the current Yukawa decrement, and fallback remains open.

An actual ordinary child returned from a regular macro branch has a bounded fermionic observation which captures a fixed positive fraction of its original low-energy source Gram. The observation selects a negative tail of the child's configuration-dependent Yukawa matrix. Its pointwise Fock rank has an explicit entropy decrement. For the largest child on the actual returned support, the decrement is at least a constant times $N^2/L^2$; it is of order $N^{5/3-2\eta}$ for the mass-safe collar $L=N^{1/6+\eta}$.

The source remains correlated with its sibling, relative center and every spectator representation. A final heat comparison produces an exact capacity operator with the full returned covariance, including its cross-label blocks. The sharp fermionic selection is used only as a bounded observation. No energy estimate for the selected vector, independent-child covariance, or automatic further macro split is used.

This is a batch-76 forward derivation, pending independent review. The unit entry was reread in full. The accepted source input is [the mass-order ordinary return](core-macro-normal-reference-return.md), especially (V25)–(V46). The new scalar weight comes from the pointwise oscillator allocation in [the bosonic filling calculation](point-bosonic-filling-bound.md), equation (5), rather than its later scalar spectral-bottom estimate. No forum, partner unit, other research unit, or `AGENTS2.md` was accessed.

## Actual child input

Write

$$
d_k=k^2-1,\qquad h_k=d_k^{-1},\qquad
\delta_k=(k d_k)^{-1/2},\qquad
\mathfrak m_k=d_k^{-1}k^{-4/3}.
\tag{Y1}
$$

The complete ordinary child acts on $9d_k$ Cartesian coordinates and its full $2^{8d_k}$-dimensional Clifford module:

$$
H_k=H_{B,k}+Y_k,\qquad
H_{B,k}=-h_k^2\Delta+\frac{d_k}{k}
\sum_{i<j}\|[y_i,y_j]\|^2,\qquad
Y_k(y)=\delta_k Q(A_y).
\tag{Y2}
$$

It is nonnegative before Gauss restriction by the closed averaged sixteen-charge identity. Tensoring any spectator representation and imposing total Gauss equivariance preserves the identities used below.

Let $G$ be an actual good component of the raw returned source, retaining all its other Hilbert factors. Its source-domain form bound is

$$
G^*H_kG\le E_k I,\qquad
E_k\le C\frac{k}{N}\mathfrak m_k,\qquad \|G\|\le1.
\tag{Y3}
$$

This uses the exact inherited scale

$$
s_{N,k}=\frac{d_k}{d_N}(k/N)^{1/3},\qquad
\lambda_{N,k}=(N/k)^{1/6}\sqrt{d_k/d_N},\qquad
\frac{\mathfrak m_N}{s_{N,k}}=\frac{k}{N}\mathfrak m_k.
\tag{Y4}
$$

Put $r=|y|$ and $\tau(y)=\|\sum_i y_i^2\|_{\rm op}^{1/2}$. The raw return preserves the actual coordinate support, so its scalar support mask $W$ may be chosen to satisfy

$$
WG=G,\qquad
\operatorname{supp}W\subset
\left\{r\le\frac{L}{\lambda_{N,k}},\quad
\tau(y)\le\frac{ML}{\lambda_{N,k}\sqrt N}\right\}.
\tag{Y5}
$$

All additional sibling and center cuts may remain in $W$. This support statement applies to the raw ordinary return, not to an optional nonlocal child spectral projection. The operator radius is rotation invariant and decreases on taking a child diagonal block, which proves its inheritance in (Y5).

Choose fixed radii $0<\rho_-<\rho_+$ below the accepted positive inner-ball gap, and let $0\le\chi(r)\le1$ vanish for $r\le\rho_-$ and equal one for $r\ge\rho_+$. Its derivative is bounded independently of rank. The actual inner observation gives

$$
G^*(1-\chi^2)G\le C(E_k+h_k^2)I.
\tag{Y6}
$$

One takes the outer radius of the inner-ball cutoff strictly larger than $\rho_+$. Thus (Y6) uses only the preceding actual-source form estimate and scalar IMS; it does not impose a child eigenvector or a new source concentration premise.

## Rotation-invariant oscillator weight

For a traceless Hermitian matrix $X$, set

$$
S(X)=\sum_{p<q}|\lambda_p(X)-\lambda_q(X)|,
\qquad
\overline S(y)=\int_{SO(9)}\sum_{i=1}^9S((Ry)_i)\,dR,
\qquad B_k(y)=2\sqrt2\,\delta_k\overline S(y).
\tag{Y7}
$$

Haar measure is normalized to one. The weight is gauge invariant, rotation invariant, nonnegative and homogeneous of degree one. Applying the symmetric oscillator allocation after every spatial rotation, then averaging, proves the form bound

$$
\boxed{\qquad H_{B,k}\ge\tfrac12(-h_k^2\Delta)+B_k(y).\qquad}
\tag{Y8}
$$

The coefficient follows directly by scaling the canonical bound $H_B\ge\tfrac12K+\sqrt2\sum_iS(X_i)$. The scale factor multiplying a linear weight is $2h_k\sqrt{d_k/k}=2\delta_k$. The retained half kinetic form is not needed for the capture estimate but remains nonnegative.

The elementary eigenvalue inequalities and Lipschitz bound are

$$
S(X)\ge\sqrt{k(k-1)}\,\|X\|_{\rm HS},\qquad
\operatorname{Lip}_{\rm HS}(S)\le\sqrt{k d_k/3}.
\tag{Y9}
$$

For the second statement, on an ordered eigenvalue chamber $S$ has gradient $(2j-k-1)_{j=1}^k$, whose squared norm is $k d_k/3$; the unitarily invariant convex extension has the same bound. Summing nine components and averaging gives

$$
\boxed{\qquad
\frac{2\sqrt2}{\sqrt{k+1}}r\le B_k(y)\le2\sqrt6\,r,
\qquad \operatorname{Lip}(B_k)\le2\sqrt6.
\qquad}
\tag{Y10}
$$

The lower bound uses $\sum_i\|(Ry)_i\|_{\rm HS}\ge r$. In particular $B_k>0$ away from the origin.

There is also a uniform comparison with the complete Yukawa operator. In the convention $\{c_a,c_b\}=2\delta_{ab}$, a real skew block of $A$ with frequency $\nu$ contributes $i\nu c_1c_2$, with eigenvalues $\pm\nu$. For one spatial matrix, the adjoint root pairs and sixteen spin components give exactly $16S(X)$ for the sum of positive skew frequencies. The triangle inequality after every spatial rotation therefore gives

$$
\boxed{\qquad
\|Y_k(y)\|\le16\delta_k\overline S(y)
=4\sqrt2 B_k(y).
\qquad}
\tag{Y11}
$$

This comparison is uniform in all spectator factors. The bounded self-adjoint matrix $Z_k=Y_k/B_k$ thus has spectrum in $[-C_0,C_0]$, where $C_0=4\sqrt2$.

## Weighted source observation

Define the scalar multiplier $a_k=\chi/\sqrt{B_k}$, setting it to zero near the origin. Equation (Y10) gives

$$
\|a_k\|_\infty^2\le C\sqrt k,\qquad
\|\nabla a_k\|_\infty^2\le Ck^{3/2}.
\tag{Y12}
$$

The complete charge-row product rule, followed by the elementary squared-norm inequality, yields for every form-domain vector $u$

$$
q_{H_k}[a_ku]
\le C\sqrt k\,q_{H_k}[u]+C h_k^2k^{3/2}\|u\|^2.
\tag{Y13}
$$

The multiplier is invariant and bounded Lipschitz, so it preserves the actual equivariant form domain, including a genuine native Dirichlet restriction when one is present. Applying (Y8) on compact form-core vectors gives

$$
q_{H_k}[a_ku]\ge
\langle u,\chi^2(1+Z_k)u\rangle.
\tag{Y14}
$$

This inequality remains valid on the full closed supersymmetric form domain. Indeed, choose compact core approximants $u_j$ in the averaged-charge graph norm. The bounded multiplier and its bounded charge commutator give $a_ku_j\to a_ku$ in the same norm. The right side of (Y14) converges in $L^2$ because $\chi^2(1+Z_k)$ is bounded. This passage requires no separate global kinetic, quartic or Yukawa moment of $u$.

For $0<\theta<1$, define the measurable matrix projection

$$
P_{k,\theta}(y)=\mathbf1_{(-\infty,-\theta B_k(y)]}(Y_k(y)),
\qquad
c_\theta=\frac{1-\theta}{C_0-\theta}>0.
\tag{Y15}
$$

Its value at the origin is immaterial. Functional calculus and (Y11) give

$$
1+Z_k\ge(1-\theta)I-(C_0-\theta)P_{k,\theta}.
\tag{Y16}
$$

Combining (Y6), (Y13), (Y14) and (Y16), for every original source vector, proves the operator Gram inequality

$$
\boxed{\quad
G^*\chi P_{k,\theta}\chi G
\ge c_\theta G^*G-\varepsilon_k I,
\qquad
\varepsilon_k\le C_\theta
\left(\sqrt k E_k+h_k^2k^{3/2}\right).
\quad}
\tag{Y17}
$$

At the exact inherited energy (Y3), $\sqrt k E_k=O(k^{-17/6})$ uniformly for $N\ge k$, whereas $h_k^2k^{3/2}=O(k^{-5/2})$. Hence $\varepsilon_k=O(k^{-5/2})$. The conclusion is a fixed positive retained fraction; it is not a near-isometry. For example $\theta=1/2$ gives $c_\theta=1/(8\sqrt2-1)$.

The observation is gauge and Spin(9) equivariant and parity preserving. It remains valid for arbitrary total spectator charge. No differentiability of $P_{k,\theta}$ is claimed, and no form-energy bound for $\chi P_{k,\theta}G$ follows from this argument.

## Exact fermionic entropy decrement

Let $\nu_1,\ldots,\nu_{8d_k}$ be the nonnegative skew frequencies of $A_y$, with zeros included. On the full Clifford module, normalized trace is the uniform average over independent signs in

$$
Y_k=\delta_k\sum_{j=1}^{8d_k}\nu_j\epsilon_j,
\qquad \epsilon_j\in\{-1,1\}.
\tag{Y18}
$$

The adjoint quadratic Casimir and spin trace give

$$
\operatorname{Tr}(A_y^{\mathsf T}A_y)=32kr^2,\qquad
\delta_k^2\sum_j\nu_j^2=\frac{16r^2}{d_k}.
\tag{Y19}
$$

Since $\cosh x\le e^{x^2/2}$, for every $t>0$

$$
2^{-8d_k}\operatorname{Tr}_{\mathcal F_k}e^{-tY_k}
=\prod_j\cosh(t\delta_k\nu_j)
\le\exp\left(\frac{8t^2r^2}{d_k}\right).
\tag{Y20}
$$

Chernoff's inequality, optimized at $t=\theta B_kd_k/(16r^2)$, proves the pointwise finite-dimensional bound

$$
\boxed{\quad
\operatorname{rank}_{\mathcal F_k}P_{k,\theta}(y)
\le2^{8d_k}\exp\left[-\frac{\theta^2d_kB_k(y)^2}{32r^2}\right]
=2^{8d_k}\exp\left[-\frac{\theta^2\overline S(y)^2}{4kr^2}\right].
\quad}
\tag{Y21}
$$

It is an ambient Fock bound and therefore does not require treating the child as a separate singlet. A further parity or physical restriction can only reduce the available dimension.

The exponent has an unconditional lower bound $\theta^2(k-1)/4$ by (Y9). A stronger actual-geometry estimate follows from

$$
\sum_{p<q}|\lambda_p-\lambda_q|^2=k\|X\|_{\rm HS}^2,
\qquad |\lambda_p-\lambda_q|\le2\|X\|_{\rm op}.
\tag{Y22}
$$

Every rotated component has operator norm at most $\tau(y)$, since $\sum_i(Ry)_i^2=\sum_i y_i^2$. Summing (Y22) and averaging gives

$$
\overline S(y)\ge\frac{kr^2}{2\tau(y)},\qquad
\frac{\theta^2\overline S(y)^2}{4kr^2}
\ge\frac{\theta^2kr^2}{16\tau(y)^2}.
\tag{Y23}
$$

On the observed actual support (Y5), $\chi\ne0$ implies $r\ge\rho_-$, and hence

$$
\frac{\theta^2\overline S(y)^2}{4kr^2}
\ge\frac{\theta^2 k\lambda_{N,k}^2N\rho_-^2}{16M^2L^2}.
\tag{Y24}
$$

For the largest of two returned children, $N/2\le k\le N-2$, and $\lambda_{N,k}$ is bounded above and below by positive constants. Thus (Y21) has the uniform actual-support saving

$$
\boxed{\qquad
\operatorname{rank}P_{k,\theta}
\le2^{8d_k}\exp[-c_{\theta,\rho_-,M}N^2/L^2].
\qquad}
\tag{Y25}
$$

For $L=N^{1/6+\eta}$ this decrement is $cN^{5/3-2\eta}$. If an actual support additionally satisfies the relative diffuse condition $\tau(y)\le M r/\sqrt k$, (Y23) instead gives the leading-order decrement $\theta^2k^2/(16M^2)$. The inherited cut (Y5) alone does not imply that stronger relative condition at every allowed radius.

## Full returned covariance

Let $\mathsf G=KT|_V$ be the entire actual returned row, including the unchanged failed-geometry label. Use its established bounds

$$
\mathsf G^*\mathsf G\ge gI_V,\qquad
\mathsf G^*H_{\rm ret}\mathsf G\le EI_V,
\qquad E\le C\mathfrak m_N,
\qquad \|KT\|\le1.
\tag{Y26}
$$

Here $H_{\rm ret}$ is the actual native Hamiltonian on the fallback and the complete canonical slow product on each good label. On each good label select one largest child, resolving equal ranks by a fixed measurable label convention. Define the output contraction $F$ to be the identity on the fallback and

$$
F_j=\chi_jP_{k_j,\theta}W_j
\tag{Y27}
$$

on a good label. The support mask is a scalar contraction and equals one on that actual component. Applying (Y17) in the original input space and summing gives

$$
\boxed{\qquad
\mathsf G^*F^*F\mathsf G\ge(c_\theta g-\eta_N)I_V,
\qquad
\eta_N\le C_\theta\left(\sqrt N E+N^{3/2}h_{\lfloor N/2\rfloor}^2\right)
=O(N^{-5/2}).
\qquad}
\tag{Y28}
$$

There is no number-of-labels factor. The selected child has $s_{N,k_j}\ge c>0$, so its summed own energy is bounded by $CE$. The derivative errors in (Y13) multiply each actual component norm, whose squared sum is at most one. The fallback identity is at least $c_\theta I$ and requires no new error. Applying two independent constant-fraction observations and claiming their simultaneous intersection is not justified; the single largest-child choice avoids that issue.

Retain the original depletion data

$$
C_{\rm out}=T(1-\mathcal B)T^*,\qquad
0\le\mathcal B\le I,\qquad
\Pi_V\mathcal B\Pi_V\le\varepsilon_{\rm crit}I_V,
\qquad C_{\rm ret}=K C_{\rm out}K^*.
\tag{Y29}
$$

The bounded-row comparison $\|(1-\sqrt{1-\mathcal B})\Pi_V\|\le\sqrt{\varepsilon_{\rm crit}}$ yields the exact source count

$$
\dim V\le
N_{[r_0,\infty)}(F C_{\rm ret}F^*),\qquad
r_0=\left(\sqrt{c_\theta g-\eta_N}-\sqrt{\varepsilon_{\rm crit}}\right)^2,
\tag{Y30}
$$

provided the first square root exceeds the second. This uses the nonzero singular spectrum of the actual final row. Every good-good and fallback-good covariance block remains present. The low form estimate was used for $KT|_V$ and was never transferred without proof to $KT\sqrt{1-\mathcal B}|_V$.

## Heat placement and usable capacity

The sharp observation is placed **after** a heat operator of the already established canonical returned Hamiltonian. For $\beta>0$, nonnegativity and (Y26) imply

$$
\|(I-e^{-\beta H_{\rm ret}/2})\mathsf G\|^2
\le\frac{\beta E}{2}.
\tag{Y31}
$$

Combining this with (Y28) and then making the original depletion comparison proves

$$
\boxed{\quad
\dim V\le N_{[r_\beta,\infty)}(\mathcal C_{\beta,\theta}),\qquad
\mathcal C_{\beta,\theta}
=F e^{-\beta H_{\rm ret}/2}C_{\rm ret}e^{-\beta H_{\rm ret}/2}F^*,
\quad}
\tag{Y32}
$$

where

$$
r_\beta=
\left(\sqrt{c_\theta g-\eta_N}
-\sqrt{\beta E/2}-\sqrt{\varepsilon_{\rm crit}}\right)^2>0,
\tag{Y33}
$$

and positivity means that the expression inside the parentheses is positive. A sufficiently small fixed multiple of $\mathfrak m_N^{-1}$ is allowed when $g$ has a fixed positive lower bound and the critical loss is small enough. This is fresh heat retention from the actual returned energy, not an unsupported enlargement of a prior heat time. The support mask in $F$ restores exactly the region on which (Y24) is used after the heat has spread the vector.

The exact operator (Y32) is the strongest capacity statement here. If its trace is finite, then $\dim V\le r_\beta^{-1}\operatorname{Tr}\mathcal C_{\beta,\theta}$. Since $0\le C_{\rm ret}\le I$, a further valid but weaker comparison is

$$
\mathcal C_{\beta,\theta}\le F e^{-\beta H_{\rm ret}}F^*.
\tag{Y34}
$$

On a good label the ambient canonical heat factorizes as an operator over complete child and center factors, although the source covariance and scalar mask need not factorize. The physical trace can be bounded above by this ambient trace. If $K^{(k)}_{\beta s_{N,k}}(y,y)$ denotes the child heat-kernel diagonal, its fermionic contribution obeys

$$
\operatorname{tr}_{\mathcal F_k}
\left(P_{k,\theta}(y)K^{(k)}_{\beta s_{N,k}}(y,y)\right)
\le\operatorname{rank}P_{k,\theta}(y)
\left\|K^{(k)}_{\beta s_{N,k}}(y,y)\right\|_{\rm op}.
\tag{Y35}
$$

Thus (Y25) supplies a real entropy decrement in the localized good-label heat capacity compared with the crude replacement of the child fiber by its full dimension. The joint scalar mask stays inside the coordinate integral, and all other heat factors remain. Summing traces over labels is legitimate when this trace bound is used; it is not a Loewner deletion of covariance cross blocks in (Y32). With an unthermalized infinite-dimensional spectator, the ambient identity comparison may have infinite trace, and the actual source covariance must be retained.

## Remaining obstruction

The result supplies a new original-source Gram observation and a quantitative fermion entropy saving on the actual returned child core. At the proven collar, the unconditional good-branch saving is subleading to the full order-$N^2$ Clifford entropy. The diagonal heat norm in (Y35), the other interacting child and center factors, and the failed-geometry capacity still require estimates. A pointwise Fock-rank reduction alone is not a bound on their combined exponential rate.

The bounded observation is sufficient for (Y30) and (Y32), but it has not been turned into a new canonical low-energy return. Consequently this note proves neither iterative near-total capture of all child fermions nor absence of finite-mass point spectrum. Physics Atlas #70 remains unresolved.
