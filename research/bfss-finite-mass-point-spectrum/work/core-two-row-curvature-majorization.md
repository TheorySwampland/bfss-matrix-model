# Curvature majorization for every two-row representation

## Result

The full curvature majorization is now proved for every irreducible $\mathfrak{so}(9)$ color representation of highest weight

$$
(p,q,0,0),\qquad p\ge q\ge0,\qquad p,q\in\mathbb Z.
\tag{1}
$$

If its dimension is $n$, and $\rho$ denotes the anti-Hermitian Lie-algebra action, set

$$
C_A=\sum_{i<j}\gamma_i\gamma_j\otimes\rho(L_{ij}),
\qquad
(C_B)_{ij}=\rho(L_{ij}).
\tag{2}
$$

Then

$$
\boxed{\qquad
\lambda(C_A\oplus0_{2n})
\succ\lambda(C_B\oplus C_B).
\qquad}
\tag{3}
$$

This is an infinite highest-weight theorem, proved by exact rational polynomial positivity. It is not an extrapolation from finitely many representations.

As an actual BFSS consequence, let $\pi$ be any finite direct sum of traceless symmetric-tensor representations $\mathcal H_\ell(\mathbb R^{10})$ of arbitrary degrees $\ell\ge0$, with arbitrary multiplicities. For

$$
y_i=i\,d\pi(L_{0i}),\qquad i=1,\ldots,9,
\tag{4}
$$

the complete averaged oscillator comparison holds:

$$
\boxed{\qquad
\frac12\operatorname{Tr}\varphi(A_y^2)
\le\operatorname{Tr}\varphi(M_y)
\qquad}
\tag{5}
$$

for every continuous concave $\varphi$ with $\varphi(0)=0$ on the spectral interval. Thus the determinant comparison and oscillator-pressure sign hold at every time. If $\pi$ is nontrivial, the tuple has spatial rank nine and no commuting spatial direction. All common color kernels and all zero modes are included.

This extends the vector and trivial part of [the finite representation family](core-orthogonal-coset-pressure.md) to symmetric tensors of arbitrary degree. Adding arbitrary chiral-spinor summands to this new family is not asserted: their mixed color sectors need not have the form (1). The earlier finite spinor family remains covered by its separate proof.

This is a seventy-fifth-batch derivation, pending independent review. The exact unit `ENTRY.md` was reread in full. The forum was closed and no partner unit was used. The arbitrary four-coordinate $\mathfrak{so}(9)$ theorem, the unrestricted nine-matrix pressure comparison, and the original increasing-rank positive point-spectrum question remain open.

## Spectrum for a two-row weight

Write $d=p-q$. Use the polynomial Weyl-dimension expression

$$
\mathscr D(\mu)=
\prod_{i=1}^4\frac{\mu_i+r_i}{r_i}
\prod_{i<j}
\frac{(\mu_i+r_i)^2-(\mu_j+r_j)^2}{r_i^2-r_j^2},
\qquad r=(7/2,5/2,3/2,1/2).
\tag{6}
$$

In the formulas below, its polynomial extension is evaluated also on a boundary branch that is not dominant; every such branch has dimension zero. Put $n=\mathscr D(p,q,0,0)$.

The spin curvature has the four ordered levels

$$
a=2q+d+12,\qquad b=d+7,\qquad c=5-d,
\qquad e=-2q-d,
\tag{7}
$$

with respective multiplicities

$$
\begin{aligned}
m_a&=\mathscr D(p-\tfrac12,q-\tfrac12,\tfrac12,\tfrac12),\\
m_b&=\mathscr D(p-\tfrac12,q+\tfrac12,\tfrac12,\tfrac12),\\
m_c&=\mathscr D(p+\tfrac12,q-\tfrac12,\tfrac12,\tfrac12),\\
m_e&=\mathscr D(p+\tfrac12,q+\tfrac12,\tfrac12,\tfrac12).
\end{aligned}
\tag{8}
$$

The vector curvature has the ordered levels

$$
p+7,\qquad q+6,\qquad2,\qquad1-q,\qquad-p,
\tag{9}
$$

with respective multiplicities

$$
\begin{aligned}
n_P&=\mathscr D(p-1,q,0,0),&
 n_Q&=\mathscr D(p,q-1,0,0),\\
n_2&=\mathscr D(p,q,1,0),&
 n_N&=\mathscr D(p,q+1,0,0),\\
n_L&=\mathscr D(p+1,q,0,0).
\end{aligned}
\tag{10}
$$

These spectra follow from the tensor-product Casimir identities already derived in the preceding note:

$$
C_A\big|_{T\subset S\otimes R}=9+c(R)-c(T),
\qquad
C_B\big|_{T\subset V\otimes R}
=\frac{8+c(R)-c(T)}2,
\tag{11}
$$

where $c(\mu)=\sum_i\mu_i(\mu_i+2r_i)$. Tensoring a two-row weight by the spin representation gives exactly the four possible dominant weights in (8). Tensoring by the vector gives the five possible dominant weights in (10). The zero dimensions at $p=q$ or $q=0$ remove absent branches without changing the formulas.

In particular,

$$
\sum m_\bullet=16n,\qquad
\sum n_\bullet=9n,
\qquad
\operatorname{Tr}C_A=\operatorname{Tr}C_B=0.
\tag{12}
$$

The retained certificate verifies both dimension identities and both zero-trace identities as exact polynomial identities, before checking any sign.

## Reduction to three thresholds

Define the positive-part gap

$$
F(t)=\operatorname{Tr}(C_A-t)_+
+2n(-t)_+
-2\operatorname{Tr}(C_B-t)_+.
\tag{13}
$$

For equal-length lists with equal sum, $F(t)\ge0$ for every real $t$ is equivalent to (3). The gap is continuous and piecewise linear. Its derivative jumps upward only at a spin level or at zero; at a vector level it jumps downward. A negative minimum would therefore occur at a spin level or zero. The extreme spin levels in (7) enclose the vector spectrum and give gap zero. It remains to check only

$$
t=b=d+7,\qquad t=c=5-d,\qquad t=0.
\tag{14}
$$

First assume $q\ge1$.

At $b$, the exact expression is

$$
F(b)=m_a(2q+5)-2n_Pq-2n_Q(q-d-1)_+.
\tag{15}
$$

Define $P_{b,0}=m_a(2q+5)-2n_Pq$ and $P_{b,1}=P_{b,0}-2n_Q(q-d-1)$. Both are polynomials with nonnegative rational coefficients in $d,q$. They are the two branches of (15), so $F(b)\ge0$.

At zero, retaining the possibly negative term $m_c(5-d)$ gives the lower bound

$$
\begin{aligned}
F(0)\ge P_0
={}&m_a(2q+d+12)+m_b(d+7)+m_c(5-d)\\
&-2\bigl[n_P(q+d+7)+n_Q(q+6)+2n_2\bigr].
\end{aligned}
\tag{16}
$$

The polynomial $P_0$ also has nonnegative rational coefficients in $d,q$, so $F(0)\ge0$. The assumption $q\ge1$ is used here to exclude the vector level $1-q$ from the positive part.

For the remaining threshold define

$$
P_c=m_a(2q+2d+7)+m_b(2d+2)
-2\bigl[n_P(q+2d+2)+n_Q(q+d+1)\bigr].
\tag{17}
$$

Then

$$
F(c)=P_c-2n_2(d-3)_+-2n_N(d-q-4)_+
+2n(d-5)_+.
\tag{18}
$$

There are three regions.

* For $0\le d\le3$, (18) equals $P_c$, whose rational coefficients in $d,q$ are nonnegative.
* For $3\le d\le q+4$, it is at least $P_c-2n_2(d-3)$. This polynomial again has nonnegative rational coefficients in $d,q$; the omitted $2n(d-5)_+$ only helps.
* For $d\ge q+4$, put $d=q+4+z$, with $z\ge0$. Since $q\ge1$, every positive part in (18) is now linear. Its exact factorization is

$$
\begin{aligned}
F(c)={1\over302400}
&\left[\prod_{j=1}^5(q+j)\right](2q+5)
\left[\prod_{j=7}^{10}(z+2q+j)\right](z+3q+11)\\
&\times\bigl(6z^2+18zq+59z+12q^2+87q+138\bigr),
\end{aligned}
\tag{19}
$$

which is positive on this region. This proves all three threshold inequalities for $q\ge1$.

## One-row boundary

When $q=0$, only the spin levels $-p$ and $p+7$ have nonzero multiplicity, and these are also the vector extremes. The only nontrivial threshold is zero. For $p\ge1$ its exact value is

$$
\begin{aligned}
F(0)
&=\frac{2p(6p-1)}{p+1}\binom{p+7}{7}\\
&=\frac{p(6p-1)(p+2)(p+3)(p+4)(p+5)(p+6)(p+7)}{2520}>0.
\end{aligned}
\tag{20}
$$

The $p=q=0$ representation is trivial. Equations (15)–(20) therefore prove (3) for every two-row weight, including every wall of the dominant chamber.

## Exact polynomial certificate

The complete executable proof is retained in [two-row-curvature-majorization.py](two-row-curvature-majorization.py). Reproduce it with

```text
uv run --with sympy python research/bfss-finite-mass-point-spectrum/work/two-row-curvature-majorization.py
```

It constructs every multiplicity directly from (6), proves (12) by exact expansion, and constructs the threshold polynomials from their displayed definitions. It then expands each relevant polynomial and checks that every rational coefficient is nonnegative. The verification treats $d,q,z$ as symbolic variables; it does not evaluate a finite list of highest weights.

| Polynomial checked | Variable | Number of nonzero rational coefficients |
| --- | --- | ---: |
| $P_{b,0}$ | $d,q$ | 75 |
| $P_{b,1}$ | $d,q$ | 80 |
| $P_0$ | $d,q$ | 88 |
| $P_c$ | $d,q$ | 88 |
| $P_c-2n_2(d-3)$ | $d,q$ | 87 |
| Exact far-region expression after $d=q+4+z$ | $z,q$ | 84 |
| One-row expression after $p=z+1$ | $z$ | 9 |

All seven coefficient checks, both dimension identities, and both trace identities passed. The helper executed this exact source with `uv run --with sympy python /tmp/bfss-skew-pressure/two_row_majorization_proof.py`; the executed source was copied unchanged to the retained path. Its algebraic checks were not repeated after copying. SymPy is used only for exact rational polynomial arithmetic and coefficient signs. The decisive sign claims can also be reproduced by any symbolic system implementing those operations.

## Actual symmetric-tensor coset family

Let

$$
\pi=\bigoplus_{\ell\ge0}m_\ell\mathcal H_\ell(\mathbb R^{10}),
\qquad m_\ell\in\mathbb Z_{\ge0},
\tag{21}
$$

with only finitely many nonzero multiplicities. Here $\mathcal H_\ell$ is the irreducible traceless symmetric-tensor representation, equivalently homogeneous harmonic polynomials of degree $\ell$. Its dimension is

$$
\dim\mathcal H_\ell(\mathbb R^{10})
=\binom{\ell+9}{9}-\binom{\ell+7}{9},
\tag{22}
$$

with an out-of-range binomial interpreted as zero. Degrees $0,1,2,3$ have dimensions $1,10,54,210$.

The restriction to $\operatorname{Spin}(9)$ is

$$
\mathcal H_\ell(\mathbb R^{10})\downarrow
=\bigoplus_{k=0}^{\ell}\mathcal H_k(\mathbb R^9).
\tag{23}
$$

For example, separate the distinguished coordinate $x_0$ from the other nine coordinates in a harmonic polynomial; each nine-dimensional harmonic type of degree $k\le\ell$ has a unique harmonic extension with leading term $x_0^{\ell-k}P_k(x)$, giving (23).

Every term on the right has one-row highest weight $(k,0,0,0)$. Products of two such symmetric tensors decompose into tensor diagrams with at most two rows: the ordinary symmetric-tensor product rule produces two-row diagrams, and orthogonal contractions remove pairs of boxes without adding rows. The representations are self-dual, so every color type in

$$
\operatorname{End}(\pi)
\simeq \pi\otimes\pi^*
\tag{24}
$$

has the form (1). This includes cross terms between different degrees and different copies. Removing the scalar identity to pass to traceless color space preserves that conclusion.

For the actual tuple (4), the exact identities from the preceding coset proof give

$$
[D_i,D_j]=\rho(L_{ij}),\qquad
\Lambda=C_{\mathfrak{so}(10)}-C_{\mathfrak{so}(9)}.
\tag{25}
$$

Thus $\Lambda$ commutes with the curvature representation. Diagonalize it on each color multiplicity space, and write $\Lambda=sI$ on the resulting irreducible sector. Adding $s$ to every entry of (3), then applying concavity, gives

$$
\frac12\operatorname{Tr}\varphi(A^2)
+\operatorname{Tr}\varphi(\Lambda)
\le\operatorname{Tr}\varphi(H),
\qquad H=M+DD^*.
\tag{26}
$$

Trace-concave subadditivity for positive $M,DD^*$ gives

$$
\operatorname{Tr}\varphi(H)
\le\operatorname{Tr}\varphi(M)+\operatorname{Tr}\varphi(DD^*)
=\operatorname{Tr}\varphi(M)+\operatorname{Tr}\varphi(\Lambda).
\tag{27}
$$

The last equality uses $D^*D=\Lambda$ and $\varphi(0)=0$. Cancelling proves (5). The zero-padding and positive shift retain every zero mode. As in the preceding proof, the top partial sum in (3) also ensures that the intermediate $H$ and $\Lambda$ spectra stay within $[0,\|A\|^2]$, so no larger domain of $\varphi$ is needed.

Any nontrivial differential of the simple Lie algebra $\mathfrak{so}(10)$ is faithful. Its nine coset generators are independent, and a combination commuting with all nine must vanish. This proves the stated full-nine and no-commuting-direction properties. Common scalings, spatial orthogonal rotations, and simultaneous color-unitary conjugations preserve (5); independently scaling different representation blocks is not asserted.

## Strict deficit and remaining scope

For these actual tuples the exact moment identity and the complete concave theorem give

$$
\operatorname{Tr}\varphi(M)-\frac12\operatorname{Tr}\varphi(A^2)
\ge4k_\varphi\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2,
\qquad -\varphi''\ge k_\varphi\ge0.
\tag{28}
$$

In particular, with $K\ge\|A\|$ and $f(x)=(\tanh x-x\operatorname{sech}^2x)/x^3$, $f(0)=2/3$,

$$
\mathcal P_c\le
-c^4f(cK)\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2
\qquad(c\ge0).
\tag{29}
$$

The [uniform-time stability theorem](core-uniform-time-pressure-stability.md) therefore supplies actual open neighborhoods of every noncommuting base in this enlarged family, including bases with common color kernels. No repeated stability proof or source-capture claim is needed here.

The new ingredient is the exact three-threshold proof for every two-row color representation. A helper developed and executed the symbolic certificate; the root of this algebra subtask supplied the threshold reduction and the actual representation-family consequence. Exploratory optimizations of arbitrary matrix-valued curvature in color dimensions three and four produced no counterexample, but their outcome is not a premise of any result above.

The four-coordinate highest-weight case remains unresolved. The dimension-weighted spin/vector coupling gives a natural conditional-expectation comparison, but it does not yet provide the stronger zero-padded majorization required here. Physical source capture and the source-weighted global heat assembly remain separate from these local spectral inequalities, so the original positive point-spectrum question is still open.
