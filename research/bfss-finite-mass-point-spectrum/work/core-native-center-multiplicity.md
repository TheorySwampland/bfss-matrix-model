# Center multiplicity in the native spectral limit

## Result and accepted input

The fixed-rank comparison spectrum in [the native threshold limit](core-frequency-threshold-extension.md) can be made explicit, including equal-block permutations and both fermion parities. Under the accepted threshold-kernel input, its first positive level is

$$
\beta_9=\frac12 j_{7/2,1}^{\,2},
\qquad M_0(q)=128(q-1),
\tag{1}
$$

where $j_{\nu,n}$ is the $n$th positive zero of $J_\nu$. The next distinct positive level is $\beta_{11}=j_{9/2,1}^2/2$, with multiplicity $9M_0(q)$. In particular, for each fixed rank,

$$
\boxed{
\lim_{R\to\infty}R^2\lambda_{256}\!\left(H_q^D(B_R)\right)
=\begin{cases}
\beta_{11},&q=2,\\
\beta_9,&q\ge3.
\end{cases}}
\tag{2}
$$

This result concerns the actual native Dirichlet operator, retaining its entire physical fermion module. It identifies a limitation of a dimension-only application of the [256-state core criterion](core-separation.md): a finite fixed-rank count need not be below 256. It does not give an estimate uniform in growing rank or establish any positive point eigenvalue.

The extra accepted input here is `thm:main` of [the threshold introduction](../input/openai/threshold-bound-state/sections/01-introduction.tex): each finite-rank relative kernel is one-dimensional, an even Spin(9) singlet in the specified exterior grading. Set $\mathcal K_1=\mathbb C$ in even degree. This manuscript is an explicitly usable secondary input under [the input register](../input/README.md), at source commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, dated September 24, 2026. Its proof is not independently audited here. The general comparison theorem itself did not require this value of the kernel dimension.

The permutation action is the natural center exterior action and the graded permutation of internal kernels in `def:profile-space` of [the accepted lift section](../input/openai/threshold-bound-state/sections/05-lifts.tex). The fast-line convention is the even equivariant vacuum in [the fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). No extra permutation character or orbit-volume multiplicity is inserted. The following sixty-second-batch derivation is new and pending independent review; it uses no new external source or numerical computation.

## Character of the comparison fiber

Fix an unordered partition $C=(n_1,\ldots,n_k)$ of $q$, with $k\ge2$. Its real center space per spatial coordinate is

$$
W_C=\left\{c\in\mathbb R^k:\sum_\alpha n_\alpha c_\alpha=0\right\},
\qquad |c|_C^2=\sum_\alpha n_\alpha c_\alpha^2.
\tag{3}
$$

Let $G_C=\prod_n S_{m_n}$ permute equal-sized blocks, where $m_n$ is the number of parts equal to $n$. These permutations are orthogonal for (3). The complete center boson space is $\mathbb R^9\otimes W_C$, of dimension $d_C=9(k-1)$, and its center Clifford module can be written

$$
\mathcal F_C=\Lambda\!\left(\mathbb C^8\otimes W_{C,\mathbb C}\right).
\tag{4}
$$

The tensor product of the accepted internal kernel lines contributes the trivial even representation. If $\rho_C(\sigma)$ denotes the action on $W_C$, the exterior-algebra trace identity therefore gives

$$
\begin{aligned}
\chi_C(\sigma)&=\operatorname{Tr}_{\mathcal F_C}\sigma
=\det_{W_C}(I+\rho_C(\sigma))^8,\\
\widetilde\chi_C(\sigma)&=\operatorname{Tr}_{\mathcal F_C}((-1)^F\sigma)
=\det_{W_C}(I-\rho_C(\sigma))^8.
\end{aligned}
\tag{5}
$$

These follow by diagonalizing the complexified orthogonal action: each exterior generator contributes $1+z$ to the ordinary trace and $1-z$ to the supertrace. The chosen polarization has eight copies of each center eigenvalue. The internal kernels and the fast vacuum have even parity, so (5) is also the parity inherited by the physical profile.

Let $\mathcal Y_\ell^C$ be the complex space of degree-$\ell$ spherical harmonics on $\mathbb R^9\otimes W_C$. Polynomial decomposition into harmonic polynomials times powers of the invariant radius gives

$$
\sum_{\ell\ge0}\operatorname{Tr}_{\mathcal Y_\ell^C}(\sigma)t^\ell
=\frac{1-t^2}{\det_{W_C}(I-t\rho_C(\sigma))^9}
=:\mathcal H_{C,\sigma}(t).
\tag{6}
$$

Indeed the generating function of symmetric polynomial powers is the reciprocal determinant, and multiplication by $|c|^2$ removes one copy shifted by two degrees. The use of the dual representation for polynomials gives the same determinant because the eigenvalues of these real permutation representations are invariant under inversion.

Taking the finite-group invariant projection gives the exact angular multiplicities

$$
\boxed{
\begin{aligned}
m_{C,\ell}
&=\frac1{|G_C|}\sum_{\sigma\in G_C}
\chi_C(\sigma)[t^\ell]\mathcal H_{C,\sigma}(t),\\
m_{C,\ell}^{\pm}
&=\frac1{2|G_C|}\sum_{\sigma\in G_C}
\bigl(\chi_C(\sigma)\pm\widetilde\chi_C(\sigma)\bigr)
[t^\ell]\mathcal H_{C,\sigma}(t).
\end{aligned}}
\tag{7}
$$

The superscripts $+$ and $-$ mean even and odd fermion parity. These numbers are nonnegative integers because they are dimensions of actual invariant subspaces. The quotient normalization of the flat measure affects norms, not these dimensions. All Spin(9) types are retained; (7) does not select a rotation representation.

There is a useful cycle form of (5)--(7). If $\sigma$ has cycle lengths $L_1,\ldots,L_c$ on the $k$ blocks, the weighted constant direction is its invariant complement to $W_C$. Hence

$$
\det_{W_C}(I-t\rho_C(\sigma))
=\frac{\prod_{a=1}^c(1-t^{L_a})}{1-t},
\qquad
\chi_C(\sigma)=
\begin{cases}
2^{8(c-1)},&\text{all }L_a\text{ odd},\\
0,&\text{some }L_a\text{ even}.
\end{cases}
\tag{8}
$$

Also $\widetilde\chi_C(\sigma)=0$ if $c>1$, whereas a single $k$-cycle has $\widetilde\chi_C(\sigma)=k^8$. Such a cycle belongs to $G_C$ only when all blocks are equal. Thus the entire signed angular multiplicity has the closed form

$$
\boxed{
\sum_{\ell\ge0}(m_{C,\ell}^+-m_{C,\ell}^-)t^\ell
=\begin{cases}
\displaystyle k^7\frac{(1-t^2)(1-t)^9}{(1-t^k)^9},
& C=(n,\ldots,n),\\[6pt]
0,&\text{otherwise}.
\end{cases}}
\tag{9}
$$

The factor $k^7$ uses the $(k-1)!$ single cycles among $k!$ permutations. This is a finite-dimensional angular character calculation; it is not an index assertion about the noncompact Hamiltonian.

## Radial spectrum and native parity

On the unit ball of dimension $d=d_C$, separation of variables for $-\Delta/2$ gives, in degree $\ell$, the regular radial solution

$$
u_{\ell}(r)=r^{-(d-2)/2}J_{\ell+(d-2)/2}(\sqrt{2E}\,r).
\tag{10}
$$

This follows by inserting a degree-$\ell$ spherical harmonic with eigenvalue $\ell(\ell+d-2)$ into the radial Laplacian. Regularity at zero selects $J$, and the Dirichlet boundary at $r=1$ selects its positive zeros. Each radial level has multiplicity (7). Consequently the comparison counts, including the one even kernel line, are

$$
\boxed{
\begin{aligned}
\mathcal N_q(L)
&=1+\sum_{C\text{ proper}}\sum_{\ell\ge0}\sum_{n\ge1}
m_{C,\ell}\,\mathbf1_{\{j_{d_C/2-1+\ell,n}^{\,2}/2\le L\}},\\
\mathcal N_q^\pm(L)
&=\mathbf1_{\{\pm=+\}}+
\sum_{C\text{ proper}}\sum_{\ell\ge0}\sum_{n\ge1}
m_{C,\ell}^{\pm}\,\mathbf1_{\{j_{d_C/2-1+\ell,n}^{\,2}/2\le L\}}.
\end{aligned}}
\tag{11}
$$

These formulas are for $L\ge0$. Each sum at fixed $L$ is finite. The fixed-rank limit already proved in the preceding note identifies (11) as the eventual native count whenever $L$ is not a comparison eigenvalue.

The same conclusion holds separately in both fermion parities. The physical Hamiltonian, zero extension, radial dilation, and scalar localizers commute with parity. The accepted profile maps intertwine parity by the even fast-line convention and the graded internal product. Full polarized exhaustion therefore restricts to either sector. For the reverse bound, parity-project an accepted recovery lift: its leading profile has the requested parity, its norm convergence is retained, and the charge output is projected into the opposite parity. The charge form and the finite-family Gram estimates are consequently unchanged. Applying the existing min--max argument within each sector yields

$$
\mathcal N_q^\pm(L-)\le
\operatorname{Tr}1_{[0,L/R^2]}(H_q^D(B_R)|_{F_\pm})
\le\mathcal N_q^\pm(L)
\quad\text{eventually as }R\to\infty.
\tag{12}
$$

In particular there is eventual equality off the discrete comparison spectrum. This argument does not require a charge to preserve a Dirichlet operator domain; the charge changes parity in the common physical form realization.

## The first two positive levels

The smallest-dimensional proper stratum is a binary partition, with $d_C=9$. For unequal binary blocks, the permutation group is trivial and the center Clifford dimension is 256, split as 128 even and 128 odd states. Let

$$
h_9(\ell)=\binom{\ell+8}{8}-\binom{\ell+6}{8},
\tag{13}
$$

with binomial coefficients zero when the upper entry is smaller than eight. Its angular multiplicity is $256h_9(\ell)$, half in each fermion parity.

For the equal binary partition, the nontrivial permutation acts as $-I$ on the one-dimensional $W_C$. On the center exterior module it is $(-1)^F$, whereas on degree-$\ell$ harmonics it is $(-1)^\ell$. Equivariance therefore retains only fermion parity congruent to $\ell$ modulo two. Its total multiplicity is $128h_9(\ell)$. There are $\lfloor(q-1)/2\rfloor$ unequal binary partitions, and one equal partition if $q$ is even. If $e_q=\mathbf1_{\{q\text{ even}\}}$, summing them gives

$$
\begin{aligned}
M_\ell(q)&=128(q-1)h_9(\ell),\\
M_\ell^\pm(q)&=64\bigl(q-1\pm(-1)^\ell e_q\bigr)h_9(\ell).
\end{aligned}
\tag{14}
$$

For completeness the ordering of the first two distinct positive energies follows from the radial equation, with no numerical zero estimate. After multiplication by $r^{(d-1)/2}$, the radial form has the centrifugal coefficient $((d-1)(d-3)+4\ell(\ell+d-2))/(8r^2)$. Increasing its Bessel order strictly increases the first eigenvalue. Thus the binary $\ell=1$ ground energy lies strictly above the binary $\ell=0$ ground energy. It lies below the second binary $\ell=0$ radial level: the second radial $\ell=0$ eigenfunction has one interior zero and a negative interior minimum before its final zero at the boundary, while

$$
\frac{d}{dr}\bigl(r^{-\nu}J_\nu(kr)\bigr)
=-k r^{-\nu}J_{\nu+1}(kr).
\tag{15}
$$

Taking $k=j_{\nu,2}$ shows $j_{\nu+1,1}<j_{\nu,2}$. Every partition with three or more blocks has dimension at least eighteen, so its ground Bessel order is at least eight, strictly larger than the binary $\ell=1$ order $9/2$. These facts establish the asserted ordering.

Since $h_9(0)=1$ and $h_9(1)=9$, the first level has multiplicities

$$
M_0=128(q-1),\qquad
M_0^\pm=64(q-1\pm e_q),
\tag{16}
$$

and the second has

$$
M_1=9\cdot128(q-1),\qquad
M_1^\pm=9\cdot64(q-1\mp e_q).
\tag{17}
$$

If $\nu_{q,j}$ lists comparison eigenvalues with multiplicity, then

$$
\begin{aligned}
\nu_{q,1}&=0,\\
\nu_{q,j}&=\beta_9,
&&2\le j\le1+M_0,\\
\nu_{q,j}&=\beta_{11},
&&2+M_0\le j\le1+M_0+M_1.
\end{aligned}
\tag{18}
$$

The preceding native eigenvalue convergence now proves (2). For $q=2$, the zero level and first positive level account for only 129 states; the 256th state is in the second level. For $q\ge3$, the first positive level already contains at least 256 states.

## Implication for core counting

For every fixed $q$ and $\beta_9<L<\beta_{11}$, the precise eventual count is

$$
\boxed{
\operatorname{Tr}1_{[0,L/R^2]}(H_q^D(B_R))
=1+128(q-1)
\quad\text{for sufficiently large }R.
}
\tag{19}
$$

The corresponding even and odd counts are $1+M_0^+$ and $M_0^-$. At a comparison threshold itself only the two-sided bracket supplied by the native limit is asserted. The onset radius in (19) depends on $q$ and $L$.

These Dirichlet multiplicities need not be multiples of 256. The global positive point eigenspace carries the massive charge Clifford action, but the native Dirichlet spectral subspace does not carry that same invariant action. The parity restriction in (12) commutes with the Hamiltonian and introduces no such boundary invariance claim.

Equation (19) distinguishes a bounded comparison capacity from the strict capacity below 256 needed by the global positive-energy Clifford multiplicity criterion. Above the first threshold even a single fixed child can contribute that many comparison states. One must retain the actual observation, its energy threshold, the bulk factor, and any extra structure that reduces the image. The calculation supplies no rank-uniform onset, no ordinary terminal factorization by itself, and no construction or exclusion of the exact positive atoms required by #70.
