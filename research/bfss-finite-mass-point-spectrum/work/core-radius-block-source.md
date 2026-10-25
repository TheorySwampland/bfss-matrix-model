# Almost-full block restriction without a matrix cap

Batch-99 update: the [polynomial-radius theorem](core-polynomial-radius-source.md) only requires the transition coefficient divided by the local gap to vanish. It preserves source and heat on polynomial radius windows, including a strict majority block through native radius $N$. A shrinking-layer inner observation gives the corresponding original point-witness occupation alternative. The almost-full rank and stronger geometric gap at slowly growing radii below remain complementary.

## Result and scope

The actual low source and actual heat can be restricted to an almost-full active block throughout a native radius ball, without a separate matrix norm cutoff. The complete flag-volume estimate already permits the elementary cap implied by that ball. Its extra entropy costs one half of a logarithm of rank, which can be paid by a slightly narrower block tube.

At radius two, choose a fixed exponent $1/16<p<2$. The retained compression has rank $N-O(N/\log N)$ and full traceless commutator gap bounded below by a constant times $N^{-4p-1}$. The original form source, its Gram, and each additional charge source have explicit controlled errors. The bounded low spectrum and time-two heat are preserved. For the global low spectral projection, the localization margin now involves only the radius and block distance; no matrix-cap boundary remains.

The same statements hold for radius $R_N\ge2$ with $\log R_N=o(\log N)$. In that case the discarded rank is $O(N(1+\log R_N)/\log N)=o(N)$. Thus a slowly growing radius window is available. No global spatial tightness is proved, and the actual heat capacity of the retained region is still unevaluated. These batch-98 mathematical conclusions await independent review.

## Paying the radius ball directly

Use the original native physical form and notation of the [almost-full block theorem](core-almost-full-block-source.md):

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
L_N=-h^2\Delta+2U+2\Phi\ge0,\\
U\ge0,\qquad \|\Phi(y)\|\le4\sqrt2|y|,\qquad
\tau(y)=\left\|\sum_{i=1}^9y_i^2\right\|_{\rm op}^{1/2}.
\end{gathered}
\tag{1}
$$

Let $D_N$ be any gauge-invariant open domain contained in $|y|<R_N$. It may already have other ordinary Dirichlet restrictions. Any pre-existing constant full-color projection is retained. All scalar functions used below are gauge and spatial-rotation invariant, so they preserve that projection, all rotation types and both parities.

Positivity of $\sum_i y_i^2$ gives

$$
\tau(y)^2\le\operatorname{Tr}\sum_i y_i^2=|y|^2,
\qquad
\sqrt N\tau(y)<M_N:=R_N\sqrt N
\quad(y\in D_N).
\tag{2}
$$

Consequently the old complete flag-volume bound applies on the whole radius ball with this value of $M_N$. The inequality in (2) is automatic; it does not impose an additional domain restriction or require a cap multiplier.

For a block profile $\boldsymbol n$, write $q(\boldsymbol n)=N^2-\sum_jn_j^2$ and let $e_{\boldsymbol n}$ denote distance to its entire orbit-saturated block-diagonal locus, including relative centers. Define

$$
f_\theta(y)=\min_{q(\boldsymbol n)\ge\theta N^2}
\frac{Ne_{\boldsymbol n}(y)}{\sqrt{q(\boldsymbol n)}},
\qquad \operatorname{Lip}(f_\theta)\le\theta^{-1/2},
\qquad C_{\rm flag}=64\pi(9/8)^9e^{9/2}.
\tag{3}
$$

Fix $1/16<p<2$ and set

$$
\begin{gathered}
\eta_N=\frac{R_N}{2}N^{-p},\qquad b_N=4\eta_N=2R_NN^{-p},\\
\mathfrak k_N=(8p-\tfrac12)\log N-\log(2^8C_{\rm flag}),\\
\kappa_N=\frac{27}{2}\left(1+\log\frac{R_N}{2}\right),\qquad
\theta_N=\frac{\kappa_Nd+(N-1)\log2}{N^2\mathfrak k_N}.
\end{gathered}
\tag{4}
$$

Assume $R_N\ge2$ and $\log R_N=o(\log N)$. Then, for all sufficiently large ranks, $\mathfrak k_N>0$, $b_N\le M_N$, $0<\theta_N<1/2$, and the profile family in (3) is nonempty. Moreover

$$
\theta_N\sim
\frac{27(1+\log(R_N/2))}{(16p-1)\log N}=o(1).
\tag{5}
$$

The [complete volume estimate](core-flag-tube-volume.md#summing-every-profile) has base

$$
B_{b_N}=C_{\rm flag}\frac{M_N}{R_N}
\left(\frac{b_N}{R_N}\right)^8
=2^8C_{\rm flag}N^{1/2-8p}
=e^{-\mathfrak k_N}.
\tag{6}
$$

Thus the full profile sum is exactly calibrated, including its finite-rank combinatorial factor:

$$
\frac{|D_N\cap\{f_{\theta_N}<4\eta_N\}|}
{|B_{9d}(R_N)|}
\le2^{N-1}B_{b_N}^{\theta_NN^2}
=e^{-\kappa_Nd}.
\tag{7}
$$

This is where the condition $p>1/16$ enters. It pays the automatic cap's additional $N^{1/2}$ in (6). No exceptional high-matrix-norm set is discarded probabilistically.

## The actual local gap

The [volume-to-gap theorem](core-actual-heat-source-bridge.md#from-paid-volume-to-an-actual-gap) applies componentwise before physical restriction. For $\mathcal O_N=D_N\cap\{f_{\theta_N}<4\eta_N\}$, it gives

$$
\begin{aligned}
L_{\mathcal O_N}
&\ge\left[\frac{81}{e^2R_N^2}e^{2\kappa_N/9}
-8\sqrt2R_N\right]I\\
&=R_N\left(\frac{81e}{8}-8\sqrt2\right)I
>15R_NI.
\end{aligned}
\tag{8}
$$

The strict last inequality follows from $e>8/3$ and $\sqrt2<3/2$. Set the low window to $E_N=5R_N$. The separation from the local gap is at least $10R_N$. These are inequalities for the actual kinetic and fermionic operator; the scalar quartic potential is only bounded below by zero.

For the bounded original domain $D_N$, define

$$
\begin{gathered}
\ell_N=\frac{\eta_N\sqrt{\theta_N}}h,\qquad
a_N=\min\{1,e\exp[-2\sqrt{10R_N}\,\ell_N/e]\},\\
\Delta_N=\frac{\pi^2h^2}{4\theta_N\eta_N^2},\qquad
S_N=\{f_{\theta_N}\le2\eta_N\}.
\end{gathered}
\tag{9}
$$

The complete bounded low spectral window obeys

$$
\|\mathbf1_{S_N}\mathbf1_{[0,E_N]}(L_{D_N})\|\le a_N.
\tag{10}
$$

Indeed the distance-cutoff recursion from the earlier theorem uses only $\operatorname{Lip}(f_\theta)$ and (8). Its original Dirichlet boundary is already respected. Under the stated parameter assumptions, $\Delta_N\to0$ and $a_N$ decays faster than every power of $N$. The exponent has size

$$
\sqrt{R_N}\ell_N\asymp_p
N^{2-p}R_N^{3/2}
\sqrt{\frac{1+\log(R_N/2)}{\log N}}.
\tag{11}
$$

## The original source and charge error

Use the same sine/cosine partition as the [transition-weighted source estimate](core-almost-full-block-source.md#a-transition-weighted-source-estimate): its angle rises linearly from zero to $\pi/2$ on $\eta_N<f_{\theta_N}<2\eta_N$. Write its two factors as $\chi_{\rm b},\chi_{\rm g}$. Their squared gradients sum to at most $\Delta_Nh^{-2}\mathbf1_{S_N}$.

Let an actual form-domain row satisfy $\|T\|\le A$ and $q_{D_N}[Tu]\le e_N\|u\|^2$. Its good output remains the scalar restriction $T_{\rm g}=\chi_{\rm g}T$ into $D_{{\rm g},N}=D_N\cap\{f_{\theta_N}>\eta_N\}$. Splitting spectrally only to estimate transition mass gives

$$
\delta_N:=\left(Aa_N+\sqrt{\frac{e_N}{5R_N}}\right)^2,
\qquad
\|\mathbf1_{S_N}T\|^2\le\delta_N
\le2A^2a_N^2+\frac{2e_N}{5R_N}.
\tag{12}
$$

Exact IMS and the Gram identity then prove

$$
\boxed{
\begin{gathered}
T_{\rm g}^*T_{\rm g}\succeq T^*T-\delta_NI,\\
q_{D_{{\rm g},N}}[T_{\rm g}u]
\le\left[\left(1+\frac{2\Delta_N}{5R_N}\right)e_N
+2\Delta_NA^2a_N^2\right]\|u\|^2,\\
\|[\mathsf Q_\alpha,\chi_{\rm g}]T\|^2
\le\Delta_N\delta_N\qquad(\alpha=1,\ldots,16).
\end{gathered}
}
\tag{13}
$$

Here each normalized physical charge has square $L_N$ and derivative-symbol norm $h|\xi|$. The charge equation is understood on zero-extended physical form vectors, without assigning a self-adjoint Dirichlet charge. Every pre-existing source term is multiplied by $\chi_{\rm g}$ and remains present. In particular, $e_N=o(h)$ and bounded $A$ imply Gram loss $o(h)$, retained form energy $o(h)$ and each new squared charge error $o(h)$. An arbitrarily small original source still retains the separate exponential term displayed in (13).

## The retained compression

Apply the [adaptive hierarchy](core-adaptive-block-inertia.md) with the automatic cap (2) and parameter

$$
\epsilon_N=\frac{\eta_N^4}{4M_N^2}
=\frac{R_N^2}{64}N^{-4p-1}.
\tag{14}
$$

If $f_{\theta_N}(y)>\eta_N$, the hierarchy's total broken dimension is less than $\theta_NN^2$. The largest relative block rank therefore exceeds $a_{\theta_N}=(1+\sqrt{1-2\theta_N})/2$. For $Y_i=\sqrt N y_i$, there is an actual compression $P$ of rank $n$ satisfying

$$
\boxed{
\begin{gathered}
\frac nN>a_{\theta_N},\qquad
N-n<\left(\frac{27}{2(16p-1)}+o(1)\right)
\frac{N(1+\log(R_N/2))}{\log N},\\
g(P):=\inf_{\substack{A=PAP\ne0\\ A=A^*,\ \operatorname{Tr}A=0}}
\frac{\sum_i\|[A,PY_iP]\|_{\rm HS}^2}{\|A\|_{\rm HS}^2}
>\frac{a_{\theta_N}^2R_N^2}{64}N^{-4p-1},\\
\#\left\{j:\lambda_j(N\Lambda_y)\ge
\frac{a_{\theta_N}^2R_N^2}{64}N^{-4p-1}\right\}
>a_{\theta_N}^2N^2-1.
\end{gathered}
}
\tag{15}
$$

Extra commutant zero directions are included in the infimum. The last line uses orthogonality of compressed diagonal and off-block commutators, followed by interlacing. The source map uses only $f_{\theta_N}$; no moving block projection is inserted. The smaller spectators, their centers and their correlations remain.

At radius two, the new full-gap lower bound is $a_{\theta_N}^2N^{-4p-1}/16$. Compared with the fixed-cap theorem, removing the matrix cap costs one extra power of $N$ in this geometric gap. It does not weaken the actual local physical gap (8).

## Low spectrum and heat on the full radius domain

For eigenvalues of the two ordinary bounded physical Dirichlet realizations, min--max and the negative bad-energy term in IMS give

$$
\boxed{
\lambda_j\le\lambda_j^{\rm g}\le\lambda_j+\zeta_N,
\qquad
\zeta_N=\frac{\Delta_Na_N^2}{1-a_N^2},
\qquad\lambda_j\le E_N=5R_N.
}
\tag{16}
$$

The multiplier is injective on the complete low subspace once $a_N<1$, and $15R_N>E_N$ allows the same subtraction used in the preceding theorem. Thus no term $E_Na_N^2$ is needed in $\zeta_N$. In particular $d\zeta_N\to0$.

The full ambient short-time trace bound remains valid without a matrix cap, because it uses only radius, the field lower bound and the full Fock rank. At $s_N=1/(5R_N)$ it reads

$$
\log Z_{D_N}(s_N)\le dC(R_N),\qquad
C(R)=8\log2+\frac{8\sqrt2}{5}
+\frac92\log\left(\frac{5e}{18}R^3\right).
\tag{17}
$$

At $R=2$, the already verified radius-two bound gives $C(2)<16$. The function $10R-1-C(R)$ has derivative $10-27/(2R)>0$ for $R\ge2$, so it exceeds three throughout that range. Since $(2-s_N)E_N=10R_N-1$, the complete spectral tail above $E_N$ at time two is at most $e^{-3d}$. Combining this with (16) proves

$$
\boxed{
Z_{D_{{\rm g},N}}(2)\le Z_{D_N}(2)
\le e^{2d\zeta_N}Z_{D_{{\rm g},N}}(2)+e^{-3d},
\qquad d\zeta_N\to0.
}
\tag{18}
$$

Both the scalar potential and physical kinetic time remain unchanged. This is a heat comparison on the radius-only domain, not a bound on the surviving heat itself. A finite operator approximation on that enlarged domain must pay its actual potential norm; fixed-cap constants from the earlier finite matrix theorem are not transferred unchanged.

## Direct global occupation with only a radial margin

Use the full canonical native operator and the local gap domain $\mathcal O_N=\{|y|<R_N,\ f_{\theta_N}<4\eta_N\}$. If an invariant observed set $K_N$ satisfies

$$
|y|\le R_N-\delta_{r,N},\qquad
f_{\theta_N}(y)\le2\eta_N,\qquad \delta_{r,N}>0,
\tag{19}
$$

its distance from the complement is at least $\rho_N=\min\{\delta_{r,N},2\eta_N\sqrt{\theta_N}\}$. The actual global spectral projection consequently obeys

$$
\boxed{
\|\mathbf1_{K_N}\mathbf1_{[0,5R_N]}(L_N)\|
\le\min\left\{1,e\exp\left[-\frac{\sqrt{10R_N}\,\rho_N}{eh}\right]\right\}.
}
\tag{20}
$$

There is no $N^{-1/2}$ cap margin in (20). With a fixed positive fractional radial margin, the exponent has the size in (11). For example $R_N=2(\log N)^a$, $a\ge0$, covers an expanding native radius window when $a>0$, with discarded rank $O(N\log\log N/\log N)$. The exact formula (20) applies to any smaller radial margin as well.

A global form-only row instead satisfies the paid estimate $\|\mathbf1_{K_N}T\|\le A$ times the right side of (20) plus $\sqrt{e_N/(5R_N)}$. Neither this nor (20) asserts that the full low state has negligible mass beyond the growing ball. The source and heat theorem (13)--(18) requires its stated bounded-domain premise.

This also applies directly to every possible exact point witness in the original massive window. Under the unitary native dilation, $L_N=2h_N/(dN^{1/3})$. Hence

$$
\begin{gathered}
h_N\Psi_N=\varepsilon_N\Psi_N,\qquad
2N\varepsilon_N\in[a,b],\qquad\|\Psi_N\|=1,\\
L_N\widetilde\Psi_N
=\frac{2\varepsilon_N}{dN^{1/3}}\widetilde\Psi_N,
\qquad
\frac{2\varepsilon_N}{dN^{1/3}}\le\frac{b}{dN^{4/3}},\\
\|\mathbf1_{K_N}\widetilde\Psi_N\|
\le e\exp\left[-\frac{\sqrt{10R_N}\,\rho_N}{eh}\right]
\quad\text{for all sufficiently large }N.
\end{gathered}
\tag{21}
$$

No bounded-domain premise is needed in (21): it is the global spectral estimate (20) applied to the exact normalized eigenvector. It is a necessary occupation constraint on every candidate sequence, not an assertion that any such sequence exists or that its mass is contained in the observed ball.

## A common occupation alternative for the original point witness

The independent [actual charge bound](core-retained-capacity.md#direct-global-occupation) gives $\|\mathbf1_{\{r\le13/10\}}\mathbf1_{[0,1/2]}(L_N)\|\le e\exp[-d/(40e)]$. Combine it with (20) using $R_N=2\log(eN)$ and $p=1/8$. Define the disjoint retained annulus and outer region by

$$
\begin{gathered}
\mathcal A_N=\{13/10<|y|\le\log(eN),\ f_{\theta_N}(y)>2\eta_N\},
\qquad \mathcal E_N=\{|y|>\log(eN)\},\\
\rho_N=\min\{R_N/2,2\eta_N\sqrt{\theta_N}\},\qquad
\beta_N=e\exp\left[-\frac{\sqrt{10R_N}\,\rho_N}{eh}\right],\\
\boxed{
\|\mathbf1_{\mathcal A_N\cup\mathcal E_N}\widetilde\Psi_N\|^2
\ge1-e^2e^{-d/(20e)}-\beta_N^2,
\qquad
-\log(\beta_N/e)\asymp N^{15/8}\log N\sqrt{\log\log N}.
}
\end{gathered}
\tag{22}
$$

This holds uniformly for every possible exact point witness in a fixed massive window $[a,b]$, at all sufficiently large ranks. Its proof bounds the complement by the sum of the two excluded indicators. The spectral estimates apply because the native eigenvalue in (21) is eventually below $1/2$. No assertion about a preferred rotation type, parity or ordering of eigenvalues enters.

Every configuration in $\mathcal A_N$ has the actual compression (15), now with rank deficit $O(N\log\log N/\log N)$ and full compressed gap at least a positive constant times $N^{-3/2}\log^2N$. Formula (22) permits arbitrary sharing of probability between that annulus and the exterior; it does not prove spatial tightness or bound the interacting capacity of the annulus. It combines the two new local exclusions directly at the original exact-point-state quantifier.

## Remaining interface and provenance

The result removes the separate matrix-cap complement from the geometric classification at every included radius. The retained region still contains strongly irreducible interacting configurations. A strict physical capacity estimate or a distinct current estimate there is still needed; global radius escape and smaller-child contributions are not resolved by this argument.

The unit entry and original problem were reread in full. The accepted inputs are the complete flag-volume estimate, actual volume-to-gap and spectral-localization theorem, transition-weighted source calculation and adaptive hierarchy. The radius-only calibration, slowly growing radius extension, source and heat preservation, and absence of a cap boundary are derived here. No new external result is imported. The Markdown style skill remains applied. Work is confined to this research unit and temporary files. No AGENTS file was modified, and AGENTS2.md, other research units and the forum were not consulted.
