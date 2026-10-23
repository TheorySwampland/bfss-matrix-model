# Observed Yukawa Gibbs comparison

Batch 81 continuation: the [two-temperature cover](core-balance-temperature-cover.md) treats both signs of thermal mismatch and covers the single-temperature matching set by finite scalar observations. Its [actual source construction](core-balance-temperature-source.md) transfers the complete Gram and covariance with $O(h^2)$ form cost. The [scalar-balance well](core-scalar-balance-well.md) shows that the resulting finite-Fock deficit does not remove the capped negative ground of the scalar upper reference at source-compatible penalty strength; genuine joint heat remains the unresolved target.

A bounded fermionic observation can enter a joint boson–fermion Gibbs comparison as a dual potential, without projecting the actual source or differentiating the observation. The exact finite-Fock Gibbs probability determines its entropy gain. A negative-Yukawa band does not contribute its uniform-trace rank deficit again once it is typical in the tilted Gibbs law. Conversely, the actual high-excitation constraint on a sufficiently isotropic sea has an explicit extensive thermal deficit at native time proportional to the color dimension, without a one-particle spectral gap.

The result keeps the complete scalar corrected heat trace and the actual environment entropy. It does not prove that the isotropic region captures the source, nor that its full corrected heat cost is smaller than the new deficit. This is a batch-80 derivation, pending independent review. The own-unit entry was read in full. The accepted inputs are the complete child normalization and measured relative-entropy inequality in [the joint Gibbs calculation](core-child-quartic-gibbs.md), the actual bounded negative-Yukawa observation in [the child capacity calculation](core-child-yukawa-capacity.md), and the high-excitation constraint in [the sea-offset calculation](core-sea-offset-occupation.md). No other unit, forum, or `AGENTS2.md` was accessed.

## Bounded matrix field

Let $\Omega$ be a bounded native bosonic domain and retain the complete finite Clifford factor $\mathcal F$, of dimension $D_F$. Use

$$
H=H_B+Y(y),\qquad
H_B=-h^2\Delta_\Omega+V(y),\qquad V\ge0,
\tag{1}
$$

with genuine Dirichlet form restriction, bounded Hermitian $Y$ on $\Omega$, and an arbitrary environment $\mathcal R$. The physical subspace may be embedded in this complete ambient space for the upper comparison. No separate singlet condition is imposed on a charged child. A scalar source supported in a bounded buffered domain belongs to this native form space by its established product-rule estimate; that estimate is an input here.

Let $\rho$ be an actual normalized joint density on boson, Clifford, and environment factors. Write $\rho_{\mathcal R}=\operatorname{Tr}_{B,\mathcal F}\rho$. For any bounded measurable Hermitian matrix field $K(y)$, define

$$
m_K(y)=\log\left[D_F^{-1}\operatorname{tr}_{\mathcal F}e^{K(y)}\right],
\qquad
B_{t,K}=H_B-\frac1t m_K(y),\qquad t>0.
\tag{2}
$$

The scalar operator $B_{t,K}$ is semibounded and has trace-class heat on $\Omega$. The exact entropy comparison is

$$
\boxed{\quad
S(\rho)-S(\rho_{\mathcal R})
\le\log D_F+\log\operatorname{Tr}_B e^{-tB_{t,K}}
+t\operatorname{Tr}(\rho H_B)-\operatorname{Tr}(\rho K).
\quad}
\tag{3}
$$

Only the auxiliary reference factorizes. The actual $\rho$ and every boson–fermion, child–environment, and label covariance remain unchanged.

For a proof, set

$$
\sigma=
\frac{e^{-tB_{t,K}}}{\operatorname{Tr}_Be^{-tB_{t,K}}}
\otimes\frac{I_{\mathcal F}}{D_F}\otimes\rho_{\mathcal R},
\qquad L=K-m_KI.
\tag{4}
$$

Pointwise $\operatorname{tr}_{\mathcal F}e^L=D_F$, and therefore $\operatorname{Tr}(\sigma e^L)=1$. This remains true although $L$ does not commute with the bosonic Gibbs density. The accepted measured variational inequality gives $D(\rho\|\sigma)\ge\operatorname{Tr}(\rho L)$. Expanding its left side and canceling the two occurrences of $m_K$ proves (3). The proof does not split $e^{-tH_B+K}$ into an equality of operator products. The environment support is handled by the same finite-spectrum regularization as in the accepted entropy calculation. Finite-energy states on the bounded domain have the finite bosonic entropy needed here; the relative-entropy formulation also supplies the extended conditional statement.

Taking the supremum over densities with no environment also proves the genuine trace inequality

$$
\operatorname{Tr}_{B,\mathcal F}e^{-tH_B+K(y)}
\le D_F\operatorname{Tr}_B e^{-tH_B+m_K(y)}.
\tag{5}
$$

The scalar multiplication field stays inside the scalar heat exponential. No commutation with its kinetic term is asserted.

## Observation as a dual potential

Let $P(y)$ be a measurable orthogonal projection commuting pointwise with $Y(y)$. It need not have a spatial derivative. For $s\ge0$, use

$$
K_{t,s}=-tY+sP,
\qquad
m_{t,s}=\log\left[D_F^{-1}\operatorname{tr}_{\mathcal F}e^{-tY+sP}\right],
\qquad
\mathcal Z_{t,s}=D_F\operatorname{Tr}_B e^{-tH_B+m_{t,s}}.
\tag{6}
$$

If $e=\operatorname{Tr}(\rho H)$ and $p=\operatorname{Tr}(\rho P)$, (3) becomes

$$
\boxed{\qquad
S(\rho)-S(\rho_{\mathcal R})
\le\log\mathcal Z_{t,s}+te-sp.
\qquad}
\tag{7}
$$

In particular, no energy bound for $P\rho P$ is used. The sharp observation appears only in a bounded multiplication potential and in its expectation on the original state.

Define the actual pointwise finite-Fock Gibbs probability

$$
p_t(y)=
\frac{\operatorname{tr}_{\mathcal F}(P(y)e^{-tY(y)})}
{\operatorname{tr}_{\mathcal F}e^{-tY(y)}}.
\tag{8}
$$

Since $P$ and $Y$ commute,

$$
\boxed{\quad
m_{t,s}(y)=m_{t,0}(y)
+\log\left[1+(e^s-1)p_t(y)\right].
\quad}
\tag{9}
$$

Thus (7) with the field (9) retains the full nonuniform thermal weight. Suppose, as an additional bound on the reference domain, $p_t(y)\le p_*<1$ almost everywhere and the actual state obeys $p\ge c$. Scalar potential comparison and the min–max principle give

$$
\log\mathcal Z_{t,s}
\le\log\mathcal Z_{t,0}
+\log[1+(e^s-1)p_*].
\tag{10}
$$

This is trace monotonicity through ordered eigenvalues, not operator monotonicity of the exponential. Optimizing (7) over $s\ge0$ yields

$$
\boxed{\quad
S(\rho)-S(\rho_{\mathcal R})
\le\log\mathcal Z_{t,0}+te-\mathfrak D_+(c\|p_*),
\quad}
\tag{11}
$$

where

$$
\mathfrak D_+(c\|p)=
\begin{cases}
c\log(c/p)+(1-c)\log[(1-c)/(1-p)],&c>p,\\
0,&c\le p.
\end{cases}
\tag{12}
$$

The endpoint values follow by limits. Formula (12) is obtained by solving $e^s=c(1-p)/[p(1-c)]$ when $c>p$; otherwise $s=0$ minimizes the bound. It shows precisely when the observation gives an additional entropy decrement relative to this reference.

## Negative Yukawa band

For an ordinary returned child, write the full Yukawa spectrum in the accepted convention as

$$
Y=\sum_{j=1}^{8d}a_j\epsilon_j,
\qquad a_j\ge0,\quad\epsilon_j\in\{-1,1\},
\qquad
\sigma^2(y)=\sum_ja_j^2=\frac{16r^2}{d}.
\tag{13}
$$

Zero frequencies remain among the slots. Then

$$
m_{t,0}(y)=\sum_j\log\cosh(ta_j),
\qquad
\mu_t(y)=\partial_t m_{t,0}
=\sum_j a_j\tanh(ta_j),
\qquad 0\le\mu_t\le t\sigma^2.
\tag{14}
$$

Take the actual negative band $P=\mathbf1_{\{Y\le-b(y)\}}$, where $b=\theta B_k>0$ away from the removed inner region. Under the tilted probability (8), Chernoff's inequality gives, for any $u\ge0$,

$$
p_t(y)\le
\exp[-ub+m_{t+u,0}-m_{t,0}].
\tag{15}
$$

The exact bound $\partial_t^2m_{t,0}\le\sigma^2$ then proves

$$
\boxed{\quad
p_t(y)\le
\exp\left[-\frac{(b-\mu_t)_+^2}{2\sigma^2}\right]
\le\exp\left[-\frac{(b-t\sigma^2)_+^2}{2\sigma^2}\right].
\quad}
\tag{16}
$$

The first inequality is understood as the trivial upper bound one when $b\le\mu_t$. If $t\sigma^2\le b/2$, the exponent in (16) is at least $b^2/(8\sigma^2)$, one quarter of the uniform-trace Chernoff exponent at $t=0$.

The actual child observation gives $\operatorname{Tr}(\rho\chi^2P)\ge c_\theta-\epsilon/g$ for its normalized returned density with source Gram lower bound $g$, and hence the same lower bound for $p=\operatorname{Tr}(\rho P)$. Equations (11) and (16) are a valid way to use that capture in a joint Gibbs comparison. The previously computed uniform-trace rank deficit cannot be subtracted once more from $\mathcal Z_{t,0}$ without the tilted estimate (8)–(10). In particular, this dual estimate gives zero extra decrement when its thermal probability bound is at least the capture fraction. No assertion about an independent-child density is involved.

## High excitation without a spectral gap

For a general finite quadratic fermion Hamiltonian let its complete excitation energy above the pointwise ground floor be

$$
\mathcal E=Y+G=\sum_{j=1}^{8d}b_jn_j,
\qquad b_j\ge0,\quad n_j\in\{0,1\},
\qquad
Z_{\rm exc}(t)=\prod_j(1+e^{-tb_j}).
\tag{17}
$$

The scalar shift $G$ cancels from the probability (8). For $P_a=\mathbf1_{\{\mathcal E\ge a\}}$, $a>0$, and $0<u<t$,

$$
\boxed{\quad
p_t^{(a)}(y)
\le e^{-ua}\frac{Z_{\rm exc}(t-u)}{Z_{\rm exc}(t)}.
\quad}
\tag{18}
$$

All zero modes contribute exactly one to this ratio. Choosing $u=t/2$ yields a simple gap-free bound. For $q\in[0,1]$,

$$
\frac{1+q}{1+q^2}\le\frac{1+\sqrt2}{2}=:C_*.
\tag{19}
$$

The maximum occurs at $q=\sqrt2-1$, as follows by differentiating the ratio. Applying (19) separately with $q=e^{-tb_j/2}$ gives

$$
\boxed{\quad
p_t^{(a)}(y)\le
\min\left\{1,\exp\left[-\frac{ta}{2}+8d\log C_*\right]\right\}.
\quad}
\tag{20}
$$

The full product in (18) is stronger and can use the actual frequency distribution. Neither bound assumes a smallest positive frequency or discards a central Fock factor.

At time $t=\tau d$, define $\gamma=\tau a/2-8\log C_*$. If $\gamma>0$, (11) and the elementary binary-entropy bound give

$$
\boxed{\quad
S(\rho)-S(\rho_{\mathcal R})
\le\log\mathcal Z_{\tau d,0}+\tau d\,e
-c\gamma d+\log2,
\qquad \operatorname{Tr}(\rho P_a)\ge c.
\quad}
\tag{21}
$$

Indeed $\mathfrak D_+(c\|e^{-\gamma d})\ge c\gamma d-\log2$ whenever $c>e^{-\gamma d}$; when it is not, the right-hand saving is nonpositive and (21) follows from $s=0$. Thus (21) is valid for every $0\le c\le1$.

## Actual isotropic scalar observation

The sea-offset result uses the doubled native normalization

$$
\mathscr H=-h^2\Delta+2U+2\Phi,
\qquad Y=2\Phi,
\qquad
\mathcal E=2E=2h\sum_j\lambda_jn_j,
\qquad h=d^{-1}.
\tag{22}
$$

Here $E=\Phi+G_{\rm sea}$ is the excitation variable of that note. The factor of two in (22) is necessary when applying (17)–(21) to the doubled native heat. Let $z<z_*$ be fixed, choose a fixed buffered scalar observation $\chi$ supported where $Z\le z$, and put $e_0=e_*(z)>0$. The accepted actual inequality gives

$$
r_N:=\|[e_*(Z)-E]_+\psi_N\|\longrightarrow0,
\qquad
\|[e_0-E]_+\chi\psi_N\|\le r_N.
\tag{23}
$$

For $0<\delta<2e_0$, choose $a=2e_0-\delta$. Spectral calculus, using only that $\chi$ commutes with $E$, proves

$$
\boxed{\quad
\|(I-P_a)\chi\psi_N\|^2
\le\frac{4r_N^2}{\delta^2}.
\quad}
\tag{24}
$$

If $m_N=\|\chi\psi_N\|^2$ stays bounded below, the normalized actual observed density therefore has

$$
\operatorname{Tr}(\rho_NP_a)\ge
1-\frac{4r_N^2}{\delta^2m_N}=1-o(1).
\tag{25}
$$

The scalar observation has the native energy bound supplied by the sea-offset product rule; no derivative of $P_a$ is needed. For a mixed source the same calculation applies with squared norms replaced by their actual traces and with its actual scalar observed mass retained.

The resulting thermal rate is

$$
\gamma=\tau\left(e_*(z)-\frac\delta2\right)
-8\log\frac{1+\sqrt2}{2}.
\tag{26}
$$

It is positive for sufficiently large fixed $\tau$. For orientation only, at $z=0$ and $\delta\downarrow0$, the required inequality is $\tau>8\log[(1+\sqrt2)/2]/e_*(0)$, approximately $3.27136$. The exact expression in (26), rather than this rounded number, is the premise.

No lower bound for $m_N$ follows from this argument. If the isotropic scalar observation loses all mass, (25) is not used; the complementary anisotropic branch remains. For a nonvanishing scalar observation, (21), (25), and (26) give an extensive entropy decrement relative to its exact corrected scalar reference, conditional on the already proved native energy of that observation.

## Full source and remaining heat

For a finite original subspace and its actual returned row $G$, let $\rho=G\Pi G^*/\operatorname{Tr}(G\Pi G^*)$. The accepted Gram bounds $gI\le G^*G\le I$ give $S(\rho)\ge\log(g\dim\Pi)$; its complete energy is at most $E/g$ when $G^*HG\le EI$. Substituting this density in (7) or (11) retains its actual environment entropy $S(\rho_{\mathcal R})$. Continuous label and sibling correlations are never replaced by a diagonal label law or independent state. If a further scalar observation is used, its own Gram and energy bounds are required; the preceding row's bounds are not automatically inherited after conditioning on a small mass.

The remaining reference is precisely

$$
\mathcal Z_{t,0}
=D_F\operatorname{Tr}_B
\exp\left[-tH_B+
\log\left(D_F^{-1}\operatorname{tr}_{\mathcal F}e^{-tY(y)}\right)\right].
\tag{27}
$$

Every scalar kinetic direction and native boundary remains. For the traceless quadratic Yukawa matrix, the logarithmic field is nonnegative, so $\mathcal Z_{t,0}\ge D_F\operatorname{Tr}_B e^{-tH_B}$. The new observation gain must be compared with this full cost, not only with a fiber dimension. The result does not assert that (27) is close to the true supersymmetric heat, or that a native nonuniform source capacity is small.

This construction changes the usable fermionic target: the negative band must be measured in its tilted Gibbs law, while actual positive excitation can be thermally rare at time $\tau d$ even with arbitrary soft modes. To obtain a spectral exclusion one must still control the corrected spatial heat on the actual source, its environment and fallback, and the capture of the relevant scalar branch. The increasing-rank finite-mass point-spectrum problem remains unresolved.
