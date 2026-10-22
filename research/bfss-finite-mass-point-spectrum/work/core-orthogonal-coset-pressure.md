# Full concave pressure comparison for orthogonal coset tuples

Batch 75 continuation: the [two-row curvature theorem](core-two-row-curvature-majorization.md) extends the comparison to arbitrary finite sums of harmonic symmetric Spin(10) representations. It does not establish arbitrary mixtures of those new representations with the spinor family treated below, independently rescaled blocks or unrestricted tuples.

## Result

There is an unbounded-rank family of genuinely nine-direction actual BFSS configurations satisfying the complete concave-function comparison

$$
\boxed{\qquad
\frac12\operatorname{Tr}\varphi(A_y^2)
\le\operatorname{Tr}\varphi(M_y),
\qquad \varphi(0)=0,
\qquad}
\tag{1}
$$

for every continuous concave function on the spectral interval. In particular the determinant comparison holds at every $u\ge0$, the oscillator pressure is nonpositive at every time, and the zero-point excess is nonnegative. Neither a spatial null direction nor a commuting spatial direction is present.

Let $L_{ab}=E_{ab}-E_{ba}$ generate the real compact Lie algebra $\mathfrak{so}(10)$, with $0\le a<b\le9$. Let $\pi$ be any finite direct sum of the trivial, 10-dimensional vector, and either 16-dimensional chiral spin representation of $\operatorname{Spin}(10)$. The Lie-algebra differential is used below; the chiral representations need not descend to $SO(10)$. Define

$$
y_i=i\,d\pi(L_{0i}),\qquad i=1,\ldots,9.
\tag{2}
$$

The matrices are traceless Hermitian. Equation (1) holds for every such tuple, as well as after a common real scaling, spatial orthogonal rotation, and simultaneous color-unitary conjugation. Whenever $\pi$ has a nontrivial summand, the tuple has spatial rank nine and no nonzero commuting spatial combination.

The allowed sizes are $N=a+10b+16(c_++c_-)$ with nonnegative integer multiplicities. Taking one vector summand and adding trivial summands gives an example at every $N\ge10$. Arbitrary mixtures of vector and spin summands are included. The proof does not extend to arbitrary $\mathfrak{so}(10)$ representations without an additional representation inequality.

A nontrivial differential of the simple Lie algebra $\mathfrak{so}(10)$ is faithful. The nine $L_{0i}$ are independent, and a combination $\sum_i n_iL_{0i}$ commuting with every $L_{0j}$ has all $n_i=0$. This proves the spatial-rank and commuting-direction assertions, even in the presence of repeated or trivial summands.

This is a seventy-fourth-batch derivation, pending independent review. The exact unit `ENTRY.md` was reread in full; the forum was closed and no partner unit was used. The theorem advances the true averaged $M=L^*L$ comparison, and is not a pointwise-in-spinor assertion. The unrestricted nine-direction comparison and the original increasing-rank positive point-spectrum question remain open.

## Curvature reduction

Keep the definitions

$$
\begin{gathered}
D_i=\operatorname{ad}_{y_i},\qquad
\Lambda=\sum_iD_i^2,\qquad
A=\sum_i\gamma_i\otimes D_i,\qquad
D w=(D_iw)_i,\\
M_{ij}=\delta_{ij}\Lambda-D_jD_i,\qquad
H=M+DD^*=I_9\otimes\Lambda+C_B,\\
C_A=A^2-I_{16}\otimes\Lambda
=\sum_{i<j}\gamma_i\gamma_j\otimes[D_i,D_j],\qquad
(C_B)_{ij}=[D_i,D_j].
\end{gathered}
\tag{3}
$$

Let $\rho$ be the induced unitary Lie-algebra representation on traceless complex color matrices. Since $[L_{0i},L_{0j}]=-L_{ij}$,

$$
[D_i,D_j]=\rho(L_{ij}).
\tag{4}
$$

Write $C_G=-\sum_{0\le a<b\le9}\rho(L_{ab})^2$ and $C_K=-\sum_{1\le i<j\le9}\rho(L_{ij})^2$ for the positive Casimirs of $\mathfrak{so}(10)$ and $\mathfrak{so}(9)$. Then

$$
\Lambda=C_G-C_K,
\tag{5}
$$

so $\Lambda$ commutes with the entire $\mathfrak{so}(9)$ action. Decompose the color space into $\mathfrak{so}(9)$ isotypic components and diagonalize $\Lambda$ on each multiplicity space. Every resulting color sector is an irreducible $\mathfrak{so}(9)$ module $R$ with

$$
\Lambda=qI_R,\qquad q\ge0.
\tag{6}
$$

The operators $A^2$ and $H$ preserve these sectors. The individual $D_i$ need not preserve them; that is why $H$, rather than $M$, is used first.

Let $V$ and $S$ denote the vector and spin representations of $\mathfrak{so}(9)$, of dimensions 9 and 16. On $S$, the generators are $\frac12\gamma_i\gamma_j$, so their Casimir is 9. The Casimir of $V$ is 8. Therefore, on an irreducible summand $T$ of the indicated tensor product,

$$
\begin{aligned}
C_A\big|_{T\subset S\otimes R}&=9+c(R)-c(T),\\
C_B\big|_{T\subset V\otimes R}&=\frac{8+c(R)-c(T)}2.
\end{aligned}
\tag{7}
$$

These follow by expanding the total Casimir of a tensor product. In particular, the spectral calculation is finite-dimensional Lie-algebra algebra; no differential Dirac operator or asymptotic spectral formula is an assumption.

## Color type

The restrictions of the allowed $\mathfrak{so}(10)$ summands to $\mathfrak{so}(9)$ are

$$
1\downarrow=1,\qquad 10\downarrow=1\oplus V,
\qquad16_+\downarrow=S,\qquad16_-\downarrow=S.
\tag{8}
$$

The representations $1,V,S$ are self-dual. Their products satisfy

$$
\begin{gathered}
V\otimes V=1\oplus\Lambda^2V\oplus\operatorname{Sym}_0^2V,\\
S\otimes S=\bigoplus_{p=0}^4\Lambda^pV,
\qquad V\otimes S=S\oplus R_{128}.
\end{gathered}
\tag{9}
$$

The middle identity follows directly from the Clifford-monomial basis of $\operatorname{End}(S)$: products of zero through four distinct gamma matrices form $1+9+36+84+126=256$ independent matrices. Clifford multiplication $V\otimes S\to S$ gives the last decomposition; its kernel is $R_{128}$.

Consequently the only nontrivial color types in $\operatorname{End}(\pi)$ are

$$
V,\quad\Lambda^2V,\quad\operatorname{Sym}_0^2V,\quad
\Lambda^3V,\quad\Lambda^4V,\quad S,\quad R_{128},
\tag{10}
$$

with dimensions $9,36,44,84,126,16,128$, respectively. Removing the scalar identity to obtain traceless color space cannot introduce any other type. Multiplicities are unrestricted.

## Exact curvature spectrum

The following table gives the complete spectra determined by (7). The notation $x^m$ means eigenvalue $x$ with multiplicity $m$; it does not mean a power of the number $x$.

| Color type $R$ | Spectrum of $C_A$ on $S\otimes R$ | Spectrum of $C_B$ on $V\otimes R$ |
| --- | --- | --- |
| $V$, dimension 9 | $8^{16},\ (-1)^{128}$ | $8^1,\ 1^{36},\ (-1)^{44}$ |
| $\Lambda^2V$, dimension 36 | $14^{16},\ 5^{128},\ (-2)^{432}$ | $7^9,\ 2^{84},\ (-1)^{231}$ |
| $\operatorname{Sym}_0^2V$, dimension 44 | $9^{128},\ (-2)^{576}$ | $9^9,\ 1^{231},\ (-2)^{156}$ |
| $\Lambda^3V$, dimension 84 | $18^{16},\ 9^{128},\ 2^{432},\ (-3)^{768}$ | $6^{36},\ 3^{126},\ (-1)^{594}$ |
| $\Lambda^4V$, dimension 126 | $20^{16},\ 11^{128},\ 4^{432},\ (-1)^{768},\ (-4)^{672}$ | $5^{84},\ 4^{126},\ (-1)^{924}$ |
| $S$, dimension 16 | $18^1,\ 10^9,\ 4^{36},\ 0^{84},\ (-2)^{126}$ | $4^{16},\ (-\tfrac12)^{128}$ |
| $R_{128}$ | $19^9,\ 13^{36},\ 9^{128},\ 7^{126},\ 3^{231},\ (-1)^{594},\ (-3)^{924}$ | $(\tfrac{17}{2})^{16},\ 4^{128},\ (\tfrac12)^{432},\ (-\tfrac32)^{576}$ |

For completeness, these tables can be reconstructed from short tensor-product rules. In orthogonal highest-weight coordinates for $\mathfrak{so}(9)$,

$$
c(\mu)=\sum_{i=1}^4\mu_i(\mu_i+2r_i),
\qquad r=(7/2,5/2,3/2,1/2).
\tag{11}
$$

The summands of $S\otimes\Lambda^pV$, for $0\le p\le4$, have highest weights

$$
(\underbrace{3/2,\ldots,3/2}_{k},
 \underbrace{1/2,\ldots,1/2}_{4-k}),
\qquad k=0,\ldots,p,
\tag{12}
$$

with dimensions $16,128,432,768,672$ and Casimirs $9+k(10-k)$. The successive gamma-contraction maps give this decomposition. Since $c(\Lambda^pV)=p(9-p)$, this yields all form rows of the spin column.

For $1\le p\le4$,

$$
V\otimes\Lambda^pV
=\Lambda^{p+1}V\oplus\Lambda^{p-1}V\oplus T_p,
\tag{13}
$$

where $T_p$ is the traceless hook component of highest weight $(2,1,\ldots,1,0,\ldots,0)$ with $p-1$ ones. At $p=4$, $\Lambda^5V\simeq\Lambda^4V$. The hook dimensions are $44,231,594,924$, and their Casimirs are $p(9-p)+10$. Equation (7) gives the vector-curvature eigenvalues $p$, $9-p$, and $-1$ with the multiplicities displayed above.

The other needed decompositions are

$$
\begin{aligned}
S\otimes\operatorname{Sym}_0^2V&=R_{576}\oplus R_{128},\\
V\otimes\operatorname{Sym}_0^2V&=R_{156}\oplus R_{231}\oplus V,\\
V\otimes R_{128}&=R_{576}\oplus R_{432}\oplus R_{128}\oplus S.
\end{aligned}
\tag{14}
$$

Here $R_{576}$ has highest weight $(5/2,1/2,1/2,1/2)$ and Casimir 29; $R_{156}$ is $\operatorname{Sym}_0^3V$, with Casimir 30. For the first line, gamma contraction $c(T)_b=\sum_a\gamma_aT_{ab}$ of a symmetric traceless spin tensor lands in the gamma-traceless vector-spinors $R_{128}$. It is onto: if $\sum_a\gamma_aw_a=0$, the tensor $T_{ab}=(\gamma_aw_b+\gamma_bw_a)/11$ is symmetric traceless and satisfies $c(T)=w$. The kernel has dimension $704-128=576$ and the stated highest weight. The second line is the ordinary symmetric-tensor trace decomposition. The third follows by tensoring $V\otimes S=S\oplus R_{128}$ once more and using the first two form spin decompositions.

Finally,

$$
S\otimes R_{128}
=V\oplus\Lambda^2V\oplus\Lambda^3V\oplus\Lambda^4V
\oplus\operatorname{Sym}_0^2V\oplus T_2\oplus T_3\oplus T_4.
\tag{15}
$$

To obtain (15), tensor the last identity in (9) by $S$, substitute the Clifford decomposition $S\otimes S=\bigoplus_{p=0}^4\Lambda^pV$, use (13), and cancel the common form summands. This also derives the last row without a separate tensor-product lookup. All stated dimensions can be checked by

$$
\dim R_\mu
=\prod_i\frac{\mu_i+r_i}{r_i}
\prod_{i<j}
\frac{(\mu_i+r_i)^2-(\mu_j+r_j)^2}{r_i^2-r_j^2}.
\tag{16}
$$

## Finite majorization certificate

For each row of the curvature table, with $n=\dim R$, the exact decreasing lists obey

$$
\boxed{\qquad
\lambda(C_A\oplus0_{2n})
\succ\lambda(C_B\oplus C_B).
\qquad}
\tag{17}
$$

Both lists have $18n$ entries and sum zero. The following complete certificate checks every partial sum using only integers. It doubles all eigenvalues to avoid half integers. No matrix eigenvalue routine or floating-point arithmetic is used.

```python
rows = [
    (9, [(16,16),(-2,128)], [(16,1),(2,36),(-2,44)]),
    (36, [(28,16),(10,128),(-4,432)],
         [(14,9),(4,84),(-2,231)]),
    (44, [(18,128),(-4,576)], [(18,9),(2,231),(-4,156)]),
    (84, [(36,16),(18,128),(4,432),(-6,768)],
         [(12,36),(6,126),(-2,594)]),
    (126, [(40,16),(22,128),(8,432),(-2,768),(-8,672)],
          [(10,84),(8,126),(-2,924)]),
    (16, [(36,1),(20,9),(8,36),(0,84),(-4,126)],
         [(8,16),(-1,128)]),
    (128, [(38,9),(26,36),(18,128),(14,126),(6,231),
           (-2,594),(-6,924)],
          [(17,16),(8,128),(1,432),(-3,576)]),
]
for n, spin, vector in rows:
    assert sum(m for _,m in spin) == 16*n
    assert sum(m for _,m in vector) == 9*n
    left = sorted([x for x,m in spin for _ in range(m)]
                  + [0]*(2*n), reverse=True)
    right = sorted([x for x,m in vector for _ in range(2*m)],
                   reverse=True)
    gap = 0
    for x,y in zip(left,right):
        gap += x-y
        assert gap >= 0
    assert len(left) == len(right) == 18*n and gap == 0
    print(n, "all partial sums verified")
```

The embedded certificate was executed with `uv run python -` and printed the seven color dimensions, each with all partial sums verified. The trivial color type has zero curvature and needs no calculation.

On a sector (6), add $q$ to every entry of (17). Positivity of $A^2$ and $H$ gives nonnegative shifted entries. The table also shows $\lambda_{\max}(C_B)\le\lambda_{\max}(C_A)$ on every sector, so $[0,\|A\|^2]$ contains the spectra of $H$, $\Lambda$ and $M$ as well. Concavity therefore gives

$$
\frac12\operatorname{Tr}_{S\otimes R}\varphi(qI+C_A)
+n\varphi(q)
\le\operatorname{Tr}_{V\otimes R}\varphi(qI+C_B).
\tag{18}
$$

Sum (18) over every color sector and its multiplicity:

$$
\frac12\operatorname{Tr}\varphi(A^2)
+\operatorname{Tr}\varphi(\Lambda)
\le\operatorname{Tr}\varphi(H).
\tag{19}
$$

For positive $M$ and $DD^*$, trace concavity with $\varphi(0)=0$ gives

$$
\operatorname{Tr}\varphi(H)
\le\operatorname{Tr}\varphi(M)+\operatorname{Tr}\varphi(DD^*)
=\operatorname{Tr}\varphi(M)+\operatorname{Tr}\varphi(\Lambda).
\tag{20}
$$

One direct proof of the first inequality pinches the positive Gram matrix with diagonal blocks $M$ and $DD^*$; its nonzero spectrum is that of $M+DD^*$. The last equality uses $D^*D=\Lambda$ and $\varphi(0)=0$. Cancelling (19)–(20) proves (1). Common color kernels and all fermionic and bosonic zero modes remain in this argument.

## Two concrete configurations

In the vector representation, (2) is unitarily equivalent, up to a common sign, to the star tuple

$$
y_i=E_{0i}+E_{i0}\in M_{10}(\mathbb C),\qquad i=1,\ldots,9.
\tag{21}
$$

The traceless color space splits into a scalar, two vectors, an antisymmetric tensor, and a symmetric traceless tensor, with $\Lambda$ respectively equal to $20,8,12,2,2$. The exact fermion spectrum is

$$
\lambda(A^2)=0^{1008},\ 7^{256},\ 11^{256},\ 16^{32},\ 20^{32}.
\tag{22}
$$

A separate calculation of the rank update $M=H-DD^*$ gives

$$
\begin{aligned}
\lambda(M)={}&0^{166},\ 1^{240},\ 3^{231},\ 4^{84},\\
&7^{80},\ 9^{44},\ 13^{36},\ 16^1,\ 19^9.
\end{aligned}
\tag{23}
$$

The only coupled multiplicity block is a two-by-two update in the vector type. If $Q_j=E_{0j}-E_{j0}$ and $T=\operatorname{diag}(-9,1,\ldots,1)/\sqrt{90}$, then

$$
D_iQ_j=E_{ij}+E_{ji}-2\delta_{ij}E_{00},
\qquad
\left|\left\langle T,D_i\frac{Q_j}{\sqrt2}\right\rangle\right|^2
=\frac{20}{9}\delta_{ij}.
\tag{24}
$$

The two component squared norms are $20/9$ and $88/9$. The resulting $M$ multiplicity block is

$$
\frac19\begin{pmatrix}11&-4\sqrt{110}\\-4\sqrt{110}&160\end{pmatrix},
\tag{25}
$$

with eigenvalues 0 and 19. All other updates are scalar on multiplicity space. Equations (22)–(23) are an additional explicit illustration; the general theorem above does not depend on the coupled-block calculation.

For a chiral spin representation, (2) can be written $y_i=\gamma_i/2$ in a compatible Clifford basis. Its traceless color space is $\bigoplus_{p=1}^4\Lambda^pV$. Direct Clifford commutation gives $\Lambda=p$ for even $p$ and $\Lambda=9-p$ for odd $p$. The curvature table consequently gives

$$
\begin{aligned}
\lambda(A^2)={}&0^{1104},\ 3^{1536},\ 7^{256},\ 8^{864},\\
&15^{256},\ 16^{32},\ 24^{32}.
\end{aligned}
\tag{26}
$$

Both examples lie beyond the sufficient one-sided curvature range in [the preceding determinant criterion](core-averaged-pressure-determinant.md). Already the color $\Lambda^2V$ sector has $\Lambda=2I$ and a spin-curvature eigenvalue 14; the symmetric tensor sector in the vector example has $C_B=-2$ at $\Lambda=2$. The full concave proof succeeds without excluding that endpoint.

## Strict pressure and stability interface

The comparison is strict in a quantified sense for every noncommuting tuple in the class. For arbitrary Hermitian color tuples, the exact second moments are

$$
\frac12\operatorname{Tr}A^4
=8\operatorname{Tr}\Lambda^2+8\mathcal C,
\qquad
\operatorname{Tr}M^2=8\operatorname{Tr}\Lambda^2,
\qquad
\mathcal C=\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2.
\tag{27}
$$

If $-\varphi''\ge k\ge0$ on the spectral interval, apply (1) to $\varphi(s)+ks^2/2$. Equation (27) gives

$$
\operatorname{Tr}\varphi(M)-\frac12\operatorname{Tr}\varphi(A^2)
\ge4k\mathcal C.
\tag{28}
$$

In particular, with $K\ge\max(\|A\|,\|M\|^{1/2})$,

$$
\mathcal P_c\le-c^4f(cK)\mathcal C,
\qquad
f(x)=\frac{\tanh x-x\operatorname{sech}^2x}{x^3},
\qquad f(0)=\frac23.
\tag{29}
$$

The function $f$ is positive and decreasing, as established in the earlier pressure analysis. One may take $K=\|A\|$: the complete concave comparison implies the corresponding top-eigenvalue bound for $M$. The zero-point consequence is the strict lower bound $\operatorname{Tr}\sqrt M-\frac12\operatorname{Tr}|A|\ge\mathcal C/K^3$ when $K>0$.

The all-time perturbation result in [uniform-time pressure stability](core-uniform-time-pressure-stability.md) can therefore be applied with the full majorization coefficient to every noncommuting tuple here, including ones with nontrivial common color kernels. That separate result supplies open neighborhoods; the exact representation theorem itself makes no perturbative assumption.

## Remaining route and provenance

The proof establishes a finite representation class, not the unrestricted pure-curvature or averaged-pressure conjecture. For an arbitrary irreducible $\mathfrak{so}(9)$ color type, (7) still reduces the question to explicit tensor-product Casimirs, but the required majorization has not been proved in general. A universal version would extend (1) to all $\mathfrak{so}(10)$ coset representations. It would still not prove the assertion for arbitrary nine Hermitian matrices.

A proposed entropy shortcut in the unrestricted curvature problem also failed. Let $F_{ij}=t(E_{ij}-E_{ji})$ on vector color, let $X=I+C_A$, and put $J(X)=-\log\det X$. The commuting pinches $P_i(X)=(X+\gamma_iX\gamma_i)/2$ remove the curvature edges incident to direction $i$. Here $C_A$ has eigenvalues $8t$ with multiplicity 16 and $-t$ with multiplicity 128. After one pinch the nonzero curvature eigenvalues are $7t$ with multiplicity 16 and $-t$ with multiplicity 112. Thus

$$
\frac{\sum_{i=1}^9[J(X)-J(P_iX)]}{J(X)}
\longrightarrow\frac98\qquad(t\uparrow1).
\tag{30}
$$

A putative degree-two factor of two in this pinching estimate cannot be used. This is a failure of an intermediate bound, not a counterexample to the desired determinant comparison.

The curvature table, Casimir reduction, finite partial-sum certificate, and representation-family theorem are internal derivations. A helper derived the star tuple's exact bosonic spectrum and identified the failed pinching estimate. Exploratory representation computations suggested the broader family, but no floating-point spectrum or unproved extrapolation is a premise of (1). Targeted literature searches on Clifford determinant and block-matrix majorization supplied no external premise of the theorem.

The result supplies additional actual noncommuting full-nine centers for the local quantum heat comparison at every time. It neither proves that physical low-energy packets select these centers nor supplies the source-weighted global assembly required by the original spectral problem.
