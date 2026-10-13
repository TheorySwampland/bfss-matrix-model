# Thin binary observation on the physical low band

## Result

The actual low spectral subspace has exponentially small overlap with a thin scalar binary tube carrying a bounded density of reference oscillator excitations. This follows directly from the physical transverse-radius barrier and a Gaussian tail estimate. It requires no comparison between parent and product-channel energies.

Write $N=n+m$, $M=nm$, and let $d>0$ be the scalar cross-block frequency. In the exact ordered binary slice, separate the longitudinal relative center $c_e=\sqrt{M/N}\,d$, the longitudinal traceless children $u_e$, the remaining slow coordinates $b_\perp$, and the $16M$ real transverse off-block coordinates $t$. Consider a slow gate supported where

$$
d^3\ge128N,\qquad
|u_e|^2\le\frac{c_e^2}{16},\qquad
|b_\perp|^2\le\frac{M}{4d}.
\tag{1}
$$

The gate also lies in an actual ordered chart; no claim that the trace-radius condition alone guarantees spectral ordering is needed. Let $P_{\le k}^{B}(d)$ be the scalar bosonic oscillator projection onto total occupation at most $k$, tensored with the identity on every fermionic factor. If $\Pi_{N,b}=\mathbf1_{[0,b/(2N)]}(H_N)$, then for all sufficiently large $N$,

$$
\boxed{
\|P_{\le k}^{B}(d)\chi_s U\Pi_{N,b}\|^2
\le2e^{-c_bN^2}+2e^{-3M/100},
\qquad 0\le k\le M/1000.
}
\tag{2}
$$

Here $0\le\chi_s\le1$ is any slow multiplier supported in (1), and $U$ is the exact chart unitary, with gated observations extended by zero outside that chart. Constants do not depend on the slow or fast fermionic dimension. Since $M\ge N-1$, the right side decays exponentially in rank for every split, and exponentially in $N^2$ for a balanced split.

In particular, every fixed-degree polynomial correction of the scalar Gaussian remains suppressed in this tube, even if its norm relative to the Gaussian is extensive. Pointwise unitary rotations of the fermions preserve the estimate. Thus the first Spin rotation and the finite-degree vacuum corrections in [the binary calculation](binary-vacuum-correction.md) do not by themselves supply low-band norm in the region (1). The operator theorem concerns this observation, not the full binary band or every child background. It applies to continuum packets as well as point vectors, so it does not settle the original spectral question.

This is a twenty-seventh-batch derivation, pending independent review. It uses the accepted exact slice and the [whole-window transverse barrier](transverse-radius-barrier.md). The only added formula is the standard Hermite generating function identified below. The twenty-eighth batch extends it to [the principal Gaussian](binary-principal-observation.md) and, with a small absolute operator-width condition and interior slow collars, proves an [unfiltered actual parent observation](binary-thin-localization.md).

## Physical geometric comparison

The exact slice preserves the trace radius and the transverse trace radius relative to its fixed spatial axis:

$$
r^2=c_e^2+|u_e|^2+|b_\perp|^2+|t|^2,
\qquad
\rho_8^2=|b_\perp|^2+|t|^2.
\tag{3}
$$

The fixed-axis observation is gauge invariant. It need not be rotation invariant, and no rotation type is removed from the spectral projection. The flat fast-coordinate measure is the one after the exact half-density transformation. Block ordering is imposed on the slow variables, so the fast fiber remains the full Euclidean space.

Introduce the auxiliary fast coordinate cutoff

$$
\chi_f=\mathbf1_{\{|t|^2\le9M/d\}}.
\tag{4}
$$

On the joint support of $\chi_s\chi_f$, equations (1) and (3) imply

$$
\begin{aligned}
\rho_8^2&\le\frac{37M}{4d},\\
r^2&\le\frac{M}{N}d^2
\left(\frac{17}{16}+\frac{37N}{4d^3}\right)
\le\frac{581}{512}\frac{M}{N}d^2,\\
\rho_8^2r
&\le\frac{37}{4}\sqrt{\frac{581}{512}}\frac{M^{3/2}}{\sqrt N}
\le\frac{37}{32}\sqrt{\frac{581}{512}}N^{5/2}.
\end{aligned}
\tag{5}
$$

The last coefficient is less than $1.232$, whereas $0.9\sqrt2>1.272$. The actual fixed-axis barrier has threshold

$$
T_{N,8}
=\frac{(8(N^2-1)-2)^2}{32\sqrt{2N(N^2-1)}}
=\sqrt2N^{5/2}(1+o(1)).
\tag{6}
$$

Thus the joint observation lies in $\{\rho_8^2r\le0.9T_{N,8}\}$ at sufficiently large rank. The whole low-window estimate, transferred through the exact chart unitary, gives

$$
\|\chi_s\chi_fU\Pi_{N,b}\|^2\le e^{-c_bN^2}.
\tag{7}
$$

The center frequency in (1) has no upper bound. Both the geometric comparison and the subsequent fast estimate are uniform over that whole region.

## Gaussian observation

For the normalized scalar Gaussian $\Omega_d(t)=(d/\pi)^{4M}e^{-d|t|^2/2}$, the random variable $2d|t|^2$ has a chi-squared distribution with $16M$ degrees of freedom. A direct exponential-moment bound gives

$$
\|(1-\chi_f)\Omega_d\|^2
\le e^{-c_GM},
\qquad c_G=1-8\log(9/8)>0.
\tag{8}
$$

For example, its moment generating function is $(1-2s)^{-8M}$; minimizing $e^{-18sM}(1-2s)^{-8M}$ gives $s=1/18$ and (8). This proves a stronger fast-tail exponent for the vacuum alone than the one in (2).

Let $J_0$ insert this Gaussian, with any normalized fast fermion line. Since $\chi_s$ acts only on slow variables,

$$
\begin{aligned}
\|J_0^*\chi_sU\Pi_{N,b}\|
&\le\|J_0^*\chi_s\chi_fU\Pi_{N,b}\|
 +\|J_0^*\chi_s(1-\chi_f)U\Pi_{N,b}\|\\
&\le e^{-c_bN^2/2}+e^{-c_GM/2}.
\end{aligned}
\tag{9}
$$

The second step uses the Gaussian tail of the adjoint insertion; it makes no tail assumption on the physical input. This cutoff split is why the result estimates an actual nonlocal vacuum observation without commuting that observation through the spectral projection.

## Low oscillator occupation

The same argument controls a growing family of Gaussian polynomials. Let $D=16M$ and let $\mathcal N_B$ be the scalar oscillator number operator of frequency $d$ in $D$ real dimensions. For $0<q<1$, put $a_q=(1-q)/(1+q)$. The diagonal oscillator kernel is

$$
q^{\mathcal N_B}(t,t)
=\left(\frac d\pi\right)^{D/2}
(1-q^2)^{-D/2}e^{-da_q|t|^2}.
\tag{10}
$$

Equation (10) follows by multiplying the normalized one-dimensional Hermite functions and applying [NIST DLMF, equation 18.18.28](https://dlmf.nist.gov/18.18.E28) at equal arguments, then taking the tensor product. Only this scalar generating identity is imported; the dimension-dependent tail bound below is derived here.

The positive spectral inequality $P_{\le k}^{B}\le q^{-k}q^{\mathcal N_B}$ gives

$$
\|(1-\chi_f)P_{\le k}^{B}\|^2
\le\operatorname{Tr}\bigl((1-\chi_f)P_{\le k}^{B}\bigr)
\le q^{-k}\operatorname{Tr}\bigl((1-\chi_f)q^{\mathcal N_B}\bigr).
\tag{11}
$$

The trace here is taken only on the scalar bosonic fiber. Tensoring the resulting operator norm estimate with the identity on any fermionic or slow Hilbert space does not alter it. There is no trace or dimension factor from the Clifford space.

The diagonal kernel in (10) is $(1-q)^{-D}$ times a normalized Gaussian with precision $da_q$. If $a_q>8/9$, its chi-squared Chernoff bound yields

$$
\operatorname{Tr}\bigl((1-\chi_f)q^{\mathcal N_B}\bigr)
\le e^{-c(q)M},
\quad
c(q)=9a_q-8-8\log(9a_q/8)+16\log(1-q).
\tag{12}
$$

Choose $q=1/1024$. Then $c(q)>1/25$ and $\log(1/q)<7$, so (11)--(12) imply

$$
\boxed{
\|(1-\chi_f)P_{\le k}^{B}\|^2
\le e^{-3M/100},\qquad k\le M/1000.
}
\tag{13}
$$

These constant inequalities need no numerical premise. To check the lower one, write $f(a)=9a-8-8\log(9a/8)$; on $[8/9,1]$, $0\le f'(a)\le1$. Therefore $c(q)\ge c_G-2q/(1+q)-16q/(1-q)$. The alternating upper bound through degree five for $\log(1+1/8)$ makes this rational lower bound exceed $1/25$. The stated decimal checks are $c(q)=0.0401671\ldots$ and $c_G=0.0577357\ldots$.

Finally split $P_{\le k}^{B}\chi_sU\Pi$ at $\chi_f$ exactly as in (9). The first term is bounded by (7), and the second by the adjoint of (13). Squaring their sum proves (2). This argument uses the entire bosonic spectral projection, including every angular degeneracy in that projection.

## Dressed reference and remaining scope

Let $W(b,t)$ be any pointwise unitary on the fermionic factors. It commutes with the scalar cutoffs, and

$$
\|(1-\chi_f)WP_{\le k}^{B}\|
=\|(1-\chi_f)P_{\le k}^{B}\|.
\tag{14}
$$

Replacing the reference projection by $WP_{\le k}^{B}W^*$ therefore preserves (2). This includes the first binary Spin rotation even when its vacuum overlap correction is extensive. More generally, any normalized reference section in the range of $WP_{\le k}^{B}$ obeys the same observation estimate. A polynomial of fixed total degree times the scalar Gaussian belongs to such a subspace for fixed $k$, irrespective of its coefficients or subsequent normalization.

This excludes capture by the specified reference families only while their slow multiplier remains inside (1). It does not exclude a band with appreciable internal transverse width, a strongly altered bosonic distribution, or a nonperturbative reference beyond this low-occupation range. The fixed absolute-operator tube of the [actual binary complement theorem](binary-background-band.md#absolute-width-complement) does not impose (1), so it is not ruled out by this result.

The geometric implication is concrete: a nonnegligible low-band component near a well-separated scalar binary configuration must leave this thin slow tube or carry more than the small reference occupation density controlled above. Further local vacuum correction at the scalar axis cannot replace the required treatment of those broader backgrounds. No exact spectral atom or massive-window exclusion is inferred.
