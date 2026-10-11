# Limit of algebraic collective dressing

Status: exact representation-index bound, a consequence of the established interior spectral estimate, and an explicitly scoped Gaussian interaction calculation. No exact positive eigenstate is constructed. Written 2026-10-12.

## Result

Trace-index enhancement cannot create the required energy scale from a fixed positive level of a fixed simple source algebra other than SU(2). More precisely, for a fixed compact simple Lie algebra $\mathfrak g$ there is a root-system integer $p_{\mathfrak g}\ge1$ such that every $N$-dimensional unitary representation has trace index

$$
\kappa(\rho_N)\le C_{\mathfrak g}N^{1+2/p_{\mathfrak g}}.
$$

The integer is one only for $\mathfrak{su}(2)$, and the exponent is optimal. A fixed positive source level $E$ therefore has separately quantized collective mass

$$
2N\kappa(\rho_N)^{-1/3}E
\ge2EC_{\mathfrak g}^{-1/3}
N^{\frac23(1-1/p_{\mathfrak g})},
$$

which diverges for every other fixed simple algebra.

There is also a bound uniform in a growing SU($k$) source rank. With the defining trace normalization at both ranks,

$$
\boxed{\quad
\kappa(\rho:\mathfrak{su}(k)\to\mathfrak{su}(N))
\le\frac{N(N^2-1)}{k(k^2-1)}.
\quad}
$$

Consequently an embedding cannot turn a source family whose scaled masses escape to infinity into a finite-mass family. For $k\to\infty$, the embedded scaled mass is bounded below by the source scaled mass times a factor tending to one.

Finally, the radial scale of any fixed-profile, fixed-algebra truncation is at most $O(\sqrt N)$. An honest full-Hilbert-space dressing retaining uniform tightness at that scale has vanishing overlap with the entire full-operator spectral window $[0,b/(2N)]$. The statement also holds for a growing-rank source tight at $k^{5/6}$ when $k=o(N)$. Thus a successful dressing must change the leading radial distribution; it cannot be a norm-small correction to a lift that retains the collective scale.

## Index normalization

Fix a compact simple $\mathfrak g$ and a positive invariant inner product, independently of $N$. Use Hermitian generators $t_a$ orthonormal for that product, and write

$$
[t_a,t_b]=if_{ab}{}^c t_c.
$$

For a nontrivial unitary representation $\rho$ on $\mathbb C^N$, invariance and simplicity imply

$$
\operatorname{Tr}_N\rho(t_a)\rho(t_b)=\kappa(\rho)\delta_{ab}.
$$

This identity defines the index used here. It avoids the convention-dependent integer normalization sometimes attached to the name Dynkin index. Indices add under direct sum and multiply under composition when the intermediate metric is its chosen defining trace metric.

Let $h_{\mathfrak g}=K+V+Y$ denote the nine-matrix supersymmetric Hamiltonian formed with the fixed structure constants. The trace-orthonormal image basis $e_a=\rho(t_a)/\sqrt\kappa$ has structure constants $f_{ab}{}^c/\sqrt\kappa$. Separately quantizing the classical subalgebra truncation therefore gives

$$
h^{\mathrm{tr}}_{N,\rho}=K+\kappa^{-1}V+\kappa^{-1/2}Y
\simeq\kappa^{-1/3}h_{\mathfrak g},
$$

under $q=\kappa^{1/6}y$. This is an exact statement about the separate truncation. It does not embed its eigenfunctions into the full physical Hilbert space; the measure-zero issue from [channel-scaling.md](channel-scaling.md) remains.

## Fixed simple algebra

Let $\alpha_i^\vee$ be simple coroots and $\omega_i$ the fundamental weights. Write every positive coroot as

$$
\beta^\vee=\sum_i c_i(\beta)\alpha_i^\vee,
\qquad h_\beta=\sum_i c_i(\beta).
$$

Define constants depending only on the fixed root system and metric:

$$
p_i=\#\{\beta^\vee>0:c_i(\beta)>0\},
\quad p=\min_i p_i,
\quad H=\max_{\beta^\vee>0}h_\beta,
\quad W=\sum_i\|\omega_i\|.
$$

For an irreducible highest weight $\lambda=\sum_i m_i\omega_i$, put $M=\max_i m_i$ and choose a node $i$ attaining this maximum. The Weyl dimension formula and the quadratic Casimir formula are the only representation-theoretic inputs; see [Etingof, Lemma 26.6 and §26.5](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec_full.pdf). They give

$$
d_\lambda=\prod_{\beta^\vee>0}
\left(1+\frac{\sum_jm_jc_j(\beta)}{h_\beta}\right),
\qquad
c_2(\lambda)=(\lambda,\lambda+2\varrho),
\qquad\varrho=\sum_i\omega_i.
$$

All factors in the product are at least one. Every factor containing node $i$ is at least $(M+1)/H$. Hence

$$
d_\lambda\ge\left(\frac{M+1}{H}\right)^{p_i},
\qquad
M+1\le H d_\lambda^{1/p_i}\le H d_\lambda^{1/p}.
$$

Also

$$
c_2(\lambda)
=\|\lambda+\varrho\|^2-\|\varrho\|^2
\le W^2(M+1)^2.
$$

Tracing $\sum_a\rho(t_a)^2=c_2(\lambda)I$ yields the exact normalization identity

$$
\kappa(V_\lambda)\dim\mathfrak g=d_\lambda c_2(\lambda).
$$

Combining these inequalities proves

$$
\kappa(V_\lambda)
\le C_{\mathfrak g}d_\lambda^{1+2/p},
\qquad
C_{\mathfrak g}=\frac{H^2W^2}{\dim\mathfrak g}.
$$

For a reducible representation, include every repeated irreducible summand separately, including trivial summands of index zero. With $s=1+2/p$,

$$
\kappa\left(\bigoplus_aV_{\lambda_a}\right)
\le C_{\mathfrak g}\sum_a d_{\lambda_a}^{s}
\le C_{\mathfrak g}\left(\sum_a d_{\lambda_a}\right)^s
=C_{\mathfrak g}N^s.
$$

For rank one the only simple algebra is $\mathfrak{su}(2)$ and $p=1$. In a connected Dynkin diagram of rank at least two, every node has a neighbor. Besides its simple coroot, reflection in a neighboring simple node supplies another positive coroot containing it. Therefore $p\ge2$ for every other simple algebra.

The exponent is sharp. For a node minimizing $p_i$, take $\lambda=t\omega_i$. Exactly $p_i$ factors of the Weyl product grow linearly with $t$, so

$$
d_{t\omega_i}\sim A_it^p,
\qquad
c_2(t\omega_i)\sim\|\omega_i\|^2t^2,
\qquad
\kappa(V_{t\omega_i})\asymp d_{t\omega_i}^{1+2/p},
$$

with $A_i=\prod_{c_i(\beta)>0}c_i(\beta)/h_\beta>0$. For a prescribed non-simply-connected compact group, restrict $t$ to an allowed arithmetic progression; the exponent is unchanged.

For $\mathfrak{su}(k)$, a positive coroot contains node $i$ precisely when its interval crosses that node, giving $p_i=i(k-i)$ and $p=k-1$. A fixed source level therefore has

$$
2N\varepsilon_N^{\mathrm{tr}}
\gtrsim N^{\frac{2(k-2)}{3(k-1)}}.
$$

The restriction that $\mathfrak g$ and $E>0$ are fixed is essential. No estimate here controls an independently varying source level $E_N\to0$, a varying source metric, or a source algebra whose dimension grows with $N$.

## Compact source with several factors

For a fixed semisimple algebra $\mathfrak g=\bigoplus_a\mathfrak g_a$, the pullback trace metric has an index $\kappa_a$ on each simple ideal, with different ideals orthogonal. Its separately quantized Hamiltonian is the sum of the factor Hamiltonians $\kappa_a^{-1/3}h_{\mathfrak g_a}$. The preceding bound applies to the restriction of the full $N$-dimensional representation to each factor, including all multiplicities.

For fixed internal source levels, every positive factor contribution is nonnegative. A positive level on a non-SU(2) factor forces mass escape. The only remaining fixed-factor possibility puts the positive energy in SU(2) factors, with macroscopic SU(2) representation content as in [channel-scaling.md](channel-scaling.md); other factors would have to occupy zero-energy states if such states exist. This is a necessary statement about the separate source model, not an existence assertion for its ground states or for the full target model.

If the retained compact algebra has a nonzero abelian center and those center coordinates are actually quantized, it includes a free Laplacian factor. Its tensor sum has no point spectrum: Fourier transformation in the free coordinate gives atomless spectral measures, whose convolution with any other spectral measure is atomless. Freezing those coordinates to zero would be a further classical truncation, not a bound state of that quantized compact algebra.

## Uniform bound for a growing source rank

For $\mathfrak{su}(k)$ use the canonical source metric $\operatorname{Tr}_k(t_at_b)=\delta_{ab}$. Let $\iota_k:\mathfrak{su}(2)\to\mathfrak{su}(k)$ be its principal irreducible embedding. Its index is

$$
\kappa(\iota_k)=\frac{k(k^2-1)}6.
$$

For any nontrivial $\rho:\mathfrak{su}(k)\to\mathfrak{su}(N)$,

$$
\kappa(\rho\circ\iota_k)=\kappa(\rho)\kappa(\iota_k).
$$

Restrict the composite representation to SU(2) and decompose its $N$-dimensional space into irreducibles of dimensions $n_a$. The elementary SU(2) trace identity gives

$$
\kappa(\rho\circ\iota_k)
=\frac16\sum_a(n_a^3-n_a)
\le\frac{N(N^2-1)}6.
$$

Dividing proves the uniform index bound stated above. It needs no highest-weight estimate with constants depending on $k$, and includes reducible target representations.

Suppose a positive eigenvalue $E_k$ of the source operator is used in the separate truncation, with formal target energy $\varepsilon_N=\kappa(\rho)^{-1/3}E_k$. Then

$$
\boxed{\quad
2N\varepsilon_N
\ge2kE_k
\left(\frac{1-k^{-2}}{1-N^{-2}}\right)^{1/3}.
\quad}
$$

For $k\to\infty$, the factor on the right tends to one, uniformly for $N\ge k$. Therefore source mass escape cannot be cured by such an embedding. Bounded target mass requires bounded source scaled energy $2kE_k$. This does not prove that the source already has a strictly positive finite accumulation: its scaled energy might instead tend to zero. It does show that the embedding has not generated the needed shrinking energy from source levels of ordinary positive size.

For example, repeated defining representations with $N=rk$ have index $r$ and formal scaled energy $2kE_k r^{2/3}$. Thus a hypothetical source family with mass-zero accumulation could be inflated formally by choosing $r$; its full quantum retention would remain an additional unsolved issue. The inequality distinguishes that possibility from creation of finite mass out of a source whose masses diverge.

## Full-space overlap obstruction

Write

$$
s_N=\sqrt{N^2-1}\,N^{-1/6}\sim N^{5/6},
\qquad
\Pi_N=\mathbf1_{[0,b/(2N)]}(h_N),
$$

with fixed $b>0$. The established [interior escape estimate](interior-escape.md), equation (16), gives for every fixed $0<c<3/8$

$$
\left\|\mathbf1_{\{r\le cs_N\}}\Pi_N\right\|=O(N^{-2}).
$$

Let $\Phi_N$ be any normalized **honest vector in the full physical Hilbert space**, and suppose its radial law is uniformly tight on a scale $R_N=o(s_N)$:

$$
\lim_{L\to\infty}\limsup_{N\to\infty}
\|\mathbf1_{\{r>LR_N\}}\Phi_N\|=0.
$$

Then the tail beyond $cs_N$ tends to zero. Self-adjointness of $\Pi_N$ and Cauchy–Schwarz imply

$$
\|\Pi_N\Phi_N\|
\le
\left\|\mathbf1_{\{r\le cs_N\}}\Pi_N\right\|
+\|\mathbf1_{\{r>cs_N\}}\Phi_N\|
\longrightarrow0.
$$

This statement includes the entire low spectral window, not only exact eigenvectors. It does not assume that the trial vector itself has bounded form energy or a finite radius moment. The $O(N^{-2})$ operator norm comes specifically from the spectral-subspace estimate; the weaker form-energy probability estimate is a different assertion and is not used in this overlap proof.

Moreover, if $\|\Psi_N-\Phi_N\|\to0$, then $\|\Pi_N\Psi_N\|\to0$ by contractivity. A norm-small dressing therefore cannot repair a full-space trial family with this radial tightness.

For a fixed simple source algebra, the separately quantized coordinate dilation gives $r=\kappa_N^{1/6}|y|$. The universal fixed-algebra bound $\kappa_N\le C_{\mathfrak g}N^3$ implies $r\le C_{\mathfrak g}^{1/6}\sqrt N\,|y|$. A fixed normalized source wavefunction, or any uniformly tight source family, thus predicts a radial law tight at $O(\sqrt N)$. This observation is only a statement about its pushed-forward collective probability law. The linear truncation itself is not a full-space vector. The overlap conclusion applies once a proposed full-space lift, including every transverse factor, actually retains that tightness.

There is a growing-rank refinement. Suppose source profiles at rank $k=k(N)$ are uniformly tight at radius $k^{5/6}$, and $k=o(N)$. The uniform index bound gives

$$
\frac{\kappa(\rho)^{1/6}k^{5/6}}{N^{5/6}}
\le
\left(\frac{k}{N}\right)^{1/3}
\left(\frac{1-N^{-2}}{1-k^{-2}}\right)^{1/6}
\longrightarrow0.
$$

Their collective radial law remains tight on a scale $o(N^{5/6})$, so any full-space dressing retaining that law has vanishing low-window overlap. A source radius substantially larger than $k^{5/6}$, or a dressing changing the leading radial distribution, lies outside this conclusion. If $k$ is comparable to $N$, the source already has the same order of rank complexity as the target.

## Many-mode Gaussian diagnostic

A broad cloud of omitted modes can enlarge the radius. It cannot be treated as a weak interaction correction at the desired energy scale in the following explicit class.

Around a principal sphere, let $T_{\ell m}$ be real Hermitian trace-orthonormal color harmonics. Take six independent centered spectator matrices with an isotropic Gaussian law,

$$
Y_A=\sum_{\ell=2}^L\sum_m z_{A,\ell m}T_{\ell m},
\qquad
\mathbb E z_{A,\ell m}z_{B,\ell'm'}
=\delta_{AB}\delta_{\ell\ell'}\delta_{mm'}v_\ell.
$$

Let $P_1$ denote color projection onto the principal spin-1 summand, and let $\kappa_N=N(N^2-1)/6$. Trace invariance turns the spin-1 component of a commutator into the action of its normalized generators on each spin-$\ell$ representation. The Casimir identity then gives exactly

$$
\mathbb E\|P_1[Y_A,Y_B]\|^2
=\frac2{\kappa_N}\sum_{\ell=2}^L
\ell(\ell+1)(2\ell+1)v_\ell^2\quad(A\ne B).
$$

Indeed, the generator action preserves $\ell$, and summing its squared matrix elements gives $\ell(\ell+1)(2\ell+1)$; normalized principal generators supply the factor $2/\kappa_N$. Independence of the two matrices gives the product $v_\ell^2$.

Write $R^2=\mathbb E\sum_A\operatorname{Tr}Y_A^2=6\sum_\ell(2\ell+1)v_\ell$. Positivity of the remaining commutator components and Cauchy–Schwarz yield

$$
\mathbb EV_{\mathrm{spectator}}
\ge\frac5{12}\frac{R^4}{\kappa_NW_L},
\qquad
W_L=\sum_{\ell=2}^L\frac{2\ell+1}{\ell(\ell+1)}
=H_L+H_{L+1}-\frac52.
$$

The Cauchy–Schwarz step is sharp for the projected contribution when $v_\ell$ is proportional to $1/[\ell(\ell+1)]$. Since $L\le N-1$, a cloud with $R^2\asymp N^{5/3}$ has

$$
\mathbb EV_{\mathrm{spectator}}\gtrsim\frac{N^{1/3}}{\log N}.
$$

For the frozen harmonic covariance from [transverse-scale.md](transverse-scale.md),

$$
v_\ell=\frac{\kappa_N^{1/3}}
{2\sqrt2|y|\sqrt{\ell(\ell+1)}},
$$

one instead has $R^2\asymp\kappa_N^{1/3}L/|y|$ and

$$
\mathbb EV_{\mathrm{spectator}}
\ge\frac{15}{8y^2}\kappa_N^{-1/3}\bigl((L+1)^2-4\bigr).
$$

At fixed nonzero $y$, reaching $R\asymp N^{5/6}$ requires $L\asymp N^{2/3}$, and this displayed quartic term is then of order $N^{1/3}$, compared with the requested total energy of order $N^{-1}$.

This is not a lower bound on the full supersymmetric energy. Fermionic contributions and correlations can produce cancellations, and correlated approximately commuting fields fall outside this independent Gaussian law. The calculation identifies what a viable many-mode construction would have to control: substantial leading interactions and their supersymmetric cancellation. A universal claim that finitely many modes cannot reach large radius would be false without extra assumptions, because even one commuting spatial matrix can extend arbitrarily far with zero quartic potential.

## Remaining construction

The new bounds leave two possible departures from the failed transport mechanism. One is a source family that already possesses the requisite shrinking point spectrum and anomalously broad radius. The other is a genuinely interacting dressing that changes the leading radius, covariance, and energy balance while retaining an exact spectral atom. Neither is provided by subalgebra representation theory alone.

The index inequality shows why passing to a higher-dimensional representation cannot replace that spectral work. The Gaussian calculation shows why adding enough independent harmonic modes to repair the radius also changes the leading Hamiltonian. The unresolved step remains exact eigenstate retention in the enlarged interacting system, not refinement of the three-generator collective energy.
