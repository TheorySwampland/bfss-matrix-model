# Yukawa coefficient row at low angular degree

The thirty-ninth-batch [true-packet extension](core-yukawa-packet.md) combines the coefficient row below with a trace-norm bound for its Clifford commutators. The resulting normalized commutator column is $O(d^{-1/2})$ and controls the matrix multiplier error for full Dirichlet polynomial images, without an angular-degree restriction.

## Result

The actual full sixteen-fermion BFSS Yukawa coefficient row has order $N^{3/2}$, uniformly on the complete fermion module. Its bound follows from an exact color-Casimir decomposition and does not require a Spin(9) singlet, a fermion-parity restriction, or a gauge-singlet assumption. Gauge-singlet constant angular spinors have the same optimal rank power.

Put

$$
d=N^2-1,\qquad D=9d,\qquad
F(X)=\sum_{I=1}^{9}\sum_{a=1}^{d}x_I^aF_{Ia},\qquad
\mathcal C_G=\sum_aG_a^2.
\tag{1}
$$

The conventions are $\{\psi_{a\alpha},\psi_{b\beta}\}=\delta_{ab}\delta_{\alpha\beta}$ and a trace-orthonormal Hermitian color basis, so the adjoint Casimir is $2N$. On the complete fermion module,

$$
\boxed{\quad
\sum_{I,a}F_{Ia}^2+9\mathcal C_G\le240Nd\,I.
\quad}
\tag{2}
$$

In particular, with $\beta_N=\sqrt{240Nd}$, both the coefficient row and its adjoint column have norm at most $\beta_N$. For ordinary spherical harmonic projections $P_\ell$, the resulting actual angular block estimate is

$$
\boxed{\quad
\|P_{\ell+1}F(\omega)P_\ell\|
\le\beta_N\sqrt{\frac{\ell+1}{D+2\ell}}.
\quad}
\tag{3}
$$

Consequently, for $P_{\le L}=\sum_{\ell=0}^LP_\ell$ and an integer $L\ge1$,

$$
\boxed{\quad
\|P_{\le L}F(\omega)P_{\le L}\|
\le2\sqrt{240Nd}\sqrt{\frac{L}{9d+2L-2}}
\le\sqrt{\frac{320}{3}}\sqrt{NL}.
\quad}
\tag{4}
$$

For $L=0$ the compression is zero. Each statement remains valid on the canonical physical gauge-invariant angular space, retaining every Spin(9) type and both fermion parities. These are direct thirty-first-batch derivations, pending independent review. They improve the low-angular estimate, rather than the global pointwise bound $\|F(\omega)\|\le4\sqrt{2Nd}$.

## Color decomposition

Let $(A_a)_{bc}=-f_{abc}$, and for a real skew matrix $M$ acting on the fermion coefficient space define the Hermitian operator

$$
\mathcal J(M)=-\frac i2\sum_{r,s}M_{rs}\psi_r\psi_s.
\tag{5}
$$

The [Yukawa convention](ground-transform.md) gives, up to a common sign that has no effect below,

$$
F_{Ia}=\mathcal J(\Gamma^I\otimes A_a),\qquad
G_a=\mathcal J(I_{16}\otimes A_a).
\tag{6}
$$

Fix one spatial label $I$. The real symmetric matrix $\Gamma^I$ squares to one and has eigenspaces of dimension eight. The dimension assertion follows without a chosen gamma representation: any other $\Gamma^J$ interchanges its two eigenspaces. An orthogonal change of fermion coefficient basis therefore splits the real fermion space into $8\mathfrak{su}(N)\oplus8\mathfrak{su}(N)$. Let $G_a^{I,+}$ and $G_a^{I,-}$ be the color generators acting on these two factors. The two families commute, and

$$
G_a=G_a^{I,+}+G_a^{I,-},\qquad
F_{Ia}=G_a^{I,+}-G_a^{I,-}.
\tag{7}
$$

Writing $\mathcal C_{I,\pm}=\sum_a(G_a^{I,\pm})^2$, expansion gives the exact operator identity

$$
\boxed{\quad
\sum_aF_{Ia}^2
=2\mathcal C_{I,+}+2\mathcal C_{I,-}-\mathcal C_G.
\quad}
\tag{8}
$$

Thus the required quartic Clifford sum closes through ordinary color Casimirs. The positive and negative factors depend on $I$; they are not simultaneously diagonalized or treated as commuting for different spatial labels. Summing their individual upper bounds is sufficient.

## Maximum color Casimir

Either real $8d$-dimensional factor admits a color-invariant complex polarization by pairing its eight real spinor labels. Its Clifford module, as a color representation, is

$$
\mathcal S_\pm\simeq
\Lambda^\bullet\bigl(\mathfrak{sl}_N(\mathbb C)\otimes\mathbb C^4\bigr).
\tag{9}
$$

The quadratic color action is the exterior action. There is no vacuum charge because every adjoint generator has zero trace. This also follows directly from the creation operators $c=(\psi_1+i\psi_2)/\sqrt2$, for which $\{c,c^*\}=1$.

Use the root normalization in which every root of $\mathfrak{su}(N)$ has squared length two. If $\varrho$ is the Weyl vector, the quadratic Casimir of highest weight $\lambda$ is

$$
C(\lambda)=(\lambda,\lambda+2\varrho).
\tag{10}
$$

It gives $C(\mathrm{adj})=2N$, matching (1). Every weight of one exterior adjoint copy is a sum of selected roots and zero weights. Equivalently it has the form $\sum_{\alpha>0}n_\alpha\alpha$ with $n_\alpha\in\{-1,0,1\}$. For four copies one has $-4\le n_\alpha\le4$, and hence

$$
8\varrho-\lambda
=\sum_{\alpha>0}(4-n_\alpha)\alpha
\tag{11}
$$

is a nonnegative sum of positive roots for every weight $\lambda$ of (9). In particular every dominant highest weight occurring in (9) is dominated by $8\varrho$. Since $8\varrho+\lambda+2\varrho$ is dominant,

$$
C(8\varrho)-C(\lambda)
=(8\varrho-\lambda,10\varrho+\lambda)\ge0.
\tag{12}
$$

For completeness, in the realization with roots $e_i-e_j$,

$$
\varrho=\frac12\sum_{j=1}^N(N+1-2j)e_j,\qquad
|\varrho|^2=\frac{N(N^2-1)}{12}=\frac{Nd}{12}.
\tag{13}
$$

Equations (10)--(13) prove

$$
0\le\mathcal C_{I,\pm}
\le C(8\varrho)I
=80|\varrho|^2I
=\frac{20}{3}Nd\,I.
\tag{14}
$$

Inserting this in (8), then summing the nine spatial labels, proves (2). No Clifford trace or dimension factor from the exponentially large module appears.

On a fermion color-isotypic component with Casimir $c_\lambda$, (2) gives the more specific bound

$$
\sum_{I,a}F_{Ia}^2
\le(240Nd-9c_\lambda)I.
\tag{15}
$$

For a physical angular vector of degree $\ell$, its fermion color type must pair with an orbital type contained in $\operatorname{Sym}^\ell(\mathrm{adj}\otimes\mathbb R^9)$. Thus only types with $c_\lambda\le2\ell(\ell+N-1)$ can occur: every highest weight of $\mathrm{adj}^{\otimes\ell}$ is dominated by $\ell\theta$, where $\theta$ is the highest root, and $C(\ell\theta)=2\ell(\ell+N-1)$. This compatibility does not improve the uniform upper bound by inserting that upper bound for $c_\lambda$ into the negative term of (15). The gain at low degree instead comes from the harmonic matrix element in (3).

## Gauge-singlet rank power

The order $\sqrt{Nd}$ in the coefficient row cannot be improved uniformly even on fermionic color singlets. Fix one spatial label $I$. The representation (9) contains an irreducible constituent of highest weight $8\varrho$: in each of the four exterior copies, wedge all positive-root vectors. Their product has weight $8\varrho$ and is killed by every raising operator.

The constituent of highest weight $8\varrho$ is self-dual since $-w_0\varrho=\varrho$. Therefore the two factors in (7) contain a tensor-product color singlet $v$ with

$$
\mathcal C_Gv=0,\qquad
\mathcal C_{I,+}v=\mathcal C_{I,-}v=\frac{20}{3}Nd\,v.
\tag{16}
$$

For a unit such vector, (8) yields

$$
\sum_a\|F_{Ia}v\|^2=\frac{80}{3}Nd.
\tag{17}
$$

All other spatial square sums are nonnegative. Hence the column restricted to fermionic color singlets has norm between $\sqrt{80Nd/3}$ and $\sqrt{240Nd}$. A constant angular function with fermion value $v$ is physical, without any requirement that it be a Spin(9) singlet. Although its diagonal Yukawa expectation is zero, the outgoing degree-one Yukawa column is nonzero. In fact (3) at $\ell=0$ has the exact identity

$$
\|F(\omega)v\|_{L^2(S^{D-1})}^2
=\frac1D\sum_{I,a}\|F_{Ia}v\|^2.
\tag{18}
$$

For the vector in (16), this lies between $(80/27)N$ and $(80/3)N$. Thus the degree-zero-to-one physical Yukawa transition has precisely order $\sqrt N$ in rank.

## Harmonic matrix element

Combine the spatial and color labels into $j=1,\ldots,D$, and abbreviate the corresponding Hermitian matrices by $F_j$. Give polynomial coefficients the Fischer inner product, in which multiplication by $x_j$ is adjoint to $\partial_j$. On homogeneous degree $m$ polynomials,

$$
\sum_j\|\partial_jp\|_{\mathrm F}^2
=m\|p\|_{\mathrm F}^2.
\tag{19}
$$

For a harmonic polynomial $p$ of degree $\ell+1$, each derivative remains harmonic of degree $\ell$. The coefficient row estimate and (19) therefore imply

$$
\left\|\sum_jF_j\partial_jp\right\|_{\mathrm F}
\le\beta_N\sqrt{\ell+1}\,\|p\|_{\mathrm F}.
\tag{20}
$$

The adjoint operator is the degree-$\ell+1$ harmonic projection of $\sum_jx_jF_j$ from degree $\ell$. For homogeneous harmonic polynomials, Fischer norm and normalized spherical norm satisfy

$$
\|p_\ell\|_{\mathrm F}^2
=D(D+2)\cdots(D+2\ell-2)\,
\|p_\ell\|_{L^2(S^{D-1})}^2.
\tag{21}
$$

The ratio of adjacent normalization factors is $D+2\ell$. Applying (21) to (20) proves (3).

Linear multiplication has only harmonic shifts $+1$ and $-1$. Its raising blocks have orthogonal output degrees, so the norm of the raising operator on degrees below $L$ is bounded by the largest block norm. The function $(\ell+1)/(D+2\ell)$ is increasing because $D>2$. Decomposing the sharp compression into that raising operator and its adjoint proves the first inequality of (4); $D+2L-2\ge9d$ proves the second.

The same argument also bounds the full outgoing column:

$$
\begin{aligned}
\|F(\omega)P_{\le L}\|
&\le\beta_N\left[
\sqrt{\frac{L+1}{D+2L}}+
\sqrt{\frac{L}{D+2L-2}}
\right]\\
&\le2\beta_N\sqrt{\frac{L+1}{D+2L}}.
\end{aligned}
\tag{22}
$$

The second summand in the first line is zero for $L=0$. These ambient estimates restrict to the physical space because $F(\omega)$ and the ordinary harmonic projections commute with the combined gauge and Spin(9) actions and preserve fermion parity.

## Scope

At $L=o(d)$, (4) is $O(\sqrt{NL})=o(\sqrt{Nd})$, a strict improvement over the full pointwise Yukawa norm. It gives the actual matrix coefficient input for excluding low angular degree in a fixed natural-radius core. A bound for a sharply compressed form alone does not control the low-angular portion of an uncompressed low-energy vector, because the Hamiltonian couples adjacent angular blocks. Such a spectral observation requires the separate cutoff and propagation argument.

The coefficient calculation makes no assertion about radial capture, positive spectral atoms, or their multiplicity. Its gauge-singlet witness concerns an angular coefficient and is not a BFSS eigenstate or a normalizable full-space trial state.
