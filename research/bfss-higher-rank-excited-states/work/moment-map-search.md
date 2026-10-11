# Classical search with the full moment constraint

Date: 2026-10-12. Status: exact finite-dimensional reduction and an exploratory numerical search. This is not a quantum spectral result.

## Purpose

The previous [rotator search](variational-route.md) allowed four color matrices, one position direction in each rotating spatial plane. A general SU(3) configuration has nine spatial matrices and eight independent color coordinates. A failure in the four-matrix family could therefore miss a lower-energy shape with more nonzero singular values. The present calculation removes that restriction, and also imposes the full angular-momentum tensor and Gauss constraint instead of only four commuting angular components.

At angular momenta $(J,J,J,J)$ the SU(2)+1 classical comparator remains $9\,2^{-4/3}J^{4/3}$. Finding a classical configuration below it would motivate a new high-weight quantum variational construction. Its absence in a finite search cannot exclude that possibility.

## Exact momentum elimination

Use the problem's orthonormal Hermitian color basis, $\operatorname{Tr}(t_at_b)=\delta_{ab}$ and $[t_a,t_b]=if_{abc}t_c$. Write $X=(x_i^a)$ and $P=(p_i^a)$ as real $9\times8$ arrays. The classical Hamiltonian is

$$
H_{\mathrm{cl}}(X,P)=\frac12\sum_{i,a}(p_i^a)^2
+\frac14\sum_{i,j,c}\left(\sum_{a,b}f_{abc}x_i^a x_j^b\right)^2.
$$

Prescribe the complete angular two-form $L_{2a-1,2a}=\ell_a$ for $a=1,\ldots,4$, with all other independent entries zero. The moment constraints are

$$
L_{ij}=\sum_a(x_i^a p_j^a-x_j^a p_i^a),
\qquad
G_c=\sum_{i,a,b}f_{abc}x_i^a p_i^b=0.
$$

For fixed $X$, these are 44 linear equations on 72 momentum coefficients. Let $M_X$ be their matrix and $b=(L,0)$ their prescribed value. A solution exists exactly when $b\in\operatorname{Ran}M_X$. The minimum kinetic energy is

$$
T_L(X)=\frac12b^t(M_XM_X^t)^+b,
\qquad
P_*(X)=M_X^t(M_XM_X^t)^+b,
$$

where $+$ denotes the Moore–Penrose inverse. This follows by orthogonally decomposing any admissible momentum into the minimum-norm solution and the null space of $M_X$. The reduction therefore loses no classical momentum configuration at the prescribed full moment value. It is valid on every feasible rank stratum, although its differential formula below is used only while the rank is locally constant.

The script computes an SVD of $M_X$ rather than squaring its condition number. It discards singular values below $10^{-11}$ of the largest and rejects a trial if the resulting moment residual exceeds $10^{-6}$. All retained search outputs have residual below $9\times10^{-15}$.

Let $V(X)$ be the displayed quartic potential. Uniform scale is eliminated analytically:

$$
T_L(tX)=t^{-2}T_L(X),\qquad V(tX)=t^4V(X),
\qquad t_*^6=\frac{T_L(X)}{2V(X)}.
$$

The scale-minimized objective is

$$
\mathcal E_L(X)=3\,2^{-2/3}T_L(X)^{2/3}V(X)^{1/3}.
$$

This is invariant under rescaling of $X$. Its kinetic and potential contributions obey $T_*=2V_*$, which is simply the stationary uniform-scale equation, not a quantum virial assertion.

## Gradient and diagnostic

Put $\eta=(M_XM_X^t)^+b$. Differentiation on a constant-rank feasible stratum gives

$$
\delta T_L=-\eta^t(\delta M_X)P_*.
$$

For $C_{ijc}=f_{abc}x_i^a x_j^b$,

$$
\frac{\partial V}{\partial x_i^a}
=\sum_{j,b,c}C_{ijc}f_{abc}x_j^b.
$$

The envelope theorem then gives $\nabla\mathcal E_L=t_*^{-2}\nabla T_L+t_*^4\nabla V$. This analytic gradient is used by L-BFGS-B. The script checks it against a centered directional finite difference at a full-rank random configuration. The retained run gave $-1.2627582316256314$ analytically and $-1.2627582319346686$ by finite differences.

A separate normalization diagnostic embeds three orthonormal SU(2) generators and their commuting U(1) generator in four odd spatial coordinates, with position norms $(3,1,1,1)$. Its kinetic minimum is $\frac12(1/9+3)$ and potential is $3$ for unit angular charges. The computed scale-minimized energy is $3.659305710022972$, agreeing with this explicit formula, with moment residual $3.85\times10^{-16}$.

These diagnostics validate the implemented classical objective and derivative at the checked inputs. They do not establish global optimization or any quantum eigenvalue statement.

## Computation

The retained run uses seed 6902, eight generic full-coordinate starts, and at most 1200 iterations per start. NumPy is 2.5.4 and SciPy is 1.18.1. The exact command is

```sh
uv run --with numpy==2.5.4 --with scipy==1.18.1 python research/bfss-higher-rank-excited-states/work/moment_map_probe.py --starts 8 --maxiter 1200 > research/bfss-higher-rank-excited-states/work/moment-map-result.jsonl
```

The source is [moment_map_probe.py](moment_map_probe.py), and the retained [JSONL output](moment-map-result.jsonl) includes every final coordinate and momentum array, moment residual, singular value, optimizer status, gradient norm, and initial diagnostic. There is no discarded successful lower-energy run.

| Quantity | Observed value |
| --- | ---: |
| Charge tuple | $(1,1,1,1)$ |
| Number of starts | $8$ |
| Least retained energy | $3.7797675958348114$ |
| Greatest retained energy | $3.7807646478329016$ |
| Previous four-plane finite minimum | Approximately $3.779763149685$ |
| SU(2)+1 escape comparator | $3.571652366928449$ |
| Maximum retained moment residual | Less than $9\times10^{-15}$ |

Every run approached a configuration with four singular values near $0.891$ and four much smaller singular values. The extra position directions therefore contracted toward the earlier four-plane family in these runs. Five searches hit their iteration limit. Three returned a relative-objective convergence flag, but their final gradient norms were between $0.03$ and $0.28$, so those flags are not treated as evidence of stationary convergence. Near the limiting rank-four configuration, the moment matrix becomes ill-conditioned and the quotient objective need not have a smooth full-rank extension.

The exact SU(2)+U(1) frame already gives a lower escape path: take its commuting radius to infinity while holding the internal SU(2) radii fixed and optimize the common scale. The free orbital kinetic term vanishes and the energy tends to $9\,2^{-4/3}$. Thus the observed finite configuration cannot be the global classical minimum. The numerical result is that eight full-coordinate starts did not expose a different finite shape with a favorable margin, not that the global minimum has been proved to equal the channel value.

## Consequence

The previous restricted ansatz was a real limitation; the exact moment-map reduction provides a way to remove it. The present broader computation supplies additional negative evidence for equal-four-weight classical binding, while retaining its singular-rank and local-search limitations. Repeating the same random scan without a new geometric candidate would have low information value.

A positive quantum conclusion would still require constructing states in an actual Spin(9) or superspin type, controlling quantum and fermionic terms, proving the full exterior threshold, and obtaining a strict variational margin. None of those requirements is replaced by this classical computation. The assertion of the research task remains unchanged and unresolved.
