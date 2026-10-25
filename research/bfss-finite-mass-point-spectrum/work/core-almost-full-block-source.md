# Almost-full block geometry of the actual low source

Batch-98 update: the [radius-only theorem](core-radius-block-source.md) removes the matrix cap by paying its automatic value, and allows $R_N\ge2$ with $\log R_N=o(\log N)$. It preserves the actual source and heat, with full compressed gap one power of rank weaker. Combined with the [new inner-ball gap](core-retained-capacity.md), it gives a common occupation alternative for every original exact point witness. The fixed-cap result below retains its sharper geometric gap.

## Result and scope

The actual block-tube gap admits a rank-dependent refinement. A low source in a bounded radius-two, matrix-cap-two domain can be restricted, with vanishing Gram loss and negligible energy error, to configurations with an actual compressed matrix block of rank $N-O(N/\log N)$. That block has a quantified full traceless commutator gap. For each fixed $0<p<2$, its gap is at least a constant times $N^{-4p}$. The corresponding number of stiff directions of the original full inertia is $N^2-O(N^2/\log N)$.

The key source estimate uses spectral depletion only to bound the mass in the cutoff transition. The actual output is still scalar multiplication of the original source. This improves the naive IMS condition from a tube width much larger than $\sqrt h$ to a width much larger than $h$, with the stated logarithmic margin. It does not assign exponential depletion to a form-only source.

The same smaller domain preserves the bounded low spectrum and fixed-time actual heat. A global spectral statement retains the radius and native cap margins. These conclusions can be imposed together with the earlier fixed tube deletion. Neither a selected compression nor a large count of stiff inertia directions is a complete heat-capacity bound. The increasing-rank positive point-spectrum question remains open. These batch-97 derivations await independent review.

## Original form and a local gap

Use the original doubled native physical operator and its ordinary Dirichlet restriction:

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
L_N=-h^2\Delta+2U+2\Phi\ge0,\\
U\ge0,\qquad \|\Phi(y)\|\le4\sqrt2|y|,\qquad
\tau(y)=\left\|\sum_{i=1}^9y_i^2\right\|_{\rm op}^{1/2},\\
D_N\subset\{|y|<R,\ \sqrt N\tau(y)<M\}.
\end{gathered}
\tag{1}
$$

The open domain $D_N$ is gauge invariant. It may vary with rank and need not be convex. Any pre-existing constant full-color projection may be retained. All scalar multipliers below are gauge and spatial-rotation invariant, so they preserve that projection, both parities and every available rotation type. No boundary condition is added to the global canonical operator; each local Dirichlet operator is explicitly a comparison or target restriction.

For a block profile $\boldsymbol n=(n_j)$, let $q(\boldsymbol n)=N^2-\sum_jn_j^2$, and let $e_{\boldsymbol n}$ be distance to its entire block-diagonal gauge orbit, including relative block centers. For $0<\theta<1$ with a nonempty profile family, put

$$
f_\theta(y)=
\min_{q(\boldsymbol n)\ge\theta N^2}
\frac{N e_{\boldsymbol n}(y)}{\sqrt{q(\boldsymbol n)}},
\qquad
\operatorname{Lip}(f_\theta)\le\theta^{-1/2}.
\tag{2}
$$

The [actual heat/source bridge](core-actual-heat-source-bridge.md) proves the following finite-rank statements. Set

$$
\begin{gathered}
C_{\rm flag}=64\pi(9/8)^9e^{9/2},\qquad
B_b=C_{\rm flag}\frac M R\left(\frac bR\right)^8,\\
v_N=\min\{1,2^{N-1}B_b^{\theta N^2}\},\qquad
\mathcal O_b=D_N\cap\{f_\theta<b\}.
\end{gathered}
\tag{3}
$$

For $0<b\le M$ and $B_b<1$, scalar heat domination applied to every fermion component gives

$$
L_{\mathcal O_b}\ge g_N I,
\qquad
g_N=\frac{81}{e^2R^2}v_N^{-2/(9d)}-8\sqrt2R.
\tag{4}
$$

If $g_N\ge g>E>0$, the complete low spectral projection of the bounded Dirichlet operator satisfies

$$
\left\|\mathbf1_{\{f_\theta\le r\}}\Pi_E(L_{D_N})\right\|
\le\min\left\{1,
e\exp\left[-\frac{(b-r)\sqrt\theta\sqrt{g-E}}{eh}\right]\right\},
\qquad r<b.
\tag{5}
$$

This is an operator-norm statement on the whole spectral window. In particular no multiplicity or Fock-rank factor enters it. All the inequalities in (3)--(5) are finite-rank inequalities, so their parameters may be selected as functions of $N$ before taking a limit.

## A transition-weighted source estimate

Choose $b=4\eta$, and use the scalar partition

$$
\begin{gathered}
\vartheta(y)=\frac\pi2
\min\left\{1,\max\left\{0,\frac{f_\theta(y)-\eta}{\eta}\right\}\right\},\\
\chi_{\rm b}=\cos\vartheta,\qquad
\chi_{\rm g}=\sin\vartheta,\qquad
\chi_{\rm b}^2+\chi_{\rm g}^2=1,\\
S=\{f_\theta\le2\eta\},\qquad
h^2\bigl(|\nabla\chi_{\rm b}|^2+|\nabla\chi_{\rm g}|^2\bigr)
\le\Delta\mathbf1_S,\qquad
\Delta=\frac{\pi^2h^2}{4\theta\eta^2}.
\end{gathered}
\tag{6}
$$

Their target domains are $D_{\rm b}=D_N\cap\{f_\theta<2\eta\}$ and $D_{\rm g}=D_N\cap\{f_\theta>\eta\}$. The usual Lipschitz form approximation gives the corresponding Dirichlet membership. In particular the good multiplier vanishes at its new boundary.

By (5), define a bound on the transition-region low spectral mass:

$$
\begin{gathered}
a=\min\left\{1,e\exp\left[-\frac{2\eta\sqrt\theta\sqrt{g-E}}{eh}\right]\right\},\\
\|\mathbf1_S\Pi_E(L_{D_N})\|\le a.
\end{gathered}
\tag{7}
$$

Let $T$ be an actual source row from any Hilbert input space into the original physical form domain, with

$$
\|T\|\le A,\qquad
q_{D_N}[Tu]\le e_N\|u\|^2.
\tag{8}
$$

Only the form bound is assumed. Splitting $T$ spectrally for the purpose of estimating its norm gives

$$
\|\mathbf1_ST\|
\le aA+\sqrt{e_N/E},\qquad
\delta_N:=\bigl(aA+\sqrt{e_N/E}\bigr)^2.
\tag{9}
$$

Indeed $\|(I-\Pi_E)T\|^2\le e_N/E$ by the nonnegative spectral theorem. No spectral projection is applied to the output source. Define $T_{\rm g}=\chi_{\rm g}T$ and $T_{\rm b}=\chi_{\rm b}T$. Their exact Gram identity and IMS identity, with the error localized as in (6), prove

$$
\boxed{
\begin{gathered}
T_{\rm g}^*T_{\rm g}=T^*T-T_{\rm b}^*T_{\rm b},\qquad
0\preceq T_{\rm b}^*T_{\rm b}\preceq\delta_N I,\\
q_{D_{\rm g}}[T_{\rm g}u]
+q_{D_{\rm b}}[T_{\rm b}u]
\le(e_N+\Delta\delta_N)\|u\|^2,\\
q_{D_{\rm g}}[T_{\rm g}u]
\le(e_N+\Delta\delta_N)\|u\|^2.
\end{gathered}
}
\tag{10}
$$

The bad target is a subdomain of the gap domain, so the stronger second line subtracts at least $g\|T_{\rm b}u\|^2$ when solving for the good energy. The weaker last line is often sufficient. A useful explicit version is

$$
\boxed{
\delta_N\le2A^2a^2+\frac{2e_N}{E},\qquad
q_{D_{\rm g}}[T_{\rm g}u]
\le\left[\left(1+\frac{2\Delta}{E}\right)e_N
+2\Delta A^2a^2\right]\|u\|^2.
}
\tag{11}
$$

This is stronger than bounding the IMS error by $\Delta A^2$. Its improvement concerns the energy cost of the actual cutoff, not an exponential assertion about the original form-only row. The row can have high-energy mass of order $e_N/E$ in the transition region, and (9)--(11) pay it.

The same estimate controls the additional charge source. Normalize any original supercharge so that its square on physical vectors is $L_N$. Its derivative symbol has norm $h|\xi|$, since the derivative coefficient is $\sqrt2h\,\Gamma^i_{\alpha\beta}\psi_\beta^a$ and the stated Clifford convention gives its squared symbol $h^2|\xi|^2$. Scalar multiplication commutes with the other charge terms. Thus, for each of the sixteen charges,

$$
\boxed{
\|[\mathsf Q_\alpha,\chi_{\rm g}]T\|^2
\le\Delta\delta_N.
}
\tag{12}
$$

If an original row obeys $\mathsf Q_\alpha T=TR_\alpha+F_\alpha$ on an input core, the localized row obeys $\mathsf Q_\alpha T_{\rm g}=T_{\rm g}R_\alpha+\chi_{\rm g}F_\alpha+[\mathsf Q_\alpha,\chi_{\rm g}]T$, with exactly the new error in (12). No cancellation of the pre-existing error or projection of the right action is assumed. On a Dirichlet domain, the charge equation is understood for the inherited zero-extended physical form vectors; the charge itself is not assigned a new self-adjoint Dirichlet realization.

## A rank-dependent gap with an explicit constant

Fix $0<p<2$, take $R=M=2$, and set

$$
\begin{gathered}
\eta_N=N^{-p},\qquad b_N=4\eta_N,\qquad
\mathfrak k_N=\log\frac1{C_{\rm flag}(2\eta_N)^8},\\
\kappa=\frac{27}{2},\qquad
\theta_N=\frac{\kappa d+(N-1)\log2}{N^2\mathfrak k_N}.
\end{gathered}
\tag{13}
$$

All statements below concern sufficiently large $N$ such that $b_N\le2$, $\mathfrak k_N>0$, $0<\theta_N<1/2$ and the profile family in (2) is nonempty. These conditions follow from the explicit formulas. There is no rounding or rank-independent replacement of the profile threshold $q\ge\theta_NN^2$.

The complete profile sum is now exactly calibrated:

$$
2^{N-1}B_{b_N}^{\theta_NN^2}=e^{-\kappa d},\qquad
\theta_N\sim\frac{27}{16p\log N}.
\tag{14}
$$

Therefore (4) gives a rank-independent actual gap on $f_{\theta_N}<4\eta_N$:

$$
\boxed{
L_{\mathcal O_{4\eta_N}}
\ge\left(\frac{81e}{4}-16\sqrt2\right)I>30I.
}
\tag{15}
$$

The last inequality is exact: $e>8/3$ and $\sqrt2<3/2$ make the difference strictly greater than $54-24=30$. This argument includes every fermion component before imposing the physical or color restriction.

Use $E=10$, $g=30$, and abbreviate

$$
\begin{gathered}
\ell_N=\frac{\eta_N\sqrt{\theta_N}}h
\sim\sqrt{\frac{27}{16p}}\,
\frac{N^{2-p}}{\sqrt{\log N}},\\
a_N=\min\{1,e\exp[-2\sqrt{20}\,\ell_N/e]\},\qquad
\Delta_N=\frac{\pi^2}{4\ell_N^2}
=O(N^{2p-4}\log N).
\end{gathered}
\tag{16}
$$

In particular $\Delta_N\to0$, while $a_N$ decays faster than every negative power of $N$. For every uniformly bounded form row with $e_N=o(h)$, equations (10)--(12) give

$$
\boxed{
\begin{gathered}
T_{\rm g}^*T_{\rm g}\succeq T^*T-o(h)I,\qquad
q_{D_{\rm g}}[T_{\rm g}u]\le o(h)\|u\|^2,\\
\|[\mathsf Q_\alpha,\chi_{\rm g}]T\|=o(\sqrt h).
\end{gathered}
}
\tag{17}
$$

More precisely the energy is at most $(1+2\Delta_N/E)e_N+2\Delta_NA^2a_N^2$, and the new squared charge error is at most $2\Delta_Ne_N/E+2\Delta_NA^2a_N^2$. These stronger formulas should be used when an application needs a smaller original source scale. If $e_N$ is much smaller than every polynomial, the separate exponential remainder is retained rather than called a relative $o(e_N)$ error.

The naive global IMS debit would have required $\Delta_N=o(h)$, hence $p<1$. The transition estimate gives the full stated range $p<2$ without altering the actual row.

## The retained compression has almost full rank

Use the [adaptive block hierarchy](core-adaptive-block-inertia.md), with

$$
\epsilon_N=\frac{\eta_N^4}{4M^2}=\frac{N^{-4p}}{16}.
\tag{18}
$$

For any retained point with $f_{\theta_N}(y)>\eta_N$, every hierarchy at this parameter has $q<\theta_NN^2$. Indeed its pinching error obeys $|y-z|^2\le2M\sqrt{\epsilon_N}\,q/N^2=\eta_N^2q/N^2$, which would put the point in $f_{\theta_N}\le\eta_N$ if $q\ge\theta_NN^2$.

Let $\alpha$ be the largest relative block rank. Since $\sum_j\alpha_j^2>1-\theta_N$ and $\alpha\ge\sum_j\alpha_j^2$, one first has $\alpha>1/2$. The other block ranks sum to $1-\alpha$, hence their squared sum is at most $(1-\alpha)^2$. Therefore

$$
\alpha^2+(1-\alpha)^2>1-\theta_N,
\qquad
\boxed{\alpha>a_{\theta_N}:=\frac{1+\sqrt{1-2\theta_N}}2.}
\tag{19}
$$

This sharper largest-block bound pays the smaller spectators collectively. In particular there is an actual compression $P$ of rank $n=\alpha N$ satisfying

$$
\boxed{
\begin{gathered}
\frac nN>a_{\theta_N},\qquad
N-n<\left(\frac{27}{32p}+o(1)\right)\frac N{\log N},\\
g(P)\ge\epsilon_N\alpha^2
>\frac{a_{\theta_N}^2}{16}N^{-4p},\\
\#\left\{j:\lambda_j(N\Lambda_y)
\ge\frac{a_{\theta_N}^2}{16}N^{-4p}\right\}
>a_{\theta_N}^2N^2-1.
\end{gathered}
}
\tag{20}
$$

Here $Y_i=\sqrt N y_i$, $g(P)$ is the infimum of $\sum_i\|[A,PY_iP]\|_{\rm HS}^2/\|A\|_{\rm HS}^2$ over all traceless Hermitian $A=PAP$, and $\Lambda_y$ is the original full inertia. Extra commutant directions count as zeros. Thus (20) is a full gap on an actual compression, not its least positive eigenvalue.

For traceless generators supported in that block, the compressed diagonal commutators are orthogonal to the discarded off-block commutators of the original tuple. Eigenvalue interlacing therefore gives the last line of (20). This does not assert a global operator inequality with the pinched tuple or supply a continuous choice of $P(y)$. No such choice enters the scalar source construction.

## Low spectrum and actual heat survive

Put $D_{{\rm g},N}=D_N\cap\{f_{\theta_N}>\eta_N\}$. Let $\lambda_j$ and $\lambda_j^{\rm g}$ be the ordered physical Dirichlet eigenvalues on the original and good domains, including multiplicities and any constant color restriction. For every $\lambda_j\le E=10$, scalar multiplication by $\chi_{\rm g}$ is injective on the first $j$ eigenvectors once $a_N<1$.

The local gap improves the elementary Rayleigh comparison. For any vector in this low subspace, write $b_u=\|\chi_{\rm b}u\|^2$. IMS and (15) give

$$
\begin{aligned}
q_{D_{{\rm g},N}}[\chi_{\rm g}u]
&\le\lambda_j\|u\|^2-30b_u
+\Delta_Na_N^2\|u\|^2,\\
\|\chi_{\rm g}u\|^2&=\|u\|^2-b_u
\ge(1-a_N^2)\|u\|^2.
\end{aligned}
\tag{21}
$$

Since $30>\lambda_j$, retaining the negative bad energy eliminates an unnecessary normalization loss proportional to $\lambda_j a_N^2$. Min--max proves

$$
\boxed{
\lambda_j\le\lambda_j^{\rm g}\le\lambda_j+\zeta_N,
\qquad
\zeta_N=\frac{\Delta_Na_N^2}{1-a_N^2},
\qquad \lambda_j\le10.
}
\tag{22}
$$

These domains have compact resolvent at every fixed rank. The first inequality is ordinary form-domain monotonicity. The proof of the second uses the entire low subspace and its actual Gram, rather than treating cut off eigenvectors as orthogonal.

Define $Z_D(t)=\operatorname{Tr}_{\rm phys}e^{-tdL_{D_N}}$, with the same notation for the good domain. The actual short-time ambient bound from the bridge gives $Z_D(1/10)\le e^{C d}$, where $C<16$ for radius two. Hence the complete original spectral tail above ten at time two is at most $e^{-3d}$. Combining it with (22) gives

$$
\boxed{
Z_{D_{{\rm g},N}}(2)
\le Z_D(2)
\le e^{2d\zeta_N}Z_{D_{{\rm g},N}}(2)+e^{-3d},
\qquad d\zeta_N\longrightarrow0.
}
\tag{23}
$$

This is a true heat comparison at the original physical interaction and kinetic scales. It applies to rank-dependent domains. In particular $D_N$ can already be the fixed retained domain $f_{3/4}>1/32$ from batch 96, so the new restriction can be added to that previous deletion. Neither condition is silently substituted for the other.

## Global spectral occupation keeps the cap margin

For the full canonical native operator, take the local gap domain with the open radius and native cap two and $f_{\theta_N}<4\eta_N$. If an invariant observed set $K_N$ obeys

$$
|y|\le2-\Delta_r,\qquad
\sqrt N\tau(y)\le2-\Delta_M,\qquad
f_{\theta_N}(y)\le2\eta_N,
\qquad \Delta_r,\Delta_M>0,
\tag{24}
$$

its distance from the local-domain complement is at least

$$
\rho_N=\min\left\{\Delta_r,\frac{\Delta_M}{\sqrt N},
2\eta_N\sqrt{\theta_N}\right\}.
\tag{25}
$$

The original global spectral estimate then gives

$$
\boxed{
\|\mathbf1_{K_N}\Pi_{10}(L_N)\|
\le\min\{1,e\exp[-\sqrt{20}\,\rho_N/(eh)]\}.
}
\tag{26}
$$

For fixed positive radius and cap margins, the exponent has order $N^{3/2}$ when $p<1/2$, and order $N^{2-p}/\sqrt{\log N}$ when $p\ge1/2$. The exact minimum in (25) is the statement when margins also vary. The global state has not been presumed to satisfy a bounded Dirichlet condition.

This conclusion excludes the nearly fragmented geometries only in the specified capped region. It neither removes the cap complement nor gives a global unweighted mass lower bound on the retained region.

## Remaining interface

The source estimate, compression and heat restriction are simultaneously compatible: all use the same rank-dependent distance and the same ordinary retained domain. The original source's Gram, form energy and extra charge commutator are paid explicitly. Every actual low source with the stated bounded-domain premise can therefore be studied on almost-full active blocks at polynomial internal gap.

The remaining spectators have total rank $O(N/\log N)$, but their correlations, positions and effect on the heat trace are not deleted. The gap in (20) shrinks polynomially; it is not a uniform gap for the complete Hamiltonian. A full inertia-gap condition alone also does not certify distance from every previously excluded tube. The actual capacity estimate must retain the domain conditions, scalar potential, fermionic field and chronology together.

## Provenance

The unit entry and original problem were reread in full at continuation, and the published batch-96 state was inspected. The accepted local inputs are the actual tube gap and spectral localization, the complete flag-volume count and the adaptive block hierarchy. The transition-weighted form and charge estimates, rank-dependent calibration, sharp largest-block consequence, improved low-eigenvalue shift and their common actual heat restriction are derived here. No new external theorem is imported. Work is confined to this research unit and temporary files; no other unit, forum or AGENTS2.md was consulted. The Markdown style skill remains applied.
