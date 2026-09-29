# Fragmented block Gibbs reduction

Bounded-amplitude block tubes whose blocks are all smaller than a fixed positive fraction of the total rank have a strict pressure deficit, when their interblock separation is sufficiently large. A distance-based localization proves that the union of their inner collars has vanishing probability in the actual BFSS singlet Gibbs state. Removing that union also preserves the full fixed-mass rank pressure upper and lower envelopes. The family may have overlapping tubes and exponentially many labels; no Dirichlet heat estimate for the union is assumed.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The inputs are the actual [block normal heat bound](block-normal-heat.md), the positive pressure floor and entropy argument in [weighted tube Gibbs localization](weighted-tube-gibbs-localization.md), and full-space positivity from the [operator review](operator-review.md). The construction below neither supplies a complete block cover nor infers global branch selection or injectivity from an interblock gap.

The full source passed an [independent review](fragmented-block-gibbs-review.md), including the partition-sensitive rank bound, physical cutoff domains, coherent local entropy summand, and direct complement trace comparison. A second reviewer separately checked the cutoff, entropy, and heat argument.

## Admissible family

Fix an inverse temperature \(\beta>0\), an internal amplitude \(M>0\), and an ordinary Hilbert–Schmidt collar width \(a>0\). The separation \(r\ge\max\{2,100M\}\) and maximal block fraction \(0<\eta\le e^{-1}\) will be chosen below, independently of the regulator mass and rank.

For each \(N\), let \(\{\Omega_{N,j}:1\le j\le K_N\}\) be a finite family of nonempty gauge-invariant open physical regions satisfying all hypotheses of [the block heat theorem](block-normal-heat.md#statement-and-domain), with the same \(M,r\). In particular, each region has its own chosen embedded block branch, an injective normal-addition parametrization, intertwiner lower bound \(S_{ps}\ge r^2\), internal operator norms below \(M\), and normal operator norms below \(r/(64\sqrt2)\). Its partition obeys

\[
N=\sum_{p=1}^{k_j}n_{j,p},\qquad
k_j\ge2,\qquad
\max_p n_{j,p}\le\eta N.
\tag{1}
\]

The regions and their branch choices are independent of \(m\). They need not be mutually disjoint, and their decompositions need not agree on overlaps. All relabeling and branch choices that are counted as separate members are included in \(K_N\). Assume, for a fixed finite \(L\ge0\),

\[
\log K_N\le L N\log(eN).
\tag{2}
\]

An empty family is permitted, with empty excluded set and no reduction needed. The formulas below concern \(K_N\ge1\).

Distance is measured in the ordinary ambient norm \(|X|^2=\sum_I\operatorname{Tr}X_I^2\), not the normalized norm \(|X|/\sqrt N\). Define

\[
f_{N,j}(X)=\min\left\{1,\frac{\operatorname{dist}(X,\Omega_{N,j}^{\,c})}{a}\right\},
\qquad \sigma_N(X)=\max_j f_{N,j}(X),
\]

\[
\mathcal A_N=\{\sigma_N=1\}
=\bigcup_j\{X:\operatorname{dist}(X,\Omega_{N,j}^{\,c})\ge a\},
\qquad
\Omega_N^{\rm comp}=\{\sigma_N<1\}.
\tag{3}
\]

Each \(f_{N,j}\) is globally gauge invariant and \(a^{-1}\)-Lipschitz. Thus \(\mathcal A_N\) is closed and \(\Omega_N^{\rm comp}\) is open. These definitions use physical distances and do not require a projection onto a block branch. The admissibility assumptions concern the individual tubes only.

## Partition-sensitive heat bound

Put

\[
\mathsf A_\beta(r)=\frac{2076\beta}{r^2}
+8\log\coth\left(\frac{5\beta r}{64}\right),
\]

\[
\mathsf B_{\beta,M}
=72\beta M+8\log2
+9\log_+\left(4\sqrt{\frac e3}\frac M{\sqrt\beta}\right),
\qquad \log_+x=\max\{0,\log x\},
\]

\[
b_{\beta,m}=9\log_+\left(\left[2\sinh\left(\frac{\beta m}{4}\right)\right]^{-1}\right).
\tag{4}
\]

For one admissible partition, write \(x_p=n_p/N\), \(d_p=n_p^2-1\), \(d_A=\sum_p d_p\), and \(d_0=\sum_p n_p^2-1\). Retain the bound \(72M\sum_p n_p^2\) for the internal Yukawa norm from equation (12) of the block heat proof, before its final enlargement to \(72M(N^2-1)\). Likewise retain the rank-dependent scalar-volume expression before its uniform enlargement. The resulting actual Dirichlet trace satisfies

\[
\boxed{
\log Z^D_{N,j,m}(\beta)
\le N^2\left[\mathsf A_\beta(r)
+\eta\left(\mathsf B_{\beta,M}+\frac92\log\frac1\eta\right)\right]
+N b_{\beta,m}.
}
\tag{5}
\]

Here is the rank calculation. Since \(x_p\le\eta\) and \(\sum_p x_p=1\),

\[
\sum_p x_p^2\le\eta,
\qquad
\sum_p x_p^2\log(1/x_p)
=\sum_p x_p[x_p\log(1/x_p)]
\le\eta\log(1/\eta).
\tag{6}
\]

The last inequality uses monotonicity of \(x\log(1/x)\) on \((0,e^{-1}]\). The scalar internal factor in the block proof is bounded by

\[
\exp\left[\frac92\sum_p d_p\log(N/n_p)\right]
\left(4\sqrt{\frac e3}\frac M{\sqrt\beta}\right)^{9d_A}.
\tag{7}
\]

Equations (6)–(7) give the last two internal terms in (5). The internal and relative fermions contribute at most \(8\eta N^2\log2\); the internal Yukawa cost is at most \(72\beta M\eta N^2\). The cross heat exponent is at most \(8N^2\), its geometric scalar cost is at most \(2076\beta N^2/r^2\), and the center oscillator exponent is at most \(9N\). This proves (5), including arbitrarily unequal block ranks.

No term \(9N^2/(2e)\) is retained from the coarser displayed block theorem: it has been replaced by the sharper partition-dependent expression in (7). This refinement uses the proved estimates preceding that enlargement, rather than subtracting a cost from its final statement.

## Threshold choice

Let \(s_F>0\) be the established fermion-singlet entropy constant and \(c_{\rm corr}=337/50\). The existing correlated-block pressure floor gives

\[
p_*(\beta)=\frac{s_F}{4[1+(4c_{\rm corr}\beta/(3s_F))^3]}>0,
\qquad c_\beta=\frac14p_*(\beta).
\tag{8}
\]

There is \(m_0(\beta)>0\) such that, for each fixed \(0<m<m_0(\beta)\), the actual full-singlet partition function satisfies

\[
\log Z_{N,m}(\beta)\ge c_\beta N^2
\quad\text{for all sufficiently large }N.
\tag{9}
\]

The rank threshold may depend on that fixed mass. No planar limit is assumed.

Choose \(r\ge\max\{2,100M\}\) so large that \(\mathsf A_\beta(r)\le c_\beta/8\). Then choose one fixed \(\eta\in(0,e^{-1}]\) so small that

\[
\eta\left(\mathsf B_{\beta,M}+\frac92\log(1/\eta)\right)
\le\frac{c_\beta}{8}.
\tag{10}
\]

Both choices are possible: \(\mathsf A_\beta(r)\to0\) as \(r\to\infty\), and \(\eta\log(1/\eta)\to0\) as \(\eta\downarrow0\). They are independent of \(m,N\). Thus (5) gives

\[
\log\sum_{j=1}^{K_N}Z^D_{N,j,m}(\beta)
\le\frac{c_\beta}{4}N^2+N b_{\beta,m}+\log K_N.
\tag{11}
\]

For every fixed mass in (9), equations (2), (9), and (11) imply, eventually,

\[
G_{N,m}:=\log Z_{N,m}(\beta)
-\log\sum_j Z^D_{N,j,m}(\beta)
\ge\frac{c_\beta}{2}N^2.
\tag{12}
\]

The block fraction \(\eta\) is positive and fixed; it is not required to tend to zero with rank.

## Overlap-safe cutoff

Suppress \(N\) in the notation and set

\[
\ell=\max\{1,\lceil(\log K)/2\rceil\},
\qquad
\zeta(s)=(2s-1)_+\quad(0\le s\le1),
\qquad \theta=\frac\pi2\zeta(\sigma).
\]

On \(\{\sigma>1/2\}\), define

\[
v_j=\frac{f_j^\ell}{(\sum_i f_i^{2\ell})^{1/2}},
\qquad
\chi_j=\sin\theta\,v_j\quad(1\le j\le K),
\qquad \chi_0=\cos\theta.
\tag{13}
\]

Extend each \(\chi_j\), \(j\ge1\), by zero on \(\{\sigma\le1/2\}\); there \(\chi_0=1\). The resulting functions are globally Lipschitz and gauge invariant, and

\[
\chi_0^2+\sum_{j=1}^K\chi_j^2=1,
\qquad \chi_j=0\text{ on }\Omega_j^c,
\qquad \chi_0=0\text{ on }\mathcal A.
\tag{14}
\]

On the region where the normalized vector is used, differentiation and Hölder give

\[
\begin{aligned}
\sum_j|\nabla v_j|^2
&\le\frac{\ell^2}{a^2}
\frac{\sum_j f_j^{2\ell-2}}{\sum_j f_j^{2\ell}}\\
&\le\frac{\ell^2K^{1/\ell}}{a^2\sigma^2}
\le\frac{4e^2\ell^2}{a^2}.
\end{aligned}
\tag{15}
\]

For \(\ell=1\), terms with zero numerator base may be bounded by one, which gives the same estimate. Also \(|\nabla\theta|\le\pi/a\). The mixed terms cancel because \(\sum_j v_j\nabla v_j=0\). Hence, almost everywhere,

\[
\sum_{j=0}^K|\nabla\chi_j|^2
\le\frac{\pi^2+4e^2\ell^2}{a^2},
\qquad
W:=\frac1{2N}\sum_{j=0}^K|\nabla\chi_j|^2
\le\delta_{N,K,a}:=\frac{\pi^2+4e^2\ell^2}{2Na^2}.
\tag{16}
\]

The zero extensions at \(\sigma=1/2\) are continuous because \(\sin\theta=0\) there; the displayed derivative bound yields the global Lipschitz property. The construction has no overlap multiplicity factor. From (2),

\[
\delta_{N,K_N,a}=O_{L,a}(N\log^2(eN))=o(N^2).
\tag{17}
\]

## Physical form domain

Multiplication by \(\chi_j\), \(j\ge1\), maps the full regulated singlet form domain into the actual singlet Dirichlet domain on \(\Omega_j\). Multiplication by \(\chi_0\) similarly maps into the Dirichlet domain on \(\Omega^{\rm comp}\). To prove this, first take a compact smooth full-core vector and replace the relevant nonnegative cutoff by \((\chi_j-\epsilon)_+\). Its support is a compact subset of its claimed open region, because the cutoff vanishes on the complement. Smooth approximation on that compact support gives a Dirichlet core approximation; gauge averaging preserves the open region and the form convergence.

Let \(\epsilon\downarrow0\). The local first Sobolev convergence follows from the Lipschitz product rule and the fact that a weak gradient vanishes almost everywhere on a function's zero set. All potential coefficients, including the fermion-valued Yukawa term, are bounded on the fixed compact support. Thus the cutoff vector belongs to the local Dirichlet form domain.

Every scalar cutoff commutes with all multiplication terms of the prescribed Hamiltonian. On the compact core the exact IMS identity is therefore

\[
\sum_{j=0}^K q_{N,m}[\chi_j\psi]
=q_{N,m}[\psi]+\langle\psi,W\psi\rangle.
\tag{18}
\]

Each term on the left is nonnegative, since it is an actual Dirichlet restriction of the nonnegative physical Hamiltonian. Equations (16), (18) give boundedness of the localization map in the full form norm. Approximation from the full core and closedness of the local forms extend the domain assertions and (18) to every physical form vector. This argument does not require a global coercive bound on the bare kinetic energy by the BFSS form.

## Finite-rank Gibbs estimate

Let \(\varrho=e^{-\beta H_{N,m}}/Z_{N,m}(\beta)\) be the actual full-singlet Gibbs state and let \(H_j\) be the actual Dirichlet Hamiltonian on \(\Omega_j\). For this entropy argument use the original full Hamiltonian in the zeroth component. The map

\[
V\psi=(\chi_0\psi,(\chi_j\psi)_{j=1}^K)
\]

is an isometry into the sum of the full Hilbert space and \(\bigoplus_{j=1}^K\mathcal H_j\). Binary-pinch its Gibbs image between these two summands only. The local summand keeps its off-diagonal coherences between different labels; its Hamiltonian is the block-diagonal operator \(H_+=\bigoplus_jH_j\), with heat trace \(Z_+=\sum_j Z^D_{N,j,m}(\beta)\).

Put

\[
p=\operatorname{Tr}\varrho\sum_{j=1}^K\chi_j^2
=\operatorname{Tr}(\varrho\sin^2\theta)
\ge\operatorname{Tr}(\varrho\mathbf1_{\mathcal A_N}).
\]

The binary entropy identity, Gibbs variational on the two summands, and (18) give

\[
\boxed{
p\,[\log Z_{N,m}(\beta)-\log Z_+]
\le h(p)+\beta\delta_{N,K,a},
\qquad h(p)=-p\log p-(1-p)\log(1-p).
}
\tag{19}
\]

There is no additional \(\log K\) entropy term. Infinite-dimensional entropy passage is the same binary-pinch argument as in [weighted localization](weighted-tube-gibbs-localization.md#entropy-localization-lemma): apply the construction first to normalized finite spectral Gibbs truncations, use finite conditional energies supplied by (18), and pass to the limit. Alternatively the finite binary entropy increase bounds all conditional entropies directly.

For \(G=\log Z_{N,m}-\log Z_+>0\), the two-point entropy duality yields the explicit finite-rank bound

\[
\boxed{
\operatorname{Tr}(\varrho\mathbf1_{\mathcal A_N})
\le\frac{2[\beta\delta_{N,K,a}+\log(1+e^{-G/2})]}{G}.
}
\tag{20}
\]

Indeed \(h(p)-Gp/2\le\log(1+e^{-G/2})\). For a bound using only the individual heat estimates, replace \(G\) in (20) by the positive lower bound

\[
\log Z_{N,m}(\beta)-\frac{c_\beta}{4}N^2
-N b_{\beta,m}-\log K_N.
\]

The right side of (20) decreases with its positive gap argument.

At each fixed \(0<m<m_0(\beta)\), (12) gives for all sufficiently large \(N\)

\[
\boxed{
\operatorname{Tr}(\varrho\mathbf1_{\mathcal A_N})
\le\frac{2\beta(\pi^2+4e^2\ell_N^2)}{c_\beta N^3a^2}
+\frac{4e^{-c_\beta N^2/4}}{c_\beta N^2}
=O_{\beta,L,a}\left(\frac{\log^2(eN)}N\right).
}
\tag{21}
\]

The rate constant is independent of \(m\) in this interval; the threshold rank can depend on the fixed mass. In particular,

\[
\lim_{m\downarrow0}\limsup_{N\to\infty}
\operatorname{Tr}(\varrho_{N,m,\beta}\mathbf1_{\mathcal A_N})=0.
\tag{22}
\]

## Heat complement reduction

Now use the actual Dirichlet Hamiltonian \(H^{\rm comp}_{N,m}\) on \(\Omega_N^{\rm comp}\) in the zeroth component. The domain result makes \(V\) a Hilbert-space isometry mapping the physical form domain into the direct-sum form domain of this operator and all \(H_j\). Equation (18) then gives the form comparison needed for min–max, yielding

\[
\boxed{
Z_{N,m}(\beta)
\le e^{\beta\delta_{N,K,a}}
\left[Z^{\rm comp}_{N,m}(\beta)+\sum_jZ^D_{N,j,m}(\beta)\right].
}
\tag{23}
\]

The finite direct sum has compact resolvent and finite heat trace, by Dirichlet inclusion in the finite-mass physical operator. Equation (23) is an eigenvalue comparison; no monotonicity of the operator exponential is used. The trace of the union of tubes never enters the proof.

Dirichlet inclusion gives \(Z^{\rm comp}_{N,m}\le Z_{N,m}\). If \(G>\beta\delta_{N,K,a}\), rearranging (23) proves that the complement trace is nonzero and

\[
\boxed{
0\le\log Z_{N,m}-\log Z^{\rm comp}_{N,m}
\le\beta\delta_{N,K,a}
-\log(1-e^{\beta\delta_{N,K,a}-G}).
}
\tag{24}
\]

Equations (12), (17) imply, at every fixed mass in (9),

\[
0\le\log Z_{N,m}(\beta)-\log Z^{\rm comp}_{N,m}(\beta)
\le\beta\delta_{N,K_N,a}+2e^{-c_\beta N^2/4}
=o(N^2)
\tag{25}
\]

for all sufficiently large ranks. Thus the full and complement normalized logarithmic traces have equal rank upper limits and equal rank lower limits at each such fixed mass. The same equalities persist for the corresponding outer mass upper or lower envelopes. This does not require existence of either rank limit.

## Scope

The result is a genuine global Gibbs exclusion and heat reduction for every admissible finite family: the remaining physical open set is exactly the complement in (3), and no prior localization of the Gibbs state into the tubes is assumed. It excludes a fixed positive small maximal block fraction, rather than only partitions whose largest relative rank vanishes.

It does not prove that this complement has a large collision block everywhere. Points outside the chosen tube collars remain, including uncovered branches, insufficient separation, large internal amplitudes, or points near tube boundaries. A complete geometric cover identifying all those alternatives is separate work. The bounded-amplitude tube hypotheses and their injectivity assumptions cannot be removed by the distance cutoff.

Finally, a normalized logarithmic heat-trace difference of \(o(N^2)\) at one temperature does not establish an energy comparison, a full-sequence thermal limit, or the requested low-temperature power law.
