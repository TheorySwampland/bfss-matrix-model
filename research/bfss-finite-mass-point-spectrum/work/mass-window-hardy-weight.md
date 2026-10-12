# Hardy weight in the massive window

## Result

The full low-window inverse-radius estimate gives a stronger Hardy inequality after restriction to a positive massive band. For fixed $0<a<b$, its coefficient grows as $N^{2/3}$, although the Hardy coefficient on the entire ground-state complement is bounded above independently of rank. This supplies a useful quantitative criterion for an actual Euler commutator; it does not construct that commutator or exclude an atom by itself.

A second result concerns the exact product of physical children and their free centers. Keeping every child point and continuous spectral sector, a product observation with center radius $R$ and each child radius at most $R/(8\sqrt N)$ has exponentially small norm on the massive low window when $R\le\kappa_bN^{21/22}$. This is a theorem for the product channel. Its use in the physical forest requires a comparison with rank bounds and an appropriately small radius floor, neither of which is supplied here.

Finally, the full low continuum admits packets with local residence time proportional to $L^2$. Therefore a uniform replacement of that cost by $L/|q|$ cannot follow from a low-energy filter and point-spectrum removal alone. A component selected by its total energy can still sit at a proper positive threshold.

These are new twenty-fifth-batch deductions from [the full low spectral-window bound](low-window-radial-bound.md), [the reduced Hardy calculation](reduced-hardy-form.md), and the exact canonical product structure. They are pending independent review. All physical spectral projections below act on the full physical Hilbert space, without a Spin(9) or parity restriction.

## Actual band inequality

Write

$$
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},\qquad
\lambda_-={a\over2N},\qquad \lambda_+={b\over2N},\qquad
P_N=\mathbf1_{[\lambda_-,\lambda_+]}(H_N).
\tag{1}
$$

For each fixed $p>0$, the accepted whole-window estimate gives, for sufficiently large $N$,

$$
B_{N,p}:=\|r^{-p/2}P_N\|
\le C_{b,p}^{1/2}\mathfrak s_N^{-p/2}.
\tag{2}
$$

Because $H_N^{-1/2}P_N$ has norm at most $\lambda_-^{-1/2}$ and its range remains in $\operatorname{Ran}P_N$,

$$
\boxed{\quad
\|r^{-p/2}P_NH_N^{-1/2}\|^2
\le {2N\over a}C_{b,p}\mathfrak s_N^{-p}
=O_{a,b,p}(N^{1-5p/6}).
\quad}
\tag{3}
$$

Here $P_NH_N^{-1/2}$ means the bounded spectral multiplier $\mathbf1_{[\lambda_-,\lambda_+]}(H_N)H_N^{-1/2}$. No unbounded inverse is applied at zero. In particular every $u\in\operatorname{Ran}P_N$ satisfies

$$
\boxed{\quad
q_H[u]\ge c_{a,b}N^{2/3}\|r^{-1}u\|^2.
\quad}
\tag{4}
$$

This does not conflict with the rank-independent upper bound $49/8$ for the full reduced Hardy coefficient: the almost extremal channel packets for that coefficient can have arbitrarily small energy and are not confined to (1). The lower endpoint $a>0$ is essential to (3).

The ground state is preserved in the required sense: $P_NP_0=0$ exactly. For any fixed real physical charge $Q$ with $Q^2=H_N$, the spectral band is also invariant under $Q$. Thus (2) applies to both $u$ and $Qu$, without commuting the radial multiplier through $P_N$ and without assuming that $u$ is an eigenvector.

There is an interior refinement. Fix $c<c_*$, with $c_*$ from the whole-window barrier, and let $r_0=c\mathfrak s_N$. Its small-ball estimate has the form

$$
\|\mathbf1_{\{r\le t\}}\psi\|^2
\le A_N(t/r_0)^{\gamma_N},\qquad 0<t\le r_0,
\quad \|\psi\|=1,
\quad \psi\in\operatorname{Ran}\mathbf1_{[0,\lambda_+]}(H_N),
\tag{5}
$$

where $\gamma_N\asymp N^2$ and $A_N\le\exp\{-\alpha N^2+O_b(N^{1/3}+\log N)\}$ for fixed $\alpha>0$. Integrating the inner part of the radial probability measure gives

$$
\boxed{\quad
\|\mathbf1_{\{r\le r_0\}}r^{-p/2}P_N\|^2
\le r_0^{-p}A_N{\gamma_N\over\gamma_N-p},
\qquad p<\gamma_N.
\quad}
\tag{6}
$$

Consequently a polynomial rank loss in an interior weighted form is negligible. This statement concerns an actual weighted form or operator row once established; it does not identify any formal channel error with such a form.

## Euler current criterion

Suppose an actual self-adjoint observable $A_N$ has a legitimate physical charge commutator form on the band,

$$
c_Q(A_N)[x,y]
=\langle x,Qy\rangle+\mathfrak r_N[x,y],
\qquad x,y\in\operatorname{Ran}P_N,
\tag{7}
$$

and suppose its corresponding Hamiltonian form satisfies the product identity

$$
c_H(A_N)[u,u]
=c_Q(A_N)[Qu,u]+c_Q(A_N)[u,Qu].
\tag{8}
$$

The hypotheses include the relevant physical domain and approximation statements. Formula (8) is not inferred solely from a channel calculation.

First assume the symmetric weighted estimate

$$
|\mathfrak r_N[x,y]|
\le K_N\|r^{-p/2}x\|\,\|r^{-p/2}y\|.
\tag{9}
$$

Equation (3) immediately gives the two-charge bound

$$
|\mathfrak r_N[x,y]|
\le C_{a,b,p}K_NN^{1-5p/6}\|Qx\|\,\|Qy\|.
\tag{10}
$$

For the actual Hamiltonian current one should use band invariance once more, instead of only inserting (10). Equations (2), (7), and (8) imply

$$
\begin{aligned}
|c_H(A_N)[u,u]-2q_H[u]|
&\le 2K_N B_{N,p}^2\|Qu\|\,\|u\|\\
&\le 2K_N B_{N,p}^2\lambda_-^{-1/2}q_H[u]\\
&\le C_{a,b,p}K_NN^{1/2-5p/6}q_H[u].
\end{aligned}
\tag{11}
$$

Thus a remainder of the form (9) with $p=1$ is perturbative in this current if $K_N=o(N^{1/3})$. For $p=2$ the sufficient condition is $K_N=o(N^{7/6})$. A bounded coefficient at the borderline exponent would instead require its actual numerical constant to be smaller than the main current coefficient.

The same estimates follow from an actual one-sided row $R_N$ representing the remainder, provided

$$
\|r^pR_NP_N\|\le K_N.
\tag{12}
$$

Indeed $|\langle x,R_Ny\rangle|\le K_N\|r^{-p}x\|\|y\|\le C_{b,2p}^{1/2}K_N\mathfrak s_N^{-p}\|x\|\|y\|$, and the preceding band argument applies. This uses the inverse moment with exponent $2p$; it does not manufacture a balanced estimate from a one-sided operator norm.

A useful different hypothesis retains one charge in the remainder:

$$
\mathfrak r_N[x,y]
=\langle r^{-p/2}x,L_NQy\rangle
+\langle Qx,\widetilde L_Nr^{-p/2}y\rangle,
\qquad \|L_N\|+\|\widetilde L_N\|\le\ell_N.
\tag{13}
$$

Then

$$
|\mathfrak r_N[x,y]|
\le C_{a,b,p}\ell_N N^{1/2-5p/12}\|Qx\|\,\|Qy\|,
\tag{14}
$$

while $\|Q^2u\|\le\lambda_+^{1/2}\|Qu\|$ gives the stronger current estimate

$$
\boxed{\quad
|c_H(A_N)[u,u]-2q_H[u]|
\le C_{a,b,p}\ell_NN^{-5p/12}q_H[u].
\quad}
\tag{15}
$$

For a single inverse-radius factor, namely $p=2$ in (13), the sufficient condition is $\ell_N=o(N^{5/6})$.

The argument also applies to a different closed multiplier $W_N$. If $\|W_NP_N\|\le\beta_N$, replace $B_{N,p}$ by $\beta_N$ throughout: a balanced remainder has current error at most $2K_N\beta_N^2\lambda_-^{-1/2}q_H[u]$, and a remainder with one multiplier and one charge has error at most $C_{a,b}\ell_N\beta_Nq_H[u]$. Thus an anisotropic inverse-weight estimate can be inserted without reducing it to a radial one.

If the observable also satisfies the actual eigenvector virial theorem, a strictly positive right-hand lower bound in (11) or (15) excludes an eigenvector in the band. Establishing that observable and its weighted remainder remains a separate task. In particular an already proved critical comparison row is not automatically the Euler defect in (7).

## Band inverse at zero

The same estimate has a bounded inverse formulation:

$$
\boxed{\quad
\|r^{-p/2}P_NH_N^{-1}P_Nr^{-p/2}\|
\le C_{a,b,p}N^{1-5p/6}.
\quad}
\tag{16}
$$

The operator denotes the positive bounded extension obtained by composing the weighted half-inverse with its adjoint. For a scalar cutoff $|\chi_L|\le1$ supported in $r\le L$,

$$
\|\chi_LP_NH_N^{-1}P_N\chi_L\|
\le\min\left\{{2N\over a},\ C_{a,b}L^2N^{-2/3}\right\}.
\tag{17}
$$

At $L\asymp\mathfrak s_N$, the second bound is still of order $N$. Its product with a massive energy of order $N^{-1}$ is only of order one. Neither (16) nor (17) estimates a resolvent on the band itself or supplies an observation-time bound.

## Canonical center estimate

Fix a partition $n_1+\cdots+n_\ell=N$ into positive integers. On its exact canonical product space let

$$
H_\pi=\sum_{j=1}^{\ell}H_{n_j}+K_c,
\qquad K_c=-\tfrac12\Delta_c,
\qquad c\in\mathbb R^d,
\qquad d=9(\ell-1).
\tag{18}
$$

Each child operator is nonnegative. The rank-one factor has zero internal radius and the trivial zero Hamiltonian. Finite-dimensional fermion factors and the physical child constraints do not change the center inequalities below. Restricting to a permutation-symmetric reducing subspace can only reduce their operator norms.

Write $\Pi_{\pi,E}=\mathbf1_{[0,E]}(H_\pi)$. For $\ell\ge2$, the Hilbert-valued Hardy inequality gives

$$
\|\mathbf1_{\{|c|\le L\}}\Pi_{\pi,E}\|^2
\le\min\left\{1,{8EL^2\over(d-2)^2}\right\}.
\tag{19}
$$

A stronger bound follows directly from the free-center spectral projection. Positivity and commutation imply $\Pi_{\pi,E}\le\mathbf1_{[0,E]}(K_c)$. The Hilbert--Schmidt norm of the scalar center operator therefore gives

$$
\boxed{\quad
\|\mathbf1_{\{|c|\le L\}}\Pi_{\pi,E}\|^2
\le\min\left\{1,
{(L\sqrt{2E}/2)^d\over\Gamma(d/2+1)^2}\right\}
\le\min\left\{1,{1\over\pi d}
\left({eL\sqrt{2E}\over d}\right)^d\right\}.
\quad}
\tag{20}
$$

The first fraction is exactly $\operatorname{vol}(B_L)\operatorname{vol}(B_{\sqrt{2E}})/(2\pi)^d$. Its use does not require a finite-dimensional child Hilbert space: the operator norm of the scalar center operator is unchanged by tensoring with the child identity. The Hilbert--Schmidt calculation is made only in the center factor.

There is also a forced-equation version. If $T_\pi^2=H_\pi$ and $(T_\pi-q)\eta=f$ in the actual canonical charge domain, then

$$
\|\mathbf1_{\{|c|\le L\}}\eta\|
\le {\sqrt8 L\over d-2}
\bigl(|q|\,\|\eta\|+\|f\|\bigr).
\tag{21}
$$

This uses only $\|\nabla_c\eta\|\le\sqrt2\|T_\pi\eta\|$ and Hardy. Applied to an extracted physical coefficient, it retains its complete extraction source. It does not remove the lower radius needed to justify that source equation. The available free dimension is $9(\ell-1)$, rather than the ambient matrix dimension $9(N^2-1)$.

## Product capacity bound

For $R,L>0$, define the simultaneous product observation

$$
\Gamma_{\pi;R,L}
=\mathbf1_{\{|c|\le R\}}
\prod_{j=1}^{\ell}\mathbf1_{\{r_j\le L\}},
\qquad E_N={b\over2N}.
\tag{22}
$$

All factors in (22) are coordinate multipliers. No child spectral sector is removed. Since $E_N\le b/(2n_j)$, the physical whole-window small-ball estimate applies to each projected child. In particular, for every fixed $c_b<c_*$ there are constants $a_b>0$ and $n_b$ such that

$$
\|\mathbf1_{\{r_j\le L\}}\mathbf1_{[0,E_N]}(H_{n_j})\|^2
\le e^{-a_bn_j^2}
\quad\text{if }n_j\ge n_b\text{ and }L\le c_b\mathfrak s_{n_j}.
\tag{23}
$$

Here the constants are independent of $N\ge n_j$. The child bound follows by inclusion in its own window $[0,b/(2n_j)]$; hence neither an eigenvector hypothesis nor a selected ground state is used.

Choose a constant $A_b$ so that $n\ge A_bL^{6/5}$ and $n\ge n_b$ imply $L\le c_b\mathfrak s_n$. The following dichotomy is exact:

* If some child has $n_j>\max\{n_b,A_bL^{6/5}\}$, its factor alone makes $\|\Gamma_{\pi;R,L}\Pi_{\pi,E_N}\|^2$ exponentially small in $n_j^2$ by (23).
* Otherwise every child has size at most $\max\{n_b,A_bL^{6/5}\}$, so $\ell\ge N/\max\{n_b,A_bL^{6/5}\}$. The large free-center dimension can then be inserted into (20).

For the first assertion, $\Pi_{\pi,E_N}\le\mathbf1_{[0,E_N]}(H_{n_j})$, and the remaining coordinate cutoffs commute with the selected child cutoff and are contractions. The same argument applies to the center factor. No product of separate probabilities is asserted.

Set

$$
R_N=\kappa N^{21/22},\qquad
L_N={R_N\over8\sqrt N}={\kappa\over8}N^{5/11}.
\tag{24}
$$

For fixed $\kappa>0$ and sufficiently large $N$, a large child in the first case has size at least a constant times $\kappa^{6/5}N^{6/11}$, giving a bound $\exp\{-c_{b,\kappa}N^{12/11}\}$. In the second case,

$$
d\ge c_b\kappa^{-6/5}N^{5/11},
\qquad
{eR_N\sqrt{2E_N}\over d}
\le C_b\kappa^{11/5}.
\tag{25}
$$

Choose a fixed $\kappa_b>0$ so small that the last upper bound is at most $1/2$. Equation (20) then proves, uniformly over all partitions with at least two blocks,

$$
\boxed{\quad
\left\|\Gamma_{\pi;R,R/(8\sqrt N)}
\mathbf1_{[0,b/(2N)]}(H_\pi)\right\|^2
\le\exp\{-c_bN^{5/11}\},
\qquad 0<R\le\kappa_bN^{21/22}.
\quad}
\tag{26}
$$

The extension from $R_N$ to smaller $R$ is monotonicity of the simultaneous coordinate observation. A one-block product, if included formally, is covered by its child bound. The supremum of (26) is also the bound on the orthogonal direct sum over partitions, so no number-of-partitions factor appears there. The physical forest is not assumed to be that orthogonal direct sum.

For a fixed $\varepsilon>0$, the same reasoning in a less sharp form gives a useful necessary capacity condition:

$$
\boxed{\quad
\|\Gamma_{\pi;R,L}\Pi_{\pi,E_N}\|^2\ge\varepsilon
\quad\Longrightarrow\quad
N\le C_{b,\varepsilon}
\left(1+{R\over\sqrt N}\right)(1+L^{6/5}).
\quad}
\tag{27}
$$

Indeed (23) bounds each child size by $C_{b,\varepsilon}(1+L^{6/5})$, and (19) bounds the block count by $C_{b,\varepsilon}(1+R/\sqrt N)$. For $L=R/(8\sqrt N)$, solving the large-scale version of (27) yields the exponent $21/22$ in (24).

The actual adaptive geometry instead uses

$$
L_{\rm eff}(R)=\sqrt{R_0(N)^2+R^2/(64N)}.
\tag{28}
$$

Equation (27) remains a valid product statement with $L=L_{\rm eff}(R)$. The stronger conclusion (26) would require the floor to satisfy $R_0(N)\lesssim R_N/\sqrt N$, in addition to a physical-to-product low-energy comparison with controlled errors. The currently accepted common floor $R_0(N)\ge C N^{27/2}$ fails this requirement. Thus (26) is not an improved physical radial barrier or a proof of a physical spectral gap.

## Threshold residence obstruction

Consider first the free operator $K=-\Delta/2$ on $\mathbb R^9$, with no point spectrum. Let $G_q=g(K/q^2)$, where $g=1$ on a fixed interval $[0,b_0]$ with $b_0>0$. Choose a normalized Schwartz function $f$ with compact Fourier support and nonzero mass in a fixed ball, and set

$$
f_L(x)=L^{-9/2}f(x/L),\qquad \chi_L(x)=\chi(x/L).
\tag{29}
$$

If $|q|L$ is sufficiently large, then $G_qf_L=f_L$. Schrödinger scaling gives

$$
\int_0^\infty
\|\chi_Le^{-itK}G_qf_L\|^2\,dt
=L^2\int_0^\infty\|\chi e^{-isK}f\|^2\,ds
\ge c_fL^2.
\tag{30}
$$

Only a sufficiently short fixed interval in $s$ is needed for the final positive lower bound. Therefore an observation bound of the form

$$
\int_0^\infty\|\chi_Le^{-itK}G_qv\|^2\,dt
\le\gamma_N{L\over|q|}\|v\|^2
\tag{31}
$$

forces $\gamma_N\ge c_f|q|L$. It cannot hold uniformly over unbounded $L$ at a fixed nonzero $q$. At the natural massive scales $|q|\asymp N^{-1/2}$ and $L\asymp N^{5/6}$, it already forces $\gamma_N\gtrsim N^{1/3}$.

Removing a ground atom does not alter this countermodel: take the direct sum of a one-dimensional zero state and $K$, and then remove that zero state. A proper positive threshold is equally relevant. For $\nu+K$, a filter that is nonzero at $\nu$ includes packets with excess energy $O(L^{-2})$ and again has the cost (30). The phase $e^{-it\nu}$ does not affect the observation. Consequently even a filter separated from zero total energy need not impose a positive center velocity. These are exact canonical obstructions; no general-rank BFSS scattering lower bound is asserted here.

There is a useful conditional way to select a component without paying for their number. For commuting nonnegative components of $H_\pi$, let real joint spectral multipliers $\gamma_j$ satisfy $\sum_j\gamma_j^2=P$ on a chosen band and commute with $H_\pi$. If actual bounded nonnegative observables $A_j$ obey $c_{H_\pi}(A_j)=B_j^*B_j$ and $\|A_j\|\le S_j$, then

$$
A=\sum_j\gamma_jA_j\gamma_j,
\qquad
c_{H_\pi}(A)=\sum_j\gamma_jB_j^*B_j\gamma_j,
\qquad
0\le A\le(\max_jS_j)P.
\tag{32}
$$

The norm estimate uses the quadratic partition $\sum_j\gamma_j^2=P$ and has no component-count loss. Selecting a component with total energy at least a fixed fraction of $q^2$ is possible by a joint spectral partition, but it does not verify a velocity bound for that component: its energy may be stored at a positive child threshold. One still needs a relative-excess-energy estimate or a recursive treatment of its point sectors. Spatial localization after the nonlocal multipliers $\gamma_j$ also requires its own commutator control.

## Remaining physical step

The actual estimate (4) and the current criteria (11), (15) are ready for a proven physical Euler remainder. The product estimate (26) identifies a useful rank-sensitive geometric target while retaining the full child spectrum. Its missing physical ingredient is a low-energy channel comparison valid below the present forest floor. The residence calculation (30) rules out treating a full low child continuum as though every state had velocity comparable to $|q|$. None of these conclusions establishes a positive massive eigenstate or its exclusion without that additional physical input.
