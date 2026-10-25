# Thermal gauge character at the original interaction time

Batch 92 continuation: the [total-mixedness theorem](core-thermal-mixedness-character.md) replaces the worst-mode bound by an orientation-sensitive Gaussian determinant estimate and a radius-only extensive gauge deficit. Its thermal low-color consequence and original-time physical heat comparison need no matrix operator-norm cap. The [joint displacement estimate](core-orbit-displacement-phase.md) combines it with actual orbit geometry in one group integral. The complete spatial capacity remains open.

## Result and scope

The actual full-Fock thermal density has a uniform gauge-character deficit on a fixed native matrix cap. The proof uses a completely positive Clifford attenuation channel as an auxiliary comparison; it does not change the physical state, representation or Hamiltonian. The resulting character bound enters the physical Golden--Thompson formula before Hölder. Thus its extensive saving retains the original Yukawa time and spends no extra fraction of kinetic energy.

A second consequence controls the low-Casimir weight of that same, generally non-gauge-invariant, thermal density. A Weyl-dimension estimate turns the character bound into exponentially small thermal weight below a sufficiently small positive normalized color cut. It also bounds the full correlated trace with a positive Casimir penalty at the unchanged interaction time.

These are bounds for the actual full quadratic fermion field. A proper color compression of its exponential is not declared Gaussian. The bounds apply to a compressed physical heat trace by ordinary form restriction to the uncompressed operator first. The complete spatial phase integral remains, and a strict summed capacity below $256$ is not proved. These batch-91 derivations await independent review.

## Actual thermal covariance

Use the native convention

$$
d=N^2-1,\qquad h=d^{-1},\qquad n=9d,\qquad
L_D=-h^2\Delta_D^D+2U+2\Phi,
\qquad
\beta=t/h=td,
\tag{1}
$$

on a bounded gauge-invariant domain $D$ satisfying $\sum_i y_i^2\le M_0^2I/N$. The time $t>0$ and cap $M_0$ are fixed independently of rank. The full fermion module has $16d$ Majorana generators $c_j$, normalized by $\{c_i,c_j\}=2\delta_{ij}$.

Let $A_y=\sum_i\gamma_i\otimes\operatorname{ad}_{y_i}$ have eigenvalues $\pm\nu_j$, $1\le j\le8d$, and put $\delta_F=(Nd)^{-1/2}$. The accepted full-Clifford trace and coefficient bound in [the interaction calculation](core-casimir-potential-entropy.md#a-uniform-full-clifford-gibbs-deficit) give

$$
\begin{gathered}
Z_F(y,\beta)=\operatorname{Tr}_{\mathcal F_N}e^{-2\beta\Phi(y)}
=\prod_{j=1}^{8d}2\cosh(\beta\delta_F\nu_j),\\
\rho_y=\frac{e^{-2\beta\Phi(y)}}{Z_F(y,\beta)},\qquad
\|K_y\|=\max_j|\tanh(\beta\delta_F\nu_j)|,\\
\|A_y\|\le12\left\|\sum_i y_i^2\right\|^{1/2}.
\end{gathered}
\tag{2}
$$

Here $K_y$ is the real antisymmetric Majorana covariance, with entries $-i\operatorname{Tr}(\rho_y[c_r,c_s])/2$. In particular

$$
\boxed{
\|K_y\|\le k_0:=\tanh(12tM_0)<1,\qquad
1-k_0^2=\operatorname{sech}^2(12tM_0)=:a_0>0.
}
\tag{3}
$$

The factor $\sqrt d/N\le1$ was dropped in obtaining (3). One may instead retain the actual pointwise value $a_y=\operatorname{sech}^2(\beta\delta_F\|A_y\|)$. No quasifree premise is imposed on an unknown physical source; only the explicitly quadratic thermal multiplier in (2) is Gaussian.

## A Clifford attenuation comparison

For $0\le\kappa\le1$ define a unital completely positive map $\Lambda_\kappa$ on the full Clifford matrix algebra by adjoining an equally large maximally mixed Majorana environment, mixing each physical and environmental generator by the orthogonal rotation

$$
c_j\longmapsto\kappa c_j+\sqrt{1-\kappa^2}\,e_j,
\qquad
e_j\longmapsto-\sqrt{1-\kappa^2}\,c_j+\kappa e_j,
\tag{4}
$$

and taking the environmental normalized trace. The rotation is implemented by a unitary in the enlarged Clifford module. Physical and environmental generators anticommute in that module, so this is an ordinary unitary dilation followed by a partial trace.

Every nonempty product of distinct environmental generators has trace zero. Therefore on the standard Majorana monomial basis,

$$
\boxed{
\Lambda_\kappa(c_{i_1}\cdots c_{i_p})
=\kappa^p c_{i_1}\cdots c_{i_p}.
}
\tag{5}
$$

The map is also trace preserving and self-adjoint for the normalized trace inner product, as follows directly from this orthogonal monomial basis. Wick's formula then shows that it sends a Gaussian covariance $K'$ to $\kappa^2K'$.

Let $\rho_K$ be any even Gaussian density with $\|K\|\le k<1$. When $k>0$, take $\kappa=\sqrt k$ and the valid Gaussian covariance $K'=K/k$. Equation (5) gives $\rho_K=\Lambda_\kappa(\rho_{K'})$. The case $k=0$ is the maximally mixed density and follows by the same formula with $\kappa=0$.

For a real orthogonal transformation $O$ of the physical Majorana space, choose its rotation-plane decomposition. Its unitary Clifford implementation has, up to a scalar phase, the form

$$
U(O)=\prod_{j=1}^{8d}
\left(\cos\frac{\theta_j}{2}
+\sin\frac{\theta_j}{2}\,c_{2j-1}c_{2j}\right).
\tag{6}
$$

Zero rotation angles include all fixed directions. The factors commute, and each two-generator product has eigenvalues $\pm i$. Orthogonal covariance of (5) gives

$$
\begin{aligned}
\Lambda_\kappa(U(O))
&=\prod_j\left(
\cos\frac{\theta_j}{2}
+k\sin\frac{\theta_j}{2}\,c_{2j-1}c_{2j}
\right),\\
\boxed{
|\operatorname{Tr}(\rho_KU(O))|
\le\prod_j
\left(\cos^2\frac{\theta_j}{2}
+k^2\sin^2\frac{\theta_j}{2}\right)^{1/2}.
}
\end{aligned}
\tag{7}
$$

The last product is the exact operator norm of the displayed commuting normal product. Neither $K$ nor $\rho_K$ is required to commute with $O$. This is the point of using the channel instead of diagonalizing the density and the rotation simultaneously.

## Actual color character

For a color rotation $g\in SU(N)$ with fundamental eigenangles $\vartheta_1,\ldots,\vartheta_N$, the Majorana action is $I_{16}\otimes\operatorname{Ad}_g$. Each nontrivial adjoint rotation plane occurs sixteen times; the Cartan directions are fixed. If

$$
\chi_K(g)=\operatorname{Tr}_{\mathcal F_N}(\rho_KU_g),
\qquad
x_{ij}=4\sin^2\frac{\vartheta_i-\vartheta_j}{2},
\tag{8}
$$

then (7) becomes

$$
\boxed{
|\chi_K(g)|
\le\prod_{i<j}\left(1-\frac{(1-k^2)x_{ij}}4\right)^8
\le
\exp\left[-2a\left(N^2-|\operatorname{Tr}_{\mathbb C^N}g|^2\right)\right],
\quad 0\le a\le1-k^2.
}
\tag{9}
$$

For the second inequality use $\log(1-z)\le-z$ and $\sum_{i<j}x_{ij}=N^2-|\operatorname{Tr}g|^2$. The possible phase in the Clifford lift is harmless because only the absolute character is used. Both fermion parities remain in the trace.

There is an elementary uniform Haar estimate

$$
\int_{U(N)}|\operatorname{Tr}g|^{2m}\,dg
=\sum_{\substack{\lambda\vdash m\\\ell(\lambda)\le N}}
(f^\lambda)^2
\le m!.
\tag{10}
$$

Indeed the tensor-power character $(\operatorname{Tr}g)^m$ decomposes into Schur characters with multiplicities $f^\lambda$, the dimensions of the corresponding permutation representations. Character orthogonality gives the equality, and the decomposition of the regular representation of the permutation group gives $\sum_{\lambda\vdash m}(f^\lambda)^2=m!$. All integrands here are invariant under a common phase, so their $SU(N)$ and $U(N)$ Haar integrals agree.

Expanding the positive exponential and using (10) proves, for $0\le b<1$, $\int e^{b|\operatorname{Tr}g|^2}\,dg\le(1-b)^{-1}$. Thus (9) yields

$$
\boxed{
\int|\chi_K(g)|\,dg
\le\frac{e^{-2aN^2}}{1-2a},
\quad 0<a\le1-k^2,\quad a<\frac12.
}
\tag{11}
$$

For a fixed available $a_0>0$, define the exact optimized deficit

$$
\begin{gathered}
a_N^*=\min\left\{a_0,\frac{1-N^{-2}}2\right\},\\
D_N(a_0)=2a_N^*N^2+\log(1-2a_N^*),\\
\boxed{
\int|\chi_{K_y}(g)|\,dg\le e^{-D_N(a_0)},\qquad
\frac{D_N(a_0)}{N^2}\longrightarrow\min\{2a_0,1\}.
}
\end{gathered}
\tag{12}
$$

The minimum in the first line is strictly below $1/2$. If it selects the second entry, the exact deficit is $N^2-1-2\log N$. The bound can be used pointwise with $a_0$ replaced by $a_y$ from (3), since no derivative of this parameter occurs.

## Physical heat before Hölder

First take the ordinary full-Fock physical operator $L_D$ in (1). Golden--Thompson on the physical Hilbert space retains the exact free gauge diagonal. Its scalar Dirichlet kernel $p_{\beta,D}$ is nonnegative and bounded by the full Euclidean kernel. Gauge averaging therefore gives

$$
\begin{aligned}
\operatorname{Tr}_{\rm ph}e^{-\beta L_D}
&\le\int_D e^{-2\beta U(y)}
\int_{SU(N)}p_{\beta,D}(y,gy)
\operatorname{Tr}_{\mathcal F_N}
\left(U_ge^{-2\beta\Phi(y)}\right)\,dg\,dy\\
&\le k_\beta\int_D e^{-2\beta U(y)}Z_F(y,\beta)
\int_{SU(N)}
e^{-|y-gy|^2/(4\beta h^2)}|\chi_{K_y}(g)|\,dg\,dy,
\end{aligned}
\tag{13}
$$

where $k_\beta=(4\pi\beta h^2)^{-n/2}$. The first inner integral is real after integration. Taking absolute values only in the second line is a legitimate upper bound. No positive matrix order is inferred by averaging a scalar kernel inequality against the unitary matrices $U_g$.

Dropping only the nonnegative spatial displacement penalty and using (12) gives

$$
\boxed{
\operatorname{Tr}_{\rm ph}e^{-(t/h)L_D}
\le e^{-D_N(a_0)}
k_{t/h}\int_D e^{-2tU(y)/h}
Z_F(y,t/h)\,dy.
}
\tag{14}
$$

This has the same scalar quartic and the same fermion time as the original phase integral. It does not spend a Hölder factor or replace $t$ by a larger fermion time. It is an upper bound on the full physical heat, not a statement that a fermion-color projection commutes with the interaction.

A harmonic reference can be retained as well. Add $\omega^2r^2$ to the scalar kinetic operator and subtract it in the multiplication term before Golden--Thompson. The killed scalar oscillator kernel is bounded by its full Mehler kernel. With $\ell=2t\omega>0$,

$$
\begin{aligned}
p_{\beta,\omega}(y,gy)
&=p_{\beta,\omega}(y,y)
\exp\left[-\frac{\omega|y-gy|^2}{2h\sinh\ell}\right],\\
p_{\beta,\omega}(y,y)
&=\left(\frac{\omega}{2\pi h\sinh\ell}\right)^{n/2}
\exp\left[-\frac{\omega}{h}\tanh(\ell/2)\,r^2\right].
\end{aligned}
\tag{15}
$$

The same absolute-character argument therefore proves

$$
\boxed{
\begin{aligned}
\operatorname{Tr}_{\rm ph}e^{-(t/h)L_D}
\le{}&e^{-D_N(a_0)}
\left(\frac{\ell}{\sinh\ell}\right)^{9d/2}k_{t/h}\\
&\times\int_D
\exp\left\{\frac1h
\left[
\frac{\ell(\ell-2\tanh(\ell/2))}{4t}r^2-2tU(y)
\right]\right\}
Z_F(y,t/h)\,dy.
\end{aligned}
}
\tag{16}
$$

Equation (14) is the limit $\ell\downarrow0$. The oscillator term is a genuine comparison of the same physical operator; its scalar compensation is displayed in full.

For a constant physical color projection $P$, ordinary form restriction gives

$$
\operatorname{Tr}_{P\mathcal H_{\rm ph}}
e^{-(t/h)(PL_DP)}
\le
\operatorname{Tr}_{\mathcal H_{\rm ph}}e^{-(t/h)L_D}.
\tag{17}
$$

Thus (14) or (16) applies to each legitimate compressed patch of [the source row](core-joint-color-potential-observation.md#physical-reconstruction-of-a-finite-patch-row). This step enlarges the physical form domain first. It does not replace $e^{-2\beta P\Phi P}$ by a Gaussian density or claim a weighted operator Jensen inequality for that exponential.

## Thermal low-color weight

Let $C_G$ be the actual fermion Casimir, normalized so that the adjoint eigenvalue is $2N$, and write

$$
P_c=\mathbf1_{\{C_G\le cNd\}},\qquad
p_c(K)=\operatorname{Tr}(\rho_KP_c),\qquad c>0.
\tag{18}
$$

This is a positive thermal weight even though $\rho_K$ need not commute with $P_c$. Use the central projector kernel $S_c(g)=\sum_{c_\lambda\le cNd}(\dim V_\lambda)\overline{\chi_\lambda(g)}$, where the sum may include all group types below the cut, not only those occurring in the fermion space. Character orthogonality gives $\|S_c\|_2^2=\sum_{c_\lambda\le cNd}(\dim V_\lambda)^2$. Squaring (9), applying (10), and then Cauchy--Schwarz yields

$$
\boxed{
p_c(K)
\le
\left(\sum_{c_\lambda\le cNd}(\dim V_\lambda)^2\right)^{1/2}
\frac{e^{-2aN^2}}{\sqrt{1-4a}},
\qquad
0<a\le1-k^2,\quad a<\frac14.
}
\tag{19}
$$

The representation count in (19) has a useful elementary estimate. Write a dominant $SU(N)$ highest weight as $\lambda_1\ge\cdots\ge\lambda_N$, $\sum_i\lambda_i=0$, with integral differences. Its Casimir is $c_\lambda=\|\lambda\|^2+2\rho\cdot\lambda$. Dominance makes the second term nonnegative, so $\|\lambda\|\le L:=\sqrt{cNd}$ below the cut. There are at most $(1+\lfloor2L\rfloor)^{N-1}$ such highest weights, since the integral differences $\lambda_i-\lambda_N$ lie between zero and $2L$.

For each difference length $j$, Cauchy--Schwarz gives $\sum_{i=1}^{N-j}(\lambda_i-\lambda_{i+j})\le2L\sqrt{N-j}$. Concavity of the logarithm in the Weyl dimension product then proves

$$
\begin{aligned}
\log\dim V_\lambda
&\le
\mathscr J_N(c):=
\sum_{j=1}^{N-1}(N-j)
\log\left(1+\frac{2\sqrt{cNd}}{j\sqrt{N-j}}\right),\\
\frac{\mathscr J_N(c)}{N^2}
&\longrightarrow
\mathscr J(c):=
\int_0^1(1-x)
\log\left(1+\frac{2\sqrt c}{x\sqrt{1-x}}\right)\,dx,\\
\boxed{
\mathscr J_N(c)\le4\sqrt2\,c^{1/4}N^2,\qquad
\mathscr J(c)\longrightarrow0\quad(c\downarrow0).
}
\end{aligned}
\tag{20}
$$

For the finite bound use $\log(1+z)\le2\sqrt z$, $d\le N^2$, $(N-j)^{3/4}\le N^{3/4}$ and $\sum_{j=1}^{N-1}j^{-1/2}\le2\sqrt N$. The integral limit is a Riemann sum with integrable logarithmic endpoint singularities; the same bound or dominated convergence gives its small-$c$ limit.

Combining (19)--(20) gives the explicit finite-rank bound

$$
\boxed{
p_c(K)
\le
\min\left\{1,\,
\frac{(1+\lfloor2\sqrt{cNd}\rfloor)^{(N-1)/2}}
{\sqrt{1-4a}}\,
\exp\left[\mathscr J_N(c)-2aN^2\right]
\right\}.
}
\tag{21}
$$

For example choose any fixed $0<a\le\min\{a_0,1/8\}$ and set $c_0=a^4/1024$. Then $4\sqrt2\,c_0^{1/4}=a$, and uniformly over the actual matrix cap,

$$
\boxed{
p_{c_0}(K_y)\le
\exp[-aN^2+O_{a}(N\log N)].
}
\tag{22}
$$

This is an extensive thermal low-color exclusion at the original interaction time. It is not a claim about the color law of an unknown low-energy source. It also shows that deleting this sufficiently small low-color band removes only an exponentially small fraction of the *full thermal multiplier's* trace. A lower bound for the trace of the compressed exponential does not follow.

## Correlated Casimir factor

The same estimate supplies a direct bound for the positive correlated trace appearing in the uncompressed Gaussian specialization of [the physical gauge-diagonal comparison](core-correlated-gauge-heat.md). For every fixed $s>0$, the scalar spectral inequality $e^{-sC_G/N}\le P_c+e^{-scd}I$ gives

$$
\boxed{
\frac{\operatorname{Tr}\left(
e^{-sC_G/N}e^{-2t\Phi(y)/h}\right)}
{Z_F(y,t/h)}
\le
p_c(K_y)+e^{-scd}.
}
\tag{23}
$$

No commutation of $C_G$ and $\Phi$ is used: multiply the positive operator inequality by the positive density and take its trace. With $c=c_0$ from (22), the right side is $\exp[-aN^2+O_a(N\log N)]+\exp[-sc_0d]$. Thus a fixed positive Casimir factor has a strictly extensive effect on the same full thermal density.

More generally, if a positive color-scalar weight $W$ obeys $0\le W\le e^{-sC_G/N}$, the same right side bounds $\operatorname{Tr}(We^{-2t\Phi/h})/Z_F$. In particular the inverse representation-dimension and minimum-degree factors of the cited comparison can be bounded this way at their actual constants. One must first use (17) when the original heat target has a proper color compression; the density of $P\Phi P$ is not covered by (2).

## Remaining target

Equations (14), (16) and (23) supply distinct legitimate bounds retaining the original scalar interaction and fermion time. They may be compared or inserted into the corresponding exact interfaces. Their gauge savings are not automatically multiplied together: each estimates the same gauge restriction, and a product would require a separate joint argument.

The explicit constants deteriorate as $tM_0$ grows, because the available mixedness is only $\operatorname{sech}^2(12tM_0)$. Their positivity at every fixed time and cap does not settle the sign of the complete heat exponent. The original scalar and Yukawa phase, actual patch domains and total patch capacity remain. No strict capacity below $256$, global core capture, increasing-rank spectral exclusion or exact positive eigenstate is obtained here.

## Provenance

The unit entry was reread in full for batch 91. Accepted own-unit inputs are the full quadratic fermion trace, its native coefficient bound, the physical gauge average, ordinary Dirichlet form restriction and the finite source row. The Clifford attenuation construction, mixed character bound, Haar moment application, explicit Weyl-dimension estimate, thermal low-color weight and unchanged-time interacting heat consequences are derived here. The tensor-character and Weyl formulas are used in their stated finite-dimensional forms and the needed estimates are displayed explicitly.

The Markdown style skill is applied. No external source, other research unit, forum or AGENTS2.md is used, and no old proof is broadly re-audited. No numerical spectral certificate is introduced. New mathematical conclusions await independent review.
