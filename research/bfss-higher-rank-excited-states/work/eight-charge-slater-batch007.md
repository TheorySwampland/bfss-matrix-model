# Positive Slater reconstruction

Date: 2026-10-12. Status: exact reconstruction and variance bound; the deterministic scalar amplitude remains to be evaluated. This addresses the full finite-coupling eight-charge trial, including its lower fermion degrees. It supplies no new numerical energy or binding claim.

## Result

Let $\mathcal F=\Lambda^\bullet\mathbb C^n$ with its standard Hermitian norm. The BFSS seed polarization has $n=64$. For a Haar-distributed orthonormal $k$-frame $Q=(q_1,\ldots,q_k)$, put $q=q_1\wedge\cdots\wedge q_k$ and $d_k=\binom nk$. For every $\psi_k\in\Lambda^k\mathbb C^n$,

$$
Z_k=d_k|\langle q,\psi_k\rangle|^2\ge0,
\qquad
\mathbb E_Q Z_k=\|\psi_k\|^2.
\tag{1}
$$

Moreover,

$$
\boxed{
\mathbb E_Q Z_k^2\le
\frac{(k+1)(n-k+1)}{n+1}\|\psi_k\|^4.
}
\tag{2}
$$

Equality holds for a decomposable $\psi_k$. Thus the relative variance is bounded independently of the dimension $\binom nk$ of the exterior-power space. For $n=64$ and $k\le8$,

$$
\frac{\operatorname{Var}Z_k}{\|\psi_k\|^4}
\le \frac{448}{65}\approx6.89231.
\tag{3}
$$

The convention $Z_0=|\psi_0|^2$ covers the scalar sector without sampling.

## Proof

The first orbit moment is a scalar on the irreducible $U(n)$ module $V_k=\Lambda^k\mathbb C^n$. Its trace is one, giving

$$
\mathbb E_Q|q\rangle\langle q|=\frac{I_{V_k}}{d_k}.
\tag{4}
$$

The vector $(e_1\wedge\cdots\wedge e_k)^{\otimes2}$ is a highest-weight vector of weight $2\omega_k$. Its orbit spans precisely the irreducible Cartan component $V_{2\omega_k}\subset\operatorname{Sym}^2V_k$. If $P_{2\omega_k}$ is the orthogonal projector onto that component and $D_k=\dim V_{2\omega_k}$, the same averaging and trace argument gives

$$
\mathbb E_Q|q^{\otimes2}\rangle\langle q^{\otimes2}|
=\frac{P_{2\omega_k}}{D_k}.
\tag{5}
$$

Consequently,

$$
\mathbb E_QZ_k^2
=\frac{d_k^2}{D_k}
\|P_{2\omega_k}(\psi_k\otimes\psi_k)\|^2
\le\frac{d_k^2}{D_k}\|\psi_k\|^4.
\tag{6}
$$

The hook formula for the rectangular partition $(2^k)$ yields

$$
D_k=\prod_{j=1}^k
\frac{(n-k+j)(n-k+j+1)}{j(j+1)},
\qquad
\frac{d_k^2}{D_k}
=\prod_{j=1}^k\frac{j+1}{j}\frac{n-k+j}{n-k+j+1}
=\frac{(k+1)(n-k+1)}{n+1}.
\tag{7}
$$

A decomposable $\psi_k$ has its tensor square in the Cartan component, proving sharpness. No hypothesis on the coefficients of a general $\psi_k$ is used in the upper bound.

## Full norm

Write the full finite-$g$ pointwise eight-charge state as

$$
F_g(X)=\sum_{k\in\{0,2,4,6,8\}}F_{g,k}(X).
$$

At a fixed bosonic point $X$, independently sample one Haar frame for each nonzero degree and set

$$
Z(X)=\sum_k\binom{64}{k}
|\langle q^{(k)},F_{g,k}(X)\rangle|^2.
\tag{8}
$$

Then $Z\ge0$, $\mathbb E_QZ=\|F_g(X)\|^2$, and

$$
\operatorname{Var}_QZ
\le\frac{448}{65}\sum_k\|F_{g,k}(X)\|^4
\le\frac{448}{65}\|F_g(X)\|^4.
\tag{9}
$$

The same final bound holds if the frames are coupled, including as initial columns of one Haar unitary: bound each covariance by the product of the two standard deviations. Sampling a single complex Gaussian $64\times8$ matrix and orthonormalizing its columns supplies such a Haar flag. The arbitrary phases of the frame columns do not affect (8).

The bound controls only the extra fermionic sampling noise conditional on $X$. It does not bound the variation of $\|F_g(X)\|^2$ under bosonic sampling. In particular, it is not an error bar for a Rayleigh quotient.

## Positive energy

Let $D$ be one of the eight normalized isotropic complex supercharges used in the product defining $\Psi_g$. On physical states their anticommutators vanish and $D^2=0$. Therefore $D\Psi_g=0$. The supersymmetry identity $\{D,D^*\}=2H_g$ gives the quadratic-form identity

$$
\boxed{
\langle\Psi_g,H_g\Psi_g\rangle
=\frac12\|D^*\Psi_g\|^2.
}
\tag{10}
$$

This uses the full state, including every interaction order. Polynomial times Gaussian states lie in the required common operator domain. The ninth charge produces odd exterior degrees $1,3,5,7,9$. Applying (1) to these degrees gives a nonnegative unbiased estimator of the energy numerator, provided the scalar amplitudes of $D^*\Psi_g$ are evaluated exactly. Its conditional relative variance is at most

$$
\max_{k\le9}\left[\frac{(k+1)(65-k)}{65}-1\right]
=\frac{99}{13}\approx7.61538.
\tag{11}
$$

For the scaled trial convention $H_{\mathrm{physical}}=\omega H_g$, multiply the resulting quotient by $\omega$.

## Radial integration

The bosonic radius can be integrated exactly with positive weights once the scalar amplitude is available. Write $X=\rho u$, $u\in S^{71}$, and remove the common unit Gaussian:

$$
\Psi_g(X)=e^{-|X|^2/2}F_g(X),
\qquad
D^*\Psi_g(X)=e^{-|X|^2/2}G_g(X).
$$

The degree bounds are $\deg F_g\le16$ and $\deg G_g\le18$. Under normalized Gaussian integration $\pi^{-36}e^{-|X|^2}\,dX$, the direction is uniform and $t=\rho^2$ has density $t^{35}e^{-t}/\Gamma(36)$. For any fixed direction and Slater frame, averaging the two amplitude squares at $X=\pm\sqrt t\,u$ leaves a polynomial in $t$. Its degree is at most $16$ for the norm and $18$ for the energy numerator.

A generalized Gauss–Laguerre rule with parameter $35$ and $m$ nodes integrates polynomials through degree $2m-1$. Thus nine positive nodes suffice for the norm, and ten positive nodes suffice for the energy numerator. One common ten-node rule handles both quantities exactly. With nodes $t_j$ and weights $w_j>0$ normalized by $\sum_jw_j=\Gamma(36)$, replace each squared scalar amplitude $B(X)=|\mathcal A_k(X,Q)|^2$ by

$$
\mathcal R B(u)=
\frac1{2\Gamma(36)}\sum_{j=1}^{10}w_j
\left[B(\sqrt{t_j}\,u)+B(-\sqrt{t_j}\,u)\right].
\tag{12}
$$

This is exact radial conditional integration, preserves positivity, and requires twenty deterministic amplitude evaluations per direction and frame. It removes radial sampling variance without introducing an inner stochastic square. Angular variation and fermionic sampling variance remain.

The same Slater frame can be used at all twenty points without increasing the guaranteed relative variance. At a fixed direction, their positive weighted outer products form a positive operator $\rho_k$ on $\Lambda^k\mathbb C^{64}$. Equations (5)–(7) imply

$$
\mathbb E_Q\left[d_k\langle q,\rho_kq\rangle\right]^2
=\frac{d_k^2}{D_k}\operatorname{tr}
\left[P_{2\omega_k}(\rho_k\otimes\rho_k)\right]
\le\frac{d_k^2}{D_k}(\operatorname{tr}\rho_k)^2.
$$

Thus the bounds (3) and (11) also hold after exact radial integration, conditional on the direction.

## Amplitude requirement

The reconstruction reduces the needed object to a scalar overlap

$$
\mathcal A_k(X,Q)=\langle q_1\wedge\cdots\wedge q_k,F_g(X)\rangle.
\tag{13}
$$

For a deterministic Clifford-word expansion

$$
F_g(X)=\sum_{r=1}^R a_r(X)
\theta(v_{r,1})\cdots\theta(v_{r,m_r})s,
\qquad m_r\le8,
\tag{14}
$$

each summand in (12) is a vacuum Wick Pfaffian of size $m_r+k\le16$. The full norm would otherwise require $R^2$ pairwise word overlaps. Thus random Slater reconstruction changes this dependence to $R$ per sample, with the explicit dimension-independent conditional noise bound above. The ninth-charge numerator requires Pfaffians of size at most $18$.

This does not yet bound $R$. Fourier-space potential terms contain second derivatives; position-space kinetic terms contain first derivatives. In either representation, their action on earlier coefficients must be retained. A rank-two Gaussian boundary followed only by pointwise Clifford multiplication does not evaluate the full state.

An inner stochastic estimate $\widehat{\mathcal A}_k$ cannot be inserted into (8): even if it is unbiased,

$$
\mathbb E|\widehat{\mathcal A}_k|^2
=|\mathcal A_k|^2+\operatorname{Var}(\widehat{\mathcal A}_k).
\tag{15}
$$

The resulting positive estimate would have an uncontrolled upward bias. A usable implementation therefore needs a deterministic scalar-amplitude contraction, or a separate exact positive identity proving cancellation of this term. No full scalar-amplitude implementation, bosonic Monte Carlo run, or finite-scale energy evaluation was performed for this note.

## Color contraction

There is a useful exact bound for a prospective position-space scalar-amplitude contraction. Fix a bosonic derivative forest, a vacuum fermion pairing, every spatial and spin label, and one assignment of the unpaired creation legs to the Slater columns. Let $\ell$ be the number of charges: $\ell=8$ for the trial, and $\ell=9$ for the positive energy numerator. At final fermion degree $k$, the number of internal fermion pairs is

$$
m=\frac{\ell-k}{2}\le4.
\tag{16}
$$

Every potential vertex carries a structure constant $f_{ABC}$. Its uncontracted bosonic legs carry pointwise coordinate vectors, and its uncontracted fermionic leg carries one fixed Slater column. Every kinetic vertex identifies its derivative color with its fermion color, so it is a Kronecker-delta wire. Its derivative can land on a potential input or on the Gaussian; the latter includes Hermite pair contractions between two kinetic vertices. These Gaussian pair terms must be retained.

Suppress all kinetic delta wires. Every remaining path joining two potential legs passes through at least one internal fermion-pair edge. Distinct paths use disjoint pair edges. Hence at most $m$ internal color edges remain. Other paths supply unary coordinate or Slater insertions, or scalar closed loops. Direct summation therefore requires at most

$$
8^m\le4096
\tag{17}
$$

color assignments, each containing at most nine local factors. This bound also covers two edges connecting the same pair of potential vertices. It does not require a dense fermion state or a dense jet in the 72 bosonic coordinates.

The special structure-constant tensors permit a further exact reduction. A double color edge contracts two structure constants by

$$
\sum_{a,b}f_{abc}f_{abd}=C_{\mathrm{adj}}\delta_{cd},
\tag{18}
$$

up to the orientation sign; here $C_{\mathrm{adj}}=6$ for the Hermitian trace-orthonormal SU(3) convention. A triple edge is scalar, and a self-loop vanishes by antisymmetry. After these reductions the remaining simple graph has at most four edges. It is a forest, a triangle with at most one additional edge, or a four-cycle, possibly with disconnected components. Leaf elimination and matrix multiplication contract each such graph in $O(8^3)$ arithmetic up to a fixed factor. The structure-constant identity is essential: the simple-graph treewidth bound alone would not justify this cost for arbitrary tensors on parallel edges.

This controls only the color sum at fixed remaining labels. It does not yet control the total number of spatial and spin assignments or the cost of their coherent Slater antisymmetrization. For reference, the number of ways to choose $m$ internal fermion pairs among $\ell$ labeled charge slots is

$$
\frac{\ell!}{k!\,2^m m!}.
\tag{19}
$$

For eight charges and $m=1,2,3,4$ these numbers are $28,210,420,105$; for nine charges they are $36,378,1260,945$. Multiplying such combinatorial upper bounds is not a validated runtime estimate. A useful implementation must aggregate the remaining creator legs by determinants or cofactors, retain all derivative branches and relative signs, and verify the resulting scalar amplitude before starting a full-energy computation.
