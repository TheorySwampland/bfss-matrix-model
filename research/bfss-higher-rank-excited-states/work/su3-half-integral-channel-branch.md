# SU(3) half-integral channel branch

Date: 2026-10-12. Status: exact finite representation and physical normalizer argument, pending independent review. The unit [ENTRY.md](../ENTRY.md), current [STATUS.md](../STATUS.md), and [eighteenth batch](../output/batch-018.md) were read. This note extends the stable physical channel construction to half-integral ordinary labels. It uses the established finite occupation minimum and exact scalar harmonic rule; no interacting approximation is introduced.

## Result

Fix half-integral $m>4$ and $r$ with $\tfrac12\le r\le m$, and set

$$
p_* =\left\lceil\frac{m+r-4}{2}\right\rceil.
\tag{1}
$$

For every half-integral $\lambda=(n,b,m,r)$ with $n\ge b$ and sufficiently large $b$, there is one physical internal SU(2) type $\mu$ such that

$$
\boxed{
b-2\le\mu_1\le b+2,\qquad
(\mu_2,\mu_3,\mu_4)=O_{m,r}(1),\qquad
N_{\min}(\mu)=2p_*.
}
\tag{2}
$$

The same $\mu$ supplies a $2+1$ channel for each prescribed total conjugation sign $\chi=\pm1$. More precisely, for some integer $D\ge0$,

$$
V_\lambda\subset44\otimes V_\mu\otimes\mathcal H_D,
\qquad
V_\lambda\subset44\otimes V_\mu\otimes\mathcal H_{D+1}.
\tag{3}
$$

The outer $44$ has even slow fermion parity, so the two channels in (3) have opposite canonical conjugation signs. All bounds are uniform in $n\ge b$, including $n=b$. In particular, neither a first-row parity adjustment nor an extra neutral pair is required.

## Parity allocation

Let $G=\operatorname{Spin}(9)$, $H=\operatorname{Spin}(8)$ fix the internal Cartan direction, and $K=\operatorname{Spin}(7)$ fix an independent pair of slow vectors. At neutral occupation $2p$, retain the purely bosonic submodule

$$
K_p^{\rm bos}=\operatorname{Sym}^p(8_v)\otimes\operatorname{Sym}^p(8_v).
\tag{4}
$$

Use the outer slow representation $44$ and the inner slow representation $128$. This is a submodule of the complete physical oscillator fiber; the bosonic occupation (4) is neutral, and the inner slow factor is odd.

The half-integral witness in the [fixed-tail channel calculation](su2-fixed-tail-channel-branch.md#two-vector-minimum) can always be allocated this way. To make the allocation explicit, let $H_a=(a,0,0)$ and $S=(\tfrac12,\tfrac12,\tfrac12)$ be Spin(7) representations. The restrictions

$$
44|_K=H_2\oplus2H_1\oplus3H_0,
\qquad
128|_K=2\cdot48\oplus4S\supset H_1\otimes S
\tag{5}
$$

imply

$$
44|_K\otimes\operatorname{Sym}^p(1\oplus7)\supset H_a
\quad(0\le a\le p+2),
\tag{6}
$$

$$
128|_K\otimes\operatorname{Sym}^p(1\oplus7)\supset H_l\otimes S
\quad(0\le l\le p+1).
\tag{7}
$$

For $l\ge1$, (7) follows by taking $H_{l-1}$ in the symmetric power and the Cartan component $H_l\subset H_1\otimes H_{l-1}$; for $l=0$, use a copy of $S$.

Put $M=m-\tfrac12$ and $R=r-\tfrac12$. Whenever $m+r\le2p+4$, there are integers

$$
a+l=M+R,\qquad R\le a\le p+2,\qquad R\le l\le p+1.
\tag{8}
$$

Indeed, $2R\le M+R\le2p+3$ implies $R\le p+1$, and the permitted sum interval is exactly $[2R,2p+3]$. The harmonic product contains $(M,R,0)$, and its Cartan product with $S$ contains $(m,r,\tfrac12)$. This last type occurs in $V_\lambda|_K$ through the intermediate Spin(8) weight $(b,m,r,\tfrac12)$. Thus, with

$$
B_p=128|_H\otimes K_p^{\rm bos},
\tag{9}
$$

one has $\operatorname{Hom}_K(V_\lambda,44|_K\otimes B_p|_K)\ne0$ at $p=p_*$. This records only the parity allocation of the existing finite witness; it does not substitute a connected character test for the physical normalizer argument below.

## Stable internal label

By tensor reciprocity, there are constituents $\eta\subset V_\lambda\otimes44$ and $\beta\subset B_{p_*}$ whose restrictions to $K$ share an irreducible type. Both $\eta$ and $\beta$ are half-integral: $44$ and $K_p^{\rm bos}$ are integral, while $\lambda$ and $128$ are spinorial. In particular,

$$
|\eta_i-\lambda_i|\le2,\qquad |\beta_4|\ge\tfrac12.
\tag{10}
$$

The bounded shift in (10) follows from the finite weights of $44$, as in the [stable physical lift](su2-fixed-tail-channel-branch.md#stable-physical-lift).

The common Spin(7) type gives

$$
\eta_3\le\beta_1,\qquad
\eta_4\le\beta_2,\qquad
|\beta_4|\le\eta_3.
\tag{11}
$$

For all sufficiently large $b$, $\eta_2\ge\beta_1$, since $B_{p_*}$ is fixed and finite. Define

$$
\mu=\left(\eta_2,\max\{\eta_3,\beta_2\},
\max\{\eta_4,\beta_3\},|\beta_4|\right).
\tag{12}
$$

This is a dominant half-integral Spin(9) weight. Equations (11) show both the internal interlacing

$$
\mu_1\ge\beta_1\ge\mu_2\ge\beta_2\ge\mu_3\ge\beta_3
\ge\mu_4\ge|\beta_4|
\tag{13}
$$

and the scalar-channel inequalities

$$
\min(\eta_i,\mu_i)\ge\max(\eta_{i+1},\mu_{i+1}),
\qquad i=1,2,3.
\tag{14}
$$

Moreover, $\mu_1=\eta_2\in[b-2,b+2]$, while every other coordinate is bounded in terms of the fixed tail. No assumption on the gap $n-b$ was used.

## Physical normalizer

The internal color Weyl identification acts on the sphere of Cartan directions by $y\mapsto-y$. Combined with a spatial rotation carrying the reference direction to its negative, it extends the stabilizer from $H$ to its disconnected normalizer. Its nonidentity component induces the Spin(8) outer automorphism

$$
(\beta_1,\beta_2,\beta_3,\beta_4)
\longmapsto
(\beta_1,\beta_2,\beta_3,-\beta_4).
\tag{15}
$$

The exact neutral submodule (9) is invariant under this action: it preserves the odd inner slow factor, the bosonic fast subspace, and the equal opposite-root occupations. Because $\beta_4\ne0$, the two representations in (15) are distinct. Their sum is an induced irreducible representation of the disconnected stabilizer. There is no independent extension sign of a single invariant constituent, as there would be at $\beta_4=0$.

More explicitly, let $j$ represent the nonidentity component. On both the physical fiber and $V_\mu$, $j^2$ is the same central Spin(9) element; it acts by $-1$ on these half-integral constituents. Starting with a nonzero $H$-intertwiner on the $\beta$ component supplied by (13), define its value on the exchanged component by $j_{B_p}A j_\mu^{-1}$. Equality of the two square actions makes this definition consistent, and the resulting map intertwines the full disconnected stabilizer. It is nonzero on the original component.

Thus $\mu$ occurs in the physical internal occupation-$2p_*$ bundle with the actual normalizer identification. The argument does not choose, or change, a parity of $\mu_1$.

## Both conjugation signs

The [exact scalar harmonic rule](minimal-channel-orbit.md#exact-statement) applies to the common half-integral pair $\eta,\mu$. Put

$$
D=\sum_{i=1}^4|\eta_i-\mu_i|,\qquad
d_i=\min(\eta_i,\mu_i)-\max(\eta_{i+1},\mu_{i+1}),
\qquad a_4=\min(\eta_4,\mu_4).
\tag{16}
$$

Here $d_i\ge0$ by (14), and $a_4\ge\tfrac12$ by half-integrality. Consequently

$$
\sum_{L\ge0}
\dim\operatorname{Hom}_G(V_\eta,V_\mu\otimes\mathcal H_L)t^L
=t^D\prod_{i=1}^3(1+t^2+\cdots+t^{2d_i})
(1+t+\cdots+t^{2a_4})
\tag{17}
$$

has nonzero coefficients at both $L=D$ and $L=D+1$. Since $44$ is self-dual, $\eta\subset\lambda\otimes44$ is equivalent to $\lambda\subset\eta\otimes44$. Composing the two nonzero representation embeddings gives (3).

In the established physical $2+1$ channel convention, internal SU(2) conjugation is a gauge transformation and acts trivially on physical internal states. The remaining action is outer slow fermion parity times the antipodal action on the relative harmonic. The selected outer factor is $44$, hence even. Therefore the two terms in (3) have signs $(-1)^D$ and $(-1)^{D+1}$. They use exactly the same physical internal type and the same neutral occupation. This direct construction avoids inferring sign preservation from an unsigned truncation of an arbitrary intermediate label.

Finally, the already proved weight bound $\sigma_1+\sigma_2\le4+N$ and the target inequalities $\sigma_1\ge m$, $\sigma_2\ge r$ exclude every neutral level below $2p_*$. If the physical $\mu$ constructed above admitted such a lower level, either scalar coupling in (3) would give a forbidden lower-level total channel. Hence its exact minimum is $N_{\min}(\mu)=2p_*$, proving (2) for both signs.

The actual SU(2) lower and upper form estimates can now use this finite input without changing their analytic argument. This note establishes the physical channel and its sign, not an independent global nonbinding theorem.
