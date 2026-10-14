# Stabilizer-invariant endpoint tuning

## Result

The barrier-compatible four-block configuration also admits stabilizer-invariant potential endpoints with the required residual Yukawa energy. The residual energy can be tuned in steps of order $h$ without leaving the invariant fiber. The centralizer zero modes then give a polynomially growing invariant multiplicity.

Use the actual family and normalization of [the endpoint decomposition](core-polar-endpoint.md), with

$$
N=8k,\qquad q=99/100,\qquad x=3,\qquad
d=N^2-1,\quad h=d^{-1},\quad\delta=(Nd)^{-1/2}.
\tag{1}
$$

Let $H=S(U(k)^4)$ be the connected color stabilizer of the four-block configuration, with its actual action on the BFSS fermion fiber. For either potential endpoint sign $\sigma$, there is an $H$-invariant pointwise subspace $\mathcal U_\sigma^H$ satisfying

$$
\boxed{
\begin{gathered}
\dim\mathcal U_\sigma^H\ge 2^{24}k^{32},\\
S_bu=0,\qquad
\|(f+2x^3V)u\|\le Ch\|u\|\quad(u\in\mathcal U_\sigma^H),\\
x^6V>81/8+4
\quad\text{for all sufficiently large }N=8k.
\end{gathered}
}
\tag{2}
$$

The superscript denotes invariance under the stabilizer at this configuration. It is not a count of low-energy physical angular sections. No uniform extension or kinetic estimate for such sections is claimed. These are forty-fifth-batch direct representation calculations, pending independent review.

## Color decomposition

Each occupied block is $\mathbb C^2\otimes\mathbb C^k$. The two separate spatial matrices in each block act by Pauli matrices on $\mathbb C^2$, and the shared ninth spatial matrix is the third Pauli matrix on every block. The stabilizer acts on the $\mathbb C^k$ factors.

The real Hermitian color coefficient space splits into its block-diagonal part and six unordered off-diagonal parts. For a pair $a<b$, the latter is the realification of

$$
R_{ab}\otimes\operatorname{Mat}_2(\mathbb C),
\qquad
R_{ab}=\operatorname{Hom}(\mathbb C_b^k,\mathbb C_a^k).
\tag{3}
$$

After tensoring with the sixteen real spinor directions, this off-diagonal real coefficient space has real dimension $128k^2$. Its natural complex description is $R_{ab}\otimes\mathbb C^{64}$. The one-particle skew matrix $A$ acts only on the multiplicity space $\mathbb C^{64}$ and commutes with $H$.

Both actual frames $E$ and $B$ are block diagonal, with their color matrices proportional to the identity on each $\mathbb C^k$ factor. Their active real span $\mathcal W$ is therefore fixed pointwise by $H$. The active endpoint vacuum is an $H$-invariant line. Removing the active space to form $A_\perp$ leaves every off-diagonal block unchanged.

## Invariant off-diagonal ground

An off-diagonal pair uses at most five spatial gamma matrices: the two spatial directions of each of its blocks and the common ninth direction. Any unused gamma matrix anticommutes with its complex one-particle matrix and commutes with $H$. Consequently the multiplicity-space eigenfrequencies occur in matched pairs $+\mu,-\mu$, and the zero-frequency multiplicity is even.

The Clifford module of the realification of $R\otimes\mathbb C^{64}$ has the exterior description

$$
\Lambda^*(R\otimes\mathbb C^{64})\otimes(\det R)^{-32}.
\tag{4}
$$

The determinant factor follows directly from the half-trace term in the fermionic generator: its action on the exterior vacuum is minus one half the trace on the complex one-particle space. Its exponent is integral here. Formula (4) is thus an actual representation of $H$, including its central torus.

Fill every negative-frequency copy of $R$. If there are zero-frequency copies, fill exactly half of them. The matched spectrum means that exactly thirty-two copies are filled. Their top exterior powers contribute $(\det R)^{32}$, canceling the factor in (4). This constructs an $H$-invariant ground vector for the off-diagonal quadratic Hamiltonian. No assumption that an arbitrary Gaussian vacuum is neutral is needed.

For a matched pair of nonzero frequencies, let $a_{+,r}^\dagger$ and $a_{-,r}$ create in the positive copy and annihilate in the negative copy, in an orthonormal basis of $R$, $1\le r\le k^2$. The operator

$$
\mathcal B_\mu=\sum_{r=1}^{k^2}a_{+,r}^\dagger a_{-,r}
\tag{5}
$$

is $H$-invariant. Its powers $0,\ldots,k^2$ are nonzero on the filled-negative, empty-positive ground vector. They have successive energies separated by $2\delta\mu$. Distinct matched pairs use disjoint modes. Exhausting these powers one pair at a time therefore gives an increasing sequence of invariant eigenvalues from $-M_{\rm off}$ to $+M_{\rm off}$, with maximal consecutive gap

$$
2\delta\|A\|=O(h).
\tag{6}
$$

Every target inside this off-diagonal interval is within $O(h)$ of an invariant eigenvalue.

## Available invariant energy interval

Write

$$
K_q=8\sqrt{2(1-q)}+2\sqrt q,
\qquad \|A\|\le K_q/\sqrt N.
\tag{7}
$$

At $q=99/100$, one has $K_q=(4\sqrt2+\sqrt{99})/5<16/5$.

The block-diagonal squared Hilbert--Schmidt norm is exactly $8N$. Indeed the commutator of $a\tau_i$ on $\operatorname{Mat}_2(\mathbb C)$ has squared Hilbert--Schmidt norm $4a^2$. The spinor trace contributes sixteen, the four blocks and color multiplicities contribute $4k^2$, and $2A_q^2+C_q^2=2/N$. Thus

$$
\|A_{\rm diag}\|_{\rm HS}^2
=256k^2(2A_q^2+C_q^2)=8N.
\tag{8}
$$

Since the full norm squared is $32N$, the off-diagonal norm squared is $24N$. The singular-value inequality $\|D\|_1\ge\|D\|_{\rm HS}^2/\|D\|$ gives

$$
M_{\rm off}=\frac\delta4\|A_{\rm off}\|_1
\ge\frac6{K_q}\frac N{\sqrt d}>\frac{15}{8}.
\tag{9}
$$

The block-diagonal real coefficient dimension is $4N^2-16$. Removing $\mathcal W$ cannot increase its Hilbert--Schmidt norm. Hence its residual quadratic endpoint obeys

$$
M_{\rm diag}
=\frac\delta4\|(A_\perp)_{\rm diag}\|_1
\le\frac\delta4\sqrt{4N^2\cdot8N}
=\sqrt2\frac N{\sqrt d}<\frac32
\qquad(N\ge8).
\tag{10}
$$

The block-diagonal representation has only adjoint representations of $SU(k)$ and trivial representations; the central torus acts trivially. Its nonzero-frequency ground line is invariant because these representations have determinant one. Its zero modes also admit an invariant exterior vacuum. Fix such an invariant diagonal ground vector, of energy $-M_{\rm diag}$.

The invariant off-diagonal sequence then produces a residual invariant spectrum, with mesh $O(h)$, throughout

$$
[-M_{\rm diag}-M_{\rm off},\,-M_{\rm diag}+M_{\rm off}]
\supset[-15/8,\,3/8].
\tag{11}
$$

The endpoint note gives

$$
V_N=\frac{397}{20000}(1-N^{-2}),\qquad
2x^3V_N=\frac{10719}{10000}(1-N^{-2})<1.1,
\qquad \lambda=O(h).
\tag{12}
$$

Thus $-2x^3V_N-\sigma\lambda$ lies strictly inside (11) for large rank. Choose an invariant residual eigenvector within $O(h)$ of that target and tensor it with the active endpoint vacuum. The exact compressed Yukawa formula and the $O(h)$ full active coupling from the endpoint note yield $S_bu=0$ and $\|(f+2x^3V)u\|\le Ch\|u\|$.

## Invariant zero-mode multiplicity

The common color centralizer is the traceless part of four copies of $I_2\otimes\operatorname{Herm}(k)$. As an $H$-representation it is

$$
\bigoplus_{a=1}^4\mathfrak{su}(k)_a\ \oplus\ \mathbb R^3.
\tag{13}
$$

It is orthogonal to $\mathcal W$ and lies in $\ker A$. Its sixteen real fermion copies are therefore completely absent from the residual energy and potential endpoint operators.

Choose eight complex fermion species on each real adjoint color space. The exterior vacuum is invariant, since the real adjoint representation has determinant one. Pair the species into four disjoint pairs. For each block $a$ and pair $p$, the invariant creation operator is

$$
\mathcal B_{a,p}^{0}
=\sum_{r=1}^{k^2-1}
c_{a,2p-1,r}^\dagger c_{a,2p,r}^\dagger,
\qquad 1\le a,p\le4.
\tag{14}
$$

The real adjoint inner product supplies the invariant contraction. Each power $0,\ldots,k^2-1$ is nonzero. Different powers have different species occupation numbers, so they are linearly independent. The sixteen operators act on disjoint species or blocks, giving $(k^2)^{16}=k^{32}$ independent invariant zero-energy vectors.

The three trivial real color directions contribute forty-eight real fermions, whose full Clifford module has dimension $2^{24}$ and is invariant. Tensoring these factors with the selected invariant nonzero-mode residual eigenvector and the active endpoint vacuum proves the multiplicity in (2). The $O(h)$ constraint estimate holds uniformly on the resulting subspace because every zero-mode operator factor is acted on trivially by the full $f$ and the potential drifts.

Finally, the same actual configuration has $x^6V_N=(289413/20000)(1-N^{-2})>81/8+4$ for large rank, as proved in the endpoint note. Thus neither the necessary scalar radial observation nor stabilizer invariance removes this pointwise family. Control of angular variation, its full physical kinetic energy, and the radial spectral equation remains essential.

## Differential continuation

The forty-sixth-batch [orbit calculation](core-endpoint-kinetic.md) identifies the full stabilizer, computes its color inertia and proves a uniform positive ordinary orbital cost on this endpoint subspace. The separate [normal connection](core-endpoint-normal.md) derives the forced centralizer derivative and complete residual-Clifford charge source. These extend the fiber construction to necessary physical differential conditions; the complete coupled Hamiltonian estimate remains open.
