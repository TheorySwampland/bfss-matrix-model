# Actual charge and entropy bound for retained capacity

Batch-99 update: the [spatial radial completion](core-radial-charge-completion.md) retains actual angular and radial kinetic terms, quartic and field multipliers with exact cancellation of the dimension-dependent derivative error. A homogeneous radial comparison proves that the scalar envelopes alone cannot exclude the remaining annulus. Separately, the [polynomial-radius theorem](core-polynomial-radius-source.md#a-shrinking-inner-layer-for-the-exact-point-witness) uses the all-rank gap below for a shrinking-layer global observation near the previously established critical radius.

## Result and scope

The original physical charges give a nonlinear coercive comparison for the actual interacting operator and its finite kinetic restriction. A separate joint-state entropy argument gives an explicit, evaluated upper bound on the actual heat trace. Both statements retain any already imposed constant color projection and ordinary Dirichlet domain. No matrix cap is needed.

On the radius-two domain at time two, the entropy bound is $Z_D(2)<e^{7.48d}$, improving the available elementary radius-only exponent $45.4126d$. It remains exponentially larger than the required total capacity $256$. A scalar feasible point proves that optimizing this entropy relaxation over every time and every auxiliary parameter cannot make its radius-two exponent nonpositive.

The same calculation has a strictly effective smaller-radius consequence. On $|y|<7/5$, the actual Dirichlet operator has gap greater than $9/16$ at every rank, and its time-two heat trace is below $e^{-0.31d}<1$. The gap also gives exponential exclusion of the inner ball $|y|\le13/10$ from the actual global low spectral window. These results do not settle the retained interacting core at radius two or the original positive-point-spectrum question. The batch-98 conclusions await independent review.

## Actual domain and a mixed-state charge inequality

Let $D\subset\{|y|<R\}$ be bounded, open and gauge invariant. It may include the [retained almost-full-block restriction](core-radius-block-source.md), other previously imposed ordinary Dirichlet restrictions, and a constant gauge-invariant fermion projection $P$. Write

$$
\begin{gathered}
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad
K=-h^2\Delta_D^D,\\
L_D=K+2U+2\Phi_P\ge0,\qquad \Phi_P=P\Phi P\big|_{P\mathcal F_N},\qquad
Z_D(t)=\operatorname{Tr}_{\rm phys}e^{-tL_D/h}.
\end{gathered}
\tag{1}
$$

All states below are actual physical states. Extend Dirichlet form vectors by zero into the full spatial space and embed $P\mathcal F_N$ into the full Fock space. The native physical charge identities hold on these vectors by form approximation; the individual charges need not preserve the compressed space or define self-adjoint Dirichlet operators.

For any trace-one finite-form density $\rho$, put

$$
q=\operatorname{Tr}\rho r^2,\quad
k=\operatorname{Tr}\rho K,\quad
z=-\operatorname{Tr}\rho\Phi,\quad
w=2\operatorname{Tr}\rho U,\quad
e=\operatorname{Tr}\rho L_D=k+w-2z.
\tag{2}
$$

The potential part $\mathsf P_\alpha$ of a normalized physical charge satisfies $\mathsf P_\alpha^2=2U$, $\|\mathsf Q_\alpha\psi\|^2=q_L[\psi]$ and $\{\mathsf Q_\alpha,\mathsf P_\alpha\}=2(\Phi+2U)$ on the physical form core. Cauchy--Schwarz, first in a vector and then in a spectral ensemble of $\rho$, gives $|w-z|\le\sqrt{we}$. Substituting (2) proves

$$
\boxed{\quad z^2\le kw,\qquad (k-z)^2\le ek.\quad}
\tag{3}
$$

This is a mixed-state inequality for the original operator. It uses neither a boundary virial identity nor an exponential of a compressed Gaussian field. The original [full-Fock second moment](core-thermal-mixedness-character.md#actual-thermal-mixedness-without-a-matrix-cap) also gives

$$
|z|\le4\sqrt{2q}\le A_R:=4\sqrt2R.
\tag{4}
$$

Integration by parts for zero-extended vector-valued form vectors gives the exact uncertainty inequality

$$
qk\ge\frac{n^2h^2}{4}=\frac{81}{4},
\qquad k\ge k_R:=\frac{81}{4R^2}.
\tag{5}
$$

For a mixed state, sum the vector uncertainty estimates and apply Cauchy--Schwarz once more. The constant in (5) has no finite-rank Hardy correction: it is the position--momentum uncertainty constant, with $q\le R^2$ supplied by the actual domain.

## Nonlinear coercivity and the actual finite matrix

For $A>0$, define $f_A(0)=0$ and $f_A(k)=(k-A)_+^2/k$ for $k>0$. Equations (3)--(4) imply $e\ge f_{A_R}(k)$. Its affine supporting lines give the actual form inequalities

$$
\boxed{
L_D\ge aK-2A_R(1-\sqrt{1-a})I,
\qquad 0<a<1.
}
\tag{6}
$$

Indeed $f_A'(k)=1-A^2/k^2$ for $k>A$, so the tangent of slope $a$ touches at $k=A/\sqrt{1-a}$ and has the intercept displayed in (6). Alternatively, (6) follows directly from $z^2\le kw$ by completing the square in $(1-a)k+w-2\sqrt{1-a}z$ and then using $z\le A_R$.

Let $\Pi_\Lambda=\mathbf1_{[0,\Lambda]}(K/h)$ and let $H_\Lambda=\Pi_\Lambda(L_D/h)\Pi_\Lambda$ be the [actual finite operator](core-retained-block-heat.md#a-concrete-finite-heat-capacity-certificate) on its physical range. Write $\kappa_j$ for the ordered eigenvalues of $K$ on that range. Applying min--max to each affine bound and then optimizing $a$ gives

$$
\begin{gathered}
\lambda_j(L_D)\ge f_{A_R}(\lambda_j(K)),\qquad
\lambda_j(hH_\Lambda)\ge f_{A_R}(\kappa_j),\\
\operatorname{Tr}e^{-tH_\Lambda}
\le\sum_{\kappa_j\le h\Lambda}
e^{-t f_{A_R}(\kappa_j)/h}.
\end{gathered}
\tag{7}
$$

Equation (7) is an eigenvalue comparison. The argument does not establish the operator inequality $L_D\ge f_{A_R}(K)$. If $N_T(E)$ counts eigenvalues of $T$ at most $E$, the inverse of $f_A$ gives

$$
\boxed{
N_{H_\Lambda}(E)
\le N_K\!\left(\min\left\{h\Lambda,
A_R+\frac{hE}{2}+\sqrt{A_RhE+\frac{h^2E^2}{4}}\right\}\right).
}
\tag{8}
$$

The analogous infinite-domain-cutoff statement for $L_D$ omits $h\Lambda$ and replaces $hE$ by its native energy argument. At radius two, the zero plateau extends to $A_2=8\sqrt2\approx11.3137$, while $k_2=81/16$. Thus this comparison does not itself give a positive gap on the target retained core.

## Joint entropy without discarding the field constraint

Let $\rho_B$ be the bosonic marginal of $\rho$, and let $p(y)\sigma_y$ be its diagonal Fock-valued density. Position measurement and data processing of mutual information give

$$
S(\rho)\le S(\rho_B)+\int p(y)S(\sigma_y)\,dy.
\tag{9}
$$

One may first take a finite-rank density, use finite spatial partitions and then refine them; the Fock space is finite dimensional. This avoids assigning a differential entropy to the position distribution. Finite-rank densities suffice for the source bound and for each partial Gibbs sum used below. The general finite-moment inequality also follows by the usual density approximation and entropy bounds.

For arbitrary $a,b>0$, use the full bosonic oscillator density proportional to $e^{-d(aK+br^2)}$, after zero extension. Its partition function is $[2\sinh\sqrt{ab}]^{-9d}$, and hence

$$
\frac{S(\rho_B)}d
\le ak+bq-9\log(2\sinh\sqrt{ab}).
\tag{10}
$$

Optimizing this oscillator bound at fixed $q,k$ yields $9g(\sqrt{qk}/9-1/2)$, where $g(v)=(v+1)\log(v+1)-v\log v$ and $g(0)=0$.

Write the $8d$ full-Fock mode energies of $\Phi(y)$ as $\pm\epsilon_j(y)$, including zero slots. The accepted full Yukawa trace identity gives

$$
\sum_{j=1}^{8d}\epsilon_j(y)^2=4hr^2,
\qquad
\operatorname{Tr}_{\mathcal F_N}e^{-dc\Phi(y)}
=\prod_{j=1}^{8d}2\cosh(dc\epsilon_j(y)).
\tag{11}
$$

The function $v\mapsto\log\cosh\sqrt v$ is concave: its derivative decreases because $x\operatorname{sech}^2x\le\tanh x$. Gibbs variation in the full Fock space and two applications of this concavity, first to (11) and then to position, give for every $c\ge0$

$$
\frac1d\int p(y)S(\sigma_y)\,dy
\le8\log\left(2\cosh\frac{c\sqrt q}{\sqrt2}\right)-cz.
\tag{12}
$$

A density originally supported in $P\mathcal F_N$ is simply embedded in the full Fock space when applying this inequality. Formula (11) is used only for the uncompressed reference, and no Gaussian property of $\sigma_y$ is assumed. Reversing the tilt if $z<0$ and optimizing $c$ yields the useful joint-state form

$$
\boxed{
\frac{S(\rho)}d
\le9g\!\left(\frac{\sqrt{qk}}9-\frac12\right)
+8\mathcal H\!\left(\frac{1-|z|/(4\sqrt{2q})}{2}\right),
}
\tag{13}
$$

where $\mathcal H(v)=-v\log v-(1-v)\log(1-v)$. This estimate preserves the relation of the actual bosonic and fermionic means through (3), even though it relaxes the physical-state constraint when maximizing entropy.

## An evaluated upper bound on actual heat

Fix $t>0$, $0<c<4t$ and $b>0$, and set $a=c-c^2/(4t)>0$. The exact scalar identity

$$
ak-cz-t\frac{(k-z)^2}{k}
=-\frac tk\left[z-\left(1-\frac c{2t}\right)k\right]^2\le0
\tag{14}
$$

combines (3), (9), (10) and (12) into

$$
\begin{gathered}
\frac{S(\rho)}d-te\le\mathcal C_R(t;b,c),\\
\mathcal C_R(t;b,c):=
bR^2-9\log\left(2\sinh\sqrt{b\left(c-\frac{c^2}{4t}\right)}\right)
+8\log\left(2\cosh\frac{cR}{\sqrt2}\right).
\end{gathered}
\tag{15}
$$

The use of $q\le R^2$ is legitimate in both remaining increasing terms. Apply (15) to the normalized Gibbs density on the first $m$ actual eigenvectors, then let $m$ increase. Every partial partition sum obeys the same bound, so monotone convergence proves the finite-rank statement

$$
\boxed{
Z_D(t)\le e^{d\mathcal C_R(t;b,c)}.
}
\tag{16}
$$

The same bound applies directly to $\operatorname{Tr}e^{-tH_\Lambda}$, whose trace-one densities are actual finite-form densities in the original space. Alternatively, form min--max gives $\operatorname{Tr}e^{-tH_\Lambda}\le Z_D(t)$. This is a bound on the actual interacting heat, not on a Golden--Thompson spatial majorant.

At $R=t=2$, the rational choice $c=3197/5000$, $b=7113/5000$ gives

$$
\mathcal C_2\!\left(2;\frac{7113}{5000},\frac{3197}{5000}\right)
\in(7.47935482745760,7.47935482745762),
\qquad Z_D(2)<e^{7.48d}.
\tag{17}
$$

The displayed enclosure was evaluated by outward interval arithmetic at 50 decimal digits. A numerical minimization gives $(c,b)\approx(0.63936406,1.42260524)$ and exponent $7.47935481464$; the proved estimate is the explicit rational choice (17), and no global-optimality assertion is needed. For comparison, the accepted elementary radius-only estimate at the same time is

$$
\frac1d\log Z_D(2)
\le8\log2+32\sqrt2+\frac92\log\frac e9
=45.4125008424\ldots.
\tag{18}
$$

Thus the improvement is substantial at the level of an actual exponential trace bound. It remains insufficient for the target $Z_D(2)<256$ on the full retained radius-two region.

## Actual source rank

Suppose an actual form-domain source $X:\mathbb C^m\to\mathcal H_D$ satisfies $X^*X\succeq\gamma I$ and $X^*L_DX\preceq\varepsilon_{\rm src}I$, with $\gamma>0$. Its normalized image isometry $V=X(X^*X)^{-1/2}$ gives $\rho=VV^*/m$, with $S(\rho)=\log m$ and $e\le\varepsilon:=\varepsilon_{\rm src}/\gamma$. Equations (3)--(4) imply

$$
k-z\le\delta_R(\varepsilon):=
\frac{\varepsilon+\sqrt{\varepsilon^2+4A_R\varepsilon}}2.
\tag{19}
$$

For example, $(k-z)^2\le\varepsilon k$ and $z\le A_R$ give $k\le A_R+\delta_R(\varepsilon)$ and then $k-z\le\sqrt{\varepsilon k}\le\delta_R(\varepsilon)$. Setting $a=c$ in (10) proves the explicit source estimate

$$
\boxed{
\frac{\log m}d
\le\mathcal C_R^0(b,c)+c\delta_R(\varepsilon),\qquad
\mathcal C_R^0(b,c)=bR^2-9\log(2\sinh\sqrt{bc})
+8\log\left(2\cosh\frac{cR}{\sqrt2}\right).
}
\tag{20}
$$

At $R=2$, the rational choice $c=1743/2500$, $b=149/100$ gives

$$
\mathcal C_2^0\!\left(\frac{149}{100},\frac{1743}{2500}\right)
\in(6.97306416080720,6.97306416080723),
\qquad
\frac{\log m}d<6.974+\frac{1743}{2500}\delta_2(\varepsilon).
\tag{21}
$$

Numerical minimizing parameters are approximately $(c,b)=(0.69715511,1.48997090)$. For the original $o(h)$ source and a fixed positive Gram lower bound, the correction in (20) is $o(1)$ after division by $d$. Its unnormalized logarithmic correction need not be $o(1)$. This is an exponential rank estimate, not a dimension-uniform improvement on the required source rank $256$.

## A rigorous limitation of this relaxation at radius two

The scalar moment data $q=4$, $k=z=81/16$, $w=k$ and $e=0$ satisfy all constraints used above. Their bosonic entropy expression in (13) is zero, while $z/(4\sqrt{2q})=81/(128\sqrt2)<1/2$. Consequently every heat dual in (15), for every $t,b,c$ in its admissible range, and every zero-energy dual in (20), satisfies

$$
\boxed{
\mathcal C_2(t;b,c),\ \mathcal C_2^0(b,c)
\ge8\mathcal H(1/4)
=16\log2-6\log3
=\log\frac{65536}{729}>4.49.
}
\tag{22}
$$

For completeness, the oscillator Gibbs inequality at this scalar uncertainty-saturating point gives its oscillator remainder at least $-ak$. The fermionic Gibbs dual gives its remainder at least $8\mathcal H(1/4)+cz$. Their sum is at least $8\mathcal H(1/4)+(c-a)k$, with $c-a\ge0$. This proves (22) directly, without requiring existence of a physical state realizing those moments. At every $N\ge2$, even the lower bound on this certificate's exponent gives an upper-certificate value greater than $256$. This excludes closure by optimizing this particular moment-only relaxation; it is not a lower bound on the actual heat or a counterexample to the original capacity target.

## A smaller ball with strict actual capacity

The nonlinear comparison and (5) give a true gap whenever $R^3<81/(16\sqrt2)$:

$$
L_D\ge g_R I,\qquad
g_R:=\frac{(k_R-A_R)_+^2}{k_R},\qquad
R_*:=\left(\frac{81}{16\sqrt2}\right)^{1/3}
=1.52973667699\ldots.
\tag{23}
$$

At $R=7/5$, $k_R=2025/196$ and $A_R=28\sqrt2/5$. Since $\sqrt2<99/70$, elementary rational arithmetic proves

$$
g_{7/5}>
\frac{(2025/196-198/25)^2}{2025/196}
=\frac{1723969}{3062500}>\frac9{16}.
\tag{24}
$$

The exact gap is approximately $0.56311729769$. This statement holds at every rank $N\ge2$ on the full physical radius ball and on each further ordinary or constant-color restriction.

The entropy estimate also certifies a total heat capacity below one on that ball. In (15), take $t=2$, $R=7/5$, $c=11/8$, $a=583/512$ and $b=49/8$. Then

$$
\begin{aligned}
\mathcal C_{7/5}\!\left(2;\frac{49}{8},\frac{11}{8}\right)
&=\frac{2401}{200}
-9\log\left(2\sinh\frac{7\sqrt{583}}{64}\right)
+8\log\left(2\cosh\frac{77\sqrt2}{80}\right)\\
&<-\frac{31}{100},\qquad
\boxed{Z_D(2)<e^{-0.31d}<1.}
\end{aligned}
\tag{25}
$$

Here the sign can be certified using rational inequalities alone. Put $X=7\sqrt{583}/64$ and $Y=77\sqrt2/80$. Squaring rational endpoints and truncating the positive exponential series give

$$
\begin{gathered}
X>\frac{26409}{10000},\qquad
\sum_{j=0}^{20}\frac{(26409/5000)^j}{j!}>\frac{10000}{51},\qquad
\log(2\sinh X)>\frac{527}{200},\\
\frac{13611}{10000}<Y<\frac{3403}{2500},\qquad
\sum_{j=0}^{15}\frac{(13611/5000)^j}{j!}>\frac{5000}{329},\qquad
\log(2\cosh Y)<\frac{57}{40}.
\end{gathered}
\tag{26}
$$

The first logarithmic estimate uses $\log(1-u)\ge-u/(1-u)$ with $u<51/10000$; the second uses $\log(1+u)\le u-u^2/2+u^3/3$ with $u<329/5000$. Substitution gives (25). The spectral gap in (24) is stronger than the gap obtained solely from this heat estimate; (25) separately records an evaluated actual trace.

## Direct global occupation

Apply the [actual local-gap spectral localization](core-actual-heat-source-bridge.md#direct-global-occupation-with-the-actual-margins) to the canonical global physical operator, using only the ball $r<7/5$, its gap $9/16$, the low window $[0,1/2]$, and the inner ball $r\le13/10$. The radial separation is $1/10$ and the gap separation is $1/16$, so

$$
\boxed{
\left\|\mathbf1_{\{r\le13/10\}}
\mathbf1_{[0,1/2]}(L_N)\right\|
\le\min\left\{1,e\exp\left[-\frac{d}{40e}\right]\right\}.
}
\tag{27}
$$

The $e$ in the prefactor and denominator is Euler's constant. This uses the global canonical local form and radial Lipschitz cutoffs, not a transfer from a previously capped Dirichlet operator. There is no matrix-cap margin. If a global form source satisfies $\|T\|\le A_0$ and $q_L[Tu]\le e_N\|u\|^2$, spectral splitting at $1/2$ gives

$$
\left\|\mathbf1_{\{r\le13/10\}}T\right\|
\le A_0\min\left\{1,e\exp\left[-\frac{d}{40e}\right]\right\}
+\sqrt{2e_N}.
\tag{28}
$$

Thus an original $o(h)$ source has squared inner-ball mass $o(h)$, with the separate exponentially small term retained. This does not control the region between that inner ball and the surviving almost-full-block interacting configurations at radius two, nor spatial escape beyond the available radius window.

## Remaining interface and provenance

The new finite-operator eigenvalue bound, mixed-state entropy theorem, evaluated radius-two heat estimate and inner-ball gap all concern the actual original interaction. The source normalization, proper-color embedding and global occupation errors are explicit. The strict capacity question on the retained radius-two domain remains open; its resolution needs information absent from the scalar charge and second-moment entropy relaxation, such as control of the spatial variation of the balanced fermion state or a sharper actual chronological estimate.

The unit entry and original problem were read in full for this batch. The accepted inputs are the physical charge form identities, full Yukawa second moment, actual finite kinetic restriction and local-gap spectral localization. The nonlinear comparison, entropy completion, evaluated certificates, parameter obstruction and all-rank inner-ball consequence are derived above. Two focused helpers supplied the nonlinear min--max calculation and the joint entropy calculation. Only the new formulas and their numerical certificates were checked. The Markdown style skill remains applied. Work is confined to this research unit and temporary files; no shared metadata, AGENTS2.md, other research unit, forum or commit is involved.
