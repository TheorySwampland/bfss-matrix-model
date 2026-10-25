# The physical gauge diagonal inside the interacting heat trace

Batch-96 update: the [dyadic Dirichlet theorem](core-dyadic-dirichlet-heat.md) retains the actual compressed potential and gauge kinetic kernel through chronological time slices. Its traces decrease to true heat, with an exact first commutator deficit and a quantified killed-bridge error. The initial Dirichlet certificate is distinct from the full-space Mehler majorant here. The [tube-domain bridge](core-actual-heat-source-bridge.md) supplies an independently justified physical source restriction.

Batch-95 update: the [polynomial Pauli theorem](core-compressed-pauli-polynomial.md) proves an actual rank-one Loewner lower bound for this coherent diagonal after a proper color projection, with a paid coefficient norm and the original compressed exponential. Its spatial consequence obstructs the isotropic harmonic comparison on a specified interior patch. The [physical parameter analysis](core-chronological-compressed-phase.md) also derives and exactly optimizes a full scalar compressed certificate. These statements retain their distinct scopes and do not lower-bound physical heat.

Batch 92 continuation: [actual orbit displacement](core-orbit-displacement-phase.md) now remains inside the same interacting gauge integral, with a full Haar rate, a genuine spectator correction and a fixed-width anchored estimate. Group Hölder combines it with [total thermal mixedness](core-thermal-mixedness-character.md) without changing interaction time. The complete scalar/Yukawa phase and summed capacity remain.

## Result

There is an explicit positive physical gauge diagonal that can be retained inside the actual interacting heat bound before Hölder is applied. It has a Poisson expansion in bosonic tensor degree. Every coefficient is a true invariant projection compressed against the original configuration, with an exact Schur formula on each fermion color type.

This gives three simultaneous pointwise weights: the actual stabilizer projection, a Poisson tail in the required bosonic degree, and the inverse dimension of the matching color representation. These weights remain in the same trace as the original Yukawa exponential, at its original time. A useful specialization produces a joint color-weighted phase bound with no extra kinetic allocation or inflated fermion temperature.

The construction applies to each genuine Dirichlet color window in [the physical patch row](core-joint-color-potential-observation.md). It does not yet bound the summed capacity below $256$. Its remaining matrix trace is specified explicitly, rather than replaced by independent color and Yukawa traces. These batch-91 derivations await independent review.

## Actual operator and harmonic reference

Let $\Omega\subset B_R\subset\mathbb R^{9d}$ be a bounded gauge-invariant open native domain, and let $P$ be a constant fermion color spectral projection. In particular it may be the actual two-sided Casimir window. Set

$$
\begin{gathered}
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\\
D_P=P\left(-h^2\Delta_\Omega^D+2U+2\Phi\right)P,\qquad
\Phi_P(y)=P\Phi(y)P\big|_{P\mathcal F_N},\\
K_\omega=-h^2\Delta+\omega^2|y|^2,\qquad
\theta=\beta h\omega,\qquad \beta,\omega>0.
\end{gathered}
\tag{1}
$$

The realization of $D_P$ is the ordinary restriction of the original physical form. All original rotation types and both fermion parities are retained. The harmonic reference acts on the full-space physical Hilbert space with the same constant color restriction.

Write $\mathcal A_{\beta,\omega}^P(y)$ for the diagonal kernel of its heat operator. Golden--Thompson gives the actual interacting bound

$$
\boxed{
\operatorname{Tr}e^{-\beta D_P}
\le\int_\Omega
e^{\beta\omega^2|y|^2-2\beta U(y)}
\operatorname{Tr}_{P\mathcal F_N}
\left[\mathcal A_{\beta,\omega}^P(y)
e^{-2\beta\Phi_P(y)}\right]\,dy.
}
\tag{2}
$$

Here the full-space reference diagonal is legitimate even when the original Dirichlet boundary is irregular. One implementation is to exhaust $\Omega$ from inside by bounded smooth gauge-invariant domains. Such an exhaustion follows by smoothing an invariant interior distance function and taking regular levels. On each exhaustion domain, extend $2U+2\Phi_P-\omega^2r^2$ by a bounded covariant potential and add a scalar wall of height $M$ outside. Golden--Thompson applies on the full-space physical reference. As $M\to\infty$, monotone form convergence gives its actual Dirichlet realization; the outside phase integral vanishes, dominated by the trace-class oscillator and the bounded extension. Then increase the exhaustion domains. Dirichlet min--max and monotone convergence of the positive phase integral give (2) on $\Omega$.

This construction does not assume a pointwise matrix ordering between an arbitrary physical Dirichlet heat diagonal and the full-space diagonal. It also leaves the compressed exponential in (2) unchanged.

## Exact positive gauge diagonal

Let $U_g$ denote the original color action on the complete Fock space. The physical projection and the scalar Mehler kernel give

$$
\begin{aligned}
\mathcal A_{\beta,\omega}(y)
&=m_{\beta,\omega}
e^{-(\omega/h)\tanh\theta\,r^2}
\int_{SU(N)}
e^{-\frac{\omega}{2h\sinh(2\theta)}|y-gy|^2}
U_g\,dg,\\
m_{\beta,\omega}
&=\left(\frac{\omega}{2\pi h\sinh(2\theta)}\right)^{n/2},
\qquad r=|y|,\qquad
\mathcal A_{\beta,\omega}^P=P\mathcal A_{\beta,\omega}P.
\end{aligned}
\tag{3}
$$

Although the individual unitary matrices in this integral are not positive, the integral is positive. The next expansion proves this directly and records its correlation with the actual configuration.

For $r>0$, put $\xi=y/r$ in the complexified bosonic color space $\mathcal B=\mathbb C^9\otimes\operatorname{ad}_{\mathbb C}$, and define

$$
s=\frac{\omega r^2}{h\sinh(2\theta)},\qquad
T_l(\xi)=
(\langle\xi^{\otimes l}|\otimes I)
\Pi_{\rm inv}^{(l)}
(|\xi^{\otimes l}\rangle\otimes I),
\tag{4}
$$

where $\Pi_{\rm inv}^{(l)}$ is the orthogonal invariant projection in $\operatorname{Sym}^l(\mathcal B)\otimes\mathcal F_N$. Expanding the scalar exponential in (3) gives the exact operator identity

$$
\boxed{
\mathcal A_{\beta,\omega}(y)
=m_{\beta,\omega}e^{-(\omega/h)\tanh\theta\,r^2}
\mathfrak A_s(\xi),\qquad
\mathfrak A_s(\xi)=
e^{-s}\sum_{l=0}^\infty\frac{s^l}{l!}T_l(\xi),
\qquad 0\le T_l\le I.
}
\tag{5}
$$

The series converges in operator norm. At $y=0$, set $\mathfrak A_0=T_0$, the full fermion color-singlet projection; no choice of $\xi$ matters. In particular, a color window excluding the singlet has zero physical diagonal at the origin.

Let $H_y$ be the unitary stabilizer of the tuple and let $P_{H_y}$ be its fixed-vector projection on $\mathcal F_N$. The conjugation orbit is unchanged if $SU(N)$ is replaced by $U(N)$; the central scalar action is trivial. The unitary group of the matrix commutant is connected. Since $\xi^{\otimes l}$ is fixed by $H_y$,

$$
T_l=P_{H_y}T_lP_{H_y}.
\tag{6}
$$

This is the actual stabilizer, including spectator blocks and collision strata. Its projection can equivalently be defined as the zero spectral projection of the sum of squared fermion generators along the kernel of the actual orbit inertia. That description makes it a measurable function of the tuple. Both $P_{H_y}$ and the color cut $P$ commute with $\Phi(y)$ in the combinations required in (2): $P_{H_y}$ commutes with $\Phi_P$, whereas $P$ need not commute with the original field.

## Exact Schur coefficient

Decompose the actual full Fock representation as

$$
\mathcal F_N=\bigoplus_\lambda V_\lambda\otimes M_\lambda,
\qquad D_\lambda=\dim V_\lambda,\qquad
m_\lambda=\dim M_\lambda.
\tag{7}
$$

In $\operatorname{Sym}^l(\mathcal B)$, the component matching $V_\lambda$ is $V_\lambda^*\otimes B_{l,\lambda}$. Let $\xi_{l,\lambda}$ be the corresponding component of $\xi^{\otimes l}$, and let $\rho_{l,\lambda}=\operatorname{Tr}_{B_{l,\lambda}}
|\xi_{l,\lambda}\rangle\langle\xi_{l,\lambda}|$.
It is a positive matrix on $V_\lambda^*$, and the sum of its traces over the matching components is at most one.

The invariant vector in $V_\lambda^*\otimes V_\lambda$ is the normalized maximally entangled vector. Contracting its projection gives

$$
\boxed{
T_l\big|_{V_\lambda\otimes M_\lambda}
=\frac{\rho_{l,\lambda}^{\mathsf T}}{D_\lambda}
\otimes I_{M_\lambda},
\qquad
\sum_\lambda\operatorname{Tr}\rho_{l,\lambda}\le1.
}
\tag{8}
$$

The transpose is the canonical dual identification in an orthonormal basis. It does not change positivity. The range of $\rho_{l,\lambda}^{\mathsf T}$ lies in the actual $H_y$-fixed part of $V_\lambda$. Thus (8) retains the angular direction and orbit geometry through an actual bosonic coherent tensor, in addition to the color type.

For any positive fiber matrix $B$ on the retained color space, define

$$
\mathcal B_\lambda=
\frac1{D_\lambda}
\operatorname{Tr}_{M_\lambda}
\bigl(P_\lambda B P_\lambda\bigr).
\tag{9}
$$

Then the exact pairing and a useful consequence are

$$
\begin{aligned}
\operatorname{Tr}(PT_lP\,B)
&=\sum_{\lambda\ {\rm retained}}
\operatorname{Tr}\bigl(\rho_{l,\lambda}^{\mathsf T}\mathcal B_\lambda\bigr),\\
\operatorname{Tr}(PT_lP\,B)
&\le
\max_{\substack{\lambda\ {\rm retained}\\
B_{l,\lambda}\ne0}}
\|\mathcal B_\lambda\|,
\end{aligned}
\tag{10}
$$

with maximum zero when there is no matching type. No factor counting color types is introduced. Applying (10) to $B=e^{-2\beta\Phi_P(y)}$ leaves its actual diagonal color blocks and all their multiplicity correlations.

## Degree support and the actual Fock cap

Every weight in $\operatorname{Sym}^l(\mathcal B)$ is a sum of $l$ adjoint roots or zero weights. Consequently a matching highest weight obeys $\|\lambda\|_1\le2l$. The finite full Fock representation has the additional bounds

$$
|\lambda_i|\le8(N-1),\qquad
\lambda\preceq16\varrho,\qquad
c_\lambda=\|\lambda\|_2^2+2\varrho\cdot\lambda,
\qquad
\varrho_i=(N+1-2i)/2.
\tag{11}
$$

These are the accepted full-representation bounds used in [the Casimir heat calculation](core-orbit-casimir-heat.md). The dominance bound can also be seen directly: in one exterior adjoint copy the highest possible root sum is the sum of all positive roots, $2\varrho$; the eight copies give $16\varrho$.

Define the actual root-weight length and inverse-dimension operators

$$
\mathcal N_F=\sum_\lambda\nu_\lambda P_\lambda,\qquad
\nu_\lambda=\frac12\|\lambda\|_1\in\mathbb Z_{\ge0},
\qquad
\mathcal R_F=\sum_\lambda D_\lambda^{-1}P_\lambda.
\tag{12}
$$

They are constant color-central operators and commute with $P$ and $P_{H_y}$. The linear Casimir support bound follows only after using the Fock cap:

$$
\begin{aligned}
c_\lambda
&\le9(N-1)\|\lambda\|_1
=18(N-1)\nu_\lambda,\\
PT_lP
&=P\,\mathbf1_{\{\mathcal N_F\le l\}}T_lP,\qquad
c_\lambda\le18(N-1)l
\quad\text{on every matching block}.
\end{aligned}
\tag{13}
$$

The first line uses $\|\lambda\|_2^2\le8(N-1)\|\lambda\|_1$ and $|2\varrho_i|\le N-1$. An unrestricted adjoint tensor power does not have this linear Casimir cap; the actual finite Fock representation is essential.

Let $q_s(k)=\mathbb P\{\operatorname{Poisson}(s)\ge k\}$ for nonnegative integers $k$. Equations (5), (8) and (13) give the pointwise operator bound

$$
\boxed{
0\le\mathfrak A_s(\xi)
\le P_{H_y}\mathcal R_F q_s(\mathcal N_F)
\le P_{H_y}
q_s\!\left(\left\lceil\frac{C_G}{18(N-1)}\right\rceil\right).
}
\tag{14}
$$

This retains the color-dependent Poisson weight before a trace is taken. For example, on a fixed lower color cut $C_G\ge c_-Nd$, its scalar tail has mean $s/d=\ell r^2/(2t\sinh\ell)$ at native time and threshold at least $c_-N/[18(N-1)]$ in units of $d$. Whenever that mean is smaller than the threshold by a fixed amount, it gives an extensive suppression by the ordinary Poisson rate function.

## Inverse dimension as a genuine weight

There is also a uniform lower bound on $D_\lambda$ from the actual Weyl product. Write $\Delta_{ij}=\lambda_i-\lambda_j\ge0$. Since $\Delta_{ij}\le16(N-1)$, concavity of $\log(1+x)$ on $[0,16]$ gives

$$
\begin{aligned}
\log D_\lambda
&=\sum_{i<j}\log\left(1+\frac{\Delta_{ij}}{j-i}\right)\\
&\ge\frac{\log17}{16(N-1)}
\sum_{i<j}\Delta_{ij}
=\frac{\log17}{8(N-1)}\,\varrho\cdot\lambda.
\end{aligned}
\tag{15}
$$

Dominance in (11) implies $\|\lambda\|_2^2\le16\varrho\cdot\lambda$, because $\lambda$ is dominant and $16\varrho-\lambda$ is a nonnegative sum of simple roots. Thus

$$
\boxed{
\log D_\lambda\ge
\frac{\log17}{144(N-1)}\,c_\lambda,
\qquad
\mathcal R_F\le
\exp\!\left[-\frac{\log17}{144(N-1)}C_G\right].
}
\tag{16}
$$

For a fixed lower cut $c_->0$, the inverse-dimension weight is consequently at most $\exp[-c_-\log17\,Nd/(144(N-1))]$. This is a true pointwise exponential gain, but the more informative object in (14) is the joint representation-dependent weight itself. It is not a bare rank reduction of the Fock window.

## A correlated phase at the unchanged Yukawa time

For any $u\ge0$, exponential Markov on the scalar Poisson variable gives

$$
q_s(\mathcal N_F)
\le e^{s(e^u-1)}e^{-u\mathcal N_F}.
\tag{17}
$$

The parameter may be chosen measurably at each spatial point in this pointwise bound; no derivative of it is introduced. Combining (2), (5), (14) and (17) produces

$$
\begin{aligned}
\operatorname{Tr}e^{-\beta D_P}
\le{}&m_{\beta,\omega}
\int_\Omega
e^{\beta\omega^2r^2-(\omega/h)\tanh\theta\,r^2
-2\beta U+s(e^u-1)}\\
&\quad\times
\operatorname{Tr}_{P\mathcal F_N}
\left[
P_{H_y}\mathcal R_F e^{-u\mathcal N_F}
e^{-2\beta\Phi_P(y)}
\right]\,dy.
\end{aligned}
\tag{18}
$$

All factors before the last exponential are positive and mutually commuting. They need not commute with $\Phi_P$; the trace is nevertheless nonnegative. The full time $2\beta$ of the actual Yukawa exponential has not been changed.

There is a useful exact simplification at native time. Put

$$
\beta=t/h,\qquad
\ell=2\beta h\omega=2t\omega,\qquad
u=\ell,\qquad
s=\frac{\ell r^2}{2th\sinh\ell}.
\tag{19}
$$

The identity $(e^\ell-1)/\sinh\ell=1+\tanh(\ell/2)$ cancels the Mehler radial factor in (18), leaving

$$
\boxed{
\begin{aligned}
\operatorname{Tr}e^{-(t/h)D_P}
\le{}&
\left(\frac{\ell}{4\pi th\sinh\ell}\right)^{9d/2}\\
&\times\int_\Omega
\exp\!\left[
\frac1h\left(\frac{\ell(\ell+2)}{4t}r^2-2tU(y)\right)
\right]\\
&\quad\times
\operatorname{Tr}_{P\mathcal F_N}
\left[
P_{H_y}\mathcal R_F e^{-\ell\mathcal N_F}
e^{-2t\Phi_P(y)/h}
\right]\,dy .
\end{aligned}
}
\tag{20}
$$

The scalar interaction has its original coefficient and the matrix interaction retains its original time. Every bosonic degree, gauge multiplicity and fermion component has been accounted for. The estimate uses the full harmonic reference once, rather than appending a color penalty to a kinetic trace that has already spent the same energy.

A weaker Casimir-only specialization follows from (13) and (16):

$$
\mathcal R_F e^{-\ell\mathcal N_F}
\le
\exp\!\left[
-\frac1{N-1}
\left(\frac{\ell}{18}+\frac{\log17}{144}\right)C_G
\right].
\tag{21}
$$

Using (21) inside (20) is legitimate Loewner ordering of the positive left trace factor. It retains one noncommuting color--Yukawa trace. The stronger exact Schur pairing (10), or the Poisson weight in (14) without the Chernoff relaxation, can be used instead whenever the actual field blocks can be estimated.

## Gaussian specialization and remaining task

For a proper color compression, the exponential in (18)--(20) is the actual $e^{-2\beta\Phi_P}$. For an uncompressed physical patch, $P=I$, it is the original quadratic fermion Gibbs operator. A Gaussian thermal estimate therefore applies directly in that case. It also gives a legitimate upper bound for a compressed patch after first using the ordinary form restriction

$$
\operatorname{Tr}e^{-\beta D_P}
\le
\operatorname{Tr}e^{-\beta D_I}.
\tag{22}
$$

This route and the retained compressed formula have different scopes. The latter preserves the exact color window; the former permits direct use of the full Gaussian thermal state.

The exact formula (3) gives another expression for the same uncompressed correlated integrand:

$$
\operatorname{Tr}
\left[\mathcal A_{\beta,\omega}(y)e^{-2\beta\Phi(y)}\right]
=m_{\beta,\omega}e^{-(\omega/h)\tanh\theta\,r^2}
\int
e^{-\frac{\omega}{2h\sinh(2\theta)}|y-gy|^2}
\operatorname{Tr}\left(U_g e^{-2\beta\Phi(y)}\right)\,dg.
\tag{23}
$$

The entire integral is positive, although its individual holonomy traces can have phase. The spatial displacement, the true color action and the Yukawa Gibbs factor are in the same integral. This is the place for an actual thermal characteristic-function estimate or a direct bound using the orbit inertia. Taking independent absolute maxima would discard that remaining correlation.

Equations (10), (14), (20) and (23) are new concrete interfaces for the retained interacting target. A strict bound for the resulting finite sum of physical patch heats is still required. Neither the inverse representation dimension, the Poisson tail, nor the preceding collective kinetic entropy deficit is separately asserted to make that complete sum smaller than $256$.

The focused [Pauli fiber calculation](core-gauge-diagonal-fiber.md) evaluates the actual stabilizer and Yukawa trace together. Its explicit positive Weyl integral gives an extensive upper saving that remains a valid comparison after a constant Casimir compression. A separate Kramers-positive ground-vector calculation gives a nonzero contribution to the genuine uncompressed diagonal (23), with an explicit extensive overlap penalty. The latter is pointwise, has no claimed transfer through the noncommuting color cut, and supplies no lower bound on physical heat. These two results illustrate the different information retained by the correlated diagonal.

## A full thermal specialization with explicit suppression

The [mixed-character theorem](core-thermal-gauge-character.md) supplies a concrete estimate for the Gaussian specialization, at the same native time $t$. On the fixed cap $\sum_i y_i^2\le M_0^2I/N$, choose $0<a\le\min\{\operatorname{sech}^2(12tM_0),1/8\}$ and $c_0=a^4/1024$. Put $s_N=N(\ell/18+\log17/144)/(N-1)$. Equations (21)--(23) of that theorem and the positive ordering in (21) above give

$$
\boxed{
\begin{aligned}
&\operatorname{Tr}_{\mathcal F_N}
\left[
P_{H_y}\mathcal R_F e^{-\ell\mathcal N_F}
e^{-2t\Phi(y)/h}
\right]\\
&\qquad\le
Z_F(y,t/h)
\left[
e^{-aN^2+O_a(N\log N)}+e^{-s_Nc_0d}
\right].
\end{aligned}
}
\tag{24}
$$

Thus (20) has an explicit positive extensive thermal suppression after passing to the uncompressed physical domain as in (22). Its scalar phase and original Yukawa time are retained. The same companion gives a direct absolute-character estimate for the full holonomy integral (23), with a different scalar oscillator compensation. These are alternative valid bounds on the same gauge correlation; their gains are not multiplied. Neither currently closes the strict summed capacity, and the exact compressed formula (20) remains available for stronger direct estimates.

## Provenance

The unit entry was reread in full and the published batch-90 state was inspected. Accepted inputs are the physical color representation and its highest-weight bounds, the original Dirichlet form and patch row, the scalar Mehler kernel and the already used physical Golden--Thompson principle. The positive coherent-degree expansion, exact Schur contraction, configuration-dependent stabilizer support, degree/color Poisson weight, inverse-dimension bound and retained interacting phase are derived here. The stronger dimension coefficient in (16) was supplied by the root during synthesis and is proved above. The Markdown style skill is applied. No external source, other research unit, forum, AGENTS2.md, shared metadata or commit is part of this note. The original finite-mass point-spectrum question remains unresolved.
