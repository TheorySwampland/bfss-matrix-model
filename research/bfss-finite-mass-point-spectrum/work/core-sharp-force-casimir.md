# Sharp adjoint Clifford force Casimir

The batch-84 [nonthermal force Fisher theorem](core-nonthermal-force-fisher.md) combines the actual $50N$ identity with a quadratic-row Fourier bound to give an $Nd$-scale, mean-dependent force-orbit Bures cost for arbitrary full-Fock densities on a fixed native cap. This requires no thermal approximation, but transfer from the force-orbit tangent to actual spatial or Gibbs derivatives remains necessary.

The full adjoint–Clifford double commutator has sharp gap $16N$ away from the scalar matrix, improving the earlier sufficient constant $8N$. The same gap holds on the physical imaginary skew one-particle space, where no scalar subtraction is needed. The actual linear BFSS thermal generator belongs to a more strongly damped eigenspace with exact eigenvalue $50N$.

These are batch-83 forward results, pending independent review. The proof retains every spin and color component and treats $N=2$ as well as larger ranks. Its representation bounds are derived below; no external decomposition table, numerical spectrum or re-audit of an unchanged argument is used.

## Result and spin reduction

Let $V=\mathbb C^N$, $\mathfrak g=\mathfrak{sl}_N(\mathbb C)$, $d=N^2-1$, and let the Hermitian generators obey $\operatorname{Tr}_V(t_at_b)=\delta_{ab}$. In the real orthonormal Hermitian basis of $\mathfrak g$, the matrices $D_a=\operatorname{ad}_{t_a}$ are Hermitian, purely imaginary and antisymmetric. Set

$$
B_{ia}=\gamma_i\otimes D_a,
\qquad
\mathcal A(Z)=\sum_{i=1}^9\sum_{a=1}^d[B_{ia},[B_{ia},Z]],
\qquad m=16d.
\tag{1}
$$

Then, for every complex $m\times m$ matrix $Z$,

$$
\boxed{
\sum_{i,a}\|[B_{ia},Z]\|_{\rm HS}^2
\ge16N\left\|Z-\frac{\operatorname{Tr}Z}{m}I_m\right\|_{\rm HS}^2.
}
\tag{2}
$$

Equality on the orthogonal complement of the scalar occurs exactly on the spin grade-two matrices tensored with the color identity. In particular the constant is attained at every $N\ge2$. For a physical one-particle matrix $J\in i\mathfrak{so}(m)$, the trace is zero, and its equality space is the thirty-six-dimensional real space spanned by $i\gamma_i\gamma_j\otimes I_d$, $i<j$.

The color Casimir and spin channel are

$$
\mathcal C(T)=\sum_a[D_a,[D_a,T]],
\qquad
\sum_aD_a^2=2NI_d,
\qquad
\sum_i\gamma_iS\gamma_i=\lambda_kS,
\quad \lambda_k=(-1)^k(9-2k),
\tag{3}
$$

on a Clifford grade $k=0,\ldots,4$. These grades have dimensions $1,9,36,84,126$ and span the full spin matrix space. The channel identity follows by moving $\gamma_i$ through the $k$ distinct generators. Grades above four are represented by their complementary grade in the irreducible nine-dimensional Clifford module.

If $\mathcal C(T)=cT$, expansion of the two commutators gives

$$
\sum_aD_aTD_a=(2N-c/2)T,
\qquad
\boxed{\mathcal A(S\otimes T)
=[4N(9-\lambda_k)+\lambda_kc]S\otimes T.}
\tag{4}
$$

The remaining issue is the exact range of $c$ on the color matrix space. The loose estimate $c\le8N$ is unnecessary.

## Color Casimir bound at every rank

Use the type-$A_{N-1}$ weight coordinates with roots $e_i-e_j$ of squared length two and

$$
\theta=e_1-e_N,
\qquad
\rho_i=\frac{N+1-2i}{2},
\qquad
c(\lambda)=\langle\lambda,\lambda+2\rho\rangle.
\tag{5}
$$

This is the normalization of (3): $c(\theta)=2N$. The invariant symmetric color form identifies $\operatorname{End}(\mathfrak g)$ with $\mathfrak g\otimes\mathfrak g$. Each of its irreducible highest weights $\lambda$ satisfies $\lambda\le2\theta$ in dominance order, since every weight of an adjoint factor is at most its highest weight $\theta$.

If $\lambda,\mu$ are dominant and $\mu-\lambda=\sum_jn_j\alpha_j$ with $n_j\ge0$, then

$$
c(\mu)-c(\lambda)
=\sum_jn_j\langle\alpha_j,\mu+\lambda+2\rho\rangle
\ge2\sum_jn_j\ge0.
\tag{6}
$$

Here each simple root has positive pairing two with $2\rho$, and nonnegative pairing with the two dominant weights. Thus

$$
\boxed{0\le c\le c(2\theta)=4N+4.}
\tag{7}
$$

The scalar matrix is the only trivial summand, by irreducibility of the complex adjoint. Every other highest weight is a nonzero dominant root-lattice weight. Write it as decreasing integers $\lambda_1,\ldots,\lambda_N$ summing to zero. Each proper partial sum is a positive integer: a vanishing partial sum would, by monotonicity and the vanishing total, force all entries to be zero. Therefore

$$
\|\lambda\|^2\ge2,
\qquad
2\langle\rho,\lambda\rangle
=2\sum_{k=1}^{N-1}\sum_{j=1}^k\lambda_j
\ge2(N-1),
\qquad
\boxed{c\ge2N\quad\text{on the nonscalar color space}.}
\tag{8}
$$

Both arguments include $N=2$ directly. Inserting (7)–(8) in (4) gives the complete bounds below.

| Spin grade $k$ | Spin channel $\lambda_k$ | Lower bound for $\mathcal A$ |
| --- | --- | --- |
| $0$ | $9$ | $18N$ on nonscalar color; zero on scalar color |
| $1$ | $-7$ | $36N-28$ |
| $2$ | $5$ | $16N$ |
| $3$ | $-3$ | $36N-12$ |
| $4$ | $1$ | $32N$ |

For every $N\ge2$, all positive lower bounds except the grade-two one are strictly greater than $16N$. Grade two has exactly eigenvalue $16N+5c$, so equality requires scalar color. This proves (2), its sharpness and its equality space on the full matrix space.

## Physical skew refinement

The transpose parity of a real spin grade $k$ is $(-1)^{k(k-1)/2}$, namely $+,+,-,-,+$ for $k=0,\ldots,4$. Thus an imaginary skew $J$ pairs spin grades $0,1,4$ with color antisymmetric matrices and grades $2,3$ with color symmetric matrices.

A slightly sharper color bound on the antisymmetric sector is available without writing the full adjoint tensor-square decomposition. Under the exchange of the two $\operatorname{End}(V)$ factors,

$$
\begin{aligned}
\Lambda^2\operatorname{End}(V)
&\cong
(\operatorname{Sym}^2V\otimes\Lambda^2V^*)
\oplus(\Lambda^2V\otimes\operatorname{Sym}^2V^*),\\
\operatorname{Sym}^2\operatorname{End}(V)
&\cong
(\operatorname{Sym}^2V\otimes\operatorname{Sym}^2V^*)
\oplus(\Lambda^2V\otimes\Lambda^2V^*).
\end{aligned}
\tag{9}
$$

Indeed, after regrouping the two upper and two lower indices, the original exchange is the product of their two flips. Its negative eigenspace has opposite upper/lower symmetry, and its positive eigenspace has equal symmetry. Since $\mathfrak g\subset\operatorname{End}(V)$ invariantly, the same Casimir upper bounds apply to its symmetric and antisymmetric squares.

For $N\ge3$, the two upper highest weights in the first line of (9) are

$$
\mu=(2,0^{N-3},-1,-1),
\qquad \mu^*=(1,1,0^{N-3},-2),
\qquad c(\mu)=c(\mu^*)=4N.
\tag{10}
$$

The coordinates are $2\omega_1+\omega_{N-2}$ and its dual. Direct substitution in (5) gives squared norm six and $2\rho$ pairing $4N-6$. Every constituent is dominated by the displayed highest weight, so (6) applies. At $N=2$, $\Lambda^2V$ is trivial and the same two tensor products are $\operatorname{Sym}^2V$ and its dual, both the adjoint with Casimir four. Hence

$$
\boxed{
2N\le\mathcal C|_{\Lambda^2\mathfrak g}\le4N
\quad(N\ge2),
\qquad
\mathcal C|_{\Lambda^2\mathfrak{sl}_2}=4I.
}
\tag{11}
$$

There is no antisymmetric trivial summand, because the unique invariant color endomorphism is the symmetric identity. On the physical skew space, the resulting grade bounds improve to $18N,36N,16N,36N-12,34N$, respectively. The grade-one bound at rank two is exactly $50N$. The sharp overall gap and equality space remain those of (2).

## Actual linear thermal generator

The actual BFSS one-particle field has spin grade one and adjoint color:

$$
G=\sum_i\gamma_i\otimes D_{x_i}
\quad\Longrightarrow\quad
\mathcal C(D_{x_i})=2ND_{x_i},
\qquad
\boxed{\mathcal A(G)=50NG.}
\tag{12}
$$

The scalar factor in a thermal normalization does not change this identity. Consequently, for the actual native normalization

$$
G_y=2\beta\delta\sum_i\gamma_i\otimes D_{y_i},
\qquad T_{ia}=\partial_{y_i^a}G_y=2\beta\delta B_{ia},
\qquad \delta^2=(Nd)^{-1},
\tag{13}
$$

equations (2) and (12) give

$$
\boxed{
\begin{aligned}
\sum_{i,a}\|[J,T_{ia}]\|_{\rm HS}^2
&\ge\frac{64\beta^2}{d}\|J\|_{\rm HS}^2,
&&J\in i\mathfrak{so}(m),\\
\sum_{i,a}\|[G_y,T_{ia}]\|_{\rm HS}^2
&=\frac{200\beta^2}{d}\|G_y\|_{\rm HS}^2.
\end{aligned}
}
\tag{14}
$$

The first bound also holds with the scalar part subtracted for a general $J$. The $50N$ identity is specific to the linear field $G_y$. It must not be assigned to the nonlinear thermal matrix $\tanh(G_y/2)$, which can have additional spin and color components. The sharp $16N$ bound does apply to that imaginary skew matrix.

## Full-Fock trace normalization

Let $c_1,\ldots,c_m$ be Hermitian Majoranas with $\{c_a,c_b\}=2\delta_{ab}$ on the complete irreducible Clifford module, and let $\tau$ be its normalized trace. For $A\in i\mathfrak{so}(m)$ set

$$
Q(A)=\frac14\sum_{a,b}c_aA_{ab}c_b.
\tag{15}
$$

The CAR and cyclic trace give

$$
\tau(c_ac_b)=\delta_{ab},
\qquad
\tau(c_ac_bc_cc_e)
=\delta_{ab}\delta_{ce}-\delta_{ac}\delta_{be}+\delta_{ae}\delta_{bc}.
\tag{16}
$$

Antisymmetry eliminates the first contraction in the quadratic product, and the other two coincide. For $A,C\in i\mathfrak{so}(m)$ this proves

$$
\boxed{
\tau Q(A)=0,
\qquad
\tau(Q(A)Q(C))=\frac18\operatorname{Tr}(AC),
\qquad
\operatorname{Var}_\tau Q(A)=\frac18\operatorname{Tr}A^2.
}
\tag{17}
$$

For one two-Majorana block with eigenvalues $\pm a$ in $A$, the quadratic operator has eigenvalues $\pm a/2$, providing a direct normalization check. The factor $1/8$ in (17) is for the complete normalized Fock trace and the specific $1/4$ convention in (15); no parity restriction or factor of two is suppressed.

The exact own-unit entry was read in full. The spin-channel framework and physical normalization are those of [the thermal polar-flow calculation](core-thermal-polar-flow.md). The sharp color bound, full-space gap, physical-skew refinement, exact actual-field eigenvalue and trace covariance are derived above. They are algebraic inputs for the new metric argument, not a heat-rate or point-spectrum exclusion theorem by themselves. No other research unit, forum or AGENTS2.md was used, and no old file, shared metadata or commit was changed.
