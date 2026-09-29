# Weighted tube Gibbs localization

The actual weighted Dirichlet heat bound, a gauge-invariant IMS partition, and entropy localization give a quantitative BFSS Gibbs-probability bound on an inner regular commuting tube. Its inverse-square gap rows may grow as \(o(N)\). A simpler mass-moment comparison already excludes a larger tube on the same row scale, at every fixed positive mass and without the weighted fermion condition. The entropy argument supplies a faster probability bound on its smaller region, rather than a new qualitative exclusion. A local Dirichlet trace alone is not used as a probability estimate.

The complete [entry](../ENTRY.md) and the [problem](../input/problem.md) fix the prescribed full-singlet Hamiltonian and limit order. The inputs are [global normal injectivity](normal-tube-injectivity.md), [weighted physical geometry and heat](weighted-normal-geometry.md#actual-weighted-heat-bound), and the [positive pressure lower bound](correlated-block-entropy.md#consequence). No existence of a planar pressure or energy limit is assumed.

The full argument, including the sharper positive-sum derivative, binary-entropy refinement, Dirichlet domain, and larger-region mass comparison, passed an [independent review](weighted-tube-gibbs-localization-review.md).

## Statement

Let \(\varepsilon_*=2^{-17}\) and \(\kappa_0=2^{-18}\). The globally injective normal cone has physical image \(\Omega_*\), and every \(X\in\Omega_*\) has the unique decomposition

\[
X=C+Y,\qquad C=\pi(X)\in\mathcal M_N,
\qquad Y\perp T_C\mathcal M_N,
\qquad a(Y):=\max_I\|Y_I\|_{\rm op}<\varepsilon_*\rho(C).
\tag{1}
\]

For the joint eigenvalues \(d_a\in\mathbb R^9\) of \(C\), put

\[
\omega_{ab}=|d_a-d_b|,\quad
\rho(C)=\min_{a<b}\omega_{ab},\quad
r_*(C)=\max_a\sum_{b\ne a}\omega_{ab}^{-2},
\]

\[
\kappa(C)=\max_{p<q}\frac1{\omega_{pq}}
\sum_{c\ne p,q}(\omega_{pc}^{-2}+\omega_{qc}^{-2}).
\tag{2}
\]

The parameter \(\kappa\) is the weighted fermion row parameter, denoted \(\eta\) in the geometric source. It is not a shape-operator bound. For \(L\ge1\), define the measurable inner region

\[
\mathcal A_{N,L}=
\left\{X\in\Omega_*:
\frac{a(Y)}{\rho(C)}\le\frac{\varepsilon_*}{2},
\quad r_*(C)\le L,
\quad \kappa(C)\le\frac{\kappa_0}{2}\right\}.
\tag{3}
\]

Write \(H=H_{N,m}\), \(Z=\operatorname{Tr}_{\rm singlet}e^{-\beta H}\), and \(\varrho=e^{-\beta H}/Z\). For every fixed \(\beta>0\), there is \(m_0(\beta)>0\) such that, for each fixed \(0<m<m_0(\beta)\) and every sequence

\[
1\le L_N=o(N),
\]

one has

\[
\boxed{
\operatorname{Tr}_{\rm singlet}
\bigl(\varrho_{N,m,\beta}\,\mathbf1_{\mathcal A_{N,L_N}}\bigr)
\longrightarrow0.
}
\tag{4}
\]

For all sufficiently large ranks in each such sequence, the proof gives

\[
\operatorname{Tr}(\varrho\,\mathbf1_{\mathcal A_{N,L_N}})
\le C_\beta\frac{L_N}{N^3},
\tag{5}
\]

where the finite constant can be chosen independently of \(m\) in the stated small-mass interval. The rank threshold may depend on the fixed mass and on the sequence. The observable in (4) is multiplication by the gauge-invariant position indicator; it is a genuine probability in the original full-singlet Gibbs state.

The [mass comparison below](#mass-comparison) applies to the larger region defined only by \(X\in\Omega_*\) and \(r_*(\pi(X))\le L_N\). It gives \(O_{\beta,m}(L_N/N)\), and hence exclusion for \(L_N=o(N)\), with no small-mass or \(\kappa\) assumption. At fixed \(L\), the entropy estimate (5) improves the probability rate from \(O_{\beta,m}(N^{-1})\) to \(O_\beta(N^{-3})\) on its stated inner region.

## Gap derivative

The injectivity theorem gives \(|\pi(X)-\pi(X')|\le2|X-X'|\) and \(|Y(X)-Y(X')|\le3|X-X'|\). Its gap-distance identity gives

\[
|\nabla_X\rho(\pi(X))|\le2\sqrt2,
\qquad
\left|\nabla_X\frac{a(Y(X))}{\rho(\pi(X))}\right|
<\frac4{\rho(\pi(X))},
\tag{6}
\]

almost everywhere on \(\Omega_*\). These statements concern locally Lipschitz functions; eigenvalue-label changes and maxima cause no difficulty at points of nondifferentiability.

For clarity, the two other derivative bounds needed here can be checked directly in a local joint eigenvalue chart. In a Cartan direction \(h=(h_a)_a\), \(|h_a-h_b|\le\sqrt2|h|\). Thus, for \(r_a=\sum_{b\ne a}\omega_{ab}^{-2}\),

\[
|d r_a[h]|
\le2\sqrt2\sum_{b\ne a}\omega_{ab}^{-3}|h|
\le2\sqrt2\,r_a^{3/2}|h|.
\]

The orbital derivative vanishes by gauge invariance. Taking the maximum and composing with the 2-Lipschitz projection gives

\[
\boxed{|\nabla_Xr_*|\le4\sqrt2\,r_*^{3/2}.}
\tag{7}
\]

For a fixed pair, set \(R_{pq}=\sum_{c\ne p,q}(\omega_{pc}^{-2}+\omega_{qc}^{-2})\). Every summand is positive and every inverse gap is at most \(\sqrt{r_*}\). Differentiating the positive sum therefore gives the relative bound \(|\nabla_C R_{pq}|\le2\sqrt2\sqrt{r_*}\,R_{pq}\). Also \(|\nabla_C\omega_{pq}^{-1}|\le\sqrt2\omega_{pq}^{-2}\le\sqrt2\sqrt{r_*}\,\omega_{pq}^{-1}\). The product rule bounds the base gradient of \(R_{pq}/\omega_{pq}\) by \(3\sqrt2\sqrt{r_*}\,(R_{pq}/\omega_{pq})\). Taking the maximum and composing with \(\pi\) yields

\[
\boxed{|\nabla_X\kappa|\le6\sqrt2\,\sqrt{r_*}\,\kappa.}
\tag{8}
\]

All these bounds are for the ambient Hilbert–Schmidt metric used by the actual kinetic energy. They introduce no color or coordinate dimension factor.

## Physical cutoff

Choose scalar Lipschitz functions \(0\le\zeta,f,g\le1\) with the following properties:

* \(\zeta(s)=1\) for \(s\le1/2\), \(\zeta(s)=0\) for \(s\ge3/4\), and \(\operatorname{Lip}\zeta\le4\).
* \(f(s)=1\) for \(s\le1\), \(f(s)=0\) for \(s\ge2\), and \(\operatorname{Lip}f\le1\).
* \(g(s)=1\) for \(s\le1/2\), \(g(s)=0\) for \(s\ge1\), and \(\operatorname{Lip}g\le2\).

On \(\Omega_*\), put

\[
\sigma_L(X)=
\zeta\!\left(\frac{a(Y)}{\varepsilon_*\rho(C)}\right)
f\!\left(\frac{r_*(C)}L\right)
g\!\left(\frac{\kappa(C)}{\kappa_0}\right),
\tag{9}
\]

and extend it by zero outside \(\Omega_*\). Wherever a derivative term is nonzero, one may use \(r_*\le2L\) and \(\rho^{-1}\le\sqrt{r_*}\le\sqrt{2L}\). For the last cutoff, its derivative is nonzero only where \(\kappa\le\kappa_0\), so (8) gives \((2/\kappa_0)|\nabla_X\kappa|\le24\sqrt L\). This retains the positive row sum rather than replacing it by a rough absolute bound. Equations (6)–(8) give

\[
|\nabla\sigma_L|\le D_L,
\qquad
D_L=d_*\sqrt L,
\qquad d_*=\frac{16\sqrt2}{\varepsilon_*}+40.
\tag{10}
\]

The zero extension is globally Lipschitz. To verify that there is no boundary jump, its nonzero set has \(\rho\ge(2L)^{-1/2}\) and \(a(Y)/\rho<3\varepsilon_*/4\). Suppose a bounded sequence from its support approaches a finite physical limit. Normality gives \(|X|^2=|C|^2+|Y|^2\), so the bases remain bounded. Compactness of the diagonalizing unitary group gives a subsequence with a regular limiting commuting base, with the same positive gap lower bound, and a limiting normal residual strictly inside the cone (1). Thus the limit remains in \(\Omega_*\). The local weak derivative bound (10) extends through the complement, and hence gives a global Lipschitz bound. This is a fixed-rank domain argument; its derivative constant remains independent of rank.

Define

\[
\chi_1=\sin(\pi\sigma_L/2),
\qquad \chi_0=\cos(\pi\sigma_L/2),
\qquad \chi_0^2+\chi_1^2=1.
\tag{11}
\]

Both functions are gauge invariant. The first equals one on (3), and is nonzero only in the open physical region

\[
\Omega_{N,L}=
\{X\in\Omega_*:r_*(\pi(X))<2L,\ \kappa(\pi(X))<\kappa_0\}.
\tag{12}
\]

The actual kinetic coefficient is \(1/(2N)\). Therefore the IMS multiplication error obeys

\[
\boxed{
W_L(X):=\frac1{2N}\sum_{j=0}^1|\nabla\chi_j|^2
\le\delta_{N,L}:=\frac{\pi^2D_L^2}{8N}.
}
\tag{13}
\]

Every nonkinetic term of \(H_{N,m}\), including the fermion-valued Yukawa potential, commutes with these scalar cutoffs. Bounded Lipschitz multiplication preserves the regulated form domain. The core product rule consequently extends to the full actual singlet form and gives

\[
\sum_{j=0}^1q_{N,m}[\chi_j\psi]
=q_{N,m}[\psi]+\langle\psi,W_L\psi\rangle.
\tag{14}
\]

In addition, \(\chi_1\) maps the full form domain into the Dirichlet form domain on \(\Omega_{N,L}\). For a compact smooth core vector, replace \(\chi_1\) by \((\chi_1-\eta)_+\) and let \(\eta\downarrow0\). The truncated localized vector has compact support strictly inside (12), so smooth approximation gives the Dirichlet property. The truncations converge in the kinetic form because the weak gradient of \(\chi_1\) vanishes almost everywhere on its zero set; potentials are bounded on the original compact support. Approximate an arbitrary full form vector by the core and use boundedness of cutoff multiplication in the form norm. Gauge averaging preserves the support and the form convergence. This proves the required Dirichlet-domain assertion even where the support closure touches \(r_*=2L\) or \(\kappa=\kappa_0\).

## Entropy localization lemma

The following argument applies to any nonnegative Hamiltonian \(H\) with finite heat and energy traces, two scalar cutoffs satisfying (11), a bound \(W_L\le\delta\), and the Dirichlet mapping property just established. Let

\[
\tau_j=\chi_j\varrho\chi_j,
\qquad p_1=p=\operatorname{Tr}\tau_1,
\qquad p_0=1-p,
\qquad \varrho_j=\tau_j/p_j
\tag{15}
\]

for nonzero \(p_j\). Zero-weight terms below are omitted. Set \(Z_0=Z\), and let \(Z_1=Z_{\Omega}\) be the actual singlet Dirichlet partition function on the localized region. Then

\[
\boxed{
p(\log Z-\log Z_{\Omega})
\le h(p)+\beta\delta
\le\log2+\beta\delta,
}
\tag{16}
\]

where \(h(p)=-p\log p-(1-p)\log(1-p)\).

Here are the entropy and domain details. The map \(V\psi=(\chi_0\psi,\chi_1\psi)\) is an isometry into the direct sum of two copies of the physical singlet space. Its state \(V\varrho V^*\) has entropy \(S(\varrho)\). Pinching the two summands gives \(\widehat\varrho=\tau_0\oplus\tau_1\). Binary pinching is the equal mixture of the identity and conjugation by the unitary \(1\oplus(-1)\). The entropy-of-mixture inequalities therefore give

\[
S(\varrho)\le S(\widehat\varrho)
\le S(\varrho)+\log2,
\qquad
S(\widehat\varrho)=h(p)+\sum_jp_jS(\varrho_j).
\tag{17}
\]

The original Gibbs entropy is finite: \(S(\varrho)=\beta\operatorname{Tr}(\varrho H)+\log Z\). The [finite-mass operator and trace bounds](pressure-limit.md#bound-at-fixed-mass) establish finite energy and heat traces, while [positivity](operator-audit.md) gives \(H\ge0\). The conditional entropies in (17) are thus finite as well. For an explicit infinite-dimensional justification, first truncate the original Gibbs state spectrally and normalize it. The isometric images have finite rank, and binary pinching has entropy at most the original truncated entropy plus \(\log2\). Trace-norm convergence and lower semicontinuity of entropy imply that \(S(\widehat\varrho)\le S(\varrho)+\log2<\infty\). Concavity applied to the two unitarily equivalent states then gives the lower bound in (17). The entropy-of-mixture upper bound in finite rank also follows from \(\widehat\varrho\ge(V\varrho V^*)/2\) and monotonicity of the operator logarithm.

Equation (14), summed over a spectral decomposition of \(\varrho\), gives

\[
\sum_jp_j\operatorname{Tr}(\varrho_jH_j)
=\operatorname{Tr}(\varrho H)+\operatorname{Tr}(\varrho W_L)
\le\operatorname{Tr}(\varrho H)+\delta.
\tag{18}
\]

Here \(H_0=H\) and \(H_1\) is its actual Dirichlet restriction. Its form agrees with the full form on \(\chi_1\psi\). Each conditional energy is finite by (18) and positivity; every conditional state remains a singlet because the cutoffs are gauge invariant.

Apply Gibbs variational separately to the two conditional states. With (17)–(18),

\[
\begin{aligned}
\log Z-\beta\delta
&=S(\varrho)-\beta\operatorname{Tr}(\varrho H)-\beta\delta\\
&\le S(\widehat\varrho)-\beta\sum_jp_j\operatorname{Tr}(\varrho_jH_j)\\
&\le h(p)+(1-p)\log Z+p\log Z_{\Omega}.
\end{aligned}
\tag{19}
\]

Rearranging proves (16). Equivalently, the entire argument can be applied to the finite-rank normalized spectral Gibbs truncations; their free-energy value is \(\log Z_K\to\log Z\), so passing to the limit directly proves (16) without an exchange of infinite entropy terms.

Keeping the binary entropy gives a stronger quantitative consequence than replacing it by \(\log2\). Put \(G=\log Z-\log Z_{\Omega}>0\). The elementary two-point entropy duality

\[
\sup_{0\le p\le1}\left[h(p)-\frac G2p\right]
=\log(1+e^{-G/2})
\]

combined with (16) gives

\[
\boxed{
p\le\frac{2[\beta\delta+\log(1+e^{-G/2})]}G.
}
\]

Indeed, subtract \(Gp/2\) from (16), and bound the remaining entropy expression by its displayed supremum. No small-\(p\) assumption is needed.

If the local Dirichlet space is zero, the mapping property forces \(p=0\), and the desired exclusion is immediate. Otherwise its finite positive partition function makes every term in (16) well defined.

## Actual weighted heat input

The normal domain underlying (12) is globally injective by (1). Its cone is smaller than the \(1/32\) cone of the weighted geometric theorem, its row bound is \(r_*<2L\), and its fermion parameter is \(\kappa<\kappa_0\). The [actual complete singlet heat theorem](weighted-normal-geometry.md#actual-weighted-heat-bound) therefore gives

\[
\boxed{
\log Z_{\Omega_{N,L}}
\le A_\beta NL+(N-1)b_{\beta,m},
\qquad
A_\beta=32818\beta+\frac{1024}{\beta^2},
}
\]

\[
b_{\beta,m}=\log256-9\log\!\left(2\sinh\frac{\beta m}{4}\right).
\tag{20}
\]

All normal oscillator and fermion excitations, the gauge quotient, and the horizontal connection are included in that trace theorem. In particular, (20) is a statement about an actual Dirichlet restriction of the same Hamiltonian used in the global Gibbs state.

Since \(\chi_1=1\) on \(\mathcal A_{N,L}\), equations (13), (16), and (20) imply the finite-rank probability estimate

\[
\boxed{
\operatorname{Tr}(\varrho\,\mathbf1_{\mathcal A_{N,L}})
\le p
\le
\frac{\log2+\beta\pi^2D_L^2/(8N)}
{\log Z-A_\beta NL-(N-1)b_{\beta,m}},
}
\tag{21}
\]

whenever the displayed denominator is positive. Replacing the upper heat bound in that denominator by the exact local \(\log Z_{\Omega_{N,L}}\) also gives a valid inequality.

## Rank-first consequence

Let \(s_F>0\) be the established full fermion-singlet entropy limit and \(c_{\rm corr}=337/50\). The correlated block theorem proves

\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}
\frac{\log Z_{N,m}(\beta)}{N^2}
\ge p_*(\beta),
\qquad
p_*(\beta)=
\frac{s_F}{4[1+(4c_{\rm corr}\beta/(3s_F))^3]}>0.
\tag{22}
\]

Consequently, for \(c_\beta=p_*(\beta)/4\), there is \(m_0(\beta)>0\) such that for every fixed \(0<m<m_0(\beta)\),

\[
\log Z_{N,m}(\beta)\ge c_\beta N^2
\quad\text{for all sufficiently large }N.
\tag{23}
\]

This implication uses the lower-limit definition, not existence of either pressure limit. The threshold rank is allowed to depend on the fixed mass.

Now take \(1\le L_N=o(N)\). The local bound in (20) is \(o(N^2)\) at each fixed \(\beta,m>0\), and \(b_{\beta,m}\) is fixed. The actual logarithmic gap \(G=\log Z-\log Z_{\Omega_{N,L_N}}\) is therefore at least \(c_\beta N^2/2\) for large \(N\). Use \(D_L=d_*\sqrt L\) from (10), the sharpened entropy bound following (19), and \(\log(1+x)\le x\). They give

\[
\boxed{
\operatorname{Tr}(\varrho\,\mathbf1_{\mathcal A_{N,L_N}})
\le\frac{\beta\pi^2d_*^2}{2c_\beta}
\frac{L_N}{N^3}
+\frac{4e^{-c_\beta N^2/4}}{c_\beta N^2}.
}
\tag{24}
\]

For large \(N\), the exponentially small second term is bounded by a constant times \(N^{-3}\); since \(L_N\ge1\), this proves (4)–(5). In particular, every fixed finite inverse-square row bound is excluded with probability \(O(N^{-3})\) inside the stated inner cone and small-\(\kappa\) region. The same rank-first zero upper limit persists after subsequently taking \(m\downarrow0\); no simultaneous mass-rank limit is asserted.

## Mass comparison

There is a more general qualitative exclusion that needs neither weighted heat nor the \(\kappa\) condition. For any \(L>0\), define

\[
\mathcal R_{N,L}
=\{X\in\Omega_*:r_*(\pi(X))\le L\}.
\tag{25}
\]

For every joint eigenvalue row, Cauchy–Schwarz gives

\[
\sum_{b\ne a}\omega_{ab}^2
\ge\frac{(N-1)^2}{\sum_{b\ne a}\omega_{ab}^{-2}}
\ge\frac{(N-1)^2}{L}.
\]

Since the joint eigenvalues are centered, their ordered squared-gap sum is \(\sum_{a\ne b}\omega_{ab}^2=2N|C|^2\). Therefore on (25),

\[
\boxed{
|X|^2=|C|^2+|Y|^2
\ge|C|^2\ge\frac{(N-1)^2}{2L}.
}
\tag{26}
\]

The actual massless Hamiltonian is nonnegative, so its regulated form obeys \(H_{N,m}\ge Nm^2|X|^2/2\). Using the normalized energy \(E_{N,m}(1/\beta)=N^{-2}\operatorname{Tr}(\varrho H_{N,m})\), the Gibbs radius moment is bounded by \(2N E_{N,m}(1/\beta)/m^2\). Markov's inequality and (26) prove the exact finite-rank bound

\[
\boxed{
\operatorname{Tr}(\varrho\,\mathbf1_{\mathcal R_{N,L}})
\le
\frac{4N E_{N,m}(1/\beta)L}{m^2(N-1)^2}.
}
\tag{27}
\]

The established [fixed-mass energy bound](pressure-limit.md#consequence-for-compactness) is uniform in rank at every fixed \(\beta,m>0\). Consequently, for every such pair of parameters and every positive sequence \(L_N=o(N)\),

\[
\boxed{
\operatorname{Tr}(\varrho_{N,m,\beta}\,\mathbf1_{\mathcal R_{N,L_N}})
=O_{\beta,m}(L_N/N)\longrightarrow0.
}
\tag{28}
\]

This larger-region conclusion requires neither small \(m\) nor small \(\kappa\), and its inner-cone margin is the original definition of \(\Omega_*\), without the extra factor one half in (3). Its displayed rate constant depends on the fixed mass and is not claimed uniform as \(m\downarrow0\). The ordered rank-first zero limit nevertheless persists after mass removal. Thus the qualitative regular-tube exclusion is already a consequence of the regulator and the rank-uniform energy bound; equations (16)–(24) add a constructive entropy/IMS comparison and a sharper quantitative estimate under stronger hypotheses.

## Scope

Both probability estimates concern the original regulated singlet Gibbs state. The mass comparison gives the larger qualitative exclusion, while entropy localization gives the faster rate on the smaller region. Neither says that the Gibbs state is close to a commuting tuple, or that one particular alternative region carries all its probability. The complement of the entropy-controlled region includes configurations outside the narrow normal cone, backgrounds with larger inverse-square row sums, and backgrounds violating the small weighted fermion parameter.

No global heat upper bound, uniqueness of a planar pressure or energy limit, removal of the regulator in the energy, or \(14/5\) law follows. The sublinear restriction on \(L_N\) makes the present weighted local heat logarithm subextensive; it is not asserted to be a sharp geometric threshold.
