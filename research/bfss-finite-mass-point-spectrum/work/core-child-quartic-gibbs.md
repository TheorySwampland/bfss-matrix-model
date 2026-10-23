# Returned child quartic Gibbs bound

**Batch 80 update.** A [bounded observation can enter as a dual matrix potential](core-observed-yukawa-gibbs.md), preserving full covariance and environment entropy. Its gain uses the tilted thermal probability and does not count the same rank saving twice. The [joint balance penalty](core-balance-penalized-heat.md) gives a more selective reference where its actual small-balance premise is available; it is not automatically inherited by an arbitrary returned child.

**Batch 79 update.** The [matching bosonic heat lower bound](core-quartic-heat-sharpness.md) proves that the full reference at the stated entropy time intrinsically retains its positive order-$N^2\log L$ cost. A better classical free-energy constant alone cannot remove it. The [actual soft-spectrum criterion](core-quartic-soft-spectrum.md) identifies a sufficient determinant-weighted counting estimate for that constant, without claiming the estimate.

The returned source admits a joint boson–fermion entropy bound that keeps the complete child energy and the bosonic quartic partition function. The Yukawa contribution is paid by its exact uniform Fock moment-generating function inside a relative-entropy argument. This is a single entropy comparison for the actual correlated state; no sharp fermion projection or independent-child covariance is introduced.

The bosonic partition has two useful upper bounds. One is completely explicit and uniform in rank. The other retains the quartic scaling and halves the previous coefficient of $\log L$, at the cost of a precisely identified normalized classical matrix-integral constant. Finiteness of that constant is established for every rank, but its uniform large-rank free-energy bound is not supplied by the convergence theorem. The resulting source inequality retains the fallback and continuous label covariance and applies after a smooth restoration of the original mass-time heat.

This is a batch-78 forward derivation. The unit entry was reread in full. The accepted inputs are the actual return and exact rank inheritance in [the ordinary return](core-macro-normal-reference-return.md), the Yukawa frequency identity in [the child observation](core-child-yukawa-capacity.md), and the entropy variational interface in [the conditional-entropy calculation](core-child-conditional-entropy.md). No forum, other research unit, partner unit, or `AGENTS2.md` was accessed.

## Joint child entropy

For a rank-$k$ child use

$$
d=k^2-1,\quad n=9d,\quad h=d^{-1},\quad
H_k=H_{B,k}+Y_k,\quad
H_{B,k}=-h^2\Delta+\frac dk V_0(y),\quad
V_0(y)=\sum_{i<j}\|[y_i,y_j]\|^2.
\tag{G1}
$$

Let $\rho$ be an arbitrary joint density on this complete bosonic and Clifford child and an environment $\mathcal R$. The environment may contain a sibling, center, spectator charge and source label. Write

$$
\rho_{\mathcal R}=\operatorname{Tr}_{\rm child}\rho,\qquad
e=\operatorname{Tr}(\rho H_k),\qquad
Q=\operatorname{Tr}(\rho|y|^2),\qquad
Z_{B,k}(t)=\operatorname{Tr}_{B}e^{-tH_{B,k}}.
\tag{G2}
$$

Assume the displayed moments are finite and the ordinary bosonic energy is finite. The actual compactly supported returned source satisfies the latter condition: $Y_k$ is bounded on its coordinate support, so the closed supersymmetric form differs there from the nonnegative ordinary bosonic form by a bounded multiplication term.

For every $t>0$,

$$
\boxed{\quad
S(\rho)-S(\rho_{\mathcal R})
\le8d\log2+\log Z_{B,k}(t)+te+\frac{8t^2Q}{d}.
\quad}
\tag{G3}
$$

The energy here is the complete nonnegative child energy. There is no replacement by the larger separate kinetic or Yukawa expectation.

To prove (G3), use the auxiliary reference

$$
\sigma=
\frac{e^{-tH_{B,k}}}{Z_{B,k}(t)}
\otimes\frac{I_{\mathcal F_k}}{2^{8d}}
\otimes\rho_{\mathcal R}.
\tag{G4}
$$

The actual state need not factorize. For the matrix multiplication field

$$
L_t(y)=-tY_k(y)-\frac{8t^2|y|^2}{d},
\tag{G5}
$$

the exact skew-frequency calculation gives

$$
2^{-8d}\operatorname{Tr}_{\mathcal F_k}e^{L_t(y)}\le1.
\tag{G6}
$$

Indeed $Y_k$ has signs of frequencies with summed variance $16|y|^2/d$, and $\cosh u\le e^{u^2/2}$. Hence $\operatorname{Tr}(\sigma e^{L_t})\le1$, even though the bosonic Gibbs density does not commute with $L_t$.

The relative-entropy lower bound $D(\rho\|\sigma)\ge\operatorname{Tr}(\rho L)-\log\operatorname{Tr}(\sigma e^L)$, proved by the Gibbs variational principle and Golden–Thompson, therefore yields

$$
\begin{aligned}
&8d\log2+\log Z_{B,k}(t)+t\operatorname{Tr}(\rho H_{B,k})
+S(\rho_{\mathcal R})-S(\rho)\\
&\hspace{18mm}\ge-t\operatorname{Tr}(\rho Y_k)-8t^2Q/d.
\end{aligned}
\tag{G7}
$$

Rearrangement proves (G3). The unbounded-below test field is justified by $L_t^{(R)}=\max\{L_t,-R\}$. Its upper bound is finite because $\|Y_k(y)\|\le8\sqrt2|y|$, and $\operatorname{Tr}(\sigma e^{L_t^{(R)}})\le1+e^{-R}$. The finite moments permit $R\to\infty$. The standard finite-spectrum approximation used in the preceding entropy note handles a reference which is not faithful on the environment. Relative entropy supplies the corresponding extended formulation if entropies are not separately finite.

The penalty in (G3) comes from the Fock moment function once. A further uniform Fock-rank decrement has not been subtracted from this same comparison.

## Exact quartic partition

Define the classical bosonic integral in trace-orthonormal Cartesian measure by

$$
I_k=\int_{\mathbb R^{9d}}e^{-V_0(y)}\,dy,\qquad
A_k=(4\pi)^{-9d/2}k^{9d/4}I_k
=\left(\frac{k}{4\pi}\right)^{9d/2}
\int e^{-kV_0(X)}\,dX.
\tag{G8}
$$

The convergence theorem of [Austing–Wheater, Sections 2–5](https://arxiv.org/pdf/hep-th/0101071) gives $I_k<\infty$ for every $k\ge2$ in spatial dimension nine. Their generator convention changes the Cartesian normalization by a finite rank-dependent factor; (G8) fixes the normalization used here. The theorem's recursive constants and gap cutoffs are not a uniform bound on $A_k$.

Golden–Thompson, the free diagonal heat kernel, and quartic homogeneity give the exact-scale upper bound

$$
\begin{aligned}
Z_{B,k}(t)
&\le(4\pi th^2)^{-9d/2}
\int e^{-t(d/k)V_0(y)}\,dy\\
&=(4\pi th^2)^{-9d/2}(td/k)^{-9d/4}I_k\\
&=\boxed{A_k(d/t)^{27d/4}}.
\end{aligned}
\tag{G9}
$$

This retains the complete quartic geometry in its classical integral. It is finite despite the commuting valleys. Finiteness alone does not prove

$$
\sup_{k\ge2}\frac{\log A_k}{k^2-1}<\infty.
\tag{G10}
$$

That is a concrete missing large-rank free-energy estimate. It must not be inferred from convergence at each fixed rank.

## Explicit uniform partition alternative

There is a separate bound with no uncomputed rank constant:

$$
\boxed{\qquad
Z_{B,k}(t)\le(\sqrt\pi\,k)^9(d/t)^{27d/2},
\qquad t>0.
\qquad}
\tag{G11}
$$

In particular $\log Z_{B,k}(d)\le9\log(\sqrt\pi k)$. The stronger time exponent in (G11) is the price of the oscillator comparison; it does not retain the quartic improvement in (G9).

Use the accepted unrotated symmetric oscillator allocation

$$
H_{B,k}\ge\sum_{i=1}^9
\left[-\frac{h^2}{2}\Delta_{y_i}
+2\sqrt2\,\delta_k S(y_i)\right],\qquad
\delta_k=(kd)^{-1/2},\quad
S(X)=\sum_{p<q}|\lambda_p(X)-\lambda_q(X)|.
\tag{G12}
$$

The comparison is used through eigenvalue and trace monotonicity. No operator monotonicity of the exponential is asserted. For the one-matrix integral set

$$
I_k^{\rm lin}(a)=\int_{\operatorname{Herm}_0(k)}e^{-aS(X)}\,dX,
\qquad
J_k(b)=\int_{\operatorname{Herm}(k)}e^{-b\|X\|_1}\,dX.
\tag{G13}
$$

Tracelessness gives $S(X)\ge(k/2)\|X\|_1$. With $b=ak/2$, the orthogonal splitting $X=X_0+cI$, whose measure is $\sqrt k\,dX_0\,dc$, and the nuclear-norm triangle inequality imply

$$
I_k^{\rm lin}(a)\le\frac{b\sqrt k}{2}J_k(b).
\tag{G14}
$$

The Weyl constant is fixed by the Gaussian integral in the same trace metric. Expanding the Vandermonde determinants and using the monic Hermite norms gives

$$
\int_{\mathbb R^k}\Delta(\lambda)^2e^{-\sum_i\lambda_i^2/2}\,d\lambda
=(2\pi)^{k/2}\prod_{j=1}^k j!.
\tag{G15}
$$

For the Laplace weight $e^{-b|x|}$, the moment Gram determinant is at most the product of its diagonal entries, $2(2j)!/b^{2j+1}$. Consequently

$$
\begin{aligned}
J_k(b)
&\le(2\pi)^{k(k-1)/2}\,2^k b^{-k^2}
\prod_{j=0}^{k-1}\frac{(2j)!}{j!}\\
&\le2^k(4\pi k)^{k(k-1)/2}b^{-k^2}
\le\left(\frac{\sqrt{4\pi k}}b\right)^{k^2}.
\end{aligned}
\tag{G16}
$$

Here $(2j)!/j!\le(2k)^j$. Equations (G14)–(G16) give

$$
I_k^{\rm lin}(a)\le
\sqrt\pi\,k\left(\frac{4\sqrt\pi}{a\sqrt k}\right)^d.
\tag{G17}
$$

Apply the scalar heat trace inequality to each factor in (G12), with $a=2\sqrt2t\delta_k$. Its kinetic prefactor is $(2\pi th^2)^{-d/2}$. Multiplication by (G17) leaves exactly $\sqrt\pi k(d/t)^{3d/2}$; taking nine factors proves (G11).

Thus the usable partition estimate is

$$
\log Z_{B,k}(t)\le\mathcal U_k(t):=
\min\left\{
\log A_k+\frac{27d_k}{4}\log\frac{d_k}{t},\quad
9\log(\sqrt\pi k)+\frac{27d_k}{2}\log\frac{d_k}{t}
\right\}.
\tag{G18}
$$

## Full two-child source and continuous label

Let $G=KT|_V$ be the full actual returned row with

$$
G^*G\ge gI_V,\qquad G^*H_{\rm ret}G\le EI_V,
\qquad\|KT\|\le1,\qquad E\le C\mathfrak m_N.
\tag{G19}
$$

For a finite-dimensional original $V$, normalize $\rho=GG^*/\operatorname{Tr}(G^*G)$. Then

$$
S(\rho)\ge\log(g\dim V),\qquad
\operatorname{Tr}(\rho H_{\rm ret})\le E/g.
\tag{G20}
$$

On each good label there are two complete canonical children of ranks $m,n$, $m+n=N$. Put both children, including their bosonic coordinates and Fock spaces, in the factor being estimated. Leave the center, its Clifford factor, all spectators and the actual continuous label in $\mathcal R$. On the fallback put its full original Hilbert space in $\mathcal R$ and use a trivial child factor.

For precision, form a common child Hilbert space as the finite direct sum of all possible rank-pair child spaces and one trivial fallback block. The original row embeds measurably into this common factor tensored with $\mathcal R$; its rank-pair block agrees with its label. The full embedded density retains every original label block. The environment is its genuine partial trace: continuous-label coherences within each rank type remain, while orthogonal child rank flags can remove cross-type terms upon that partial trace. No continuous diagonal-label reference or replacement covariance is imposed.

Use an auxiliary finite mixture of Gibbs references on that common factor. In a good rank-pair block it is the product of the two bosonic Gibbs states and the two uniform Fock states, with times $t_m,t_n>0$; in the fallback it is the trivial state. Choose its mixture weights equal to the actual discrete rank-pair probabilities $p$. Applying the proof of (G3) blockwise inside one relative-entropy inequality gives

$$
\boxed{\begin{aligned}
S(\rho)\le{}&S(\rho_{\mathcal R})+H(p)\\
&+\mathbb E_\rho\!\left[\mathbf1_{\rm good}
\sum_{k\in\{m,n\}}
\left(8d_k\log2+\log Z_{B,k}(t_k)
+\frac{8t_k^2r_k^2}{d_k}\right)\right]\\
&+\operatorname{Tr}\rho\,
\mathbf1_{\rm good}\sum_{k\in\{m,n\}}t_kH_k.
\end{aligned}}
\tag{G21}
$$

Zero probabilities are treated by a limiting positive mixture. Only the discrete rank-pair entropy appears, with $H(p)\le\log N$. There is no artificial entropy of a continuous diagonal label measure. The auxiliary product Gibbs states prove an inequality; they do not replace either the actual density or its covariance.

For finite original $V$, the relevant entropies are finite. Each good child has compact coordinate support and bounded ordinary energy, while (G11) supplies a trace-class Gibbs state. Its reduced entropy is therefore finite. The common child factor is a finite mixture of these factors; the finite entropy of $\rho$ then gives finite environment entropy by the bipartite entropy inequality. The estimate leaves that environment entropy explicit rather than claiming a bound on fallback or label complexity.

Take actual support radii $R_k=L/\lambda_{N,k}$ and choose

$$
t_k=a\frac{d_k}{R_k},\qquad
s_{N,k}=\frac{d_k}{d_N}(k/N)^{1/3},\qquad
T_N:=\max_{2\le k\le N-2}\frac{t_k}{s_{N,k}}\le\frac{a d_N}{L}.
\tag{G22}
$$

The last inequality follows exactly from $d_k/d_N\le(k/N)^2$ and $\lambda_{N,k}=(N/k)^{1/6}\sqrt{d_k/d_N}$. Since every child and the center are nonnegative, the final energy term in (G21) is at most $T_NE/g$. The radial term is at most $8a^2$ times the expected total child color dimension. Combining (G18), (G20) and (G21) gives

$$
\boxed{\begin{aligned}
\log\dim V\le{}&S(\rho_{\mathcal R})+H(p)-\log g
+\frac{a d_NE}{gL}\\
&+\mathbb E_\rho\!\left[\mathbf1_{\rm good}
\sum_{k\in\{m,n\}}
\left\{(8\log2+8a^2)d_k+
\mathcal U_k\!\left(a d_k/R_k\right)\right\}\right].
\end{aligned}}
\tag{G23}
$$

At the original mass scale the explicit energy term is $O(N^{-4/3}/L)$. No inner radial deletion or sharp Yukawa selection is needed for this bound. The actual failed-geometry mass is retained in the environment.

## Restored mass-time covariance

The same estimate can be applied to an actual heat subcovariance after a smooth scalar restoration. Let $W$ equal one on the original good support, with a fixed-factor larger child and center support, and use $W=I$ on the fallback. Choose genuine buffered scalar cuts so that in parent trace coordinates

$$
\sup\sum|\nabla W|^2\le C(N/L^2+X^{-2}).
\tag{G24}
$$

The operator-radius transition has width comparable to $L/\sqrt N$, which accounts for the first term. This is the same permitted collar scale as the ordinary return. Let $C_{\rm ret}=KT(1-\mathcal B)T^*K^*$ be the unchanged depleted covariance and define

$$
S_\beta=W e^{-\beta H_{\rm ret}/2}KT\sqrt{1-\mathcal B}\,\Pi_V,
\qquad
\Gamma_\beta=S_\beta S_\beta^*
\le W e^{-\beta H_{\rm ret}/2}C_{\rm ret}e^{-\beta H_{\rm ret}/2}W^*.
\tag{G25}
$$

As before,

$$
S_\beta^*S_\beta\ge g_\beta I_V,\qquad
g_\beta=\left(\sqrt g-\sqrt{\beta E/2}-\sqrt{\varepsilon_{\rm crit}}\right)^2,
\tag{G26}
$$

when the expression inside the parentheses is positive. Unlike a sharp matrix selection, this smooth scalar restoration has a controlled form commutator. Spectral calculus and the scalar charge-row product rule give the fresh actual energy estimate

$$
S_\beta^*H_{\rm ret}S_\beta
\le E_\beta I_V,\qquad
E_\beta\le\frac{C}{\beta}
+C h_N^2(N/L^2+X^{-2}).
\tag{G27}
$$

For the heat term, use $\|H_{\rm ret}^{1/2}e^{-\beta H_{\rm ret}/2}\|^2\le1/(e\beta)$ on the full reference. The scalar restoration contributes the displayed commutator cost. Thus (G27) does not assign an unproved low energy to the depleted row before heat smoothing.

At $\beta=b\mathfrak m_N^{-1}$ and $L=N^{1/6+\eta}$, the first restoration cost divided by $\mathfrak m_N$ is $O(N^{-2\eta})$. For sufficiently far polynomial $X$ the center cost is smaller. Therefore $E_\beta=O_b(\mathfrak m_N)$, and (G23) applies to $\rho_\beta=\Gamma_\beta/\operatorname{Tr}\Gamma_\beta$ with $g,E$ replaced by $g_\beta,E_\beta$ and the fixed-factor enlarged radii. Every cross-label covariance block in (G25) remains present. This realizes the joint Gibbs bound at the original inverse-mass time with a scalar energy estimate, without differentiating a sharp fermionic projector.

## Quantitative gain and remaining constant

For a single covered rank-pair branch with no extra unthermalized spectator, the environment is just the relative center and its $2^8$ Clifford factor. Its support $|r|\le2X$ and kinetic energy at most $E/g$ give

$$
S(\rho_{\mathcal R})\le
8\log2+9\,\mathfrak s\left(
\max\left\{0,\frac{2X\sqrt{E/g}}{9h_N}-\frac12\right\}\right),
\qquad
\mathfrak s(u)=(u+1)\log(u+1)-u\log u.
\tag{G28}
$$

This is the oscillator moment bound from the preceding note and is $O(\log X+\log N)$ at mass order. The general continuous-label/fallback source retains $S(\rho_{\mathcal R})$ instead of assuming this special coverage.

If one uses the quartic branch in (G18), the child contribution to (G23), for any fixed $a>0$, is

$$
\frac{27}{4}(d_m+d_n)\log L
+\log A_m+\log A_n+O(N^2).
\tag{G29}
$$

The inherited-dilation correction is $O(N^2)$ because $\sum_{k\in\{m,n\}}d_k\log(1/\lambda_{N,k})\le CN^2$. This coefficient of $\log L$ is half the earlier elementary value $\frac{27}{2}(d_m+d_n)$. The improvement is exact with the displayed $A_k$ terms retained. A rank-uniform order-$N^2$ remainder requires the additional bound (G10).

The explicit branch (G11) always remains available and gives the preceding larger coefficient with only explicit rank constants. Neither branch yet gives a negative capacity exponent at $L=N^{1/6+\eta}$, and (G29) does not justify reusing a uniform Fock-rank saving against an already polarized heat kernel. The new contribution is a joint entropy interface with complete energy, a rigorous quartic scaling improvement, and a sharply specified remaining matrix-integral free energy. The full environment/fallback entropy and finite-mass point-spectrum question remain unresolved.
