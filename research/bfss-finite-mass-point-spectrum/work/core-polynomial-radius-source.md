# Block retention on a polynomial radius window

Batch-100 update: the [whole-family source theorem](core-fiber-family-source.md#every-original-point-witness-avoids-the-family) further removes a fixed native-cap neighborhood of every spatially rotated good four-unitary center from this necessary point-witness annulus. Its actual physical gap is $>500$ and its additional probability loss is $e^{-cN^{3/2}}$. Other majority-block configurations and the exterior remain.

## Result and scope

The actual source and heat restriction without a matrix cap extends from slowly growing radii to polynomial radii. The transition cost only needs to be small relative to the local gap. Requiring its absolute value to tend to zero was sufficient in the preceding theorem but is unnecessary.

For an explicit choice, the native ball of radius $2N$ retains a block larger than $(1+1/\sqrt{109})N/2$, up to a vanishing relative error. Its full traceless commutator gap is polynomially small but explicit. Removing the complementary block tube preserves the original $o(h)$ source, every added charge error and actual time-two heat. The corresponding direct global observation is exponentially small in $N^{1/32}$ throughout radius $N$.

A separate optimization of the accepted inner-ball gap puts the inner edge of every possible exact point witness within a shrinking layer of the established critical radius. Combining these two observations leaves almost all its norm on a majority-block annulus extending to radius $N$, or beyond that radius. This is a necessary occupation statement. It supplies neither spatial tightness nor an exact eigenstate, and the original question remains unresolved. These batch-99 conclusions await independent review.

## The transition cost relative to the gap

Use the original native physical operator and geometric notation of the [radius-only theorem](core-radius-block-source.md):

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
L_N=-h^2\Delta+2U+2\Phi\ge0,\\
\|\Phi(y)\|\le4\sqrt2|y|,\qquad
f_\theta(y)=\min_{q(\boldsymbol n)\ge\theta N^2}
\frac{Ne_{\boldsymbol n}(y)}{\sqrt{q(\boldsymbol n)}},\qquad
\operatorname{Lip}(f_\theta)\le\theta^{-1/2}.
\end{gathered}
\tag{1}
$$

Here $q(\boldsymbol n)=N^2-\sum_jn_j^2$ and $e_{\boldsymbol n}$ is distance to the full orbit-saturated block locus, with every center retained. Let $D_N$ be a gauge-invariant open domain in $|y|<R_N$. Retain any other ordinary Dirichlet restriction and pre-existing constant full-color projection. There is no matrix cap imposed on the source.

Fix constants $a>0$ and $p>1/16$, and set

$$
\begin{gathered}
R_N=2N^a,\qquad \eta_N=N^{a-p},\qquad
\mathfrak k_N=(8p-\tfrac12)\log N-\log(256C_{\rm flag}),\\
\kappa_N=\frac{27}{2}(1+a\log N),\qquad
\theta_N=\frac{\kappa_Nd+(N-1)\log2}{N^2\mathfrak k_N},\\
\theta_\infty=\frac{27a}{16p-1},\qquad
\xi=2-p+\frac{3a}{2},\qquad
0<\theta_\infty<1,\quad \xi>0.
\end{gathered}
\tag{2}
$$

The flag constant is the same explicit constant as in the preceding theorem. For all sufficiently large $N$, the full profile family is nonempty and $0<\theta_N<1$. The automatic cap is $M_N=R_N\sqrt N$. The exact volume calibration and physical gap therefore remain

$$
\begin{gathered}
\frac{|D_N\cap\{f_{\theta_N}<4\eta_N\}|}
{|B_{9d}(R_N)|}\le e^{-\kappa_Nd},\\
L_{D_N\cap\{f_{\theta_N}<4\eta_N\}}
\ge R_N\left(\frac{81e}{8}-8\sqrt2\right)I>15R_NI.
\end{gathered}
\tag{3}
$$

The $e$ in (3) is Euler's constant. The complete flag estimate is valid for every $0<\theta_N<1$; its previous restriction below one half was used only for a sharper largest-block formula. The quotient $4\eta_N/R_N=2N^{-p}$ tends to zero, so the tube is narrower than the radius and automatic cap as required.

Use low window $E_N=5R_N$, and define

$$
\begin{gathered}
\alpha_N=\min\left\{1,e\exp\left[-\frac{2\sqrt{10R_N}\eta_N\sqrt{\theta_N}}{eh}\right]\right\},\qquad
\Delta_N=\frac{\pi^2h^2}{4\theta_N\eta_N^2},\\
\alpha_N\le e\exp[-c_{a,p}N^\xi],\qquad
\frac{\Delta_N}{R_N}=O(N^{-2\xi}).
\end{gathered}
\tag{4}
$$

The constant $c_{a,p}>0$ is independent of rank. In particular, $\Delta_N$ itself is allowed to grow. Its growth is polynomial and is paid by the much smaller transition mass.

For an actual form row $T$ with $\|T\|\le A$ and $q_{D_N}[Tu]\le e_N\|u\|^2$, let $T_{\rm g}=\chi_{\rm g}T$ be the original sine cutoff into $D_{{\rm g},N}=D_N\cap\{f_{\theta_N}>\eta_N\}$. Exact transition-weighted IMS gives

$$
\begin{gathered}
\delta_N=\left(A\alpha_N+\sqrt{\frac{e_N}{5R_N}}\right)^2,\qquad
T_{\rm g}^*T_{\rm g}\succeq T^*T-\delta_NI,\\
q_{D_{{\rm g},N}}[T_{\rm g}u]
\le\left[\left(1+\frac{2\Delta_N}{5R_N}\right)e_N
+2\Delta_NA^2\alpha_N^2\right]\|u\|^2,\\
\|[\mathsf Q_\alpha,\chi_{\rm g}]T\|^2
\le\Delta_N\delta_N
\le2\Delta_NA^2\alpha_N^2+\frac{2\Delta_Ne_N}{5R_N}.
\end{gathered}
\tag{5}
$$

Thus bounded $A$ and $e_N=o(h)$ imply Gram loss $o(h)$, retained form energy $e_N[1+o(1)]+o(h)$ and every new squared charge error $o(h)$. This conclusion follows from $\Delta_N/R_N\to0$ and exponential decay in (4), without the stronger condition $\Delta_N\to0$. The separate exponential term in (5) remains explicit for unusually small original sources. The source is never replaced by a projection onto a moving block; all its original terms, spectators and correlations remain.

## A macroscopic compressed block

The accepted adaptive hierarchy, with

$$
\epsilon_N=\frac{\eta_N^4}{4M_N^2}
=\frac{R_N^2}{64}N^{-4p-1},
\tag{6}
$$

has total broken dimension below $\theta_NN^2$ whenever $f_{\theta_N}>\eta_N$. If its relative leaf ranks are $x_j$, then $\sum_jx_j=1$ and $\sum_jx_j^2>1-\theta_N$. Therefore $\max_jx_j>1-\theta_N$. When $\theta_N<1/2$, the stronger bound already proved in the preceding theorem also applies. Define

$$
b_\theta=
\begin{cases}
\dfrac{1+\sqrt{1-2\theta}}2,&0<\theta<1/2,\\[4pt]
1-\theta,&1/2\le\theta<1.
\end{cases}
\tag{7}
$$

For $Y_i=\sqrt N y_i$, some actual compression $P$ of rank $n$ then satisfies

$$
\boxed{
\begin{gathered}
n>b_{\theta_N}N,\\
g(P):=\inf_{\substack{A=PAP\ne0\\A=A^*,\ \operatorname{Tr}A=0}}
\frac{\sum_i\|[A,PY_iP]\|_{\rm HS}^2}{\|A\|_{\rm HS}^2}
>\frac{b_{\theta_N}^2R_N^2}{64}N^{-4p-1},\\
\#\left\{j:\lambda_j(N\Lambda_y)\ge
\frac{b_{\theta_N}^2R_N^2}{64}N^{-4p-1}\right\}
>b_{\theta_N}^2N^2-1.
\end{gathered}
}
\tag{8}
$$

The infimum includes every traceless direction, including possible commutant directions. The proof uses the actual compressed leaf gap and interlacing, not a background ansatz. For each fixed pair $(a,p)$ in (2), the retained rank fraction stays strictly positive.

The conditions in (2) permit some $p$ exactly when

$$
\frac{27a+1}{16}<p<2+\frac{3a}{2},
\qquad 0<a<\frac{31}{3}.
\tag{9}
$$

This is the admissible range of this calibrated estimate, not a physical maximal radius. For a prescribed fraction $\beta\in(0,1)$, the simpler sufficient bound $b_\theta\ge1-\theta$ gives $n>\beta N$ for all large ranks if

$$
0<a<\frac{31(1-\beta)}{3+24\beta}
\quad\text{and}\quad
\frac{27a/(1-\beta)+1}{16}<p<2+\frac{3a}{2}.
\tag{10}
$$

For a strict majority, the sharper branch in (7) instead needs $\theta_\infty<1/2$. Such choices exist whenever $0<a<31/30$.

The complete rank-profile tradeoff can also be retained. For $\beta\in(0,1)$ set $j=\lfloor1/\beta\rfloor$ and $\Theta(\beta)=1-j\beta^2-(1-j\beta)^2$. Among all nonnegative profiles with sum one and maximum at most $\beta$, convexity maximizes the sum of squares at $j$ entries equal to $\beta$ and one remainder. Thus the sharper sufficient condition is

$$
\theta_\infty<\Theta(\beta),\qquad
0<a<\frac{31\Theta(\beta)}{27-24\Theta(\beta)},\qquad
\frac{27a/\Theta(\beta)+1}{16}<p<2+\frac{3a}{2}.
\tag{10a}
$$

Under these conditions $n>\beta N$ at all sufficiently large ranks, and $\beta$ may replace $b_{\theta_N}$ in the gap lower bound. For $\beta\ge1/2$, $\Theta(\beta)=2\beta(1-\beta)$, recovering the majority threshold above. This is an exact profile calculation within the present geometric estimate, not an optimization over physical point states.

## Actual low spectrum and heat

The negative bad-domain term in IMS is still larger than the entire low window. Therefore the same min--max proof gives

$$
\begin{gathered}
\lambda_j\le\lambda_j^{\rm g}\le\lambda_j+\zeta_N,
\qquad
\zeta_N=\frac{\Delta_N\alpha_N^2}{1-\alpha_N^2},
\qquad \lambda_j\le5R_N,\\
d\zeta_N\longrightarrow0.
\end{gathered}
\tag{11}
$$

The last conclusion uses exponential decay against the polynomial size of $d\Delta_N$. Absolute smallness of $\Delta_N$ is again unnecessary.

The original radius-only short-time bound at $s_N=1/(5R_N)$ and its complete high-energy tail are unchanged. Since $10R-1-C(R)>3$ for every $R\ge2$, with $C(R)$ defined in the preceding theorem, one obtains

$$
\boxed{
Z_{D_{{\rm g},N}}(2)\le Z_{D_N}(2)
\le e^{2d\zeta_N}Z_{D_{{\rm g},N}}(2)+e^{-3d}.
}
\tag{12}
$$

Both sides use the actual physical operator at the same time. This comparison does not evaluate the retained trace. The surviving domain becomes larger, so no strict capacity conclusion is inferred from (12).

## An explicit majority block through radius N

Choose

$$
a=1,\qquad p=\frac{111}{32},\qquad
R_N=2N,\qquad \eta_N=N^{-79/32},\qquad
\theta_N\longrightarrow\frac{54}{109},\qquad \xi=\frac1{32}.
\tag{13}
$$

Then $b_{\theta_N}\to b_*=(1+1/\sqrt{109})/2>1/2$, and the quantitative conclusions include

$$
\begin{gathered}
\Delta_N=O(N^{15/16}),\qquad
\frac{\Delta_N}{R_N}=O(N^{-1/16}),\qquad
\alpha_N\le e e^{-cN^{1/32}},\\
n>(b_*+o(1))N,\qquad
g(P)>\frac{b_{\theta_N}^2}{16}N^{-103/8}.
\end{gathered}
\tag{14}
$$

This example explicitly has a growing absolute transition cost. Equations (5) and (12) nevertheless preserve the source and heat because the occupied transition region is sufficiently suppressed.

A smaller polynomial window gives stronger rank retention and much faster decay. Taking $a=1/2$ and $p=2$ instead gives

$$
\begin{gathered}
R_N=2\sqrt N,\qquad \eta_N=N^{-3/2},\qquad
\theta_N\longrightarrow\frac{27}{62},\qquad
b_{\theta_N}\longrightarrow\frac{1+2/\sqrt{31}}2,\\
\xi=\frac34,\qquad \Delta_N=O(N^{-1}),\qquad
g(P)>\frac{b_{\theta_N}^2}{16}N^{-8},\qquad
\alpha_N\le e e^{-cN^{3/4}}.
\end{gathered}
\tag{14a}
$$

The direct global observation then extends through radius $\sqrt N$ with the same exponential rate. This alternative keeps over $67.9$ percent of the rank asymptotically and can substantially reduce the child-rank threshold when the theorem is transferred to the actual current.

For the full global canonical operator, observe

$$
\mathcal K_N=\{|y|\le N,\ f_{\theta_N}(y)\le2\eta_N\}.
\tag{15}
$$

Its distance to the complement of the local gap domain in (3) is at least $\min\{N,2\eta_N\sqrt{\theta_N}\}$. The actual local-gap observation theorem consequently yields

$$
\boxed{
\|\mathbf1_{\mathcal K_N}\mathbf1_{[0,10N]}(L_N)\|
\le e e^{-cN^{1/32}}
}
\tag{16}
$$

for some $c>0$ and all sufficiently large ranks. This statement has no bounded-domain premise on its input state. It covers the entire global low spectral space, including zero and continuous spectrum.

## A shrinking inner layer for the exact point witness

The [balanced charge barrier](core-balanced-barrier.md) already identifies the limiting critical radius

$$
r_*:=\left(\frac{81}{16\sqrt2}\right)^{1/3},\qquad
m_*:=\frac{27}{2r_*^2}.
\tag{17}
$$

The more recent [actual charge theorem](core-retained-capacity.md#a-smaller-ball-with-strict-actual-capacity) removes its finite-rank Hardy correction: on the full physical ball of radius $R<r_*$, the gap is at least $F(R)^2$, where $F(R)=9/(2R)-(8\sqrt2/9)R^2$. The function $-F'(R)$ has its minimum $m_*$ at $R=r_*$. Thus

$$
F(R)\ge m_*(r_*-R),\qquad 0<R<r_*.
\tag{18}
$$

Let $0<\delta_N<r_*$ and use local radius $R=r_*-\delta_N/2$, observed radius $r_*-\delta_N$, and spectral window

$$
0\le E_N\le\frac{m_*^2\delta_N^2}{8}.
\tag{19}
$$

The gap separation is at least $m_*^2\delta_N^2/8$ and the radial margin is $\delta_N/2$. Hence the actual global projection satisfies

$$
\boxed{
\|\mathbf1_{\{|y|\le r_*-\delta_N\}}
\mathbf1_{[0,E_N]}(L_N)\|
\le\min\{1,e\exp[-c_*d\delta_N^2]\},
\qquad c_*:=\frac{m_*}{4\sqrt2e}.
}
\tag{20}
$$

This is a shrinking-layer refinement of the established inner barrier, not a new limiting critical radius. No upper position moment is assumed.

For every exact original point witness with $2N\varepsilon_N\in[A,B]\subset(0,\infty)$, its native dilation has eigenvalue $2\varepsilon_N/(dN^{1/3})\le B/(dN^{4/3})$. Choose

$$
\delta_N=\frac{\log(eN)}{\sqrt d}.
\tag{21}
$$

For all sufficiently large ranks, (19) holds at that eigenvalue and (20) is bounded by $e\exp[-c_*\log^2(eN)]$. Every normalized exact witness therefore obeys the common occupation alternative

$$
\begin{gathered}
\mathcal A_N=\{r_*-\delta_N<|y|\le N,\ f_{\theta_N}>2\eta_N\},
\qquad \mathcal E_N=\{|y|>N\},\\
\boxed{
\|\mathbf1_{\mathcal A_N\cup\mathcal E_N}\widetilde\Psi_N\|^2
\ge1-e^2e^{-2c_*\log^2(eN)}-e^2e^{-2cN^{1/32}}.
}
\end{gathered}
\tag{22}
$$

Every configuration in $\mathcal A_N$ has the majority block and full compressed gap in (14). The discarded probability is smaller than every fixed inverse power of rank. This result does not assert how probability is shared between the annulus and the exterior. Compared with the preceding slowly growing window, it extends the radial coverage at the cost of a smaller retained rank fraction and a weaker polynomial geometric gap.

## Remaining interface and provenance

The restriction now reaches a polynomial radius while keeping the actual source and heat. The interacting majority block still needs a capacity or current estimate, and the exterior $|y|>N$ remains uncontrolled. Stronger near-full rank at a slowly growing radius is available from the preceding theorem and is not superseded by the larger-window tradeoff here.

The entry and original problem were reread in full. The accepted inputs are the complete flag-volume estimate, adaptive hierarchy, actual local gap observation, transition-weighted IMS and radius-only heat tail. The new point is that the transition coefficient need only be small relative to the growing local gap; this gives the parameter region (9), majority example (13) and original point-witness consequence (22). The limiting inner radius was established in batch 40; only the shrinking-layer calibration uses the newer all-rank gap. No external source, other research unit, forum or AGENTS2.md was consulted. The Markdown style skill remains applied.
