# Flat-pencil determinant boundary

The true averaged determinant comparison has no large-parameter counterexample among semisimple flat relative pencils with an invertible Hermitian pivot, including pencils with nonreal joint eigenvalues in an indefinite metric. A square-zero family also satisfies the comparison at every parameter. These statements concern the actual curl matrix of a Hermitian tuple; they do not replace it by a pointwise spinor compression.

This is a seventy-seventh-batch internal derivation, pending independent review. The entry was reread in full. The unrestricted determinant and oscillator-pressure inequalities, and the original BFSS point-spectrum question, remain open.

## Definition

For Hermitian operators $D_1,\ldots,D_9$ on $\mathbb C^n$, put

$$
A=\sum_i\gamma_i\otimes D_i,
\qquad (Lz)_{ij}=D_i z_j-D_j z_i,
\qquad M=L^*L,
\qquad D^*z=\sum_iD_i z_i.
\tag{1}
$$

The real symmetric matrices $\gamma_i$ form the sixteen-dimensional Spin(9) Clifford representation. Keep every zero mode and define

$$
\Delta(u)=\log\det(I+uM)-\frac12\log\det(I+uA^2),
\qquad u\ge0.
\tag{2}
$$

The large-$u$ logarithmic coefficient is

$$
\operatorname{rank}M-\frac12\operatorname{rank}A.
\tag{3}
$$

An invertible $A$ already rules out a negative coefficient. Indeed, for $z\in\ker L$, define $T_zv=\sum_i\gamma_i v\otimes z_i$. Direct Clifford multiplication gives

$$
AT_zv=v\otimes D^*z.
\tag{4}
$$

The bivector coefficient vanishes because $Lz=0$. If also $D^*z=0$ and $A$ is invertible, then $T_z=0$. Clifford trace orthogonality gives $z_i=0$ for every $i$. Thus $D^*:\ker L\to\mathbb C^n$ is injective and

$$
\dim\ker L\le n,\qquad \operatorname{rank}M\ge8n.
\tag{5}
$$

## Relative pencil

Suppose a spatial rotation gives an invertible Hermitian pivot $B=D_9$. Set $C_i=B^{-1}D_i$, so $C_9=I$ and

$$
C_i^*B=BC_i.
\tag{6}
$$

Every $z\in\ker L$ is determined by $z_9$ through $z_i=C_i z_9$. The remaining equations are

$$
[C_i,C_j]z_9=0.
\tag{7}
$$

Consequently $\dim\ker L=n$ precisely when all the $C_i$ commute. In particular, if $A$ is invertible, vanishing of (3) is equivalent to this flatness condition. If $A$ is singular, the pivot still gives $\operatorname{rank}M\ge8n$, and (3) is strictly positive.

Assume henceforth that the commuting $C_i$ are simultaneously diagonalizable. There are an invertible matrix $Q$, a Hermitian unitary $J$, and diagonal matrices $E_i$ such that

$$
D_i=Q^*JE_iQ,
\qquad J^*=J=J^{-1},
\qquad JE_i=E_i^*J,
\qquad E_9=I.
\tag{8}
$$

To obtain this form, diagonalize the commuting relative pencil by $C_i=TE_iT^{-1}$. The Hermitian form $T^*BT$ pairs a joint eigenspace only with its complex-conjugate joint eigenspace. On a real joint eigenspace, an internal congruence reduces this form to signs. On a nonreal conjugate pair, its two diagonal blocks vanish and its off-diagonal pairing is invertible; internal changes of basis reduce the pairing to the identity. These changes preserve the diagonal $E_i$ and give a Hermitian involution $J$. Taking $Q=T^{-1}$ in the resulting basis proves (8).

Write the joint eigenvalue vectors as $e^a=(E_1^{aa},\ldots,E_9^{aa})\in\mathbb C^9$. They are nonzero because $e_9^a=1$. Put

$$
r_a=\|e^a\|,
\quad n_a=e^a/r_a,
\quad G=QQ^*,
\quad W=\bigoplus_a\operatorname{im}(e^a\wedge),
\quad K_{ab}=(G^{-1})_{ab}\langle n_a,n_b\rangle.
\tag{9}
$$

Here $W\subset\Lambda^2\mathbb C^9\otimes\mathbb C^n$ has dimension $8n$, and $K>0$.

## Endpoint determinant

If $A$ is invertible, then

$$
\begin{aligned}
\lim_{u\to\infty}\Delta(u)
={}&\log\det\!\left(P_W(I_{36}\otimes JGJ)P_W\big|_W\right)
+\log\det K-7\log\det G\\
&+8\sum_a\log\frac{\|e^a\|^2}{|e^a\cdot e^a|}
\ \ge0.
\end{aligned}
\tag{10}
$$

The dot in $e^a\cdot e^a=\sum_i(e_i^a)^2$ is complex bilinear, not Hermitian.

For the proof, let $R:\mathbb C^n\to\mathbb C^9\otimes\mathbb C^n$ be the isometry $Re_a=n_a\otimes e_a$, and let $Q_0=(\operatorname{Ran}R)^\perp$. The diagonal curl $L_E$ has kernel $\operatorname{Ran}R$, image $W$, and singular values $r_a$, each repeated eight times. Since

$$
L_D=(I_{36}\otimes Q^*J)L_E(I_9\otimes Q),
\tag{11}
$$

the product of the nonzero eigenvalues of $M$ is

$$
\operatorname{pdet}M
=\left(\prod_a r_a^{16}\right)
\det\!\left(P_W(I_{36}\otimes JGJ)P_W\big|_W\right)
\det\!\left(P_{Q_0}(I_9\otimes G)P_{Q_0}\big|_{Q_0}\right).
\tag{12}
$$

This follows by factoring $L_E$ into its isometry from $Q_0$ to $W$ and its positive singular-value matrix, then taking the determinant on the $8n$-dimensional nonzero space. Jacobi's complementary compression identity gives

$$
\det\!\left(P_{Q_0}(I_9\otimes G)P_{Q_0}\big|_{Q_0}\right)
=(\det G)^9\det\!\left(R^*(I_9\otimes G^{-1})R\right)
=(\det G)^9\det K.
\tag{13}
$$

Also $\gamma(e)^2=(e\cdot e)I_{16}$ and $\det\gamma(e)=(e\cdot e)^8$. Therefore

$$
|\det A|=(\det G)^{16}\prod_a|e^a\cdot e^a|^8.
\tag{14}
$$

Equations (12)–(14) prove the identity in (10).

The logarithm inequality for a positive compression, applied first to $W$ and then to $R$, gives

$$
\begin{aligned}
\log\det\!\left(P_W(I_{36}\otimes JGJ)P_W\big|_W\right)
&\ge8\log\det G,\\
\log\det K&\ge-\log\det G.
\end{aligned}
\tag{15}
$$

For the first trace, every color diagonal block of $P_W$ has rank eight; for the second, every $n_a$ has norm one. Finally, $|e^a\cdot e^a|\le\|e^a\|^2$. This proves the sign in (10).

If some $e^a\cdot e^a=0$, then $A$ is singular while $M$ still has rank $8n$. Thus (3) is strictly positive and $\Delta(u)\to+\infty$ instead. No division by an isotropic joint vector is made.

For real joint vectors, equality in (10) occurs exactly when the $D_i$ commute. Indeed, equality in the compression logarithm requires the compressed subspace to reduce the positive matrix. For the first compression this says $G_{ab}=0$ whenever the lines $\mathbb Re^a$ and $\mathbb Re^b$ differ; the signs in $J$ do not alter that condition. This is precisely the entrywise condition $e_i^a e_j^bG_{ab}=e_j^a e_i^bG_{ab}$ for every $i,j$, which is equivalent to $[D_i,D_j]=0$. Conversely this block condition also makes the second compression reduce $I_9\otimes G^{-1}$.

The endpoint argument does not prove the sign of $\Delta(u)$ at finite $u$ for a general semisimple relative pencil.

## Square-zero family

There is an all-parameter result for one nonsemisimple family. Let $B_1,\ldots,B_8$ be arbitrary Hermitian $m\times m$ matrices and set

$$
D_9=\begin{pmatrix}0&I\\I&0\end{pmatrix},
\qquad D_a=\begin{pmatrix}0&0\\0&B_a\end{pmatrix}
\quad(a\le8).
\tag{16}
$$

The relative operators $D_9^{-1}D_a=\left(\begin{smallmatrix}0&B_a\\0&0\end{smallmatrix}\right)$ have pairwise zero products. Thus the pencil is flat even when the $B_a$ do not commute.

Write $z_i=(x_i,w_i)$. Directly from the curl definition,

$$
\|Lz\|^2
=\sum_{a\le8}\left(\|w_a\|^2+\|x_a-B_aw_9\|^2\right)
+\sum_{a<b\le8}\|B_aw_b-B_bw_a\|^2.
\tag{17}
$$

Let $M_8$ be the active eight-direction curl Gram matrix, of size $8m$, and $\Lambda_B=\sum_aB_a^2$. Equation (17) gives

$$
M\sim(I+M_8)\oplus I^{7m}\oplus(I+\Lambda_B)\oplus0^{2m}.
\tag{18}
$$

Put $T=\sum_{a\le8}\gamma_a\otimes B_a$. A block unitary conjugation gives

$$
A\sim\begin{pmatrix}0&I\\I&T\end{pmatrix}.
\tag{19}
$$

For every eigenvalue $\lambda$ of $T$, the corresponding two eigenvalues of (19) have sum $\lambda$ and product $-1$. Define

$$
w=\frac{u}{1+u},\qquad v=\frac{u}{(1+u)^2}.
\tag{20}
$$

Equations (18)–(19) give the exact identity

$$
\Delta(u)=\log\det(I+wM_8)+\log\det(I+w\Lambda_B)
-\frac12\log\det(I+vT^2).
\tag{21}
$$

The established [rank-eight comparison](core-triality-oscillator-majorization.md) applies to the full nine-direction boson matrix $M_8\oplus\Lambda_B$ for the tuple $(B_1,\ldots,B_8,0)$. Since $w\ge v$, it proves

$$
\boxed{\quad
\Delta(u)\ge\frac12\log\frac{\det(I+wT^2)}{\det(I+vT^2)}\ge0
\qquad(u\ge0).
\quad}
\tag{22}
$$

The active matrix $M_8$ alone is not the matrix in the rank-eight theorem. Omitting the extra $\Lambda_B$ would give an incorrect stronger lower bound. Equation (21) retains it exactly.

The positive hyperbolic-cosine product already recorded in the linked note turns (22) into the all-time logcosh pressure comparison. Spatial rank nine is possible for $m\ge3$ by taking eight independent $B_a$. These auxiliary Hermitian tuples are not asserted to be full BFSS adjoint tuples.

## Search boundary

New optimizations used the true $M=L^*L$, with analytic gradients, rather than a pointwise spinor compression. Unconstrained determinant and resolvent-intermediate objectives approached commuting equality. Runs with a commutator penalty, including color dimension nine and flat-pencil seeds, retained positive determinant and logcosh gaps. The final averaged-cap tests also produced no negative gap beyond floating-point roundoff. These finite computations are exploratory negative evidence only; they prove no universal comparison. Their temporary implementation was not used as a premise of (5), (10), or (22).

The remaining counterexample possibilities include finite parameters for general flat pencils and unrestricted nonflat tuples. The semisimple endpoint result and the square-zero identity exclude specific mechanisms without deciding the unrestricted inequality or the original spectral question.
