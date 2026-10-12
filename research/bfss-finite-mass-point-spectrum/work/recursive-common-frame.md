# Recursive physical common frame

## Result

The common-band construction can be iterated through all active child blocks on the entire physical form domain. The result is a finite direct sum indexed by binary stopping trees. Each terminal factor is either a physical block retained in a compact core or a rank-one scalar block; each split contributes its free relative center. The coefficient charges are the canonical charges of these factors plus a bounded self-adjoint connection. Both strong charge intertwiners and norm capture have polynomial rank bounds, without a factor counting the trees or charts.

This gives an ordinary-domain mass-scale comparison with a complete stopping forest. It does not remove the retained cores. There is also a concrete limitation: the first-radius-moment control of a discarded child component is not stable under tensoring with an unrestricted ancestor center. An actual canonical BFSS product-channel example below has arbitrarily small form energy and an infinite center-weighted recursive reconstruction error. Thus the fixed-radius iteration here does not automatically preserve the complete weighted eigenstate source proved for the first root. The [adaptive forest construction](adaptive-forest-frame.md) repairs this limitation by making each child cutoff follow every spectator coordinate, and proves complete weighted recursion on the whole form domain.

The single-root input is [Common frame connection](common-frame-connection.md), and the final bounded-penalty argument is [Global compatibility comparison](compatible-form-comparison.md). The new content is the recursive construction, its uniform tensor and depth estimates, its support statement, and the weighted limitation. Written 2026-10-12, fourteenth batch; no separate independent review has been added.

## Single-block input and parity

For a physical block of rank $n\ge2$, let $H_n\ge0$, $h_n=q_{H_n}$, and let $Q_{n,\alpha}$ be its sixteen canonical charges. Use the common extraction at radius $R$, including its core:

$$
F_n:\mathcal H_n\longrightarrow\mathcal K_n,
\qquad \|F_n\|\le1,
\qquad S_n=F_n^*.
\tag{1}
$$

Its ordinary coefficient charges are

$$
D_{n,\alpha}=T_{n,\alpha}-K_{n,\alpha},
\qquad K_{n,\alpha}=K_{n,\alpha}^*,
\qquad \|K_{n,\alpha}\|\le k_n=\frac{Cn^2}{R}.
\tag{2}
$$

Here $T_n$ is the direct sum of the retained core charge and the canonical physical charges of the two children and their relative center. The common averaged form is $\ell_n=16^{-1}\sum_\alpha\|D_{n,\alpha}\cdot\|^2$. On the actual form domains,

$$
\begin{aligned}
\|(D_nF_n-F_nQ_n)v\|_{\rm rms}
&\le\kappa_n h_n[v]^{1/2}+\alpha_n\|v\|,\\
\|(Q_nS_n-S_nD_n)w\|_{\rm rms}
&\le\kappa_n\ell_n[w]^{1/2}+\alpha_n\|w\|,
\end{aligned}
\tag{3}
$$

with

$$
\kappa_n=Cn^{77/4}R^{-3/2},\qquad
\alpha_n=Cn^{17}R^{-1}.
\tag{4}
$$

The norm loss satisfies

$$
\|v\|^2-\|F_nv\|^2\le a_nh_n[v]+b_n\|v\|^2,
\quad
\begin{aligned}
a_n&=Cn^{9/2}/R,\\
b_n&=C\left(n^{9/2}/R+n^{10}/R^2+n^{57/2}/R^3\right).
\end{aligned}
\tag{5}
$$

These estimates hold for $R\ge C_0n^{19/2}$. Their constants are independent of the number of root charts.

The maps $F_n,S_n$ are even in fermion parity. To see this for the common band, its simple ground eigenspace has nonzero overlap with the selected even Gaussian line throughout the retained band and its simple collar. Indeed the bound $H_f\ge\delta_0(1-P_v)/16$ implies that an eigenvector with $e_0<\delta_0/20$ cannot be orthogonal to $P_v$. The frozen Hamiltonian commutes with parity, so its simple eigenspace with that overlap is even. Its normalized section, the slice spin lift, and all scalar gates therefore preserve the slow parity. The symmetric connection in (2) is odd because the physical charges are odd.

This parity statement allows the same sixteen charge labels to be used in every graded tensor product. No chart-dependent choice of a supercharge is introduced. Rank one means the one-dimensional internal Hilbert space with zero internal charge; its relative-center fermions belong to the split, rather than to that internal factor.

## Tensor replacement

Consider one canonical forest component. Its active physical ranks $n_1,\ldots,n_s$ satisfy $\sum_i n_i\le N$. It also contains stopped physical factors and free centers. Replace every active factor by (1), and leave the other factors unchanged:

$$
G=\bigotimes_{i=1}^sF_{n_i}\otimes I.
\tag{6}
$$

The direct sum of these maps over the existing forest labels is again a contraction. Let $T^{\rm old}_\alpha$ be the canonical forest charge before replacement. Let $\widehat D^{\rm new}_\alpha$ be the graded sum after replacement, using $D_{n_i,\alpha}$ in each replaced factor and the unchanged canonical charges elsewhere.

Odd charges on distinct tensor factors anticommute with the usual parity strings. Their squares act on different factors and commute. Consequently the graded sum is self-adjoint on its ordinary tensor form domain, and its squared norm is the sum of the individual squared norms. One can justify this first on the tensor charge core: the sum of the squares is the nonnegative tensor-sum operator, and multiplication by its resolvent constructs the inverse of the charge shifted by $\pm i$. Closure gives the stated domain and norm identity. Averaging over $\alpha$ therefore gives

$$
\widehat\ell^{\rm new}
=\sum_i\ell_{n_i}+\text{the unchanged canonical forms}.
\tag{7}
$$

No supersymmetry algebra inside a replaced factor is required for the cross-factor cancellation. Oddness is sufficient.

Expand the charge intertwiner of (6) one factor at a time. All other factors are contractions commuting with that factor's energy form. Minkowski followed by Cauchy–Schwarz gives

$$
\begin{aligned}
\|(\widehat D^{\rm new}G-GT^{\rm old})v\|_{\rm rms}
&\le\left(\sum_i\kappa_{n_i}^2\right)^{1/2}
q_{T^{\rm old}}[v]^{1/2}
+\left(\sum_i\alpha_{n_i}\right)\|v\|,\\
\|(T^{\rm old}G^*-G^*\widehat D^{\rm new})w\|_{\rm rms}
&\le\left(\sum_i\kappa_{n_i}^2\right)^{1/2}
\widehat\ell^{\rm new}[w]^{1/2}
+\left(\sum_i\alpha_{n_i}\right)\|w\|.
\end{aligned}
\tag{8}
$$

For every exponent $p\ge1$, $\sum_i n_i^p\le N^p$. Thus (8) has the same upper coefficients $\kappa_N,\alpha_N$ as one rank-$N$ replacement. This estimate uses neither the number of active factors nor the number of chart labels as a multiplicative constant.

There is a parallel observation inequality. Since $0\le F_{n_i}^*F_{n_i}\le I$ and the tensor factors commute,

$$
I-\bigotimes_i(F_{n_i}^*F_{n_i})
\le\sum_i I\otimes(I-F_{n_i}^*F_{n_i})\otimes I.
$$

Using (5) yields

$$
\|v\|^2-\|Gv\|^2
\le a_Nq_{T^{\rm old}}[v]+b_N\|v\|^2.
\tag{9}
$$

The new local connection $K^{\rm loc}=T^{\rm new}-\widehat D^{\rm new}$ obeys $\|K^{\rm loc}_\alpha\|\le k_N$ by (2) and $\sum_i n_i^2\le N^2$. Direct sums preserve all these bounds by taking the supremum over components.

## Previously retained connection

A later generation also has the bounded connection inherited from earlier splits. Suppose its charge is

$$
D^{\rm old}_\alpha=T^{\rm old}_\alpha-B^{\rm old}_\alpha,
\qquad B^{\rm old}_\alpha=(B^{\rm old}_\alpha)^*,
\qquad \|B^{\rm old}_\alpha\|\le K.
\tag{10}
$$

Define the next charge by bounded symmetric compression:

$$
\boxed{
D^{\rm new}_\alpha
=\widehat D^{\rm new}_\alpha-GB^{\rm old}_\alpha G^*,
\qquad
B^{\rm new}_\alpha
=K^{\rm loc}_\alpha+GB^{\rm old}_\alpha G^*.
}
\tag{11}
$$

It is self-adjoint on the ordinary canonical forest domain, is odd, and satisfies $\|B^{\rm new}_\alpha\|\le k_N+K$. This retains every previous cross-chart kernel. It does not replace $G^*G$ by the identity.

Writing $\mathcal R^{\rm loc}=\widehat D^{\rm new}G-GT^{\rm old}$ and $\mathcal S^{\rm loc}=T^{\rm old}G^*-G^*\widehat D^{\rm new}$, the exact two identities are

$$
\begin{aligned}
D^{\rm new}_\alpha G-GD^{\rm old}_\alpha
&=\mathcal R^{\rm loc}_\alpha
+GB^{\rm old}_\alpha(I-G^*G),\\
D^{\rm old}_\alpha G^*-G^*D^{\rm new}_\alpha
&=\mathcal S^{\rm loc}_\alpha
-(I-G^*G)B^{\rm old}_\alpha G^*.
\end{aligned}
\tag{12}
$$

No derivative of the discarded vector appears. Both errors in (12) satisfy (8) with the effective old and new forms in place of the canonical forms, and with coefficients

$$
\kappa_N,qquad
\gamma_K=\alpha_N+(1+\kappa_N)K.
\tag{13}
$$

Indeed the square root of the canonical form differs from that of the corrected form by at most $K\|v\|$, and the additional term in either line of (12) is at most $K$ times the input norm. This also proves strong synthesis-domain control at every generation.

## Finite stopping forest

Start with one active rank-$N$ block. At each generation replace every active block of rank at least two. The core output of each $F_n$ is marked stopped and is not split again. An exterior output is replaced by its two active children and their free relative center. Rank-one children are terminal.

Every branch has at most $N-1$ splits because each split increases its number of leaves by one and preserves the sum of leaf ranks. Thus after $m\le N-1$ generations no active nontrivial block remains. Let

$$
\mathfrak F=G_{m-1}\cdots G_0,
\qquad
\mathfrak S=\mathfrak F^*.
\tag{14}
$$

The final Hilbert space is an ordinary direct sum of graded tensor products of physical stopped blocks and free relative centers. Each stopped block retains its entire physical Hilbert space and canonical charge domain in this ambient coefficient space. The actual analyzed coefficient has an additional compact-support property below; no boundary condition is imposed on the ambient charge.

Apply (11) at each generation. The final charges have the explicit form

$$
\mathfrak D_\alpha=T^{\rm forest}_\alpha-\mathfrak K_\alpha,
\qquad
\mathfrak K_\alpha=\mathfrak K_\alpha^*,
\qquad
\|\mathfrak K_\alpha\|\le\frac{CN^3}{R}.
\tag{15}
$$

Here $T^{\rm forest}$ is the canonical sum of all terminal physical charges and free center charges. The averaged square form $\mathfrak q=16^{-1}\sum_\alpha\|\mathfrak D_\alpha\cdot\|^2$ is closed on its ordinary canonical forest form domain.

Assume from now on

$$
R\ge C_1N^{27/2},
\tag{16}
$$

where $C_1$ is chosen so that $N\kappa_N\le1$. This also ensures every single-block hypothesis. After $j$ generations the connection norm is at most $jk_N$. Since $j\le N$ and $Nk_N\le C\alpha_N$, (13) is bounded by $C\alpha_N$.

To make the accumulation explicit, suppose an intermediate analysis has intertwining coefficients $A_j,B_j$. Its energy norm is at most $(1+A_j)h_N^{1/2}+B_j\|\cdot\|$. Composing with the next replacement gives

$$
A_{j+1}\le(1+\kappa_N)A_j+\kappa_N.
\tag{17}
$$

The corresponding synthesis recurrence has the same derivative coefficient. The norm coefficients in the two directions are bounded by a sum of at most $j$ terms $C\alpha_N$, multiplied by at most $(1+\kappa_N)^j$. Since this last factor is at most $e$, both directions satisfy $A_j\le Cj\kappa_N$ and $B_j\le Cj\alpha_N$.

Consequently the complete map has the strong estimates

$$
\boxed{
\begin{aligned}
\|(\mathfrak D\mathfrak F-\mathfrak FQ_N)u\|_{\rm rms}
&\le\bar\kappa h_N[u]^{1/2}+\bar\alpha\|u\|,\\
\|(Q_N\mathfrak S-\mathfrak S\mathfrak D)\eta\|_{\rm rms}
&\le\bar\kappa\mathfrak q[\eta]^{1/2}+\bar\alpha\|\eta\|,
\end{aligned}
\quad
\begin{aligned}
\bar\kappa&=CN^{81/4}R^{-3/2},\\
\bar\alpha&=CN^{18}R^{-1}.
\end{aligned}
}
\tag{18}
$$

No spectral assumption on a child Hamiltonian has been used.

## Recursive norm capture

Put $F^{(0)}=I$ and $F^{(j+1)}=G_jF^{(j)}$. Norm loss telescopes exactly:

$$
\|u\|^2-\|\mathfrak Fu\|^2
=\sum_{j=0}^{m-1}
\left(\|F^{(j)}u\|^2-\|G_jF^{(j)}u\|^2\right).
\tag{19}
$$

The preceding intertwiner and connection bounds give

$$
q_{T^{(j)}}[F^{(j)}u]
\le C h_N[u]+Cj^2\alpha_N^2\|u\|^2.
\tag{20}
$$

Use (9), contractivity, and $\sum_{j<N}j^2\le N^3$. Then

$$
\boxed{
\|u\|^2-\|\mathfrak Fu\|^2
\le\bar a h_N[u]+\bar b\|u\|^2,
\quad
\begin{aligned}
\bar a&=CN^{11/2}/R,\\
\bar b&=C\left(N^{11/2}/R+N^{11}/R^2+N^{83/2}/R^3\right).
\end{aligned}
}
\tag{21}
$$

The final term comes from $a_NN^3\alpha_N^2$; it also dominates the smaller $N^{59/2}/R^3$ contribution of $Nb_N$. These powers are conservative. The estimate is useful once its right-side coefficients are small, rather than at every radius allowed in (16).

## Mass-scale comparison

The full ordinary-domain comparison now follows by applying the proved bounded-penalty lemma to (18) and (21). Define

$$
\mathfrak G=\mathfrak F\mathfrak F^*,\qquad
\mathfrak q_t[\eta]
=\mathfrak q[\eta]+t\langle\eta,(I-\mathfrak G)\eta\rangle,
\tag{22}
$$

and let $\mathfrak L_t$ be the associated self-adjoint operator. For $\lambda=N^{-1}$, put

$$
\bar\delta=\bar a\lambda+\bar b,\qquad
\bar\beta=2\bar\kappa+2\bar\alpha/\sqrt\lambda,
\qquad t=\lambda/\sqrt{\bar\delta}.
\tag{23}
$$

When $0<\bar\delta\le1$, the two normalized resolvent errors are bounded by $\bar\beta+2\bar\delta^{1/4}$ and $\bar\beta+3\bar\delta^{1/4}/2$. In particular,

$$
\boxed{
R/N^{37/2}\longrightarrow\infty
\quad\Longrightarrow\quad
\begin{aligned}
\lambda\|(H_N+\lambda)^{-1}
-\mathfrak F^*(\mathfrak L_t+\lambda)^{-1}\mathfrak F\|&\to0,\\
\lambda\|(\mathfrak L_t+\lambda)^{-1}
-\mathfrak F(H_N+\lambda)^{-1}\mathfrak F^*\|&\to0.
\end{aligned}
}
\tag{24}
$$

This is a comparison with the complete stopping forest, including all retained cores and cross-tree kernels. It transfers fixed continuous spectral probes as before. It neither eliminates embedded atoms nor constructs them.

## Location of the retained core

The support of the analysis gives information beyond the abstract tensor form. At every stopped leaf of rank at least two, the corresponding core multiplier is supported in its own physical radius $r_v\le2R$. Later operations act on different factors and preserve this support. Every split integrates only over its fast gate $|t_v|<2$.

Use orthonormal trace-metric coordinates for all relative centers. For a fixed stopping tree, let $Z^2$ be the sum of their squared radii. Orthogonal block decomposition and the exact slice isometries give the identity on the integral-kernel support

$$
r_{\rm input}^2
=Z^2+\sum_{v\ {m stopped}}r_v^2
+\sum_{v\ {m split}}|t_v|^2.
\tag{25}
$$

Gauge changes preserve every norm in this identity. There are at most $N$ terminal leaves and at most $N-1$ splits. Thus

$$
Z^2\le r_{\rm input}^2
\le Z^2+4N(R^2+1)
\tag{26}
$$

on that kernel support. For the root-core component, $Z=0$ and the same inequality holds.

In particular the exact operator support relations are

$$
\begin{aligned}
\mathbf1_{Z>L}\mathfrak F\mathbf1_{r\le L}&=0,\\
\mathbf1_{Z\le L}\mathfrak F
\mathbf1_{r>\sqrt{L^2+4N(R^2+1)}}&=0.
\end{aligned}
\tag{27}
$$

They follow first by Fubini on compact chart cores and then by bounded closure. Thus norm which is actually retained far beyond the total stopping-core radius must appear in free-center coordinates. Equation (27) does not assert that an actual eigenstate has such far exterior norm. The scale of the retained core is still much larger than the natural radius.

## Weighted error is not tensor stable

The original common-frame theorem controls the discarded component with the first radius moment of the same physical block. A further child extraction is different: its discarded component can be independent of a very large ancestor center. Small unweighted norm does not repair this mismatch.

Here is an example using the actual rank-two map $F_2$ at any fixed sufficiently large $R$. Take a traceless Pauli triple $X_i=a\sigma_i/\sqrt2$, $i=1,2,3$, and $X_i=0$ for $i\ge4$, with $a$ large compared with $R$. Its total radius is $\sqrt3a$. In each active root axis $e=1,2,3$, the other two matrices are entirely off diagonal after diagonalizing $X_e$, so the fast radius is $\sqrt2a>2$. The other axes have zero root weight. These strict conditions persist on a gauge-invariant neighborhood of the orbit. The core multiplier also vanishes there. Every component of $F_2$ therefore vanishes on physical vectors supported in that neighborhood.

There are nonzero physical smooth compactly supported vectors in this region. For example, a smooth gauge-invariant bump can be multiplied by a gauge-invariant fermionic Fock vacuum obtained by pairing the sixteen real spinor labels into eight complex color-adjoint creation and annihilation systems. The color adjoint action preserves that complex structure and its vacuum. Taking two independent bumps and one linear combination also ensures orthogonality to $\Omega_2$. Normalize one such vector $v$:

$$
v\in C_c^\infty\cap\mathcal H_2,
\quad \|v\|=1,
\quad \langle v,\Omega_2\rangle=0,
\quad F_2v=0,
\quad 0<h_2[v]<\infty.
\tag{28}
$$

The positive form value follows from uniqueness of the physical zero state and the orthogonality condition.

Now consider an actual canonical product channel containing this child and a free nine-dimensional center $z$. Other child factors, if present, may be placed in their accepted zero states. Choose a normalized smooth center function

$$
u(z)=C_\gamma(1+|z|^2)^{-(9+\gamma)/4},
\qquad 0<\gamma\le1.
\tag{29}
$$

Then $u\in H^1\cap L^2$, but $|z|^{1/2}u\notin L^2$. The refinement $G=F_2\otimes I$ annihilates $u\otimes v$, so

$$
(I-G^*G)(u\otimes v)=u\otimes v,
\qquad
\||z|^{1/2}(I-G^*G)(u\otimes v)\|=\infty.
\tag{30}
$$

This is not an artifact of using high total form energy. Let $u_0$ be a normalized smooth rapidly decaying center packet with free kinetic energy at most $\lambda/4$. For any $\lambda>0$, choose $0<\tau<1$ sufficiently small that

$$
w=\sqrt{1-\tau^2}\,u_0\otimes\Omega_2
+\tau u\otimes v
\tag{31}
$$

has canonical product form energy at most $\lambda$. Orthogonality and $h_2[\Omega_2]=0$ make the norm and form cross terms vanish. The center-weighted reconstruction error of the first summand is finite, because $u_0$ has that moment and $I-G^*G$ is bounded on the internal factor. The second summand has the infinite norm in (30) for every $\tau>0$. Therefore $w$ is a normalized arbitrarily-low-form-energy vector with infinite center-weighted recursive reconstruction error.

All operators and internal vectors in this example are actual canonical BFSS child data. The example is in the ordinary product-channel form domain; it is not asserted to be the analyzed image of an actual parent eigenstate. It proves the relevant limitation precisely: no whole-form tensor replacement can turn the child's own-radius discarded estimate into an ancestor-center weighted estimate using only the form energy and norm.

The algebraic recursion (12), the unweighted comparison (24), and the support statement (27) remain valid. The [ancestor-adapted child extraction](ancestor-adapted-frame.md) and [adaptive forest](adaptive-forest-frame.md) close the weighted recursion by changing the child cutoff to follow all spectator coordinates. Their complete source and reconstruction estimates hold on the whole physical form domain. The [canonical child propagation analysis](recursive-channel-propagation.md) addresses the remaining dynamical interface; the adaptive forest is not yet identified with its exactly reducible product-frame model.
