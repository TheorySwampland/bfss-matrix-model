# Quantitative point leakage and primitive mass descent

## Result and scope

The finite-moment Ward identity has a rank-explicit quantitative consequence. Let $E>0$ be an actual point energy of the canonical relative $SU(N)$ Hamiltonian, and let $\psi$ be a normalized eigenvector with finite half-position moment. Put

$$
D_N=9(N^2-1),\qquad
b_N=\sqrt{N(N-1)},\qquad
L_N=\left[\frac{N(N-1)(D_N-1)^2}{8}\right]^{1/3},
\qquad
\ell_\psi=\left\|M_\alpha\psi-\frac13Q_\alpha\psi\right\|^2.
\tag{1}
$$

The leakage is independent of $\alpha$. The new bounds are

$$
\boxed{
\left(\ell_\psi+\frac{4E}{9}\right)^2
\left(\ell_\psi+\frac E9\right)\ge L_N^3,
\qquad
\ell_\psi>L_N-\frac E3.
}
\tag{2}
$$

In particular, any finite-moment point sequence with $E_N=O(N^{-1})$ satisfies

$$
\boxed{
\liminf_{N\to\infty}\frac{\ell_{\psi_N}}{N^2}
\ge c_*:=\left(\frac{81}{8}\right)^{1/3},
\qquad
\frac{\|\mathbf1_{\{E_N\}}(h_N)M_\alpha\psi_N\|^2}
{\|M_\alpha\psi_N\|^2}=O(N^{-3}).
}
\tag{3}
$$

The norm in the numerator uses the full point eigenspace. Thus almost all quadratic-multiplier norm lies outside that eigenspace, with an explicit power of rank. This is a necessary large cancellation, not a contradiction.

At fixed rank, bounded-energy orthonormal finite-moment point sequences satisfy $\ell_{\psi_j}\to\infty$. Hence positive eigenvalues approaching zero, if present, require unbounded ordinary kinetic energy, bosonic potential energy, negative Yukawa expectation and expected radius. A uniform strictly positive leakage gap also holds at fixed rank on every bounded positive energy interval, without imposing a uniform moment bound.

Finally, exact threshold descent can be continued past finite-moment states. Every positive point energy is a sum of actual proper-threshold-irreducible point energies with total rank at most the parent rank. The entire eigenspace of each terminal atom has finite half moment and finite multiplicity. This strengthens the preceding descent to energies admitting only one finite-moment vector.

This is a seventy-second-batch forward derivation, pending independent review. The exact unit entry and input authority record were read in full. Accepted inputs are the [finite-moment Ward identity, separated virial and Yukawa bound](stopped-finite-moment-point.md), and the [exact threshold implication of half-moment failure](stopped-compact-retention.md). The new oscillator estimate is derived below directly from the canonical operator. No external literature, forum, partner unit or numerical calculation is used. The original finite-mass accumulation question remains open.

## Canonical bosonic form

On the ambient space $L^2(\mathbb R^{D_N};F_N)$, write

$$
K_I=-\frac12\Delta_{X_I},\qquad
K=\sum_{I=1}^9K_I,\qquad
V_{IJ}=\frac12\|[X_I,X_J]\|_{\rm HS}^2\quad(I<J),
\qquad V_B=\sum_{I<J}V_{IJ}.
\tag{4}
$$

The potential factor follows from the canonical term
$-\tfrac14\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2$: each unordered pair occurs twice, and the commutator of Hermitian matrices is anti-Hermitian. Define the nonnegative bosonic form

$$
H_B=K+V_B.
\tag{5}
$$

The estimates below are form inequalities involving kinetic energy and potential together. They are not pointwise lower bounds on $V_B$, which vanishes on commuting configurations. The fermion module is a finite-dimensional spectator throughout this argument. Gauge restriction preserves the inequalities.

For every scalar $a>0$, allocate the shared kinetic and potential terms by

$$
\mathscr H_I(a)
=\frac a8\sum_{J\ne I}K_J
 +\frac12\sum_{J\ne I}V_{IJ},
\qquad
\sum_{I=1}^9\mathscr H_I(a)=aK+V_B,
\tag{6}
$$

where $V_{JI}=V_{IJ}$. Each kinetic term is counted eight times with coefficient $a/8$, and each potential pair twice with coefficient $1/2$.

Fix $X_I$ as a parameter. Diagonalize it unitarily with real eigenvalues $\lambda_1,\ldots,\lambda_N$ satisfying $\sum_p\lambda_p=0$. For each $J\ne I$ and each unordered color pair $p<q$, use the two orthonormal Hermitian coordinate matrices

$$
\frac{E_{pq}+E_{qp}}{\sqrt2},\qquad
\frac{i(E_{pq}-E_{qp})}{\sqrt2}.
\tag{7}
$$

If their real coefficients in $X_J$ are $y,z$, their contribution to $\mathscr H_I(a)$ is exactly

$$
-\frac a{16}(\partial_y^2+\partial_z^2)
 +\frac{(\lambda_p-\lambda_q)^2}{4}(y^2+z^2).
\tag{8}
$$

Each one-dimensional oscillator $-A\partial_x^2+Bx^2$ has lower form bound $\sqrt{AB}$, as follows by completing the square in $\|\sqrt A\,\partial_xu+\sqrt B\,xu\|^2$. Thus the two real modes in (8) contribute $\sqrt a\,|\lambda_p-\lambda_q|/4$. There are eight values of $J\ne I$. The diagonal directions and every unused term are nonnegative, so

$$
\mathscr H_I(a)\ge
2\sqrt a\sum_{p<q}|\lambda_p-\lambda_q|.
\tag{9}
$$

No derivative of the diagonalizing transformation occurs: $\mathscr H_I(a)$ differentiates only the eight matrices $X_J$, while $X_I$ is a fixed parameter. Equivalently, this is a fiberwise orthogonal change of variables in those eight matrices. The inequality is valid also at repeated eigenvalues, where the corresponding oscillator lower bound is zero. Fubini first proves it on the compact form core, and form closure gives its stated domain.

## Traceless color gap

The sharp elementary color inequality needed in (9) is

$$
\sum_{p<q}|\lambda_p-\lambda_q|
\ge b_N\left(\sum_p\lambda_p^2\right)^{1/2},
\qquad \sum_p\lambda_p=0.
\tag{10}
$$

To prove it, order the eigenvalues increasingly and put $d_k=\lambda_{k+1}-\lambda_k\ge0$. Let $u_k$ have first $k$ entries $-(N-k)/N$ and remaining $N-k$ entries $k/N$. Then

$$
\lambda=\sum_{k=1}^{N-1}d_ku_k,\qquad
\|u_k\|=\sqrt{\frac{k(N-k)}N},\qquad
\sum_{p<q}(\lambda_q-\lambda_p)
=\sum_{k=1}^{N-1}d_k k(N-k).
\tag{11}
$$

Since $k(N-k)\ge N-1$,

$$
k(N-k)\ge b_N\|u_k\|.
\tag{12}
$$

Apply (12), then the triangle inequality for $\sum d_ku_k$, to obtain (10). Equality is attained by one exceptional eigenvalue and $N-1$ equal eigenvalues, so no stronger color coefficient is implicit here.

Summing (9) and using $\sum_I\|X_I\|_{\rm HS}\ge |X|$ gives the family of form bounds

$$
\boxed{aK+V_B\ge 2b_N\sqrt a\,r,\qquad r=|X|,\qquad a>0.}
\tag{13}
$$

At $a=1$ this is $H_B\ge2b_Nr$. Reserving half the kinetic energy and applying (13) with $a=1/2$ gives

$$
\boxed{H_B\ge\frac12K+\sqrt2\,b_Nr.}
\tag{14}
$$

Consequently the bosonic form unit ball has a bounded ordinary gradient and uniformly small $L^2$ tails outside a large ball. Rellich compactness on a ball and then the tail bound prove that $H_B$ has compact resolvent. This argument applies to the ambient finite-fermion space and to its physical gauge-invariant subspace.

## Optimized ordinary-energy inequality

For a normalized vector in the bosonic form domain, put

$$
k=\langle K\rangle,\qquad v=\langle V_B\rangle,\qquad
R=\langle r\rangle.
\tag{15}
$$

Equation (13) implies $R<\infty$ and
$ak+v\ge2b_N\sqrt a\,R$ for every $a>0$. The scalar quadratic in $\sqrt a$ is nonnegative on $(0,\infty)$; minimizing it yields

$$
kv\ge b_N^2R^2.
\tag{16}
$$

Here $k>0$ for a normalized $L^2$ vector. The already established radial uncertainty estimate, or directly integration of $\operatorname{div}(X/r)=(D_N-1)/r$ followed by Cauchy--Schwarz and Jensen, gives

$$
k\ge\frac{(D_N-1)^2}{8R^2}.
\tag{17}
$$

Multiplying (16) and (17) eliminates the radius:

$$
\boxed{k^2v\ge L_N^3.}
\tag{18}
$$

This is an ordinary bosonic form inequality. Supersymmetry is used only when inserting the point-state Ward identities in the next step. In particular, (18) does not imply a positive lower bound on the full supersymmetric Hamiltonian.

For reference, minimizing $k+v$ under (18) gives the explicit ordinary bosonic ground bound $H_B\ge3\,2^{-2/3}L_N$. The minimum in this scalar relaxation occurs at $k=2v$. This auxiliary bound is compatible with the supersymmetric zero threshold because it omits the Yukawa term.

## Quantitative Ward leakage

For the finite-half-moment point state, the accepted separated identities are

$$
k=\frac{4E}{9}+\ell_\psi,\qquad
v=\frac E9+\ell_\psi,\qquad
y:=\langle V_F\rangle=\frac{4E}{9}-2\ell_\psi,
\qquad
\ell_\psi>0.
\tag{19}
$$

These hold for every normalized finite-moment vector in the eigenspace, using its finite Clifford cyclic multiplet if needed. Substituting in (18) proves the first inequality in (2). The arithmetic mean of the three positive factors $k,k,v$ is

$$
\frac{2k+v}{3}=\ell_\psi+\frac E3.
\tag{20}
$$

Since $k-v=E/3>0$, the arithmetic-geometric mean inequality is strict. Therefore (18) gives the second inequality in (2), and also

$$
\boxed{k>L_N+\frac E9,\qquad
v>L_N-\frac{2E}{9}.}
\tag{21}
$$

The exact cubic in (2) is stronger than its linear consequence. If $16E^3<729L_N^3$, the cubic has a unique positive root as a function of $\ell$, and that root is an explicit positive lower bound. At higher energy the separate strict-leakage result remains applicable even when the displayed linear lower bound is negative.

The previous Yukawa estimate is $|y|\le\lambda_NR$, where $\lambda_N=4\sqrt{2N(N^2-1)}$. Equations (16) and (19) give the additional radius comparison

$$
\boxed{
\max\left\{0,\frac{2\ell_\psi-4E/9}{\lambda_N}\right\}
\le R\le
\frac{\sqrt{(\ell_\psi+4E/9)(\ell_\psi+E/9)}}{b_N}.
}
\tag{22}
$$

Both bounds involve the actual expectation $R$, not a channel radius floor. They show directly why arbitrarily large leakage can remain consistent with the Yukawa estimate.

For $E_N=O(N^{-1})$, $L_N/N^2\to c_*$. Thus (2) and (21) imply the lower bounds in (3), and the same $c_*$ is a lower limit for $k_N/N^2$ and $v_N/N^2$. The full-eigenspace Ward compression gives exactly

$$
\frac{\|P_E M_\alpha\psi\|^2}{\|M_\alpha\psi\|^2}
=\frac{E}{9v}
<\frac{E}{9(L_N-2E/9)}
\tag{23}
$$

whenever the final denominator is positive. If $2NE_N\to\mu^2>0$, then

$$
\limsup_{N\to\infty}N^3
\frac{\|P_{E_N}M_\alpha\psi_N\|^2}{\|M_\alpha\psi_N\|^2}
\le\frac{\mu^2}{18c_*}.
\tag{24}
$$

The separated cancellation is correspondingly precise:

$$
\frac{k_N}{v_N}=1+\frac{E_N}{3v_N}=1+O(N^{-3}),
\qquad
\frac{y_N}{v_N}=-2+\frac{2E_N}{3v_N}=-2+O(N^{-3}).
\tag{25}
$$

Neither (23) nor (25) removes the actual complementary source. They quantify how much norm and ordinary energy it must carry.

## Fixed-rank bounded-energy sequence

Let $N$ be fixed. The compactness in (14) makes bounded ordinary bosonic energy a compactness condition without separately imposing a moment cap.

First, for every $E_{\max}<\infty$, there is a number $\delta_N(E_{\max})>0$ such that

$$
\boxed{\ell_\psi\ge\delta_N(E_{\max})}
\tag{26}
$$

for all normalized finite-half-moment point vectors with $0<E\le E_{\max}$, provided this family is nonempty. To prove it, suppose $\ell_j\to0$. Then

$$
\langle H_B\rangle_j=\frac{5E_j}{9}+2\ell_j
\tag{27}
$$

is bounded. After passage to a subsequence, bosonic compactness gives $\psi_j\to\psi$ strongly with $\|\psi\|=1$, and $E_j\to E_*\in[0,E_{\max}]$. Closedness of $h_N$ gives $h_N\psi=E_*\psi$. Lower semicontinuity of the bosonic form and (13) give finite half moment for $\psi$.

If $E_*>0$, lower semicontinuity of $V_B$ gives $v_\psi\le E_*/9$. This contradicts the accepted strict Ward leakage $v_\psi>E_*/9$. If $E_*=0$, lower semicontinuity gives $k_\psi\le\liminf_j(4E_j/9+\ell_j)=0$. A normalized $L^2$ vector cannot have zero distributional gradient. Both alternatives are impossible, proving (26). This fixed-rank gap is generally not explicit and does not replace the rank-explicit bound (2).

Second, let $\psi_j$ be an orthonormal sequence of such point vectors with $E_j\le E_{\max}$. Then

$$
\boxed{\ell_j\longrightarrow\infty.}
\tag{28}
$$

Otherwise a subsequence would have bounded leakage and therefore bounded (27), contradicting compactness and orthonormality. There is a finite-rank quantitative form: for any orthonormal family of size $m$ with $E_j\le E_{\max}$ and $\ell_j\le L$, put $B=5E_{\max}/9+2L$. Spectral positivity of $H_B$ gives

$$
\|\mathbf1_{[0,2B]}(H_B)\psi_j\|^2\ge\frac12,
\qquad
\boxed{m\le2\,\operatorname{rank}\mathbf1_{[0,2B]}(H_B)<\infty.}
\tag{29}
$$

Here the bosonic spectral projection may be taken on the physical space or on the larger ambient finite-fermion space. Summing its diagonal expectations over an orthonormal family is bounded by its finite rank.

Combining (19), (22), and (28) gives

$$
k_j\sim v_j\sim\ell_j\to\infty,\qquad
y_j/\ell_j\to-2,\qquad R_j\to\infty,
\qquad
\frac2{\lambda_N}\le\liminf_j\frac{R_j}{\ell_j}
\le\limsup_j\frac{R_j}{\ell_j}\le\frac1{b_N}.
\tag{30}
$$

This applies in particular to a sequence of distinct positive point energies tending to zero, when normalized eigenvectors can be chosen with finite half moment. It proves that such accumulation cannot occur through states with bounded bosonic excitation. It does not prove nonaccumulation: a supersymmetric cancellation with all ordinary terms diverging remains possible.

## Primitive point atom

Let $\mathcal P_n=\sigma_{\rm p}(h_n)\cap(0,\infty)$ and let $\mathcal T_n^{\rm pp}$ be the exact proper-child point threshold set from the accepted threshold theorem. Define

$$
\mathcal B_n=\mathcal P_n\setminus\mathcal T_n^{\rm pp}.
\tag{31}
$$

The word primitive here means only membership in (31); it asserts no uniqueness of a decomposition and no spectral isolation. Every energy in $\mathcal B_n$ has an entire finite-dimensional eigenspace in $D((1+r^2)^{1/4})$, by the accepted off-threshold moment and finite-multiplicity results.

Take any $E\in\mathcal P_N$. If $E\in\mathcal B_N$, stop. Otherwise, the definition of the exact threshold set gives an actual proper-child point-energy sum. Repeat for every positive child energy that lies in its own threshold set, whether or not its eigenvectors already have finite moment. Each replacement strictly decreases rank along a branch. The finite tree ends with

$$
\boxed{e_i\in\mathcal B_{n_i},\qquad
2\le n_i\le N,\qquad
\sum_i n_i\le N,\qquad
\sum_i e_i=E.}
\tag{32}
$$

Zero-energy leaves may be replaced by rank-one zero leaves and account for unused rank. The resulting exact threshold-set identity is

$$
\boxed{
\mathcal T_N^{\rm pp}
=\{0\}\cup
\bigcup_{\substack{k\ge1,\ 2\le n_i<N\\\sum_i n_i\le N}}
(\mathcal B_{n_1}+\cdots+\mathcal B_{n_k}).
}
\tag{33}
$$

The forward inclusion refines every actual positive child atom; the reverse inclusion completes the indicated child ranks with rank-one zero leaves. Equation (33) is an equality of energy sets. It does not construct a parent eigenstate from child eigenstates.

This sharpening also identifies a minimal fixed-rank accumulation mechanism. Suppose $n_*$ is the smallest rank at which $\mathcal P_{n_*}$ has positive energies tending to zero. At every rank $m<n_*$ either the positive point set is empty or its infimum is strictly positive. There are only finitely many such ranks, so all positive proper-child thresholds at rank $n_*$ are bounded below by one positive number. Therefore

$$
\boxed{\mathcal P_{n_*}\cap(0,\varepsilon_*)
\subseteq\mathcal B_{n_*}}
\tag{34}
$$

for some $\varepsilon_*>0$. Any first-rank near-zero accumulation must thus occur in finite-multiplicity eigenspaces whose vectors all have finite half moment. The quantitative escape in (28)--(30) applies to its normalized orthogonal point sequence. This reduces the first accumulating rank to a primitive divergence mechanism; it does not exclude that mechanism.

## Mass consequence and remaining gap

For (32), set $A=2NE$, $a_i=2n_ie_i$, $x_i=n_i/N$ and $w_i=e_i/E$. As before,

$$
a_i=A x_iw_i,\qquad
\sum_i\sqrt{a_i}\le\sqrt A.
\tag{35}
$$

Consequently any proposed positive finite-mass parent sequence has the following exhaustive subsequence alternative, now with primitive leaves.

* A terminal leaf mass stays bounded away from zero. Its rank is a fixed positive fraction of the parent rank along a subsequence, and it gives an actual primitive point sequence with positive finite limiting mass. Equations (2)--(3) apply to every normalized vector of its entire finite-dimensional eigenspace.
* Every terminal leaf mass tends to zero. Choosing a positive leaf at each stage yields either ranks tending to infinity with zero limiting mass, or a fixed-rank sequence of positive primitive energies tending to zero. In the fixed-rank case, (28)--(30) force diverging leakage and ordinary energy cancellation.

The new estimates do not link the ordinary energy or leakage of a child eigenstate to that of its actual parent wavefunction. Such a link cannot be inferred from equality of numerical energy sums in (32). In particular, the $N^2$ leakage lower bound cannot be added over abstract leaves and charged to the parent without a new actual-state estimate.

For a primitive finite-mass sequence, the remaining requirement is especially concrete: total energy is $O(N^{-1})$ while ordinary kinetic and bosonic potential energies are at least $c_*N^2+o(N^2)$, and the Yukawa term cancels them to relative order $N^{-3}$. At a first fixed accumulating rank, the analogous cancellation has unbounded magnitude. Existing weighted source and half-moment information do not prevent either cancellation.

All source expressions and projection order remain those of the accepted actual forest. No multiplier projection has been moved through a mixed kernel, no terminal energy sum has been promoted to an upward eigenstate construction, and no compactness of the supersymmetric Hamiltonian has been asserted. The explicit bosonic form inequality, its Ward consequences and primitive descent are the new results; the finite-mass existence decision remains open.

## Seventy-third-batch continuation

The [bosonic filling bound](point-bosonic-filling-bound.md) strengthens the mass-window leakage to order N to the seven-thirds and the same-energy compression fraction to order N to the minus ten-thirds. The [weighted angular source](stopped-primitive-low-energy.md) pays global scalar localization errors and localizes fixed-rank divergent ordinary energy into every commuting cone. The intrinsic channel connection and full existence decision remain open.
