# An all-time floor for the complete chronological block envelope

Forward notice (batch 85): [The operator square](core-component-operator-square.md) and [killed chronological response](core-killed-chronological-response.md) provide cancellation-preserving matrix interfaces that retain the actual boundary and full current interactions. They leave the original envelope floor below unchanged and establish no new uniform gain or source capture.

## Result

The complete four-component block upper envelope has an extensive positive lower bound on a canonical capped radius-two domain, at every native time. This lower bound concerns the proposed upper estimate, not the original fermionic heat trace. It shows that integrating the remaining endpoint and retained-path variables more accurately cannot close that particular estimate on these domains.

The mechanism is exact. The full mean-path Fock propagator has determinant one, so its trace norm is at least the full Fock dimension. The internal-quartic residual can be untilted back to a genuine scalar native heat trace, with the original endpoint law and joint killing retained. A compact Gaussian scalar trial has energy at most $57/4+o(1)$. When the already paid fluctuation factor is included, the entire upper envelope has rate at least

$$
8\log2-\frac{57}{4}t+\frac{640}{9}t^3+o(1),
\qquad
\inf_{t>0}\left(8\log2-\frac{57}{4}t+\frac{640}{9}t^3\right)
=8\log2-\frac{19}{2}\sqrt{\frac{171}{2560}}>3.
\tag{1}
$$

The proof below gives the uniform-in-time version, rather than taking the $o(1)$ term in (1) uniformly without justification. Every positive Jensen or replica relaxation of this same envelope inherits its floor, including the optimized scalar split. The exact replica representation is derived as well.

This batch-84 result is pending independent review. The accepted input is the [adaptive spatial-block heat theorem](core-spatial-block-chronological-heat.md), including its complete chronology and killed internal-quartic residual. The [endpoint quartic comparison](core-block-endpoint-quartic.md) supplies a separate explicit control of that residual and mean action. Such scalar improvements do not evade the floor while the same full-Fock norm and fluctuation prefactor are retained. A sharper fermionic comparison is required. No negative-rate conclusion for the original heat or resolution of the point-spectrum problem follows.

## The entire remaining integral

Fix a retained set $J$ of size five and removed set $I$ of size four. Use the original normalization and the complete block envelope

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad\beta=td,
\qquad F=\dim\mathcal F=2^{8d},\qquad
P_t=\left(\frac d{4\pi t}\right)^{9d/2},\\
\mathcal B_{N,t}(D_J)
=P_t e^{2\kappa_4}
\int \sqrt{R}\,\|U_0\|_1\,d\mu,
\qquad
\kappa_4=\frac{320}{9}\mathcal C(L)^2t^3d,\\
L=12\sqrt2tM_0,\qquad\mathcal C(L)=1+9Le^{4L}.
\end{gathered}
\tag{2}
$$

Here the scalar endpoint weight is one. Every scalar factor of the accepted formula is included in the measure

$$
\begin{aligned}
d\mu={}&d\xi\,d\mathbb P_{\xi,\xi}^{\beta}\,dy\;
\mathbf1_{D_{J,\rm ret}}[\xi_\cdot]
\mathbf1_{(D_J)_\xi}(y)\\
&\times e^{-2td\int_0^1U_J(\xi_u)du}
\mathcal D_B^{-2}
e^{-d\sum_{i\in I}S_B[y_i]}.
\end{aligned}
\tag{3}
$$

The mean-path propagator is the complete chronological evolution along $\bar x=(m_By,\xi)$. Its positive residual is

$$
\begin{gathered}
R=\mathcal R_D[\xi;y]
=\mathbb E_{\zeta,B}^{\otimes4}
\left[\mathbf1_{D_J}[m_By+\zeta,\xi]
e^{-4td\int_0^1U_I(m_By+\zeta)du}\right]\in[0,1],\\
U_0'(u)=-td\,2\Phi(\bar x_u)U_0(u),
\qquad U_0(0)=I.
\end{gathered}
\tag{4}
$$

The accepted theorem states that the original unrestricted native matrix heat is at most $\mathcal B_{N,t}(D_J)$. The present note analyzes this full right side, including its remaining integral. The Gaussian determinant, endpoint action, projected path killing, endpoint fiber, internal quartic and original joint killing have not been replaced by constants in (2)–(4).

## Exact return to scalar native heat

Put $Z_R=\int R\,d\mu$. Reversing the four-component positive Gaussian tilt gives the exact identity

$$
\boxed{
P_t Z_R
=\operatorname{Tr}_{L^2(D_J)}e^{-td H'_B},
\qquad
H'_B=-h^2\Delta+2U+2U_I
\quad\text{with Dirichlet boundary on }D_J.
}
\tag{5}
$$

Indeed $\mathcal D_B^{-2}e^{-d\sum S_B}$ is precisely the normalization of the conditional product Gaussian. Its untilting restores the original four free bridges with their cross action. The total scalar action is then

$$
2U_J+\sum_{i\in I}\langle x_i,B_\xi x_i\rangle+4U_I
=2U+2U_I.
\tag{6}
$$

The joint indicator in (4) becomes the original native killed indicator. Every endpoint is integrated over its original fiber, so (5) is an actual scalar Dirichlet heat trace, not an unconstrained matrix integral. In particular the determinant and mean action disappear only by exact disintegration; they are not discarded.

Every quadratic fermion generator $2\Phi(\bar x_u)$ has zero full-Fock trace. Jacobi's determinant identity and the arithmetic-geometric mean inequality for the singular values therefore give

$$
\det U_0(1)=1,
\qquad
\boxed{\|U_0(1)\|_1\ge F.}
\tag{7}
$$

Since $\sqrt R\ge R$, equations (2), (5) and (7) prove the following floor on any actual bounded domain for which the accepted block formula applies:

$$
\boxed{
\mathcal B_{N,t}(D_J)
\ge e^{2\kappa_4}F\,
\operatorname{Tr}_{L^2(D_J)}e^{-tdH'_B}.
}
\tag{8}
$$

This is a lower bound on an upper envelope. It is not a lower bound on the original matrix heat. It uses the complete mean-path chronology through its determinant, without replacing it by an instantaneous scalar Fock trace.

## Positive replica and its best scalar split

The possible positive replica can be stated exactly. Let $Q=U_0^*U_0$ and $\mathcal I=\int\sqrt R\operatorname{Tr}\sqrt Q\,d\mu$. For any strictly positive scalar split $b$ with finite displayed integrals, concavity of the matrix square root gives

$$
\boxed{
\mathcal I\le\mathcal J(b):=
\left(\int b\,d\mu\right)^{1/2}
\operatorname{Tr}\left(\int\frac{RQ}{b}\,d\mu\right)^{1/2}.
}
\tag{9}
$$

For example, $b=1$ produces $Z=\int d\mu$ and $M=\int RQ\,d\mu$. Then $P_tM$ is the same original scalar bridge integral as (5), with the positive insertion $Q$ evaluated on its conditional mean path. This is a palindromic mean-path Fock insertion, not the square of the original fluctuating fermion propagator. It retains that nonlocal dependence exactly.

The full optimization over the scalar split has a useful variational form:

$$
\boxed{
\inf_{b>0}\mathcal J(b)
=\inf_{\substack{\sigma>0\\\operatorname{Tr}\sigma=1}}
\int\sqrt{R\,\operatorname{Tr}(Q\sigma^{-1})}\,d\mu.
}
\tag{10}
$$

To prove it, use $(\operatorname{Tr}\sqrt M)^2=\inf_\sigma\operatorname{Tr}(M\sigma^{-1})$, which follows from Hilbert–Schmidt Cauchy–Schwarz with equality at $\sigma=\sqrt M/\operatorname{Tr}\sqrt M$. For fixed $\sigma$, scalar Cauchy–Schwarz minimizes the product in (9) at $b$ proportional to $\sqrt{R\operatorname{Tr}(Q\sigma^{-1})}$. Vanishing weights are handled by a positive regularization and a limit.

Thus the optimized positive averaging imposes one common trial Fock density $\sigma$. Pointwise equality would instead require $\sigma=|U_0|/\|U_0\|_1$, so equality throughout requires these normalized matrices to agree almost everywhere on the weighted support. More importantly for the present problem, every $\mathcal J(b)$ is already above $\mathcal I$. Every such replica upper estimate inherits (8); an optimized scalar split cannot evade it.

## A canonical capped channel

The general floor (8) becomes quantitative on an explicit native family. Fix $0<\alpha<1$, $M_0\ge7$, and $R=2$. Let $\gamma$ be the accepted radial-capture constant and choose a five-element $J$:

$$
\begin{gathered}
\gamma=\min\left\{1,\frac{81}{8(16\sqrt2+1)}\right\},
\qquad\rho^2=\gamma/2,\qquad
s_J(x)=\frac{\sum_{j\in J}|x_j|^2}{|x|^2},\\
\Omega_{J,N}=
\left\{\rho<|x|<2,\quad
\tau(x)<\frac{M_0}{\sqrt N},\quad
s_J(x)>\frac{5\alpha}{9}\right\}.
\end{gathered}
\tag{11}
$$

This is the actual adaptive channel obtained from the canonical bounded radius and color-cap envelope. The quantitative example does not assert that every smaller domain supporting an arbitrary given source contains $\Omega_{J,N}$ or a trial supported there. It asserts no new source Gram bound. Equation (8), by contrast, remains valid on the actual domain supplied to it.

We construct a normalized scalar Dirichlet trial on (11) whose energy for $H'_B$ is bounded independently of rank. Start from the isotropic Gaussian amplitude in all $9d$ real coordinates,

$$
\psi_{v,N}(x)=
\left(\frac d{2\pi v}\right)^{9d/4}
e^{-d|x|^2/(4v)},
\qquad
\mathbb E_v(x_i^a x_j^b)=\frac vd\delta_{ij}\delta_{ab},
\qquad v=\frac14.
\tag{12}
$$

Its exact kinetic and quartic expectations are

$$
\begin{gathered}
\|h\nabla\psi_{v,N}\|^2=\frac9{4v},\qquad
\mathbb E_v(2U)=72v^2,\qquad
\mathbb E_v(2U_I)=12v^2,\\
\boxed{\langle\psi_{v,N},H'_B\psi_{v,N}\rangle
=\frac9{4v}+84v^2=\frac{57}{4}\quad(v=1/4).}
\end{gathered}
\tag{13}
$$

The equality in the second line is the whole-space form integral before the cutoff. For completeness, for each independent pair $i\ne j$ the original structure-constant contraction gives $\mathbb E_v\|[x_i,x_j]\|_{\rm HS}^2=2Nv^2/d$. Multiplication by $d/N$ and counting the $36$ full pairs and six internal removed pairs proves the two potential identities. No fermion trial state is used.

## Compact localization with its full cost

The Gaussian in (12) can be cut off inside (11) with asymptotically vanishing energy cost. The radial and subset quantities satisfy

$$
|x|^2\longrightarrow\frac94,
\qquad
\sum_{j\in J}|x_j|^2\longrightarrow\frac54,
\qquad s_J(x)\longrightarrow\frac59
\quad\text{in probability under }|\psi_{v,N}|^2dx.
\tag{14}
$$

These follow directly from the independent coordinate variances, since the variances of the first two quantities are $18v^2/d$ and $10v^2/d$. Their limiting values have fixed margins inside the radial and subset constraints of (11).

An elementary net estimate suffices for the color cap. For a unit vector $w\in\mathbb C^N$, $w^*x_iw$ is a centered real Gaussian of variance

$$
\operatorname{Var}(w^*x_iw)
=\frac vd\left(1-\frac1N\right)
=\frac{v}{N(N+1)}.
\tag{15}
$$

A $1/16$-net of the complex unit sphere has cardinality at most $33^{2N}$. For a Hermitian matrix, its norm is at most $8/7$ times the maximum absolute quadratic form on that net. At $v=1/4$, the scalar Gaussian tail and a union bound therefore give

$$
\boxed{
\mathbb P_v\left(\|x_i\|_{\rm op}>\frac{9}{4\sqrt N}\right)
\le2e^{-c_0N},
\qquad
c_0=\frac{3969}{512}-2\log33>0.
}
\tag{16}
$$

Choose radial and subset cutoffs equal to one near the limits in (14), supported strictly in the corresponding constraints of (11). For each matrix multiply by a Lipschitz cutoff which equals one when $\sqrt N\|x_i\|_{\rm op}\le9/4$ and vanishes when $\sqrt N\|x_i\|_{\rm op}\ge55/24$. The product cutoff $\chi_N$ then obeys

$$
\begin{gathered}
0\le\chi_N\le1,\qquad
\operatorname{supp}\chi_N\Subset\Omega_{J,N},\qquad
\|\chi_N\psi_{v,N}\|^2\longrightarrow1,\\
|\nabla\chi_N|^2\le C_{\alpha}(1+N)
\quad\text{almost everywhere},\qquad
\|h\psi_{v,N}\nabla\chi_N\|^2=o(1).
\end{gathered}
\tag{17}
$$

The color-cap support follows from $\tau(x)^2\le\sum_i\|x_i\|_{\rm op}^2\le(55/8)^2/N<49/N\le M_0^2/N$. Fixed inner support margins are also chosen for the radial and subset cutoffs, so the compact support in (17) is literal. The operator norm is one-Lipschitz in the Hilbert–Schmidt norm, and its rescaling contributes only $O(\sqrt N)$ to a cutoff derivative. Radial and subset derivatives are bounded because the radial cutoff vanishes near zero. Probability convergence follows from (14) and the nine bounds (16).

The kinetic cost can be bounded without a tail-moment assumption:

$$
\begin{aligned}
\|h\nabla(\chi_N\psi_{v,N})\|^2
&\le\left(\|h\nabla\psi_{v,N}\|
+\|h\psi_{v,N}\nabla\chi_N\|\right)^2
=\frac9{4v}+o(1),\\
\int(2U+2U_I)\chi_N^2|\psi_{v,N}|^2
&\le84v^2.
\end{aligned}
\tag{18}
$$

After normalization, $\varphi_N=\chi_N\psi_{v,N}/\|\chi_N\psi_{v,N}\|$ is an actual scalar Dirichlet form vector on $\Omega_{J,N}$ with

$$
\boxed{q'_B[\varphi_N]\le E_N:=\frac{57}{4}+\epsilon_N,
\qquad \epsilon_N\longrightarrow0.}
\tag{19}
$$

It can also be approximated by smooth compactly supported form vectors without changing the estimate. All cutoffs are scalar and gauge invariant. They are used only to construct a variational trial for the scalar trace in (5), not a negative-energy state of the supersymmetric Hamiltonian or a physical source capture.

## An all-time positive rate for the envelope

The scalar spectral theorem and Jensen's inequality for the convex exponential give, for every $t>0$,

$$
\operatorname{Tr}e^{-tdH'_B}
\ge\langle\varphi_N,e^{-tdH'_B}\varphi_N\rangle
\ge e^{-tdq'_B[\varphi_N]}
\ge e^{-tdE_N}.
\tag{20}
$$

The same trial works for every time. Since $\mathcal C(L)\ge1$, the floor (8) now gives the complete bound

$$
\boxed{
\mathcal B_{N,t}(\Omega_{J,N})
\ge\exp\left\{d\left[8\log2-E_Nt+\frac{640}{9}t^3\right]\right\}
\qquad(t>0).
}
\tag{21}
$$

This includes the fluctuation prefactor of the actual accepted estimate. Optimizing the cubic expression is elementary:

$$
\begin{gathered}
t_N=\sqrt{\frac{3E_N}{640}},\qquad
\Gamma_N=8\log2-\frac23E_N\sqrt{\frac{3E_N}{640}},\\
\Gamma_N\longrightarrow
\Gamma_*=8\log2-\frac{19}{2}\sqrt{\frac{171}{2560}}>3.
\end{gathered}
\tag{22}
$$

Consequently, for all sufficiently large $N$, uniformly over every native time,

$$
\boxed{
\inf_{t>0}\mathcal B_{N,t}(\Omega_{J,N})\ge e^{3d}.}
\tag{23}
$$

The conclusion also holds for every Jensen or optimized positive-replica upper estimate built from (9). It is stronger than failure only in the small-time interval where the isolated block determinant gain is positive. It concerns one genuine adaptive channel; summing the finite channels cannot make this positive upper envelope smaller.

## Consequence and scope

The simultaneous block theorem genuinely avoids repeated Fock factors and retains the exact quartic killing, but its remaining positive integral cannot pay the combined full-Fock trace-norm floor and the stated fluctuation envelope on the canonical domains (11). A new comparison must change this combination: for example, retain correlations before the pointwise Fock norm, or prove a substantially sharper fluctuation estimate suited to the remaining path measure. A more accurate scalar evaluation of the same right side cannot overcome (23).

The result makes no claim that the original fermionic heat has a positive rate, that every actual source domain contains the trial region, or that the physical Gauss-restricted heat has the same floor as the unrestricted comparator. It introduces no instantaneous scalar replacement of the fermion evolution. The original spectral problem remains unresolved.

The exact own-unit entry was reread in full. A focused helper supplied the positive-replica variational identity and exact untilting interface; these derivations were read in full. The compact trial, native cutoff cost and all-time rate are new analytic calculations. No other research unit, forum, partner material, AGENTS2.md, external premise, numerical spectrum or unchanged certificate rerun was used. No old proof, metadata or commit was changed. All new conclusions await independent review.
