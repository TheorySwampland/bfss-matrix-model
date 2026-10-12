# Multiplicity and leakage for Dirichlet charge compression

For the physical BFSS Dirichlet Hamiltonian, every nonzero finite spectral subspace whose dimension is not divisible by 256 has a real supercharge direction that transfers one normalized vector entirely outside that subspace. This is an exact finite dimensional consequence of the physical charge form algebra and the Adams–Lax–Phillips theorem for nonsingular Hermitian matrix pencils. No small spectral width is needed. The usual approximate Clifford argument is a weaker corollary, with an explicit sufficient condition given below.

The boundary domain and charge identities used here are established in [core-count.md](core-count.md). This result supplies no upper bound on the 256th Dirichlet eigenvalue and does not resolve Physics Atlas #70.

## Compression identity

Fix $N,R$ and write $H_D$ for the physical Dirichlet Hamiltonian on $B_R$. Let $P$ be a nonzero finite rank orthogonal projection whose range is spanned by Dirichlet eigenvectors. A choice of only part of a degenerate eigenspace is allowed. Put

$$
G=H_D|_{\operatorname{ran}P}>0,
\qquad T_\alpha=PQ_\alpha P,
\qquad L_\alpha=(I-P)Q_\alpha P.
\tag{1}
$$

All these maps are well defined because the finite dimensional domain lies in $H^1_0$. Symmetry of the minimal charge makes each $T_\alpha$ self-adjoint on $\operatorname{ran}P$. Polarizing the physical form identity gives

$$
\boxed{
\{T_\alpha,T_\beta\}
=2\delta_{\alpha\beta}G
-L_\alpha^*L_\beta-L_\beta^*L_\alpha.
}
\tag{2}
$$

This calculation uses inner products of first charge images; it never applies a second minimal charge to a superpartner with nonzero boundary trace. In particular, there is no hidden assertion that $Q_\alpha$ preserves the Dirichlet form domain.

For real $v\in\mathbb R^{16}$, define $T(v)=\sum_\alpha v_\alpha T_\alpha$ and $L(v)=\sum_\alpha v_\alpha L_\alpha$. Equation (2) becomes

$$
T(v)^2=|v|^2G-L(v)^*L(v).
\tag{3}
$$

For $|v|=1$, set

$$
F(v)=L(v)G^{-1/2},
\qquad S(v)=T(v)G^{-1/2}.
$$

Then

$$
S(v)^*S(v)+F(v)^*F(v)=I.
\tag{4}
$$

Although $T(v)$ is self-adjoint, $S(v)$ need not be. The proof below uses the Hermitian pencil $T(v)$ and retains (4) only for norm comparison.

## Nonsingular Hermitian pencil theorem

Write $m=2^b m_0$ with $m_0$ odd. The complex Hermitian clause of Adams, Lax and Phillips, *On matrices whose real linear combinations are nonsingular*, Theorem 1, states that the largest possible real dimension of a linear subspace of Hermitian $m\times m$ matrices in which every nonzero matrix is invertible is

$$
C_H(m)=2b+1.
\tag{5}
$$

The primary article is *Proceedings of the American Mathematical Society* **16** (1965), 318–322, [DOI](https://doi.org/10.1090/S0002-9939-1965-0179183-6), with an accessible [transcription of the original article](https://studylib.net/doc/7954703/on-matrices-whose-real-linear-combinations-are-nonsingular). The statement appears on p. 319 and its complex proof on pp. 321–322. The correction in **17** (1966), 945–947, [DOI](https://doi.org/10.1090/S0002-9939-1966-0201460-1), identifies an error in Lemma 4(b) affecting the quaternionic quantities $Q(m)$ and $Q_H(m)$; the complex clauses $C(m)$ and $C_H(m)$ used here remain unchanged. This scope is explicit at the start of the correction, reprinted in *Peter D. Lax, Selected Papers II*, [p. 567](https://books.google.com.hk/books?id=lzGcjfNj7vMC&pg=PA567), with a directly accessible [search excerpt from that page](https://books.google.com.hk/books?jscmd=SearchWithinVolume2&q=error&vid=lzGcjfNj7vMC&hl=en).

Only the upper bound in (5) is needed. It follows from the complex nonsingular-pencil bound $C(m)=2b+2$: if every nonzero $T(v)$ is invertible, then the matrices $T(v)+itI$ are invertible for every $(v,t)\ne0$, since $T(v)$ is Hermitian. The resulting nonsingular complex pencil has one extra real parameter. Thus a nonsingular Hermitian pencil with sixteen real parameters implies

$$
16\le C_H(m)=2\nu_2(m)+1,
\qquad\text{hence}\qquad256\mid m.
\tag{6}
$$

The required complex upper bound can be recovered without any quaternionic statement. From an $r$-parameter nonsingular complex pencil $A(x)$ of size $m$, form

$$
\begin{pmatrix}sI&A(x)\\A(x)^*&-sI\end{pmatrix}+itI.
$$

This is a nonsingular complex pencil with $r+2$ parameters and size $2m$: the Hermitian part squares to $\operatorname{diag}(s^2I+AA^*,s^2I+A^*A)$, and adding $itI$ preserves nonsingularity away from the origin. After $e$ iterations, realification and the Adams nonsingular real matrix bound imply

$$
r+2e\le\rho(2^{e+1}m),
\qquad
\rho(2^{4d+c}m_0)=8d+2^c\quad(0\le c<4).
$$

Choose $e\ge0$ with $b+e\equiv0$ or $1\pmod4$. Then $\rho(2^{e+1}m)=2(b+e)+2$, yielding $r\le2b+2$ and hence (6).

## Exact complete leakage

If $256$ does not divide $m=\operatorname{rank}P$, (6) implies that there are a real unit vector $v\in S^{15}$ and a nonzero $u\in\operatorname{ran}P$ with $T(v)u=0$. Define

$$
w=\frac{G^{1/2}u}{\|G^{1/2}u\|}.
$$

Then $\|w\|=1$ and (4) gives

$$
\boxed{
PQ_vH_D^{-1/2}w=0,
\qquad
\|(I-P)Q_vH_D^{-1/2}w\|=1.
}
\tag{7}
$$

Equivalently,

$$
\boxed{
256\nmid\operatorname{rank}P
\quad\Longrightarrow\quad
\max_{v\in S^{15}}
\|(I-P)Q_vH_D^{-1/2}P\|=1.
}
\tag{8}
$$

The converse implication needed for a stable multiplicity criterion is

$$
\boxed{
\max_{v\in S^{15}}
\|(I-P)Q_vH_D^{-1/2}P\|<1
\quad\Longrightarrow\quad
256\mid\operatorname{rank}P.
}
\tag{9}
$$

Indeed, (4) then makes every $T(v)$ invertible. Conversely, if every $T(v)$ is invertible, compactness of $S^{15}$ gives the strict inequality on the left of (9). Divisibility alone does not imply that inequality.

For $F_\alpha=L_\alpha G^{-1/2}$, a convenient sufficient condition in (9) is

$$
\left\|\sum_{\alpha=1}^{16}F_\alpha^*F_\alpha\right\|<1.
\tag{10}
$$

This follows by applying Cauchy–Schwarz to $\sum_\alpha v_\alpha F_\alpha w$. In particular, $\sum_\alpha\|F_\alpha\|^2<1$, or the stronger scalar condition $\max_\alpha\|F_\alpha\|<1/4$, suffices. For a rank not divisible by 256, (7) conversely yields the unconditional aggregate bounds

$$
\left\|\sum_{\alpha=1}^{16}F_\alpha^*F_\alpha\right\|\ge1,
\qquad
\sum_{\alpha=1}^{16}\|F_\alpha\|_{\mathrm{HS}}^2\ge1.
\tag{11}
$$

The chosen $v$ and $w$ may depend on $P,N,R$. The vector $w$ may combine several energies, and the theorem does not say that a prescribed charge or a prescribed Dirichlet eigenvector has complete leakage.

## Explicit approximate Clifford criterion

Suppose

$$
\sigma(G)\subset[\varepsilon(1-\eta),\varepsilon(1+\eta)],
\qquad0\le\eta<1,
\qquad
\|L_\alpha\|\le\ell_\alpha\sqrt\varepsilon.
$$

For $|v|=1$, (3) gives

$$
T(v)^2\ge
\varepsilon\left(1-\eta-\sum_\alpha\ell_\alpha^2\right)I.
$$

Consequently,

$$
\boxed{
\eta+\sum_{\alpha=1}^{16}\ell_\alpha^2<1
\quad\Longrightarrow\quad
256\mid\operatorname{rank}P.
}
\tag{12}
$$

In the uniform case this is $\eta+16\ell^2<1$. It is independent of the rank of the compressed space and of the BFSS parameter $N$. For example, a fixed band aspect ratio and uniformly vanishing normalized leakage eventually force either an empty space or at least 256 states.

For comparison with a usual approximate Clifford presentation, $A_\alpha=T_\alpha/\sqrt\varepsilon$ obey

$$
\|A_\alpha^2-I\|\le\eta+\ell_\alpha^2,
\qquad
\|\{A_\alpha,A_\beta\}\|\le2\ell_\alpha\ell_\beta
\quad(\alpha\ne\beta).
\tag{13}
$$

The stronger argument through the entire real pencil avoids accumulating perturbation losses while correcting sixteen generators one at a time. More generally, arbitrary Hermitian matrices $A_\alpha$ with diagonal error at most $d$ and off-diagonal anticommutator error at most $o$ have a nonsingular real pencil, and therefore dimension divisible by 256, whenever $d+(15/2)o<1$. This follows from $\sum_{\alpha<\beta}|v_\alpha v_\beta|\le15/2$ on $S^{15}$.

## Consequence of ultraviolet control

The normalized ultraviolet estimate in [core-count.md, (30)](core-count.md) holds uniformly over all real unit charge directions, with the same right-hand side. Its proof uses only the physical charge form norm and $c_v(\nu)^2=I/2$, both uniform in $v$. The shared radius is selected from Dirichlet eigenvalue pressure before choosing $v$.

For the massive subspace $P$ selected there and a cutoff $\Lambda>E_+$, denote that right-hand side by $\kappa$. Then

$$
\sup_{v\in S^{15}}
\|\mathbf1_{[\Lambda,\infty)}(H_D)Q_vH_D^{-1/2}P\|^2
\le\kappa.
\tag{14}
$$

If $256\nmid\operatorname{rank}P$, use the $v,w$ in (7). The spectral projections $P$, $\mathbf1_{[0,\Lambda)}(H_D)-P$, and $\mathbf1_{[\Lambda,\infty)}(H_D)$ are mutually orthogonal, so

$$
\boxed{
\|\bigl(\mathbf1_{[0,\Lambda)}(H_D)-P\bigr)
Q_vH_D^{-1/2}w\|^2\ge1-\kappa.
}
\tag{15}
$$

At the radius and scale in [core-count.md, (31)](core-count.md), $\Lambda=N^{1/3+\delta}$ and $\kappa=O(N^{-\delta}+N^{-2\delta})$. Thus a nonempty massive subspace of rank at most 255 necessarily transfers almost a full normalized partner norm into the complementary spectrum below that ultraviolet cutoff. This complement includes lower levels omitted from the massive window as well as neighboring and intermediate levels. Isolating the intermediate contribution requires a separate estimate on the lower omitted levels.
